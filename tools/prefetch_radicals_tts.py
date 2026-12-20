"""Tạo trước giọng đọc (cache) cho các tập video bộ thủ, gửi nhiều câu song song.

python -X utf8 tools/prefetch_radicals_tts.py --episode 6-21 --workers 8
python -X utf8 tools/prefetch_radicals_tts.py --lang en --episode all

Máy chủ giọng tiếng Việt của edge-tts hay ngắt kết nối (ConnectionClosedBeforeAudio), mỗi câu phải
thử nhiều lần. Gọi tuần tự như make_radicals_video.py thì chỉ được khoảng 1 câu/phút; gửi song song
nhiều câu thì được khoảng 10 câu/phút. File ghi vào cùng cache, cùng khóa với make_radicals_video.py,
nên bản dựng (chạy cùng lúc hoặc sau) sẽ dùng lại, không gọi dịch vụ nữa.
"""
import argparse
import asyncio
import hashlib
import os
import sys
import time
from pathlib import Path

import edge_tts

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_radicals_video as M  # noqa: E402


def cache_path(text, voice, rate):
    key = hashlib.sha256(f'{voice}|{rate}|{text}'.encode()).hexdigest()[:24]
    return M.CACHE / f'{key}.mp3'


async def collect(no):
    """Chạy build_timeline với tts giả để lấy danh sách câu cần đọc của một tập."""
    wanted = []
    dummy = next(M.CACHE.glob('*.mp3'))

    async def fake_tts(text, voice, rate):
        wanted.append((text, voice, rate))
        return dummy

    M.tts, M.trimmed, M.duration = fake_tts, (lambda p: p), (lambda p: 1.0)
    await M.build_timeline(M.S.get_episode(no))
    return wanted


async def fetch(item, stats):
    text, voice, rate = item
    target = cache_path(text, voice, rate)
    temp = target.with_name(f'{target.stem}.pre{os.getpid()}.part')
    while not (target.exists() and target.stat().st_size > 1000):
        try:
            await asyncio.wait_for(edge_tts.Communicate(text, voice, rate=rate).save(str(temp)), timeout=40)
            if temp.stat().st_size < 1000:
                raise ValueError('âm thanh rỗng')
            temp.replace(target)
            stats['ok'] += 1
        except Exception:
            temp.unlink(missing_ok=True)
            stats['fail'] += 1
            await asyncio.sleep(2)


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--episode', default='6-21')
    parser.add_argument('--workers', type=int, default=8)
    parser.add_argument('--lang', default='vi', choices=['vi', 'en'])
    args = parser.parse_args()
    M.set_lang(args.lang)
    real_tts = M.tts
    todo, seen = [], set()
    for no in M.parse_episodes(args.episode):
        for item in await collect(no):
            if item not in seen and not cache_path(*item).exists():
                seen.add(item)
                todo.append(item)
    M.tts = real_tts
    print(f'Cần tạo {len(todo)} câu.', flush=True)
    stats, start = {'ok': 0, 'fail': 0}, time.time()
    queue = asyncio.Queue()
    for item in todo:
        queue.put_nowait(item)

    async def worker():
        while not queue.empty():
            await fetch(queue.get_nowait(), stats)

    async def report():
        while True:
            await asyncio.sleep(60)
            mins = (time.time() - start) / 60
            print(f'  {stats["ok"]}/{len(todo)} câu sau {mins:.0f} phút (lỗi phải thử lại: {stats["fail"]})', flush=True)

    rep = asyncio.create_task(report())
    await asyncio.gather(*[worker() for _ in range(args.workers)])
    rep.cancel()
    print(f'Xong: {stats["ok"]} câu trong {(time.time() - start) / 60:.0f} phút.', flush=True)


if __name__ == '__main__':
    asyncio.run(main())
