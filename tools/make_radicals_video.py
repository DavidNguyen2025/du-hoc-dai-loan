"""Tạo video giới thiệu bộ thủ (MP4 1920×1080, phụ đề tiếng Việt in sẵn + file .srt).

python -X utf8 tools/make_radicals_video.py            # dựng toàn bộ
python -X utf8 tools/make_radicals_video.py --preview 30,95   # chỉ xuất vài khung PNG để xem nhanh

Cần: edge-tts, playwright (Chromium), imageio-ffmpeg. Giọng đọc tạo qua dịch vụ edge-tts
(chỉ gửi lời dẫn học liệu công khai), lưu cache ở _downloads/video-cache để chạy lại không tạo lại.
Kết quả ghi vào _downloads/video/ (không đưa vào git vì dung lượng lớn).
"""
import argparse
import asyncio
import base64
import functools
import hashlib
import json
import re
import subprocess
import sys
import threading
import wave
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import edge_tts
import imageio_ffmpeg
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from radicals import get_radicals  # noqa: E402
import radicals_video_script as S  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / '_downloads' / 'video-cache'
OUT = ROOT / '_downloads' / 'video'
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
VOICE_VI, RATE_VI = 'vi-VN-HoaiMyNeural', '+0%'
VOICE_ZH, RATE_ZH = 'zh-TW-HsiaoChenNeural', '-15%'
FPS = 30
GAP, SCENE_GAP, MIN_MORPH = .35, .6, 6.5
SITE_URL = 'davidnguyen2025.github.io/du-hoc-dai-loan/hoc-bo-thu.html'


async def tts(text, voice, rate):
    """Tạo MP3 có cache theo giọng/tốc độ/câu; thử lại 3 lần, mỗi lần tối đa 30 giây."""
    CACHE.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:24]
    target = CACHE / f'{key}.mp3'
    if target.exists() and target.stat().st_size > 1000:
        return target
    temp = target.with_suffix('.part')
    for attempt in range(1, 6):
        try:
            await asyncio.wait_for(edge_tts.Communicate(text, voice, rate=rate).save(str(temp)), timeout=30)
            if temp.stat().st_size < 1000:
                raise ValueError('âm thanh rỗng')
            temp.replace(target)
            return target
        except Exception as exc:  # mạng/dịch vụ chập chờn: chờ lâu dần rồi thử lại
            temp.unlink(missing_ok=True)
            print(f'  thử lại giọng đọc ({attempt}/5): {type(exc).__name__} {exc}', flush=True)
            if attempt == 5:
                raise RuntimeError(f'Không tạo được giọng đọc: {text[:40]}…') from exc
            await asyncio.sleep(4 * attempt)


def trimmed(path):
    """Bỏ khoảng lặng đầu/cuối của giọng tổng hợp (thường 0,3–0,7 giây) để nhịp video gọn."""
    target = CACHE / f'trim-{hashlib.sha256(str(path).encode()).hexdigest()[:16]}-{path.stat().st_size}.wav'
    if not target.exists():
        flt = ('silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.04,areverse,'
               'silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse')
        subprocess.run([FFMPEG, '-y', '-hide_banner', '-loglevel', 'error', '-i', str(path), '-af', flt,
                        '-ar', '48000', '-ac', '2', str(target)], check=True)
    return target


def duration(path):
    """Độ dài file âm thanh (giây) đọc từ thông tin ffmpeg."""
    info = subprocess.run([FFMPEG, '-hide_banner', '-i', str(path)], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    m = re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)', info)
    if not m:
        raise RuntimeError(f'Không đọc được độ dài {path}')
    h, mnt, s = m.groups()
    return int(h) * 3600 + int(mnt) * 60 + float(s)


class Timeline:
    def __init__(self):
        self.t = .6
        self.clips, self.captions, self.scenes, self.sfx = [], [], [], []

    async def say(self, text, caption=None, voice=VOICE_VI, rate=RATE_VI, gap=GAP, min_len=0.0):
        """Thêm một câu đọc; trả về (bắt đầu, kết thúc). Phụ đề giữ chữ Hán, giọng Việt bỏ chữ Hán."""
        spoken = text
        if voice == VOICE_VI:
            spoken = re.sub(r'[⺀-鿿豈-﫿]+', '', text)
            spoken = re.sub(r'\s+([,.:;])', r'\1', re.sub(r'\s{2,}', ' ', spoken)).replace(',,', ',').strip()
        path = trimmed(await tts(spoken, voice, rate))
        start, length = self.t, duration(path)
        self.clips.append((start, path))
        if caption is not False:
            self.captions.append(dict(start=start, end=start + length, text=caption or text))
        self.t = start + max(length, min_len) + gap
        return start, start + max(length, min_len)

    def clip(self, path, caption=None, gap=GAP):
        path = trimmed(path)
        start, length = self.t, duration(path)
        self.clips.append((start, path))
        if caption:
            self.captions.append(dict(start=start, end=start + max(length, 1.2), text=caption))
        self.t = start + length + gap
        return start, start + length


async def build_timeline():
    rows = {r['id']: r for r in get_radicals()}
    tl = Timeline()
    radicals = []
    for item in S.RADICALS:
        r = rows[item['id']]
        radicals.append(dict(id=r['id'], char=r['char'], name=r['name'], pinyin=r['pinyin'], meaning=r['meaning'],
                             strokes=r['strokes'], variants=r['variants'], mnemonic=r['mnemonic'],
                             img=f"/site/assets/img/radicals/{r['id']:03}.svg", caution=item.get('caution'),
                             examples=[dict(char=c, pinyin=p, hv=hv, meaning=m, word=S.WORDS[c][0],
                                            word_pinyin=S.WORDS[c][1], word_meaning=S.WORDS[c][2])
                                       for c, p, hv, m in item['examples']],
                             history=item['history']))

    # Mở đầu
    start = tl.t
    cues = []
    for i, line in enumerate(S.INTRO):
        a, b = await tl.say(line, min_len=4.5 if i == 1 else 0)
        cues.append(dict(kind=f'intro{i}', start=a, end=b))
    tl.scenes.append(dict(type='intro', start=0, end=tl.t + SCENE_GAP - GAP, cues=cues))
    tl.t += SCENE_GAP

    chapter_no = 0
    for index, r in enumerate(radicals):
        if r['id'] in S.CHAPTERS:
            chapter_no += 1
            title = S.CHAPTERS[r['id']]
            # Các bộ thuộc phần này: từ bộ hiện tại đến trước bộ mở phần tiếp theo.
            nxt = next((j for j in range(index + 1, len(radicals)) if radicals[j]['id'] in S.CHAPTERS), len(radicals))
            members = [x['char'] for x in radicals[index:nxt]]
            c0 = tl.t
            await tl.say(f'Phần {"một" if chapter_no == 1 else "hai"}. {title}.', min_len=1.6)
            tl.scenes.append(dict(type='chapter', start=c0 - .3, end=tl.t + .2, label=f'PHẦN {chapter_no}', title=title, chars=members))
            tl.t += .4
        s0 = tl.t
        cues = []
        a, b = await tl.say(f'Bộ {r["name"]}. Nghĩa là {r["meaning"].replace(";", ",")}. Đọc là:', gap=.25)
        cues.append(dict(kind='name', start=a, end=b))
        audio = ROOT / 'site' / 'assets' / 'audio' / 'radicals' / f"{r['id']:03}.mp3"
        # Phát âm tiếng Hoa Đài Loan hai lần để người học kịp nghe và nhẩm theo.
        a, _ = tl.clip(audio, gap=.7)
        _, b = tl.clip(audio, gap=.5)
        tl.captions.append(dict(start=a, end=b, text=f"{r['char']}  {r['pinyin']}"))
        cues.append(dict(kind='say', start=a, end=b))
        a, b = await tl.say(r['history'], min_len=MIN_MORPH)
        cues.append(dict(kind='history', start=a, end=b))
        tl.sfx.append(a + .83 * (b - a))   # tiếng "ting" khi chữ hiện rõ
        a, b = await tl.say('Mẹo nhớ: ' + r['mnemonic'])
        cues.append(dict(kind='mnemonic', start=a, end=b))
        ea, _ = await tl.say(f'Bộ {r["name"]} có trong:', gap=.2)
        marks = []
        for e in r['examples']:
            # Chữ → nghĩa → từ thông dụng chứa chữ đó.
            m0, _ = tl.clip(await tts(e['char'] + '。', VOICE_ZH, RATE_ZH), gap=.1)
            marks.append(m0)
            await tl.say(f"{e['hv']}, {e['meaning']}.", caption=f"{e['char']} {e['pinyin']} · Hán Việt: {e['hv']} · {e['meaning']}", gap=.25)
            w0, w1 = tl.clip(await tts(e['word'] + '。', VOICE_ZH, RATE_ZH), gap=.1)
            await tl.say(f"Từ: {e['word_meaning']}.", caption=False, gap=.35)
            tl.captions.append(dict(start=w0, end=tl.t - .35, text=f"{e['word']} {e['word_pinyin']} · {e['word_meaning']}"))
        cues.append(dict(kind='examples', start=ea, end=tl.t - .3, marks=marks))
        if r['caution']:
            a, b = await tl.say('Lưu ý: ' + r['caution'], min_len=3)
            cues.append(dict(kind='caution', start=a, end=b))
        tl.t += .5
        tl.scenes.append(dict(type='radical', index=index, start=s0 - .2, end=tl.t + .1, cues=cues))
        tl.t += SCENE_GAP

    o0 = tl.t
    cues = []
    for line in S.OUTRO:
        a, b = await tl.say(line, gap=.5)
        cues.append(dict(kind='outro', start=a, end=b))
    tl.t += 1.5
    tl.scenes.append(dict(type='outro', start=o0 - .3, end=tl.t, cues=cues))
    # Cảnh liền nhau: mỗi cảnh kết thúc khi cảnh sau bắt đầu.
    for prev, nxt in zip(tl.scenes, tl.scenes[1:]):
        prev['end'] = nxt['start']
    return dict(title=S.TITLE, url=SITE_URL, fps=FPS, duration=tl.t, radicals=radicals,
                introMorph=[46, 85, 72], scenes=tl.scenes, captions=tl.captions), tl


def write_srt(captions, path):
    def stamp(sec):
        ms = int(round(sec * 1000))
        return f'{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}'
    lines = []
    for i, c in enumerate(captions, 1):
        lines += [str(i), f"{stamp(c['start'])} --> {stamp(c['end'])}", c['text'], '']
    path.write_text('\n'.join(lines), encoding='utf-8')


RATE_HZ = 48000


def read_wav(path):
    """Đọc WAV 16-bit stereo 48 kHz (định dạng do trimmed() tạo) thành mảng float."""
    with wave.open(str(path), 'rb') as w:
        if w.getframerate() != RATE_HZ or w.getnchannels() != 2 or w.getsampwidth() != 2:
            raise ValueError(f'WAV không đúng định dạng 48 kHz stereo 16-bit: {path}')
        data = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2')
    return data.reshape(-1, 2).astype(np.float32) / 32768


def ting():
    """Tiếng 'ting' nhẹ (hai âm hài, tắt dần) khi chữ hiện rõ."""
    t = np.arange(int(RATE_HZ * 1.2)) / RATE_HZ
    wave_ = .22 * np.sin(2 * np.pi * 1318.5 * t) * np.exp(-5 * t) + .12 * np.sin(2 * np.pi * 1975.5 * t) * np.exp(-7 * t)
    return np.repeat(wave_[:, None], 2, axis=1).astype(np.float32)


def mix_audio(tl, total, path):
    """Đặt từng đoạn đọc và tiếng ting đúng thời điểm rồi cộng lại thành một file WAV."""
    out = np.zeros((int(total * RATE_HZ) + RATE_HZ, 2), dtype=np.float32)
    items = [(s, read_wav(p), 1.0) for s, p in tl.clips] + [(s, ting(), .7) for s in tl.sfx]
    for start, samples, vol in items:
        i = int(start * RATE_HZ)
        n = min(len(samples), len(out) - i)
        out[i:i + n] += samples[:n] * vol
    peak = float(np.max(np.abs(out))) or 1.0
    if peak > .98:  # tránh rè khi hai âm chồng nhau
        out *= .98 / peak
    pcm = (np.clip(out[:int(total * RATE_HZ)], -1, 1) * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE_HZ)
        w.writeframes(pcm.tobytes())


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def render(timeline, preview, out_video, audio_path):
    from playwright.sync_api import sync_playwright
    server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            page = browser.new_page(viewport={'width': 1920, 'height': 1080})
            errors = []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.goto(f'http://127.0.0.1:{server.server_port}/tools/radicals_video/player.html', wait_until='networkidle')
            status = page.evaluate('tl => init(tl)', timeline)
            if not status['fontsOk']:
                print('CẢNH BÁO: chưa tải được phông Be Vietnam Pro / Noto Serif TC, sẽ dùng phông dự phòng.')
            if preview:
                for sec in preview:
                    data = page.evaluate('t => renderFrame(t)', sec)
                    target = OUT / f'preview-{sec:06.1f}.jpg'
                    target.write_bytes(base64.b64decode(data.split(',', 1)[1]))
                    print('Đã ghi', target.relative_to(ROOT))
            else:
                frames = int(timeline['duration'] * FPS)
                enc = subprocess.Popen([FFMPEG, '-y', '-hide_banner', '-loglevel', 'error',
                                        '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                        '-i', str(audio_path), '-map', '0:v', '-map', '1:a',
                                        # JPEG vào là dải màu "pc"; đổi sang chuẩn TV để mọi nền tảng hiển thị đúng màu.
                                        '-vf', 'scale=in_range=pc:out_range=tv,format=yuv420p',
                                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
                                        '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                                        # Chuẩn hóa độ lớn âm thanh (-16 LUFS) cho YouTube/Facebook/điện thoại.
                                        '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000',
                                        '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest',
                                        str(out_video)], stdin=subprocess.PIPE)
                try:
                    for i in range(frames):
                        data = page.evaluate('t => renderFrame(t)', i / FPS)
                        enc.stdin.write(base64.b64decode(data.split(',', 1)[1]))
                        if i % (FPS * 10) == 0:
                            print(f'  khung {i}/{frames} ({i / FPS:.0f}s)', flush=True)
                finally:
                    enc.stdin.close()
                    if enc.wait() != 0:
                        raise RuntimeError('ffmpeg báo lỗi khi mã hóa video')
            data = page.evaluate('() => renderThumbnail()')
            (OUT / 'thumbnail.jpg').write_bytes(base64.b64decode(data.split(',', 1)[1]))
            if errors:
                raise RuntimeError('Lỗi trong trang dựng hình: ' + '; '.join(errors))
            browser.close()
    finally:
        server.shutdown()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--preview', help='Danh sách giây cần xuất ảnh xem thử, ví dụ 5,40,62')
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    timeline, tl = asyncio.run(build_timeline())
    total = timeline['duration']
    print(f'Thời lượng: {int(total // 60)} phút {total % 60:.0f} giây · {len(tl.clips)} đoạn âm thanh')
    (OUT / 'timeline.json').write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding='utf-8')
    if args.preview:
        render(timeline, [float(x) for x in args.preview.split(',')], None, None)
        return
    name = 'bo-thu-tap-1'
    audio = OUT / f'{name}.wav'
    mix_audio(tl, total, audio)
    write_srt(timeline['captions'], OUT / f'{name}.srt')
    video = OUT / f'{name}.mp4'
    render(timeline, None, video, audio)
    audio.unlink(missing_ok=True)
    print('Hoàn tất:', video.relative_to(ROOT), f'({video.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
