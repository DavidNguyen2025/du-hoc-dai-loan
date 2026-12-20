"""Tạo MP3 zh-TW bằng edge-tts; chỉ chạy khi cập nhật media, không chạy trong build.

python -X utf8 tools/generate_radicals_audio.py
Chỉ gửi chữ học liệu công khai. Timeout 30s/lần, tối đa 3 lần, concurrency 4.
File được ghi tạm rồi đổi tên; dừng chương trình giữ file đã hoàn tất để chạy tiếp.
"""
import argparse
import asyncio
import hashlib
import json
import logging
from pathlib import Path
import shutil
import sys
import edge_tts
from radicals_media import media_rows

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'site' / 'assets' / 'audio' / 'radicals'
VOICE = 'zh-TW-HsiaoChenNeural'
RATE = '-15%'
TIMEOUT_SECONDS = 30
MAX_ATTEMPTS = 3
CONCURRENCY = 4
LOG = logging.getLogger('radicals.audio')

def fingerprint(text):
    return hashlib.sha256(f'{VOICE}|{RATE}|{text}'.encode()).hexdigest()

async def generate(force=False):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    cache = ROOT / '_downloads' / 'radicals-audio-cache'
    cache.mkdir(parents=True, exist_ok=True)
    semaphore = asyncio.Semaphore(CONCURRENCY)
    rows = media_rows()
    # Một âm có thể dùng cho nhiều bộ, nhưng mỗi bộ có file riêng để URL ổn định.
    sounds = {r['pinyin']: r['speech'] + '。' for r in rows}
    async def create(pinyin, text):
        target = cache / f'{fingerprint(text)}.mp3'
        if target.exists() and target.stat().st_size > 1000 and not force:
            return pinyin, target
        async with semaphore:
            temp = target.with_suffix('.part')
            for attempt in range(1, MAX_ATTEMPTS + 1):
                try:
                    await asyncio.wait_for(edge_tts.Communicate(text, VOICE, rate=RATE).save(str(temp)), timeout=TIMEOUT_SECONDS)
                    if temp.stat().st_size < 1000:
                        raise ValueError('Âm thanh quá ngắn hoặc rỗng')
                    temp.replace(target)
                    LOG.info('Đã tạo %s', pinyin)
                    return pinyin, target
                except asyncio.CancelledError:
                    temp.unlink(missing_ok=True)
                    raise
                except Exception as exc:
                    temp.unlink(missing_ok=True)
                    LOG.warning('%s lần %s/%s: %s', pinyin, attempt, MAX_ATTEMPTS, exc)
                    if attempt == MAX_ATTEMPTS:
                        raise RuntimeError(f'Không tạo được âm {pinyin}') from exc
                    await asyncio.sleep(attempt * 2)
    results = await asyncio.gather(*(create(p, t) for p,t in sounds.items()))
    files = dict(results)
    manifest = {'voice': VOICE, 'rate': RATE, 'engine': 'edge-tts 7.4.2', 'items': []}
    for row in rows:
        filename = f"{row['id']:03}.mp3"
        source = files[row['pinyin']]
        target = OUTPUT / filename
        temp = target.with_suffix('.tmp')
        shutil.copyfile(source, temp)
        temp.replace(target)
        manifest['items'].append(dict(id=row['id'], char=row['char'], pinyin=row['pinyin'],
                                     synthesis_text=sounds[row['pinyin']], file=filename,
                                     sha256=hashlib.sha256(target.read_bytes()).hexdigest()))
    target = OUTPUT / 'manifest.json'
    temp = target.with_suffix('.tmp')
    temp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    temp.replace(target)
    LOG.info('Hoàn tất %s tệp MP3 cho %s âm Pinyin', len(rows), len(sounds))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--force', action='store_true', help='Tạo lại toàn bộ âm, bỏ qua cache')
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format='%(levelname)s %(message)s', stream=sys.stdout)
    try:
        asyncio.run(generate(args.force))
    except KeyboardInterrupt:
        LOG.warning('Đã dừng; chạy lại để tiếp tục từ cache.')
        raise SystemExit(130)
