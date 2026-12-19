# -*- coding: utf-8 -*-
"""Kiểm tra site/: link nội bộ hỏng + chữ tiếng Việt sót trong bản en/zh-hant."""
import re, sys, pathlib
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

ROOT = pathlib.Path(__file__).resolve().parent.parent / "site"
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import site_data
BASE = urlparse(site_data.SITE["url"]).path.rstrip("/")  # vd. "/du-hoc-dai-loan" trên GitHub Pages
VI = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links = []; s.text = []; s.skip = 0; s.stack = []
    def handle_starttag(s, t, a):
        a = dict(a)
        for k in ("href", "src"):
            if a.get(k): s.links.append(a[k])
        if a.get("srcset"):
            s.links += [x.strip().split(" ")[0] for x in a["srcset"].split(",")]
        if t in ("script", "style"): s.skip += 1
        # bỏ qua menu đổi ngôn ngữ, tên riêng, ghi nguồn ảnh
        lang = a.get("lang", "")
        cls = a.get("class", "") or ""
        s.stack.append(t)
        if lang.startswith("vi") and t != "html" or "lang__menu" in cls or "credit" in cls or "hidden" in a:
            s.skip += 1; s.stack[-1] = ("SKIP", t)
    def handle_endtag(s, t):
        if t in ("script", "style"): s.skip -= 1
        while s.stack:
            x = s.stack.pop()
            if isinstance(x, tuple): s.skip -= 1
            if (x[1] if isinstance(x, tuple) else x) == t: break
    def handle_data(s, d):
        if not s.skip and d.strip(): s.text.append(d.strip())

bad, vi_left, n = [], {}, 0
for f in ROOT.rglob("*.html"):
    n += 1
    p = P(); p.feed(f.read_text(encoding="utf-8"))
    for l in p.links:
        u = urlparse(l)
        if u.scheme or l.startswith(("#", "mailto:", "tel:", "data:", "//")): continue
        if u.path.startswith("/"):  # đường dẫn tính từ gốc tên miền (trang 404), bỏ tiền tố như /du-hoc-dai-loan/
            path = unquote(u.path)
            if BASE and path.startswith(BASE): path = path[len(BASE):]
            tgt = (ROOT / path.lstrip("/")).resolve()
        else:
            tgt = (f.parent / unquote(u.path)).resolve() if u.path else f
        if u.path.endswith("/"): tgt = tgt / "index.html"
        if not tgt.exists(): bad.append((str(f.relative_to(ROOT)), l))
    rel = f.relative_to(ROOT).as_posix()
    if rel.startswith(("en/", "zh-hant/")):
        hits = [t for t in p.text if VI.search(t)]
        if hits: vi_left[rel] = hits[:6]

print("pages:", n, "| broken links:", len(bad))
for b in bad: print("  BROKEN", b)
print("en/zh pages with Vietnamese text:", len(vi_left))
for k, v in vi_left.items(): print(" ", k, "->", v)

