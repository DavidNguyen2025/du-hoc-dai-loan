# -*- coding: utf-8 -*-
"""Ghép danh sách 144 trường (data/universities.tsv) với danh bạ Bộ Giáo dục Đài Loan
(data/raw/moe_u1_new.json, tải từ https://stats.moe.gov.tw/files/opendata/u1_new.json)
→ data/uni_base.json (slug, địa chỉ tiếng Trung, mã bưu chính, điện thoại).
Chạy lại khi tải bản danh bạ mới:  python tools/make_uni_base.py
"""
import json, csv, re, pathlib

D = pathlib.Path(__file__).resolve().parent / "data"
moe_all = json.load(open(D / "raw" / "moe_u1_new.json", encoding="utf-8-sig"))
latest = max(x["學年度"] for x in moe_all)
by = {x["學校名稱"]: x for x in moe_all if x["學年度"] == latest}
SLUG_FIX = {"唯心聖教學院": "weixin-shengjiao-college"}

def slug(en, zh):
    s = re.sub(r"[^a-z0-9]+", "-", en.lower().replace("&", "and").replace("'", "")).strip("-")
    return SLUG_FIX.get(zh) or s

out, miss = [], []
for r in csv.DictReader(open(D / "universities.tsv", encoding="utf-8"), delimiter="\t"):
    m = by.get(r["zh_name"])
    raw_addr = m["地址"] if m else ""
    pm = re.match(r"^\[(\d+)\]", raw_addr)
    out.append(dict(slug=slug(r["en_name"], r["zh_name"]), zh=r["zh_name"], en=r["en_name"], city=r["county_city"],
                    control=r["control"], kind=r["kind"], website=r["website"],
                    address_zh=raw_addr[pm.end():] if pm else raw_addr, postcode=pm.group(1) if pm else "",
                    phone=m["電話"] if m else "", moe_code=m["代碼"] if m else ""))
    if not m:
        miss.append(r["zh_name"])

slugs = [o["slug"] for o in out]
dup = {s for s in slugs if slugs.count(s) > 1}
assert not dup, dup
(D / "uni_base.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"academic year {latest}: {len(out)} schools, {len(out) - len(miss)} with MOE address")
print("missing:", ", ".join(miss))
