"""Kiểm tra nội dung các tập video bộ thủ bằng dữ liệu Unihan của Unicode.

python -X utf8 tools/check_radicals_video.py [số tập ...]

Cần tải Unihan một lần (dữ liệu công khai của Unicode):
  https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip → giải nén vào _downloads/unihan/x/

LỖI (phải sửa): chữ ví dụ không thuộc bộ đang học theo kRSUnicode; từ không chứa chữ ví dụ;
  bộ bị trùng hoặc thiếu giữa các tập.
CẢNH BÁO (đối chiếu lại): pinyin chữ ví dụ không có trong kMandarin/kHanyuPinyin.
Âm Hán Việt không kiểm tra tự động được (Unihan chỉ có âm Nôm), cần giáo viên duyệt.
"""
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import radicals_video_script as S  # noqa: E402

UNIHAN = Path(__file__).resolve().parents[1] / '_downloads' / 'unihan' / 'x'


def load_unihan():
    data = {}
    for name in ('Unihan_IRGSources.txt', 'Unihan_Readings.txt'):
        for line in (UNIHAN / name).read_text(encoding='utf-8').splitlines():
            if line.startswith('U+'):
                cp, field, value = line.split('\t', 2)
                if field in ('kRSUnicode', 'kMandarin', 'kVietnamese', 'kHanyuPinyin'):
                    data.setdefault(chr(int(cp[2:], 16)), {})[field] = value
    return data


def plain(s):
    """Chuẩn hóa pinyin để so sánh: chữ thường, bỏ dấu nháy và khoảng trắng."""
    return unicodedata.normalize('NFC', s.lower().replace("'", '').replace(' ', ''))


def readings(info):
    out = set(info.get('kMandarin', '').split())
    for part in info.get('kHanyuPinyin', '').split():
        out.update(part.split(':', 1)[-1].split(','))
    return {plain(x) for x in out if x}


def main():
    U = load_unihan()
    wanted = [int(a) for a in sys.argv[1:]] or S.episode_numbers()
    errors, warnings, seen = [], [], {}
    for no in S.episode_numbers():
        try:
            ep = S.get_episode(no)
        except ModuleNotFoundError:
            continue   # tập chưa viết
        for item in ep['radicals']:
            if item['id'] in seen:
                errors.append(f"Bộ {item['id']} có ở cả tập {seen[item['id']]} và tập {no}")
            seen[item['id']] = no
            if no not in wanted:
                continue
            where = f"Tập {no} · bộ {item['id']}"
            if not item.get('history') or not item.get('examples'):
                errors.append(f'{where}: thiếu lời dẫn hoặc ví dụ')
            for c, p, hv, m, w, wp, wm in item['examples']:
                info = U.get(c, {})
                rads = {int(v.split('.')[0].rstrip("'")) for v in info.get('kRSUnicode', '0.0').split()}
                if item['id'] not in rads:
                    errors.append(f"{where}: {c} thuộc bộ {sorted(rads)} theo Unihan, không phải bộ {item['id']}")
                if c not in w:
                    errors.append(f'{where}: từ {w} không chứa chữ {c}')
                if plain(p) not in readings(info):
                    warnings.append(f"{where}: {c} pinyin '{p}', Unihan: {info.get('kMandarin', '?')}")
                # Không so Hán Việt: kVietnamese của Unihan phần lớn là âm Nôm, so sẽ báo sai hàng loạt.
    missing = sorted(set(range(1, 215)) - set(seen))
    if missing and not sys.argv[1:]:
        errors.append(f'Chưa có trong tập nào: {missing}')
    for w in warnings:
        print('CẢNH BÁO', w)
    for e in errors:
        print('LỖI', e)
    print(f'{len(errors)} lỗi, {len(warnings)} cảnh báo · đã có {len(seen)}/214 bộ')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
