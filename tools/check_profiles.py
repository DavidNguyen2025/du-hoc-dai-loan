# -*- coding: utf-8 -*-
"""Kiểm tra bài giới thiệu trường (tools/data/uni_profiles/batch_*.json):
đủ 144 trường, đủ 3 ngôn ngữ, độ dài ~200 từ, có địa chỉ, liệt kê các ghi chú "uncertain".
Chạy:  python tools/check_profiles.py
"""
import json, re, pathlib, sys

D = pathlib.Path(__file__).resolve().parent / "data"
base = json.loads((D / "uni_base.json").read_text(encoding="utf-8"))
slugs = [u["slug"] for u in base]
by = {u["slug"]: u for u in base}
seen, problems, uncertain = {}, [], []
VI_LEFT = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)

for f in sorted((D / "uni_profiles").glob("batch_*.json")):
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        problems.append(f"{f.name}: JSON lỗi: {e}"); continue
    for pr in data:
        s = pr.get("slug")
        if s not in by:
            problems.append(f"{f.name}: slug lạ {s}"); continue
        if s in seen:
            problems.append(f"{s}: trùng ({seen[s]} và {f.name})")
        seen[s] = f.name
        nvi = len(pr.get("intro_vi", "").split())
        nen = len(pr.get("intro_en", "").split())
        nzh = len(re.findall(r"[一-鿿]", pr.get("intro_zh", "")))
        # tiếng Việt đếm theo âm tiết (split) nên ~200 từ ≈ 230–300 âm tiết
        if not 160 <= nvi <= 320: problems.append(f"{s}: intro_vi {nvi} âm tiết")
        if not 140 <= nen <= 250: problems.append(f"{s}: intro_en {nen} từ")
        if not 200 <= nzh <= 450: problems.append(f"{s}: intro_zh {nzh} chữ Hán")
        if VI_LEFT.search(pr.get("intro_en", "")): problems.append(f"{s}: intro_en có chữ tiếng Việt")
        if VI_LEFT.search(pr.get("intro_zh", "")): problems.append(f"{s}: intro_zh có chữ tiếng Việt")
        if not pr.get("name_vi"): problems.append(f"{s}: thiếu name_vi")
        if not (by[s]["address_zh"] or pr.get("address_zh")): problems.append(f"{s}: thiếu địa chỉ tiếng Trung")
        if not pr.get("address_en"): problems.append(f"{s}: thiếu address_en")
        if not (by[s]["website"] or pr.get("website")): problems.append(f"{s}: thiếu website")
        if pr.get("uncertain"):
            uncertain.append(f"{s}: {pr['uncertain']}")

missing = [s for s in slugs if s not in seen]
print(f"có bài: {len(seen)}/{len(slugs)}")
if missing: print("chưa có:", len(missing))
print(f"vấn đề: {len(problems)}"); [print("  -", p) for p in problems]
print(f"ghi chú chưa chắc chắn: {len(uncertain)}"); [print("  -", u) for u in uncertain]
sys.exit(1 if problems else 0)
