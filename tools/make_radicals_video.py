"""Tạo video giới thiệu bộ thủ (MP4 1920×1080, phụ đề tiếng Việt in sẵn, nhạc nền tự soạn; file .srt riêng cho YouTube).

python -X utf8 tools/make_radicals_video.py            # dựng toàn bộ
python -X utf8 tools/make_radicals_video.py --preview 30,95   # chỉ xuất vài khung PNG để xem nhanh
python -X utf8 tools/make_radicals_video.py --lang en --episode all   # bản tiếng Anh → _downloads/video/en/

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
VOICE_EN, RATE_EN = 'en-US-AvaNeural', '-5%'
VOICE_ZH, RATE_ZH = 'zh-TW-HsiaoChenNeural', '-15%'


class _VietnamesePack:
    """Lời đọc và chữ trên hình của bản tiếng Việt (bản tiếng Anh: radicals_video_script_en.py)."""
    UI = dict(
        brand='Du Học Khai Trí',
        episode='Tập', strokes='nét', radical_prefix='Bộ ', radical_suffix='', variants='Dạng khác:',
        mnemonic='💡 Mẹo nhớ', caution='⚠ Lưu ý dễ nhầm', hv='HV: ',
        stages=['1 Hình vật', '2 Giản lược', '3 Biến thành nét', '4 Thành bộ'],
        intro0a='Hơn 3.000 năm trước', intro0b='chữ được khắc lên mai rùa và xương thú',
        intro1='Người xưa viết bằng cách vẽ', intro2='Hình vẽ → bộ thủ → chữ Hán',
        thumb_kicker='TẬP {no} · BỘ THỦ TIẾNG TRUNG', thumb_line1='Từ hình vẽ', thumb_line2='thành chữ Hán',
        end_line='Học đủ 214 bộ thủ · hình minh họa · phát âm Hoa ngữ Đài Loan',
    )
    GRID_NOTE = 'Nhìn hình  ·  Nghe, đọc to  ·  Gắn vào từ  ·  Ôn giãn cách'

    @staticmethod
    def say_name(r):
        return f'Bộ {r["name"]}. Nghĩa là {r["meaning"].replace(";", ",")}. Đọc là:'

    @staticmethod
    def say_tip(r):
        return 'Mẹo nhớ: ' + r['mnemonic']

    @staticmethod
    def say_found_in(r):
        return f'Bộ {r["name"]} có trong:'

    @staticmethod
    def say_example(e):
        return f"{e['hv']}, {e['meaning']}.", f"{e['char']} {e['pinyin']} · Hán Việt: {e['hv']} · {e['meaning']}"

    @staticmethod
    def say_word(e):
        return f"Từ: {e['word_meaning']}."

    @staticmethod
    def say_caution(text):
        return 'Lưu ý: ' + text

    @staticmethod
    def say_chapter(no, title):
        return f'Phần {"một" if no == 1 else "hai"}. {title}.', f'PHẦN {no}'

    @staticmethod
    def grid_heading(n):
        return f'Hôm nay: {n} bộ thủ'


# Ngôn ngữ đang dựng; đổi bằng set_lang() (tham số --lang).
LANG, L, VOICE_MAIN, RATE_MAIN, OUT_LANG = 'vi', _VietnamesePack, VOICE_VI, RATE_VI, OUT


def set_lang(lang):
    """vi: bản gốc, ghi vào _downloads/video/. en: bản tiếng Anh, ghi vào _downloads/video/en/."""
    global LANG, L, S, VOICE_MAIN, RATE_MAIN, OUT_LANG, get_radicals
    LANG = lang
    if lang == 'en':
        import radicals_video_script_en as SE
        from radicals_en import get_radicals_en
        L, S, VOICE_MAIN, RATE_MAIN, OUT_LANG, get_radicals = SE, SE, VOICE_EN, RATE_EN, OUT / 'en', get_radicals_en
    elif lang != 'vi':
        raise SystemExit(f'Ngôn ngữ không hỗ trợ: {lang}')


def video_name(no):
    return f'chinese-radicals-ep-{no:02}' if LANG == 'en' else f'bo-thu-tap-{no}'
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
    tries = 10
    for attempt in range(1, tries + 1):
        await asyncio.sleep(.6)   # gọi dồn dập dễ bị dịch vụ chặn tạm thời
        try:
            await asyncio.wait_for(edge_tts.Communicate(text, voice, rate=rate).save(str(temp)), timeout=30)
            if temp.stat().st_size < 1000:
                raise ValueError('âm thanh rỗng')
            temp.replace(target)
            return target
        except Exception as exc:  # mạng/dịch vụ chập chờn: chờ lâu dần rồi thử lại
            temp.unlink(missing_ok=True)
            print(f'  thử lại giọng đọc ({attempt}/{tries}): {type(exc).__name__}', flush=True)
            if attempt == tries:
                raise RuntimeError(f'Không tạo được giọng đọc: {text[:40]}…') from exc
            await asyncio.sleep(min(90, 6 * attempt))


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

    async def say(self, text, caption=None, voice=None, rate=None, gap=GAP, min_len=0.0):
        """Thêm một câu đọc; trả về (bắt đầu, kết thúc). Phụ đề giữ chữ Hán, giọng Việt/Anh bỏ chữ Hán."""
        voice, rate = voice or VOICE_MAIN, rate or RATE_MAIN
        spoken = text
        for written, said in getattr(L, 'SPEAK_FIX', {}).items():
            spoken = spoken.replace(written, said)
        if voice != VOICE_ZH:
            spoken = re.sub(r'[⺀-鿿豈-﫿]+', '', text)
            spoken = re.sub(r'\s+([,.:;])', r'\1', re.sub(r'\s{2,}', ' ', spoken)).replace(',,', ',').strip()
        path = trimmed(await tts(spoken, voice, rate))
        start, length = self.t, duration(path)
        self.clips.append((start, path))
        if caption is not False:
            self.add_caption(start, start + length, caption or text)
        self.t = start + max(length, min_len) + gap
        return start, start + max(length, min_len)

    def add_caption(self, start, end, text, limit=100):
        """Phụ đề tối đa 2 dòng: câu dài được tách theo dấu câu, chia thời gian theo số chữ."""
        parts = [p for p in re.split(r'(?<=[.:!?])\s+', text) if p]
        chunks = []
        for p in parts:
            if chunks and len(chunks[-1]) + 1 + len(p) <= limit:
                chunks[-1] += ' ' + p
            elif len(p) > limit and ', ' in p:   # một câu quá dài: tách tiếp ở dấu phẩy gần giữa
                cut = p.rfind(', ', 0, len(p) // 2 + 20) + 1 or p.find(', ') + 1
                chunks += [p[:cut].strip(), p[cut:].strip()]
            else:
                chunks.append(p)
        total, t = sum(len(c) for c in chunks), start
        for c in chunks:
            nxt = t + (end - start) * len(c) / total
            self.captions.append(dict(start=t, end=nxt - (.05 if c is not chunks[-1] else 0), text=c))
            t = nxt

    def clip(self, path, caption=None, gap=GAP):
        path = trimmed(path)
        start, length = self.t, duration(path)
        self.clips.append((start, path))
        if caption:
            self.captions.append(dict(start=start, end=start + max(length, 1.2), text=caption))
        self.t = start + length + gap
        return start, start + length


async def build_timeline(ep):
    rows = {r['id']: r for r in get_radicals()}
    tl = Timeline()
    radicals = []
    for item in ep['radicals']:
        r = rows[item['id']]
        radicals.append(dict(id=r['id'], char=r['char'], name=r['name'], pinyin=r['pinyin'], meaning=r['meaning'],
                             strokes=r['strokes'], variants=r['variants'], mnemonic=r['mnemonic'],
                             img=f"/site/assets/img/radicals/{r['id']:03}.svg", caution=item.get('caution'),
                             examples=[dict(char=c, pinyin=p, hv=hv, meaning=m, word=w, word_pinyin=wp, word_meaning=wm)
                                       for c, p, hv, m, w, wp, wm in item['examples']],
                             history=item['history']))
    subtitle = ep['subtitle'] or '  '.join(r['char'] for r in radicals)

    if ep['no'] == 1:
        await intro_episode_1(tl)
    else:
        # Tập 2 trở đi: màn tên tập (2 câu) → lưới các bộ của tập + nhắc 4 bước.
        t0, cues = tl.t, []
        for line in ep['intro'][:2]:
            a, b = await tl.say(line, gap=.5)
            cues.append(dict(kind='title', start=a, end=b))
        tl.scenes.append(dict(type='title', start=0, end=tl.t, cues=cues))
        g0 = tl.t
        a, b = await tl.say(ep['intro'][2], min_len=3 + .35 * len(radicals))
        tl.scenes.append(dict(type='grid', start=g0 - .3, end=tl.t + .3, cues=[dict(kind='grid', start=a, end=b)],
                              heading=L.grid_heading(len(radicals)), note=L.GRID_NOTE))
        tl.t += SCENE_GAP
    await body(tl, ep, radicals)
    # Website học bộ thủ hiện chỉ có tiếng Việt, nên bản tiếng Anh không ghi đường dẫn.
    return dict(episode=ep['no'], title=ep['title'], subtitle=subtitle, url=SITE_URL if LANG == 'vi' else '',
                lang=LANG, ui=L.UI, fps=FPS, duration=tl.t,
                radicals=radicals, introMorph=ep['intro_morph'], tagline=ep['tagline'], thumbTitle=ep['thumb_title'],
                thumbId=ep['thumb_id'], scenes=tl.scenes, captions=tl.captions,
                extraChars=''.join(p['glyph'] for blk in (S.WHY, S.METHOD) for p in blk['points'])), tl


async def intro_episode_1(tl):
    cues = []
    for i, line in enumerate(S.INTRO):
        a, b = await tl.say(line, min_len=4.5 if i == 1 else 0)
        cues.append(dict(kind=f'intro{i}', start=a, end=b))
    tl.scenes.append(dict(type='intro', start=0, end=tl.t + SCENE_GAP - GAP, cues=cues))
    tl.t += SCENE_GAP
    # Vì sao học bộ thủ trước, rồi cách nhớ lâu: mỗi ý một thẻ, hiện dần theo lời đọc.
    for block in (S.WHY, S.METHOD):
        p0, cues = tl.t, []
        a, b = await tl.say(block['lead'], gap=.5)
        cues.append(dict(kind='lead', start=a, end=b))
        for pt in block['points']:
            a, b = await tl.say(pt['say'], gap=.5)
            cues.append(dict(kind='point', start=a, end=b))
        tl.t += .4
        tl.scenes.append(dict(type='points', start=p0 - .3, end=tl.t, heading=block['heading'], cues=cues,
                              points=[dict(title=p['title'], glyph=p['glyph'], note=p['note']) for p in block['points']]))
        tl.t += SCENE_GAP
    t0 = tl.t
    a, b = await tl.say(S.INTRO_TITLE, min_len=3.5)
    tl.scenes.append(dict(type='title', start=t0 - .3, end=tl.t + .3, cues=[dict(kind='title', start=a, end=b)]))
    tl.t += SCENE_GAP


async def body(tl, ep, radicals):
    """Phần chính (từng bộ thủ) và phần kết, dùng chung cho mọi tập."""
    chapters = ep['chapters']
    chapter_no = 0
    for index, r in enumerate(radicals):
        if r['id'] in chapters:
            chapter_no += 1
            title = chapters[r['id']]
            # Các bộ thuộc phần này: từ bộ hiện tại đến trước bộ mở phần tiếp theo.
            nxt = next((j for j in range(index + 1, len(radicals)) if radicals[j]['id'] in chapters), len(radicals))
            members = [x['char'] for x in radicals[index:nxt]]
            c0 = tl.t
            spoken, label = L.say_chapter(chapter_no, title)
            await tl.say(spoken, min_len=1.6)
            tl.scenes.append(dict(type='chapter', start=c0 - .3, end=tl.t + .2, label=label, title=title, chars=members))
            tl.t += .4
        s0 = tl.t
        cues = []
        a, b = await tl.say(L.say_name(r), gap=.25)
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
        a, b = await tl.say(L.say_tip(r))
        cues.append(dict(kind='mnemonic', start=a, end=b))
        ea, _ = await tl.say(L.say_found_in(r), gap=.2)
        marks = []
        for e in r['examples']:
            # Chữ → nghĩa → từ thông dụng chứa chữ đó.
            m0, _ = tl.clip(await tts(e['char'] + '。', VOICE_ZH, RATE_ZH), gap=.1)
            marks.append(m0)
            spoken, cap = L.say_example(e)
            await tl.say(spoken, caption=cap, gap=.25)
            w0, w1 = tl.clip(await tts(e['word'] + '。', VOICE_ZH, RATE_ZH), gap=.1)
            await tl.say(L.say_word(e), caption=False, gap=.35)
            tl.captions.append(dict(start=w0, end=tl.t - .35, text=f"{e['word']} {e['word_pinyin']} · {e['word_meaning']}"))
        cues.append(dict(kind='examples', start=ea, end=tl.t - .3, marks=marks))
        if r['caution']:
            a, b = await tl.say(L.say_caution(r['caution']), min_len=3)
            cues.append(dict(kind='caution', start=a, end=b))
        tl.t += .5
        tl.scenes.append(dict(type='radical', index=index, start=s0 - .2, end=tl.t + .1, cues=cues))
        tl.t += SCENE_GAP

    o0 = tl.t
    cues = []
    for line in ep['outro']:
        a, b = await tl.say(line, gap=.5)
        cues.append(dict(kind='outro', start=a, end=b))
    tl.t += 1.5
    tl.scenes.append(dict(type='outro', start=o0 - .3, end=tl.t, cues=cues))
    # Cảnh liền nhau: mỗi cảnh kết thúc khi cảnh sau bắt đầu.
    for prev, nxt in zip(tl.scenes, tl.scenes[1:]):
        prev['end'] = nxt['start']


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


def midi_hz(note):
    return 440.0 * 2 ** ((note - 69) / 12)


def music_loop(seed=7):
    """Soạn một vòng nhạc nền gốc (~50 giây, lặp liền mạch), không dùng nhạc có bản quyền.

    Ngũ cung Rê (D E F# A B), 76 nhịp/phút, vòng hợp âm D–Bm–G–A mỗi hợp âm 2 ô nhịp.
    Tiếng gảy kiểu đàn tranh bằng tổng các họa âm tắt dần; nền hợp âm êm; bass nhẹ.
    Hồi âm tính bằng tích chập vòng nên đuôi hồi âm nối vào đầu vòng, lặp không bị khựng.
    """
    rng = np.random.default_rng(seed)
    beat = 60 / 76
    bars, per_chord = 16, 2
    n = int(bars * 4 * beat * RATE_HZ)
    buf = np.zeros((n, 2), dtype=np.float64)

    def add(start_s, mono, pan=0.0):
        idx = (int(start_s * RATE_HZ) + np.arange(len(mono))) % n   # vòng: đuôi nốt quấn về đầu
        buf[idx, 0] += mono * (1 - pan) * .5 * 2 ** .5
        buf[idx, 1] += mono * (1 + pan) * .5 * 2 ** .5

    def pluck(freq, dur=2.4, amp=1.0):
        t = np.arange(int(dur * RATE_HZ)) / RATE_HZ
        tone = sum((1 / k ** 1.3) * np.sin(2 * np.pi * freq * k * (1 + .0004 * k) * t) * np.exp(-(1.8 + 1.4 * k) * t)
                   for k in range(1, 9))
        return amp * tone * np.minimum(1, t / .004)

    def pad(freqs, dur):
        t = np.arange(int(dur * RATE_HZ)) / RATE_HZ
        env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.2)
        return env * sum(np.sin(2 * np.pi * f * t) + .6 * np.sin(2 * np.pi * f * 1.003 * t) for f in freqs) / len(freqs)

    chords = [  # (gốc bass, âm hợp âm cho nền, nốt ngũ cung hợp cho giai điệu)
        (38, [62, 66, 69], [74, 76, 78, 81, 69, 66]),   # D
        (35, [59, 62, 66], [71, 74, 78, 83, 66, 69]),   # Bm
        (31, [59, 62, 67], [71, 74, 76, 79, 83, 67]),   # G
        (33, [61, 64, 69], [69, 76, 81, 73, 71, 64]),   # A
    ]
    rhythm = [1, 0, .6, 0, .8, .5, 0, .6]   # xác suất gảy từng nốt móc đơn trong ô nhịp
    prev = 74
    for bar in range(bars):
        root, tones, melody = chords[(bar // per_chord) % len(chords)]
        bar_t = bar * 4 * beat
        if bar % per_chord == 0:
            add(bar_t, .22 * pad([midi_hz(x) for x in tones], per_chord * 4 * beat + 1.0))
        for b in (0, 2):
            t = np.arange(int(1.6 * RATE_HZ)) / RATE_HZ
            add(bar_t + b * beat, .30 * np.sin(2 * np.pi * midi_hz(root + 12) * t) * np.exp(-2.2 * t) * np.minimum(1, t / .01))
        for step, p in enumerate(rhythm):
            if rng.random() >= p:
                continue
            # Đi giai điệu gần nốt trước cho mượt.
            choices = sorted(melody, key=lambda m: abs(m - prev) + rng.random() * 4)[:3]
            note = choices[int(rng.integers(len(choices)))]
            prev = note
            add(bar_t + step * beat / 2 + rng.normal(0, .006), pluck(midi_hz(note), amp=.55 + .25 * rng.random()),
                pan=float(rng.uniform(-.35, .35)))
    # Hồi âm: đáp ứng xung nhiễu tắt dần ~1,8 giây, tích chập vòng bằng FFT.
    ir_len = int(1.8 * RATE_HZ)
    t = np.arange(ir_len) / RATE_HZ
    wet = np.empty_like(buf)
    for ch in range(2):
        ir = np.zeros(n)
        noise = rng.normal(0, 1, ir_len) * np.exp(-3.8 * t)
        ir[:ir_len] = np.convolve(noise, np.ones(24) / 24, mode='same')   # làm mềm tiếng vang
        ir /= np.sqrt(np.sum(ir ** 2))
        wet[:, ch] = np.fft.irfft(np.fft.rfft(buf[:, ch]) * np.fft.rfft(ir), n)
    loop = buf + .35 * wet
    return (loop / np.max(np.abs(loop))).astype(np.float32)


def music_bed(speech, total):
    """Nhạc nền dài bằng video; tự nhỏ đi khi có giọng đọc (ducking), mở/kết mờ dần."""
    loop = music_loop()
    reps = int(np.ceil(len(speech) / len(loop)))
    music = np.tile(loop, (reps, 1))[:len(speech)]
    # Độ lớn giọng đọc theo khung 20 ms → hệ số nhạc: 0.35 khi có lời, 1 khi nghỉ.
    hop = int(.02 * RATE_HZ)
    frames = len(speech) // hop + 1
    padded = np.zeros(frames * hop)
    mono = np.abs(speech).mean(axis=1)
    padded[:len(mono)] = mono
    level = padded.reshape(frames, hop).mean(axis=1)
    target = np.where(level > .004, .35, 1.0)
    gain = np.empty(frames)
    g = 1.0
    for i, tg in enumerate(target):      # xuống nhanh (~0,1 s), lên chậm (~0,8 s)
        g += (tg - g) * (.2 if tg < g else .025)
        gain[i] = g
    gain = np.interp(np.arange(len(speech)) / hop, np.arange(frames), gain)
    t = np.arange(len(speech)) / RATE_HZ
    fades = np.minimum(1, t / 2.5) * np.clip((total + 1 - t) / 4, 0, 1)
    return music * (.32 * gain * fades)[:, None]


def mix_audio(tl, total, path):
    """Đặt từng đoạn đọc và tiếng ting đúng thời điểm, thêm nhạc nền, rồi ghi một file WAV."""
    out = np.zeros((int(total * RATE_HZ) + RATE_HZ, 2), dtype=np.float32)
    for start, p in tl.clips:
        samples = read_wav(p)
        i = int(start * RATE_HZ)
        n = min(len(samples), len(out) - i)
        out[i:i + n] += samples[:n]
    out += music_bed(out, total)
    for start in tl.sfx:
        samples, i = ting() * .7, int(start * RATE_HZ)
        n = min(len(samples), len(out) - i)
        out[i:i + n] += samples[:n]
    peak = float(np.max(np.abs(out))) or 1.0
    if peak > .98:  # tránh rè khi hai âm chồng nhau
        out *= .98 / peak
    pcm = (np.clip(out[:int(total * RATE_HZ)], -1, 1) * 32767).astype('<i2')
    with wave.open(str(path), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(RATE_HZ)
        w.writeframes(pcm.tobytes())


def report_levels(tl, total):
    """In độ lớn giọng so với nhạc (dB) lúc có lời và lúc nghỉ, để kiểm tra nhạc không lấn giọng."""
    speech = np.zeros((int(total * RATE_HZ) + RATE_HZ, 2), dtype=np.float32)
    for start, p in tl.clips:
        s, i = read_wav(p), int(start * RATE_HZ)
        n = min(len(s), len(speech) - i)
        speech[i:i + n] += s[:n]
    music = music_bed(speech, total)
    hop = int(.05 * RATE_HZ)
    sp = np.sqrt((speech[:len(speech) // hop * hop, 0].reshape(-1, hop) ** 2).mean(axis=1))
    mu = np.sqrt((music[:len(music) // hop * hop, 0].reshape(-1, hop) ** 2).mean(axis=1))
    talking = sp > .02
    db = lambda x: 20 * np.log10(max(float(x), 1e-9))
    print(f'Giọng khi đọc: {db(sp[talking].mean()):.1f} dB · nhạc khi có lời: {db(mu[talking].mean()):.1f} dB'
          f' · nhạc lúc nghỉ: {db(mu[~talking].mean()):.1f} dB')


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
                    target = OUT_LANG / f"preview-tap-{timeline['episode']}-{sec:06.1f}.jpg"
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
            (OUT_LANG / (f"thumbnail-ep-{timeline['episode']:02}.jpg" if LANG == 'en' else f"thumbnail-tap-{timeline['episode']}.jpg")).write_bytes(base64.b64decode(data.split(',', 1)[1]))
            if errors:
                raise RuntimeError('Lỗi trong trang dựng hình: ' + '; '.join(errors))
            browser.close()
    finally:
        server.shutdown()


def parse_episodes(spec):
    """'2' → [2]; '2-5' → [2,3,4,5]; '2,4' → [2,4]; 'all' → mọi tập."""
    if spec == 'all':
        return S.episode_numbers()
    out = []
    for part in spec.split(','):
        a, _, b = part.partition('-')
        out += list(range(int(a), int(b or a) + 1))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--episode', default='1', help='Số tập: 1, 2-5, 2,4 hoặc all (mặc định 1)')
    parser.add_argument('--preview', help='Danh sách giây cần xuất ảnh xem thử, ví dụ 5,40,62')
    parser.add_argument('--skip-existing', action='store_true', help='Bỏ qua tập đã có file MP4')
    parser.add_argument('--lang', default='vi', choices=['vi', 'en'], help='vi (mặc định) hoặc en: bản tiếng Anh, ghi vào _downloads/video/en/')
    args = parser.parse_args()
    set_lang(args.lang)
    OUT_LANG.mkdir(parents=True, exist_ok=True)
    for no in parse_episodes(args.episode):
        if args.skip_existing and not args.preview and (OUT_LANG / f'{video_name(no)}.mp4').exists():
            print(f'Tập {no}: đã có video, bỏ qua.')
            continue
        if args.preview:
            make_episode(no, args.preview)
            continue
        # Khóa theo tập để có thể chạy nhiều tiến trình dựng song song (ví dụ một tiến trình đi xuôi,
        # một đi ngược) mà không dựng trùng. Khóa cũ do tiến trình bị dừng để lại: xóa tay
        # (canh-dung-video.ps1 tự xóa khi không còn tiến trình dựng nào).
        lock = OUT_LANG / f'{video_name(no)}.lock'
        try:
            lock.open('x').close()
        except FileExistsError:
            print(f'Tập {no}: tiến trình khác đang dựng, bỏ qua.')
            continue
        try:
            make_episode(no)
        finally:
            lock.unlink(missing_ok=True)


def make_episode(no, preview=None):
    ep = S.get_episode(no)
    print(f'== Tập {no}: {ep["title"]}', flush=True)
    timeline, tl = asyncio.run(build_timeline(ep))
    total = timeline['duration']
    print(f'Thời lượng: {int(total // 60)} phút {total % 60:.0f} giây · {len(tl.clips)} đoạn âm thanh')
    (OUT_LANG / f'timeline-tap-{no}.json').write_text(json.dumps(timeline, ensure_ascii=False, indent=1), encoding='utf-8')
    if preview:
        render(timeline, [float(x) for x in preview.split(',')], None, None)
        return
    name = video_name(no)
    audio = OUT_LANG / f'{name}.wav'
    mix_audio(tl, total, audio)
    # Phụ đề đã in sẵn trên hình. File .srt chỉ để tải lên YouTube nếu cần, nên để ở thư mục riêng và
    # đặt tên khác tên video: trình phát (Windows Media Player, VLC…) tự nạp .srt cùng tên, chồng thêm
    # một lớp chữ lên phụ đề in sẵn, nhìn như chữ có bóng.
    (OUT_LANG / f'{name}.srt').unlink(missing_ok=True)
    (OUT_LANG / 'youtube').mkdir(exist_ok=True)
    write_srt(timeline['captions'], OUT_LANG / 'youtube' / (f'subtitles-ep-{no:02}-youtube-only.srt' if LANG == 'en' else f'phu-de-tap-{no}-chi-dung-cho-youtube.srt'))
    video = OUT_LANG / f'{name}.mp4'
    # Dựng ra file tạm rồi mới đổi tên: nếu bị dừng giữa chừng, không để lại file MP4 dở dang
    # mà --skip-existing lại tưởng là tập đã xong.
    partial = OUT_LANG / f'{name}.dang-dung.mp4'
    render(timeline, None, partial, audio)
    partial.replace(video)
    audio.unlink(missing_ok=True)
    report_levels(tl, total)
    print('Hoàn tất:', video.relative_to(ROOT), f'({video.stat().st_size / 1e6:.1f} MB)')


if __name__ == '__main__':
    main()
