# -*- coding: utf-8 -*-
"""Static site generator cho Du Học Khai Trí (3 ngôn ngữ: vi, en, zh-Hant).

Chạy:  python tools/build.py
Kết quả nằm trong thư mục site/:
  site/            -> tiếng Việt (mặc định)
  site/en/         -> tiếng Anh
  site/zh-hant/    -> tiếng Trung phồn thể
Nội dung từng ngôn ngữ: tools/site_data.py + tools/lang_vi.py, tools/lang_en.py, tools/lang_zh.py
"""
import html, json, re, pathlib, datetime
from urllib.parse import quote
from PIL import Image
import site_data, lang_vi, lang_en, lang_zh, institutions
import radicals_page

SITE = site_data.SITE
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
CREDITS = json.loads((ROOT / "tools" / "credits.json").read_text(encoding="utf-8"))
BUILD_DATE = datetime.date.today().isoformat()
esc = html.escape

LANGS = {
  "vi": {"dir": "", "html": "vi", "hreflang": "vi", "locale": "vi_VN", "in": "vi-VN", "label": "Tiếng Việt", "short": "VI", "mod": lang_vi},
  "en": {"dir": "en/", "html": "en", "hreflang": "en", "locale": "en_US", "in": "en", "label": "English", "short": "EN", "mod": lang_en},
  "zh": {"dir": "zh-hant/", "html": "zh-Hant", "hreflang": "zh-Hant", "locale": "zh_TW", "in": "zh-Hant-TW", "label": "繁體中文", "short": "中文", "mod": lang_zh},
}

# Trạng thái ngôn ngữ hiện tại (được đặt bởi set_lang)
LANG = "vi"; L = LANGS["vi"]; M = lang_vi; U = lang_vi.UI; NAME = ""; TAGLINE = ""; AUTHOR = ""
ARTICLES = []; SCHOOLS = []; COMPANIES = []; HOME_FAQ = []

def set_lang(code):
    global LANG, L, M, U, NAME, TAGLINE, AUTHOR, ARTICLES, SCHOOLS, COMPANIES, HOME_FAQ
    LANG, L = code, LANGS[code]
    M = L["mod"]; U = M.UI
    NAME, TAGLINE, AUTHOR = M.NAME, M.TAGLINE, M.AUTHOR
    ARTICLES, SCHOOLS, COMPANIES, HOME_FAQ = M.ARTICLES, M.SCHOOLS, M.COMPANIES, M.HOME_FAQ
    for a in ARTICLES:
        a["minutes"] = reading_minutes(a["body"])

def root(p):
    """Tiền tố từ trang hiện tại tới gốc website (nơi chứa assets/)."""
    return p + ("../" if LANG != "vi" else "")

# ---------------------------------------------------------------------------
# Icons (inline SVG sprite — hoạt động cả khi mở file trực tiếp)
# ---------------------------------------------------------------------------
ICONS = {
 "check": '<path d="M5 12l5 5L20 7"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "map": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "up": '<path d="M12 19V5M5 12l7-7 7 7"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>',
 "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15z"/><path d="M20 17v5H6.5a2.5 2.5 0 0 1 0-5"/>',
 "cap": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 "wallet": '<path d="M20 7H5a2 2 0 0 1 0-4h13v4"/><path d="M3 5v14a2 2 0 0 0 2 2h15V7"/><circle cx="16" cy="14" r="1.5"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.2-6.2 3.2L7 14.2 2 9.3l6.9-1z"/>',
 "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 "alert": '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
 "link": '<path d="M10 13a5 5 0 0 0 7.5.5l3-3a5 5 0 0 0-7-7l-1.7 1.7"/><path d="M14 11a5 5 0 0 0-7.5-.5l-3 3a5 5 0 0 0 7 7l1.7-1.7"/>',
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M16 6h.01M12 6h.01M12 10h.01M12 14h.01M16 10h.01M16 14h.01M8 10h.01M8 14h.01"/>',
 "heart": '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
 "chip": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 1v3M15 1v3M9 20v3M15 20v3M20 9h3M20 14h3M1 9h3M1 14h3"/>',
 "chevron": '<path d="m6 9 6 6 6-6"/>',
}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + "</svg>"

def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

BRAND_MARK = ('<svg class="brand__mark" viewBox="0 0 40 40" aria-hidden="true">'
  '<rect width="40" height="40" rx="12" fill="#d62839"/>'
  '<g fill="#fff"><circle cx="20" cy="12.5" r="4.2"/><circle cx="27.1" cy="17.7" r="4.2"/><circle cx="24.4" cy="26" r="4.2"/>'
  '<circle cx="15.6" cy="26" r="4.2"/><circle cx="12.9" cy="17.7" r="4.2"/></g><circle cx="20" cy="20" r="3.2" fill="#f2a541"/></svg>')

# ---------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------
def plain(s):
    return re.sub(r"<[^>]+>|\[\[[^\]]+\]\]", " ", s)

def reading_minutes(body):
    t = plain(body)
    if LANG == "zh":
        n = len(re.findall(r"[一-鿿]", t)) / 450 + len(re.findall(r"[A-Za-z0-9]+", t)) / 220
    else:
        n = len(t.split()) / (230 if LANG == "en" else 220)
    return max(3, round(n))

MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
def fmt_date(d):
    y, m, dd = d.split("-")
    if LANG == "en":
        return f"{MONTHS_EN[int(m) - 1]} {int(dd)}, {y}"
    if LANG == "zh":
        return f"{y}年{int(m)}月{int(dd)}日"
    return f"{int(dd):02d}/{m}/{y}"

def short_title(t):
    return re.split(r"[:：]", t)[0]

# ---------------------------------------------------------------------------
# Images
# ---------------------------------------------------------------------------
_dims = {}
def dims(slug):
    if slug not in _dims:
        with Image.open(OUT / "assets" / "img" / f"{slug}.webp") as im:
            _dims[slug] = im.size
    return _dims[slug]

def img(p, slug, alt, sizes="(max-width: 800px) 100vw, 800px", eager=False, cls=""):
    w, h = dims(slug)
    a = root(p)
    attrs = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{a}assets/img/{slug}-800.webp" srcset="{a}assets/img/{slug}-800.webp 800w, {a}assets/img/{slug}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{esc(alt)}" {attrs} data-full="{a}assets/img/{slug}.webp">')

def credit(slug):
    c = CREDITS[slug]
    artist = esc(c["artist"]) if c["artist"] and c["artist"] != "Unknown" else U["credit_unknown"]
    return (f'<span class="credit">{U["credit_photo"]}: {artist} / <a href="{esc(c["page"])}" rel="noopener nofollow" target="_blank">Wikimedia Commons</a>, '
            f'<a href="{esc(c["license_url"])}" rel="noopener nofollow" target="_blank">{esc(c["license"])}</a> ({U["credit_cropped"]})</span>')

def fig(p, slug, alt, caption):
    return f'<figure class="reveal">{img(p, slug, alt, sizes="(max-width: 820px) 100vw, 760px")}<figcaption>{caption}{credit(slug)}</figcaption></figure>'

# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------
NAV = [("index.html", "home"), ("truong-dai-hoc.html", "schools"), ("tinh-chi-phi.html", "calc"),
       ("cam-nang/index.html", "blog"), ("hoc-tap/index.html", "learn"), ("cong-ty-tu-van.html", "dir"), ("lien-he.html", "contact")]

def abs_url(path, code=None):
    lg = LANGS[code or LANG]
    path = path[:-len("index.html")] if path.endswith("index.html") else path
    return f'{SITE["url"]}/{lg["dir"]}{path}'

def head(p, path, title, desc, image, jsonld, og_type="website", extra="", alternates=True):
    url = abs_url(path)
    w, h = dims(image)
    a = root(p)
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(j, ensure_ascii=False)}</script>' for j in jsonld)
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{lg["hreflang"]}" href="{abs_url(path, c)}">\n' for c, lg in LANGS.items())
        alt += f'<link rel="alternate" hreflang="x-default" href="{abs_url(path, "vi")}">\n'
    og_alt = "".join(f'<meta property="og:locale:alternate" content="{lg["locale"]}">\n' for c, lg in LANGS.items() if c != LANG)
    fonts = "family=Be+Vietnam+Pro:wght@400;500;600;700;800" + ("&family=Noto+Sans+TC:wght@400;500;700" if LANG == "zh" else "")
    return f"""<!doctype html>
<html lang="{L['html']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0b1f3a">
<meta property="og:locale" content="{L['locale']}">
{og_alt}<meta property="og:site_name" content="{esc(NAME)}">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE['url']}/assets/img/{image}.webp">
<meta property="og:image:width" content="{w}">
<meta property="og:image:height" content="{h}">
<meta name="twitter:card" content="summary_large_image">
{extra}<link rel="icon" href="{a}assets/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="{a}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap">
<link rel="stylesheet" href="{a}assets/css/style.css">
<script>try{{var t=localStorage.getItem("theme");if(t||matchMedia("(prefers-color-scheme: dark)").matches)document.documentElement.dataset.theme=t||"dark"}}catch(e){{}}</script>
{ld}
</head>"""

def lang_switch(p, path):
    r = root(p)
    items = "".join(
        f'<li><a href="{r}{lg["dir"]}{path}" hreflang="{lg["hreflang"]}" lang="{lg["html"]}"{" aria-current=\"true\"" if c == LANG else ""}>'
        f'<b>{lg["short"]}</b>{lg["label"]}</a></li>' for c, lg in LANGS.items())
    return (f'<details class="lang"><summary class="lang__btn" aria-label="{U["lang_label"]}">{icon("globe")}<span>{L["short"]}</span>{icon("chevron", "icon lang__chev")}</summary>'
            f'<ul class="lang__menu">{items}</ul></details>')

def brand(p, label=True):
    aria = f' aria-label="{esc(NAME)} – {U["nav"]["home"]}"' if label else ""
    return f'<a class="brand" href="{p}index.html"{aria}>{BRAND_MARK}<span>{esc(NAME)}<small>{esc(TAGLINE)}</small></span></a>'

def site_search(p):
    """Ô tìm bài viết trên header: form GET tới trang Cẩm nang (?q=…), chạy được cả khi không có JS."""
    s = U["search"]
    return (f'<details class="hsearch"><summary class="icon-btn" aria-label="{s["open"]}" title="{s["open"]}">{icon("search")}</summary>'
            f'<form class="hsearch__panel" role="search" action="{p}cam-nang/index.html" method="get">'
            f'<label class="sr-only" for="hsearch-q">{s["label"]}</label>'
            f'<input id="hsearch-q" type="search" name="q" placeholder="{s["ph"]}" autocomplete="off" enterkeyhint="search" required>'
            f'<button class="btn btn--sm" type="submit">{s["btn"]}</button></form></details>')

def header(p, active, path):
    links = "".join(
        f'<li><a class="nav__link" href="{p}{href}"{" aria-current=\"page\"" if key == active else ""}>{U["nav"][key]}</a></li>'
        for href, key in NAV)
    return f"""<body>
{SPRITE}
<a class="skip-link" href="#main">{U["skip"]}</a>
<div class="progress" aria-hidden="true"></div>
<header class="site-header">
  <div class="container">
    {brand(p)}
    <nav class="nav" id="site-nav" aria-label="{U["nav_label"]}"><ul class="nav__list">{links}</ul></nav>
    <div class="header-actions">
      {site_search(p)}
      {lang_switch(p, path)}
      <button class="icon-btn theme-toggle" type="button" aria-label="{U["theme"]}" aria-pressed="false">{icon("sun","icon icon-sun")}{icon("moon","icon icon-moon")}</button>
      <a class="btn btn--sm" href="{p}lien-he.html">{icon("chat")} {U["free_consult"]}</a>
      <button class="icon-btn menu-toggle" type="button" aria-label="{U["menu"]}" aria-expanded="false" aria-controls="site-nav">{icon("menu")}</button>
    </div>
  </div>
</header>
<main id="main">"""

def footer(p):
    f = U["footer"]
    latest = "".join(f'<li><a href="{p}cam-nang/{a["slug"]}.html">{esc(short_title(a["title"]))}</a></li>'
                     for a in sorted(ARTICLES, key=lambda a: a["date"], reverse=True)[:5])
    return f"""</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        {brand(p, label=False)}
        <p>{f["about"]}</p>
        <ul>
          <li><a href="tel:{SITE['phone_raw']}">{icon("phone")} {SITE['phone']}</a></li>
          <li><a href="mailto:{SITE['email']}">{icon("mail")} {SITE['email']}</a></li>
          <li>{icon("map")} {SITE.get('address_' + LANG, SITE['address'])}</li>
        </ul>
      </div>
      <div>
        <h2>{f["explore"]}</h2>
        <ul>
          <li><a href="{p}truong-dai-hoc.html">{f["l_schools"]}</a></li>
          <li><a href="{p}tinh-chi-phi.html">{f["l_calc"]}</a></li>
          <li><a href="{p}cong-ty-tu-van.html">{f["l_dir"]}</a></li>
          <li><a href="{p}cam-nang/index.html">{f["l_blog"]}</a></li>
          <li><a href="{p}hoc-tap/index.html">{f["l_learn"]}</a></li>
          <li><a href="{p}lien-he.html">{f["l_contact"]}</a></li>
        </ul>
      </div>
      <div>
        <h2>{f["latest"]}</h2>
        <ul>{latest}</ul>
      </div>
      <div>
        <h2>{f["nl_title"]}</h2>
        <p>{f["nl_text"]}</p>
        <form class="newsletter" data-lead data-endpoint="{SITE['form_endpoint']}" novalidate>
          <label class="sr-only" for="nl-email">Email</label>
          <div class="field" style="flex:1;margin:0"><input id="nl-email" type="email" name="email" placeholder="{f["nl_ph"]}" required autocomplete="email"></div>
          <input type="hidden" name="source" value="newsletter-{LANG}">
          <button class="btn btn--sm" type="submit">{f["nl_btn"]}</button>
        </form>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>{datetime.date.today().year}</span> {esc(NAME)}. {f["ref"]}</span>
      <span><a href="{p}chinh-sach-bao-mat.html">{f["privacy"]}</a> · <a href="{p}ban-quyen-hinh-anh.html">{f["credits"]}</a> · <a href="{root(p)}sitemap.xml">{f["sitemap"]}</a></span>
    </div>
  </div>
</footer>
<a class="float-contact" href="{p}lien-he.html" aria-label="{U["float_aria"]}"><span>{U["free_consult"]}</span></a>
<button class="to-top" type="button" aria-label="{U["to_top"]}">{icon("up")}</button>
<script src="{root(p)}assets/js/main.js" defer></script>
</body>
</html>
"""

def breadcrumbs_html(p, crumbs):
    items = []
    for i, (label, href) in enumerate(crumbs):
        last = i == len(crumbs) - 1
        if last:
            items.append(f'<li><span aria-current="page">{esc(label)}</span></li>')
        elif href:
            items.append(f'<li><a href="{p}{href}">{esc(label)}</a></li>')
        else:
            items.append(f'<li><span>{esc(label)}</span></li>')
    return f'<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>{"".join(items)}</ol></nav>'

def breadcrumbs_ld(crumbs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": label, "item": abs_url(href)} for i, (label, href) in enumerate(crumbs)]}

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": L["in"], "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def faq_html(faqs, open_first=True):
    return '<div class="faq">' + "".join(
        f'<details{" open" if (i == 0 and open_first) else ""}><summary>{esc(q)}</summary><div class="answer"><p>{esc(a)}</p></div></details>'
        for i, (q, a) in enumerate(faqs)) + "</div>"

def page_hero(p, crumbs, h1, lead, image, extra=""):
    return f"""<section class="page-hero">
  {img(p, image, "", sizes="100vw", eager=True, cls="page-hero__bg")}
  <div class="container">
    {breadcrumbs_html(p, crumbs)}
    <h1>{h1}</h1>
    <p>{lead}</p>{extra}
  </div>
</section>"""

def options(lst):
    return "".join(f"<option>{o}</option>" for o in lst)

def lead_form(p, title=None, source="home"):
    f = U["form"]
    return f"""<form class="lead-form" data-lead data-endpoint="{SITE['form_endpoint']}" novalidate>
  <h3>{title or f["title"]}</h3>
  <input type="hidden" name="source" value="{source}-{LANG}">
  <div class="field"><label for="f-name-{source}">{f["name"]} *</label><input id="f-name-{source}" name="name" autocomplete="name" required><p class="error" aria-live="polite"></p></div>
  <div class="field"><label for="f-phone-{source}">{f["phone"]} *</label><input id="f-phone-{source}" name="phone" type="tel" inputmode="tel" autocomplete="tel" required><p class="error" aria-live="polite"></p></div>
  <div class="field"><label for="f-prog-{source}">{f["interest"]}</label>
    <select id="f-prog-{source}" name="program">{options(f["programs"])}</select></div>
  <button class="btn btn--block" type="submit">{f["submit"]} {icon("arrow")}</button>
  <small>{f["privacy_pre"]} <a href="{p}chinh-sach-bao-mat.html">{f["privacy_link"]}</a>{f["privacy_post"]}</small>
</form>"""

def cta_band(p, source):
    c = U["cta_band"]
    lis = "".join(f'<li style="color:#fff">{x}</li>' for x in c["points"])
    return f"""<section class="section"><div class="container"><div class="cta-band reveal">
  {img(p, "hero-taipei", "", sizes="100vw")}
  <div>
    <span class="kicker" style="color:#ffd39a">{c["kicker"]}</span>
    <h2>{c["title"]}</h2>
    <p>{c["text"]}</p>
    <ul class="checklist" style="--x:1">{lis}</ul>
  </div>
  {lead_form(p, source=source)}
</div></div></section>"""

def post_card(p, a, featured=False):
    return f"""<a class="card post-card{" post-card--featured" if featured else ""} reveal" href="{p}cam-nang/{a['slug']}.html" data-item data-cat="{a['cat']}" data-slug="{a['slug']}">
  <div class="post-card__media">{img(p, a['image'], a['image_alt'], sizes="(max-width: 640px) 100vw, (max-width: 1000px) 50vw, 400px")}<span class="tag">{esc(a['category'])}</span></div>
  <div class="card__body">
    <h3>{esc(a['title'])}</h3>
    <p>{esc(a['description'])}</p>
    <div class="meta"><span>{icon("calendar")}{fmt_date(a['date'])}</span><span>{icon("clock")}{U["min_read"].format(n=a['minutes'])}</span></div>
  </div>
</a>"""

def write(path, content):
    f = OUT / L["dir"] / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")
    print("wrote", L["dir"] + path)

def org_ld():
    return {"@context": "https://schema.org", "@type": "EducationalOrganization", "name": NAME, "url": abs_url("index.html"),
            "logo": SITE["url"] + "/assets/favicon.svg", "telephone": SITE["phone_raw"], "email": SITE["email"],
            "sameAs": [SITE["facebook"]]}

def home_crumb():
    return (U["nav"]["home"], "index.html")

# ---------------------------------------------------------------------------
# Article pages
# ---------------------------------------------------------------------------
LI = {"vi": 0, "en": 1, "zh": 2}

def _inst_name(zh, en, href=None):
    """Tên chính thức: bản zh ưu tiên tên Trung, bản vi/en ưu tiên tên Anh; luôn kèm tên còn lại."""
    a = (lambda s: f'<a href="{href}">{s}</a>') if href else (lambda s: s)
    if not en:
        return f'<strong lang="zh-Hant">{a(esc(zh))}</strong>'
    if LANG == "zh":
        return f'<strong>{a(esc(zh))}</strong><br><small lang="en">{esc(en)}</small>'
    return f'<strong lang="en">{a(esc(en))}</strong><br><small lang="zh-Hant">{esc(zh)}</small>'

# ---------------------------------------------------------------------------
# Trang giới thiệu từng trường: truong/<slug>.html
#   dữ liệu: tools/data/uni_base.json (danh bạ Bộ GD: địa chỉ, điện thoại)
#          + tools/data/uni_profiles/batch_*.json (bài giới thiệu ~200 từ, 3 ngôn ngữ)
# ---------------------------------------------------------------------------
DATA = ROOT / "tools" / "data"

def load_uni_pages():
    base = {u["slug"]: u for u in json.loads((DATA / "uni_base.json").read_text(encoding="utf-8"))}
    out = {}
    for f in sorted((DATA / "uni_profiles").glob("batch_*.json")):
        for pr in json.loads(f.read_text(encoding="utf-8")):
            b = base.get(pr.get("slug"))
            if not b:
                print("WARN: slug lạ trong", f.name, pr.get("slug")); continue
            m = dict(b)
            for k, v in pr.items():
                if v in ("", None, []):
                    continue
                if k in ("address_zh", "phone", "website", "zh", "en") and b.get(k):
                    continue  # ưu tiên dữ liệu danh bạ Bộ Giáo dục / danh sách đã kiểm tra
                m[k] = v
            if all(m.get(k) for k in ("intro_vi", "intro_en", "intro_zh")):
                out[m["slug"]] = m
    order = list(base)
    return dict(sorted(out.items(), key=lambda kv: order.index(kv[0])))

UNI_PAGES = load_uni_pages()
UNI_SLUG = {u["zh"]: s for s, u in UNI_PAGES.items()}
# Ảnh riêng của trường (đã có trong credits.json); trường khác dùng ảnh thành phố theo vùng
UNI_OWN_IMG = {"國立臺灣大學": "ntu-library", "國立清華大學": "nthu-campus", "國立成功大學": "ncku-campus", "國立政治大學": "nccu-library",
               "國立陽明交通大學": "nycu-aerial", "國立臺灣師範大學": "ntnu-campus", "東海大學": "tunghai-chapel", "輔仁大學": "fju-campus"}
REGION_IMG = {"north": ("taipei-city", "Taipei"), "central": ("taichung", "Taichung"), "south": ("kaohsiung", "Kaohsiung"), "east": ("graduation", None)}

def uni_href(p, zh):
    s = UNI_SLUG.get(zh)
    return f"{p}truong/{s}.html" if s else None

def _uni_name(u):
    return {"vi": u.get("name_vi") or u["en"], "en": u["en"], "zh": u["zh"]}[LANG]

def _clip(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    cut = s[:n]
    if LANG != "zh" and " " in cut:
        cut = cut[:cut.rfind(" ")]
    return cut.rstrip(",.;:，。、；") + "…"

def _tel(phone):
    main = re.split(r"[#轉,]|ext", phone)[0]
    d = re.sub(r"\D", "", main)
    return "+886" + d[1:] if d.startswith("0") else ("+" + d if d else "")

def school_page(u):
    p = "../"
    path = f"truong/{u['slug']}.html"
    t, li = U["uni"], LI[LANG]
    name = _uni_name(u)
    c = institutions.CITY[u["city"]]
    city, region = c[li], c[3]
    kind = institutions.KIND[u["kind"]][li]
    control = U["inst"][u["control"]]
    intro = u["intro_" + LANG].strip()
    paras = [x.strip() for x in re.split(r"\n\s*\n", intro) if x.strip()]
    desc = _clip(paras[0], 80 if LANG == "zh" else 155)
    if u["zh"] in UNI_OWN_IMG:
        image = UNI_OWN_IMG[u["zh"]]; photo = t["photo_own"].format(name=name)
    else:
        image, icity = REGION_IMG[region]
        photo = t["photo_city"].format(city=institutions.CITY[icity][li]) if icity else t["photo_generic"]
    crumbs = [home_crumb(), (U["nav"]["schools"], "truong-dai-hoc.html"), (name, path)]
    lead = t["lead"].format(kind=kind.lower() if LANG == "en" else kind, control=control.lower() if LANG == "vi" else control, city=city)
    alt_names = [(u["zh"], "zh-Hant"), (u["en"], "en")]
    alt_names = [(n, lg) for n, lg in alt_names if n and n != name]
    extra = '<p class="uni-alt">' + " · ".join(f'<span lang="{lg}">{esc(n)}</span>' for n, lg in alt_names) + "</p>" if alt_names else ""

    # Địa chỉ: bản zh dùng địa chỉ tiếng Trung; bản vi/en hiện địa chỉ tiếng Anh + tiếng Trung gốc
    addr_zh = (u.get("postcode", "") + u.get("address_zh", "")).strip()
    addr_en = u.get("address_en", "").strip()
    if LANG == "zh":
        addr = esc(addr_zh) if addr_zh else esc(addr_en)
    else:
        addr = (esc(addr_en) + (f'<br><small lang="zh-Hant">{esc(addr_zh)}</small>' if addr_zh else "")) if addr_en else (f'<span lang="zh-Hant">{esc(addr_zh)}</span>' if addr_zh else "")
    maps_q = u.get("address_zh") or u["zh"]
    rows = [(t["f_zh"], f'<span lang="zh-Hant">{esc(u["zh"])}</span>'), (t["f_en"], f'<span lang="en">{esc(u["en"])}</span>' if u["en"] else "")]
    if u.get("founded"): rows.append((t["f_founded"], esc(str(u["founded"]))))
    rows += [(t["f_kind"], kind), (t["f_control"], control), (t["f_city"], city)]
    if addr:
        rows.append((t["f_addr"], addr + f'<br><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(maps_q)}" rel="noopener nofollow" target="_blank">{icon("map")} {t["map"]}</a>'))
    if u.get("phone"):
        tel = _tel(u["phone"])
        rows.append((t["f_phone"], f'<a href="tel:{tel}">{esc(u["phone"])}</a>' if tel else esc(u["phone"])))
    if u.get("website"):
        rows.append((t["f_web"], _web(u["website"])))
    facts = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows if v)
    note = institutions.NOTES.get(u["zh"])
    note_html = f'<div class="callout callout--warn">{icon("alert")}<p>{note[li]}</p></div>' if note else ""
    body = "".join(f"<p>{esc(x)}</p>" for x in paras)

    same = [v for s, v in UNI_PAGES.items() if s != u["slug"] and v["city"] == u["city"]]
    rel_title, show_city = t["h_related"].format(city=city), False
    if not same:
        same = [v for s, v in UNI_PAGES.items() if s != u["slug"] and institutions.CITY[v["city"]][3] == region]
        rel_title, show_city = t["h_related"].format(city=dict(U["inst"]["regions"])[region]), True
    related = "".join(f'<li><a href="{v["slug"]}.html">{esc(_uni_name(v))}</a>'
                      + (f' <small>{institutions.CITY[v["city"]][li]}</small>' if show_city else "") + "</li>" for v in same[:8])
    related_html = f'<h2>{rel_title}</h2><ul class="uni-related">{related}</ul>' if related else ""

    addr_ld = {"@type": "PostalAddress", "addressCountry": "TW", "addressRegion": c[2]}
    if u.get("address_zh"): addr_ld["streetAddress"] = u["address_zh"]
    if u.get("postcode"): addr_ld["postalCode"] = u["postcode"]
    uni_ld = {"@context": "https://schema.org", "@type": "CollegeOrUniversity", "name": name,
              "alternateName": [n for n, _ in alt_names], "description": desc, "address": addr_ld, "mainEntityOfPage": abs_url(path)}
    if u.get("website"): uni_ld["url"] = "https://" + u["website"]
    if u.get("phone") and _tel(u["phone"]): uni_ld["telephone"] = _tel(u["phone"])
    if re.fullmatch(r"\d{4}", str(u.get("founded", ""))): uni_ld["foundingDate"] = str(u["founded"])

    out = head(p, path, t["title"].format(name=name, site=NAME), desc, image, [uni_ld, breadcrumbs_ld(crumbs)]) + header(p, "schools", path)
    out += page_hero(p, crumbs, esc(name), lead, image, extra=extra)
    visit = f'<p><a class="btn btn--sm btn--block" href="https://{esc(u["website"])}" rel="noopener nofollow" target="_blank">{icon("globe")} {t["visit"]}</a></p>' if u.get("website") else ""
    out += f"""
<div class="container article-layout">
  <article class="prose">
    <h2>{t["h_intro"]}</h2>
    {note_html}
    {body}
    <div class="callout">{icon("info")}<p>{t["check"]}</p></div>
    {related_html}
    <p><a href="../truong-dai-hoc.html#tat-ca-truong">{t["all"]} {icon("arrow")}</a></p>
  </article>
  <aside class="article-aside uni-aside" aria-label="{t["h_info"]}">
    <div class="sticky">
      <div class="uni-facts"><h2>{t["h_info"]}</h2><dl>{facts}</dl>{visit}</div>
      <p class="uni-photo">{photo}. {credit(image)}</p>
    </div>
  </aside>
</div>
{cta_band(p, "school")}
""" + footer(p)
    write(path, out)

def _web(web):
    return (f'<a href="https://{esc(web)}" rel="noopener nofollow" target="_blank">{esc(web.removeprefix("www."))}</a>'
            if web else "–")

def uni_table(p):
    """Bảng toàn bộ trường đại học (lọc công/tư + vùng, tìm kiếm) – dữ liệu tools/institutions.py."""
    t, li = U["inst"], LI[LANG]
    rows = []
    for zh, en, city, control, kind, web in institutions.UNIS:
        c = institutions.CITY[city]
        note = institutions.NOTES.get(zh)
        note = f'<br><small class="inst-note">⚠ {note[li]}</small>' if note else ""
        alias = f'<span hidden>{" ".join(c[i] for i in range(3) if i != li)}</span>'  # để tìm được bằng tên địa phương ở cả 3 ngôn ngữ
        rows.append(f'<tr data-item data-cat="{control} {c[3]} {kind}"><td>{_inst_name(zh, en, uni_href(p, zh))}{note}</td><td>{c[li]}{alias}</td>'
                    f'<td>{institutions.KIND[kind][li]}</td><td>{t[control]}</td><td>{_web(web)}</td></tr>')
    chips = (f'<button class="chip" type="button" data-filter="all" aria-pressed="true">{U["all"]}</button>'
             f'<button class="chip" type="button" data-filter="public" aria-pressed="false">{t["c_public"]}</button>'
             f'<button class="chip" type="button" data-filter="private" aria-pressed="false">{t["c_private"]}</button>'
             + "".join(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{n}</button>' for k, n in t["regions"]))
    n = len(rows)
    return f"""<div class="inst-list" data-filter-root>
  <div class="filter-bar"><div class="chips" role="group" aria-label="{t["filter"]}">{chips}</div>
  <label class="search">{icon("search")}<span class="sr-only">{t["search_ph"]}</span><input type="search" placeholder="{t["search_ph"]}"></label></div>
  <p class="count">{t["count"].format(n=f'<strong data-count-out>{n}</strong>')}</p>
  <table class="inst-table"><thead><tr><th>{t["h_name"]}</th><th>{t["h_city"]}</th><th>{t["h_kind"]}</th><th>{t["h_control"]}</th><th>{t["h_web"]}</th></tr></thead>
  <tbody>{"".join(rows)}</tbody></table>
  <p class="empty">{t["empty"]}</p>
</div>"""

def institute_table():
    """Bảng viện nghiên cứu – dữ liệu tools/institutions.py."""
    t, li = U["inst"], LI[LANG]
    rows = []
    for zh, en, acr, city, field, parent, web in institutions.INSTITUTES:
        label = f"{en} ({acr})" if acr else en
        rows.append(f'<tr data-item><td>{_inst_name(zh, label)}</td><td>{field[li]}</td><td>{parent[li]}</td>'
                    f'<td>{institutions.CITY[city][li]}</td><td>{_web(web)}</td></tr>')
    n = len(rows)
    return f"""<div class="inst-list" data-filter-root>
  <div class="filter-bar"><label class="search">{icon("search")}<span class="sr-only">{t["search_ph2"]}</span><input type="search" placeholder="{t["search_ph2"]}"></label>
  <p class="count">{t["count"].format(n=f'<strong data-count-out>{n}</strong>')}</p></div>
  <table class="inst-table"><thead><tr><th>{t["h_inst"]}</th><th>{t["h_field"]}</th><th>{t["h_parent"]}</th><th>{t["h_city"]}</th><th>{t["h_web"]}</th></tr></thead>
  <tbody>{"".join(rows)}</tbody></table>
  <p class="empty">{t["empty"]}</p>
</div>"""

def render_body(p, body):
    def repl(m):
        kind, rest = m.group(1), m.group(2)
        if kind == "fig":
            slug, alt, cap = rest.split("|", 2); return fig(p, slug, alt, cap)
        if kind == "mosaic":
            slug, alt, cap = rest.split("|", 2)
            return f'<figure>{img(p, slug, alt, sizes="(max-width: 800px) 50vw, 400px")}<figcaption>{cap}</figcaption></figure>'
        return m.group(0)
    body = re.sub(r"\[\[(fig|mosaic):([^\]]+)\]\]", repl, body)
    if "[[unilist]]" in body: body = body.replace("[[unilist]]", uni_table(p))
    if "[[institutes]]" in body: body = body.replace("[[institutes]]", institute_table())
    a = U["art"]
    body = body.replace("[[cta]]", f"""<div class="callout"><svg class="icon" aria-hidden="true"><use href="#i-chat"/></svg><p><strong>{a["cta_t"]}</strong> <a href="{p}lien-he.html">{a["cta_link"]}</a>{a["cta_rest"]}</p></div>""")
    body = body.replace("[[calc]]", f"""<div class="callout callout--warn"><svg class="icon" aria-hidden="true"><use href="#i-wallet"/></svg><p><strong>{a["calc_t"]}</strong> {a["calc_pre"]}<a href="{p}tinh-chi-phi.html">{a["calc_link"]}</a>{a["calc_rest"]}</p></div>""")
    return body

def article_page(a):
    p = "../"
    path = f"cam-nang/{a['slug']}.html"
    t = U["art"]
    crumbs = [home_crumb(), (U["nav"]["blog"], "cam-nang/index.html"), (a["title"], path)]
    article_ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["description"],
                  "image": [f'{SITE["url"]}/assets/img/{a["image"]}.webp'], "datePublished": a["date"], "dateModified": BUILD_DATE,
                  "author": {"@type": "Organization", "name": AUTHOR, "url": abs_url("index.html")},
                  "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": SITE["url"] + "/assets/favicon.svg"}},
                  "mainEntityOfPage": abs_url(path), "inLanguage": L["in"]}
    jsonld = [article_ld, breadcrumbs_ld(crumbs)] + ([faq_ld(a["faq"])] if a.get("faq") else [])
    extra = (f'<meta property="article:published_time" content="{a["date"]}">\n<meta property="article:modified_time" content="{BUILD_DATE}">\n'
             f'<meta property="article:section" content="{esc(a["category"])}">\n')
    hero = page_hero(p, [crumbs[0], crumbs[1], (a["category"], None), (a["title"], path)], esc(a["title"]), esc(a["description"]), a["image"], extra=f"""
    <div class="article-meta"><span>{icon("user")}{esc(AUTHOR)}</span><span>{icon("calendar")}{t["updated"]} {fmt_date(BUILD_DATE)}</span><span>{icon("clock")}{U["min_read"].format(n=a['minutes'])}</span></div>""")
    takeaways = "".join(f"<li>{esc(x)}</li>" for x in a["takeaways"])
    faq = ""
    if a.get("faq"):
        faq = f'<h2 id="cau-hoi-thuong-gap">{t["faq"]}</h2>' + faq_html(a["faq"], open_first=False)
    related = [r for r in ARTICLES if r["slug"] != a["slug"]]
    related = sorted(related, key=lambda r: (r["cat"] != a["cat"], r["date"]))[:3]
    related_html = "".join(post_card(p, r) for r in related)
    body = render_body(p, a["body"])
    html_ = head(p, path, a["seo_title"], a["description"], a["image"], jsonld, og_type="article", extra=extra) + header(p, "blog", path) + hero + f"""
<div class="container article-layout">
  <article class="prose">
    <figure style="margin-top:0">{img(p, a['image'], a['image_alt'], sizes="(max-width: 820px) 100vw, 760px").replace('loading="lazy"', 'loading="eager"')}<figcaption>{esc(a['image_alt'])}{t["dot"]}{credit(a['image'])}</figcaption></figure>
    <aside class="key-takeaways"><h2>{t["key"]}</h2><ul>{takeaways}</ul></aside>
    {body}
    {faq}
    <div class="share"><strong>{t["share"]}</strong>
      <a data-share="facebook" href="#" target="_blank" rel="noopener">Facebook</a>
      <a data-share="zalo" href="#" target="_blank" rel="noopener">Zalo</a>
      <button type="button" data-copy>{icon("link")} {t["copy"]}</button>
    </div>
    <div class="author-box"><div class="avatar" aria-hidden="true">DF</div><div><strong>{esc(AUTHOR)}</strong><p>{t["author_bio"]}</p></div></div>
  </article>
  <aside class="article-aside" aria-label="{t["aside_label"]}">
    <div class="sticky">
      <nav class="toc" aria-label="{t["toc"]}"><h2>{t["toc"]}</h2><ol></ol></nav>
      <div class="aside-cta"><h2>{t["aside_t"]}</h2><p>{t["aside_p"]}</p><a class="btn btn--sm btn--block" href="{p}lien-he.html">{t["aside_btn"]}</a></div>
    </div>
  </aside>
</div>
<section class="section section--soft"><div class="container">
  <div class="section-head section-head--left"><span class="kicker">{t["more_k"]}</span><h2>{t["more"]}</h2></div>
  <div class="grid grid--3">{related_html}</div>
</div></section>
""" + footer(p)
    write(path, html_)

# ---------------------------------------------------------------------------
# Home
# ---------------------------------------------------------------------------
# key, image, link — văn bản nằm trong U["programs"] theo cùng thứ tự
PROGRAMS = [("lang", "ntu-fu-bell", "cac-he-du-hoc-dai-loan.html#he-ngon-ngu"),
            ("bach", "ntu-library", "cac-he-du-hoc-dai-loan.html#he-dai-hoc"),
            ("master", "graduation", "hoc-bong-du-hoc-dai-loan.html"),
            ("work", "taipei-mrt", "cac-he-du-hoc-dai-loan.html#hop-tac-doanh-nghiep")]
FEATURE_ICONS = ["cap", "wallet", "star", "briefcase", "chip", "plane", "shield", "globe"]
MOSAIC = ["jiufen", "night-market", "sun-moon-lake", "kaohsiung", "alishan", "taipei-101", "lantern"]
MOSAIC_SIZES = ["(max-width: 800px) 100vw, 600px"] + ["(max-width: 800px) 50vw, 300px"] * 4 + ["(max-width: 800px) 100vw, 600px"] * 2

def home():
    p = ""
    h = U["home"]
    tabs, panels = "", ""
    for i, ((k, im, href), prg) in enumerate(zip(PROGRAMS, U["programs"])):
        t, sub, points, pills = prg["t"], prg["sub"], prg["points"], prg["pills"]
        tabs += f'<button class="tabs__btn" role="tab" id="tab-{k}" aria-controls="panel-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{t}</button>'
        pts = "".join(f"<li>{x}</li>" for x in points)
        pl = "".join(f'<span class="pill">{a}<strong>{b}</strong></span>' for a, b in pills)
        panels += f"""<div class="tabs__panel" role="tabpanel" id="panel-{k}" aria-labelledby="tab-{k}"{"" if i == 0 else " hidden"}>
  <figure>{img(p, im, prg["alt"], sizes="(max-width: 860px) 100vw, 600px")}</figure>
  <div><h3 style="font-size:1.7rem">{t}</h3><p style="color:var(--ink-2);font-size:1.08rem">{sub}</p><div class="pill-row">{pl}</div><ul class="checklist">{pts}</ul>
  <a class="btn" href="cam-nang/{href}">{h["learn_more"]} {icon("arrow")}</a></div>
</div>"""

    feat_html = "".join(f'<article class="card feature reveal reveal-delay-{i % 4}"><div class="feature__icon">{icon(ic)}</div><h3>{t}</h3><p>{d}</p></article>'
                        for i, (ic, (t, d)) in enumerate(zip(FEATURE_ICONS, h["features"])))
    steps_html = "".join(f'<li class="reveal reveal-delay-{i % 3}"><h3>{t}</h3><p>{d}</p><span class="time">{tm}</span></li>' for i, (t, d, tm) in enumerate(h["steps"]))

    arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    posts_html = post_card(p, arts[0], featured=True) + "".join(post_card(p, a) for a in arts[1:5])
    school_html = "".join(school_card(p, s, lang_vi.SCHOOLS[i][2]) for i, s in enumerate(SCHOOLS) if s[8])

    fd = h["finder"]
    def step(n, name, opts, hidden):
        o = "".join(f'<label class="option"><input type="radio" name="{name}" value="{v}"><span>{t}{f"<small>{s}</small>" if s else ""}</span></label>' for v, t, s in opts)
        return f'<fieldset class="finder__step"{" hidden" if hidden else ""}><legend>{n}</legend>{o}</fieldset>'
    finder_steps = (step(fd["q1"], "goal", fd["goal"], False) + step(fd["q2"], "lang", fd["lang"], True) + step(fd["q3"], "budget", fd["budget"], True))

    stats = "".join(f'<div class="stat"><div class="stat__num" data-count="{n}"{f" data-prefix=\"{pre}\"" if pre else ""} data-suffix="{suf}">{pre}{n}{suf}</div><div class="stat__label">{lbl}</div></div>'
                    for pre, n, suf, lbl in h["stats"])
    mosaic = "".join(f'<figure>{img(p, s, alt, sizes=sz)}<figcaption>{cap}</figcaption></figure>' for s, sz, (alt, cap) in zip(MOSAIC, MOSAIC_SIZES, h["mosaic"]))

    slides = "".join(
        f'<div class="hero__slide{" is-active" if i == 0 else ""}" data-place="{esc(place)}"{"" if i == 0 else " aria-hidden=\"true\""}>'
        f'{img(p, slug, alt, sizes="100vw", eager=(i == 0))}</div>'
        for i, (slug, place, alt) in enumerate(h["slides"]))
    dots = "".join(
        f'<button type="button" class="hero__dot{" is-active" if i == 0 else ""}" aria-label="{h["slide_go"]} {i + 1}: {esc(place)}"'
        f'{" aria-current=\"true\"" if i == 0 else ""}><span></span></button>'
        for i, (_, place, _a) in enumerate(h["slides"]))
    jsonld = [org_ld(), {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": abs_url("index.html"), "inLanguage": L["in"]}, faq_ld(HOME_FAQ)]
    out = head(p, "index.html", h["title"].format(name=NAME), h["desc"], "hero-taipei", jsonld,
               extra=f'<link rel="preload" as="image" href="{root(p)}assets/img/hero-taipei.webp" imagesrcset="{root(p)}assets/img/hero-taipei-800.webp 800w, {root(p)}assets/img/hero-taipei.webp 1600w" imagesizes="100vw">\n') + header(p, "home", "index.html")
    out += f"""
<section class="hero" data-hero-slider aria-roledescription="carousel" aria-label="{h["slides_label"]}">
  <div class="hero__media">{slides}</div>
  <div class="hero__glow" aria-hidden="true"></div>
  <div class="hero__sparks" aria-hidden="true">{"<i></i>" * 14}</div>
  <div class="container">
    <span class="eyebrow">{h["eyebrow"]}</span>
    <h1>{h["h1"]}</h1>
    <p class="hero__lead">{h["lead"]}</p>
    <div class="hero__cta">
      <a class="btn" href="#tim-he">{h["cta1"]} {icon("arrow")}</a>
      <a class="btn btn--ghost" href="tinh-chi-phi.html">{icon("wallet")} {h["cta2"]}</a>
    </div>
    <div class="hero__trust">
      <span>{icon("check")} {h["trust1"]}</span>
      <span>{icon("check")} {h["trust2"]}</span>
      <span>{icon("check")} {h["trust3"]} {fmt_date(BUILD_DATE)}</span>
    </div>
  </div>
  <div class="hero__bar">
    <p class="hero__place" aria-live="polite"><span>{h["slides"][0][1]}</span></p>
    <div class="hero__dots" role="group" aria-label="{h["slides_label"]}">{dots}</div>
    <button class="hero__toggle" type="button" aria-pressed="false" aria-label="{h["slide_pause"]}" data-pause="{h["slide_pause"]}" data-play="{h["slide_play"]}"><span></span></button>
  </div>
  <a class="scroll-cue" href="#vi-sao" aria-label="{h["scroll"]}"></a>
</section>

<section class="stats" aria-label="{h["stats_label"]}">
  <div class="container"><div class="stats__grid">{stats}</div></div>
</section>

<section class="section" id="vi-sao">
  <div class="container">
    <div class="section-head reveal"><span class="kicker">{h["why_k"]}</span><h2>{h["why_t"]}</h2>
    <p>{h["why_p"]}</p></div>
    <div class="grid grid--4">{feat_html}</div>
  </div>
</section>

<section class="section section--soft" id="chuong-trinh">
  <div class="container">
    <div class="section-head reveal"><span class="kicker">{h["prog_k"]}</span><h2>{h["prog_t"]}</h2><p>{h["prog_p"]}</p></div>
    <div data-tabs>
      <div class="tabs__list" role="tablist" aria-label="{h["prog_t"]}">{tabs}</div>
      {panels}
    </div>
  </div>
</section>

<section class="section" id="tim-he">
  <div class="container">
    <div class="finder reveal" id="finder" data-base="">
      <div class="finder__aside">
        {img(p, "lantern", "", sizes="(max-width: 860px) 100vw, 560px")}
        <span class="kicker" style="color:#ffd39a">{fd["kicker"]}</span>
        <h2>{fd["title"]}</h2>
        <p>{fd["text"]}</p>
        <ul class="checklist"><li style="color:#fff">{fd["p1"]}</li><li style="color:#fff">{fd["p2"]}</li></ul>
      </div>
      <div class="finder__main">
        <div class="finder__progress" aria-hidden="true"><span></span></div>
        {finder_steps}
        <div class="finder__nav"><button class="btn btn--outline" type="button" data-prev>{fd["back"]}</button><button class="btn" type="button" data-next>{fd["next"]}</button></div>
        <div class="finder__result" hidden aria-live="polite">
          <span class="kicker">{fd["res_k"]}</span>
          <h3 tabindex="-1"></h3>
          <p data-desc></p>
          <div class="result-box"><strong>{fd["res_budget"]}</strong> <span data-budget></span></div>
          <div style="display:flex;flex-wrap:wrap;gap:10px"><a class="btn" data-link href="#">{fd["res_read"]} {icon("arrow")}</a><a class="btn btn--outline" href="lien-he.html">{fd["res_consult"]}</a><button class="btn btn--outline" type="button" data-restart>{fd["res_restart"]}</button></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section--dark" id="quy-trinh">
  <div class="container">
    <div class="section-head reveal"><span class="kicker">{h["steps_k"]}</span><h2>{h["steps_t"]}</h2><p>{h["steps_p"]}</p></div>
    <ol class="steps">{steps_html}</ol>
    <p class="center mt-lg"><a class="btn" href="cam-nang/ho-so-xin-visa-du-hoc-dai-loan.html">{h["steps_btn"]} {icon("arrow")}</a></p>
  </div>
</section>

<section class="section" id="truong">
  <div class="container">
    <div class="filter-bar"><div class="section-head section-head--left reveal" style="margin-bottom:0"><span class="kicker">{h["sch_k"]}</span><h2>{h["sch_t"]}</h2></div>
    <a class="btn btn--outline" href="truong-dai-hoc.html">{h["sch_btn"].format(n=len(SCHOOLS))} {icon("arrow")}</a></div>
    <div class="grid grid--3">{school_html}</div>
  </div>
</section>

<section class="section section--warm" id="cuoc-song">
  <div class="container">
    <div class="section-head reveal"><span class="kicker">{h["life_k"]}</span><h2>{h["life_t"]}</h2><p>{h["life_p"]}</p></div>
    <div class="mosaic reveal">{mosaic}</div>
    <p class="center mt-lg"><a class="btn btn--outline" href="cam-nang/cuoc-song-du-hoc-sinh-dai-loan.html">{h["life_btn"]} {icon("arrow")}</a></p>
  </div>
</section>

<section class="section" id="cam-nang">
  <div class="container">
    <div class="filter-bar"><div class="section-head section-head--left reveal" style="margin-bottom:0"><span class="kicker">{h["blog_k"]}</span><h2>{h["blog_t"]}</h2></div>
    <a class="btn btn--outline" href="cam-nang/index.html">{h["blog_btn"]} {icon("arrow")}</a></div>
    <div class="grid grid--3">{posts_html}</div>
  </div>
</section>

<section class="section section--soft" id="hoi-dap">
  <div class="container">
    <div class="section-head reveal"><span class="kicker">{h["faq_k"]}</span><h2>{h["faq_t"]}</h2></div>
    {faq_html(HOME_FAQ)}
  </div>
</section>
{radicals_page.entry(LANG, root(p))}
{cta_band(p, "home")}
""" + footer(p)
    write("index.html", out)

def school_card(p, s, zh=None):
    name, short, sub, sub_lang, city, cslug, typ, strength, im = s
    href = uni_href(p, zh) if zh else None
    more = f'<p><a href="{href}">{U["uni"]["intro_link"]} {icon("arrow")}</a></p>' if href else ""
    if im in ("ntu-library", "nthu-campus", "ncku-campus", "nccu-library"):
        alt = U["sch"]["alt_campus"].format(name=name, short=short)
    else:
        alt = U["sch"]["alt_city"].format(name=name, city=city)
    media = img(p, im, alt, sizes="(max-width: 640px) 100vw, (max-width: 1000px) 50vw, 400px") if im else f'<div class="school__mono" aria-hidden="true">{short}</div>'
    tlabel = U["sch"]["public"] if typ == "cong-lap" else U["sch"]["private"]
    return f"""<article class="card school reveal" data-item data-cat="{cslug} {typ}">
  <div class="school__media">{media}</div>
  <div class="card__body"><div class="school__tags"><span class="tag">{city}</span><span class="tag">{tlabel}</span></div>
  <h3>{name} ({short})</h3><p class="zh" lang="{sub_lang}">{sub}</p><p><strong>{U["sch"]["strength"]}</strong> {strength}</p>{more}</div>
</article>"""

# ---------------------------------------------------------------------------
# Schools page
# ---------------------------------------------------------------------------
def schools_page():
    p = ""
    t = U["sch"]
    path = "truong-dai-hoc.html"
    crumbs = [home_crumb(), (U["nav"]["schools"], path)]
    cities = {}
    for sc in SCHOOLS:
        cities.setdefault(sc[5], t["taipei_combo"] if sc[5] == "dai-bac" else sc[4])
    chips = f'<button class="chip" type="button" data-filter="all" aria-pressed="true">{U["all"]}</button>'
    chips += f'<button class="chip" type="button" data-filter="cong-lap" aria-pressed="false">{t["public"]}</button><button class="chip" type="button" data-filter="tu-thuc" aria-pressed="false">{t["private"]}</button>'
    chips += "".join(f'<button class="chip" type="button" data-filter="{c}" aria-pressed="false">{n}</button>' for c, n in cities.items())
    cards = "".join(school_card(p, s, lang_vi.SCHOOLS[i][2]) for i, s in enumerate(SCHOOLS))
    ut = U["uni"]
    all_html = f"""<section class="section section--soft" id="tat-ca-truong"><div class="container">
  <div class="section-head section-head--left"><h2>{ut["h_all"]}</h2><p>{ut["p_all"]}</p></div>
  {uni_table(p)}
</div></section>""" if UNI_PAGES else ""
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "name": t["h1"], "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "CollegeOrUniversity", "name": f"{s[0]} ({s[1]})", "alternateName": s[2], "address": {"@type": "PostalAddress", "addressLocality": s[4], "addressCountry": "TW"}}}
        for i, s in enumerate(SCHOOLS)]}
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "ntu-library", [breadcrumbs_ld(crumbs), itemlist]) + header(p, "schools", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"].format(n=len(SCHOOLS)), "ntu-library")
    out += f"""
<section class="section"><div class="container" data-filter-root>
  <div class="filter-bar">
    <div class="chips" role="group" aria-label="{t["filter"]}">{chips}</div>
    <label class="search">{icon("search")}<span class="sr-only">{t["search_sr"]}</span><input type="search" placeholder="{t["search_ph"]}"></label>
  </div>
  <p class="count">{t["count"].format(n=f'<strong data-count-out>{len(SCHOOLS)}</strong>')}</p>
  <div class="grid grid--3">{cards}</div>
  <p class="empty">{t["empty"]}</p>
  <div class="callout mt-lg"><svg class="icon" aria-hidden="true"><use href="#i-info"/></svg><p>{t["note"]} <a href="cam-nang/top-truong-dai-hoc-dai-loan.html">{t["note_link"]}</a>.</p></div>
</div></section>
{all_html}
{cta_band(p, "schools")}
""" + footer(p)
    write(path, out)

# ---------------------------------------------------------------------------
# Calculator page
# ---------------------------------------------------------------------------
def calc_page():
    p = ""
    t = U["calc"]
    path = "tinh-chi-phi.html"
    crumbs = [home_crumb(), (U["nav"]["calc"], path)]
    def seg(name, opts):
        return '<div class="seg">' + "".join(
            f'<label><input type="radio" name="{name}" value="{v}"{" checked" if i == 0 else ""}><span>{x}</span></label>' for i, (v, x) in enumerate(opts)) + "</div>"
    rows_html = "".join(f'<li data-row="{k}"><span>{x}</span><b>–</b><span class="bar"><i></i></span></li>' for k, x in t["rows"])
    app_ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": t["app"], "applicationCategory": "EducationalApplication", "inLanguage": L["in"],
              "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "VND"}, "url": abs_url(path)}
    faqs = t["faqs"]
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "taipei-city", [breadcrumbs_ld(crumbs), app_ld, faq_ld(faqs)]) + header(p, "calc", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"], "taipei-city")
    checklist = "".join(f"<li>{x}</li>" for x in t["tips"])
    out += f"""
<section class="section"><div class="container">
  <div class="calc" id="calc">
    <form class="calc__form" onsubmit="return false" aria-label="{t["form_label"]}">
      <div class="field"><span class="label">{t["l_prog"]}</span>{seg("program", t["o_prog"])}</div>
      <div class="field"><span class="label">{t["l_city"]}</span>{seg("city", t["o_city"])}</div>
      <div class="field"><span class="label">{t["l_house"]}</span>{seg("housing", t["o_house"])}</div>
      <div class="field"><span class="label">{t["l_life"]}</span>{seg("life", t["o_life"])}</div>
      <div class="field"><label for="rate">{t["l_rate"]}</label>
        <div class="range-row"><input id="rate" type="range" min="700" max="950" step="5" value="820"><output id="rateOut" for="rate">820 ₫</output></div></div>
      <p class="count" style="margin:0">{t["assume"]}</p>
    </form>
    <div class="calc__result" aria-live="polite">
      <span class="kicker" style="color:#ffd39a">{t["est"]}</span>
      <div class="calc__total" data-total>–</div>
      <div class="calc__sub" data-total-twd></div>
      <ul class="calc__rows">{rows_html}</ul>
      <p class="calc__note">{t["note"]}</p>
      <a class="btn btn--block" href="lien-he.html" style="margin-top:20px">{t["quote"]}</a>
    </div>
  </div>
</div></section>
<section class="section section--soft"><div class="container">
  <div class="two-col">
    <figure class="reveal">{img(p, "night-market", t["img_alt"], sizes="(max-width: 860px) 100vw, 580px")}</figure>
    <div class="reveal"><span class="kicker">{t["k2"]}</span><h2>{t["h2"]}</h2>
      <p style="color:var(--ink-2)">{t["p2"]}</p>
      <ul class="checklist">{checklist}</ul>
      <a class="btn" href="cam-nang/chi-phi-du-hoc-dai-loan.html">{t["btn2"]} {icon("arrow")}</a></div>
  </div>
  <div class="mt-lg"></div>
  {faq_html(faqs)}
</div></section>
""" + footer(p)
    write(path, out)

# ---------------------------------------------------------------------------
# Blog index
# ---------------------------------------------------------------------------
def blog_index():
    p = "../"
    t = U["blog"]
    path = "cam-nang/index.html"
    crumbs = [home_crumb(), (U["nav"]["blog"], path)]
    arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    cats = []
    for a in arts:
        if (a["cat"], a["category"]) not in cats: cats.append((a["cat"], a["category"]))
    chips = f'<button class="chip" type="button" data-filter="all" aria-pressed="true">{U["all"]}</button>' + "".join(
        f'<button class="chip" type="button" data-filter="{c}" aria-pressed="false">{n}</button>' for c, n in cats)
    cards = "".join(post_card(p, a) for a in arts)
    itemlist = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": abs_url(f"cam-nang/{a['slug']}.html"), "name": a["title"]} for i, a in enumerate(arts)]}
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "ntu-fu-bell", [breadcrumbs_ld(crumbs), itemlist]) + header(p, "blog", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"], "ntu-fu-bell")
    out += f"""
<section class="section"><div class="container" data-filter-root data-search-index="search-index.json">
  <div class="filter-bar">
    <div class="chips" role="group" aria-label="{t["filter"]}">{chips}</div>
    <form class="search" role="search" action="index.html" method="get">{icon("search")}<label class="sr-only" for="blog-q">{t["search_sr"]}</label><input id="blog-q" type="search" name="q" placeholder="{t["search_ph"]}" autocomplete="off" enterkeyhint="search"></form>
  </div>
  <p class="search-status" data-search-status aria-live="polite"></p>
  <div class="grid grid--3">{cards}</div>
  <p class="empty">{t["empty"]}</p>
</div></section>
{cta_band(p, "blog")}
""" + footer(p)
    write(path, out)
    search_index(arts)

def search_index(arts):
    """Chỉ mục toàn văn cho ô tìm kiếm (JS chỉ tải khi người dùng bắt đầu gõ)."""
    def txt(s):
        return re.sub(r"\s+", " ", html.unescape(plain(s))).strip()
    data = [{"s": a["slug"], "t": a["title"], "d": a["description"], "c": a["category"],
             "b": txt(" ".join([*a["takeaways"], a["body"], *(f"{q} {x}" for q, x in a.get("faq", []))]))} for a in arts]
    write("cam-nang/search-index.json", json.dumps(data, ensure_ascii=False, separators=(",", ":")))


# ---------------------------------------------------------------------------
# Học tập (hub học liệu, cạnh mục Cẩm nang)
# ---------------------------------------------------------------------------
def learn_index():
    p = "../"
    t = U["learn"]
    path = "hoc-tap/index.html"
    crumbs = [home_crumb(), (U["nav"]["learn"], path)]
    # Trang bộ thủ hiện chỉ có bản tiếng Việt, luôn nằm ở gốc website.
    vi_only = "" if LANG == "vi" else ' hreflang="vi"'
    note = f'<p class="meta">{icon("globe")}{t["rad_note"]}</p>' if t["rad_note"] else ""
    rad = f"""<a class="card post-card reveal" href="{root(p)}hoc-bo-thu.html"{vi_only}>
  <div class="post-card__media"><img src="{root(p)}assets/img/radicals/085.svg" alt="" width="480" height="300" loading="lazy" decoding="async"><span class="tag">{esc(t["rad_tag"])}</span></div>
  <div class="card__body">
    <h3>{esc(t["rad_title"])}</h3>
    <p>{esc(t["rad_text"])}</p>
    {note}<span class="btn btn--sm">{esc(t["rad_btn"])} {icon("arrow")}</span>
  </div>
</a>"""
    common = f"""<a class="card post-card reveal" href="{root(p)}hoc-tap/bo-thu-thong-dung.html"{vi_only}>
  <div class="post-card__media"><img src="{root(p)}assets/img/radicals/009.svg" alt="" width="480" height="300" loading="lazy" decoding="async"><span class="tag">{esc(t["cr_tag"])}</span></div>
  <div class="card__body">
    <h3>{esc(t["cr_title"])}</h3>
    <p>{esc(t["cr_text"])}</p>
    {note}<span class="btn btn--sm">{esc(t["cr_btn"])} {icon("arrow")}</span>
  </div>
</a>"""
    related = [a for a in sorted(ARTICLES, key=lambda a: a["date"], reverse=True) if a["cat"] == "tieng-trung"]
    rel_html = ""
    if related:
        rel_html = f"""
<section class="section section--soft"><div class="container">
  <span class="kicker">{t["read_k"]}</span><h2>{t["read_t"]}</h2>
  <div class="grid grid--3 mt-lg">{"".join(post_card(p, a) for a in related)}</div>
</div></section>"""
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "jiufen", [breadcrumbs_ld(crumbs)]) + header(p, "learn", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"], "jiufen")
    out += f"""
<section class="section"><div class="container">
  <span class="kicker">{t["tools_k"]}</span><h2>{t["tools_t"]}</h2>
  <div class="grid grid--3 mt-lg">{common}{rad}</div>
</div></section>{rel_html}
{cta_band(p, "learn")}
""" + footer(p)
    write(path, out)

# ---------------------------------------------------------------------------
# Directory
# ---------------------------------------------------------------------------
def directory_page():
    p = ""
    t = U["dir"]
    path = "cong-ty-tu-van.html"
    crumbs = [home_crumb(), (U["nav"]["dir"], path)]
    def card(c, vi_cities):
        name, typ, cities, web, note = c
        initials = "".join(w[0] for w in re.sub(r"[()/&]", " ", name).split()[:2]).upper()
        city_cats = " ".join(x for x, k in (("hn", "Hà Nội"), ("hcm", "TP.HCM"), ("dn", "Đà Nẵng")) if k in vi_cities)
        site = f'<a href="https://{web}" rel="nofollow noopener" target="_blank">{web}</a>' if web else t["na"]
        return f"""<article class="card dir-card" data-item data-cat="{typ} {city_cats}">
  <header><div class="avatar" aria-hidden="true">{initials}</div><div><h3>{esc(name)}</h3><span class="type">{t["t_spec"] if typ == "chuyen" else t["t_multi"]}</span></div></header>
  <dl><dt>{t["area"]}</dt><dd>{cities or t["na"]}</dd><dt>Website</dt><dd>{site}</dd></dl>
  {f"<p>{esc(note)}</p>" if note else ""}
</article>"""
    # Quy tắc: chỉ đăng đơn vị CÓ website (để người đọc tự kiểm chứng). Đơn vị chưa có link vẫn giữ trong dữ liệu, không hiển thị.
    listed = [(c, site_data.COMPANIES[i][2]) for i, c in enumerate(COMPANIES) if site_data.COMPANIES[i][3].strip()]
    cards = "".join(card(c, vi_cities) for c, vi_cities in listed)
    chips = (f'<button class="chip" type="button" data-filter="all" aria-pressed="true">{U["all"]}</button>'
             f'<button class="chip" type="button" data-filter="chuyen" aria-pressed="false">{t["c_spec"]}</button>'
             f'<button class="chip" type="button" data-filter="da-quoc-gia" aria-pressed="false">{t["c_multi"]}</button>'
             + "".join(f'<button class="chip" type="button" data-filter="{k}" aria-pressed="false">{n}</button>' for k, n in t["cities"]))
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "taipei-101", [breadcrumbs_ld(crumbs)]) + header(p, "dir", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"].format(n=len(listed)), "taipei-101")
    checklist = "".join(f"<li>{x}</li>" for x in t["checks"])
    out += f"""
<section class="section"><div class="container" data-filter-root>
  <div class="notice" role="note">{icon("alert")}<p><strong>{t["notice_t"]}</strong> {t["notice"]} <a href="lien-he.html">{t["notice_link"]}</a>{t["notice_end"]}</p></div>
  <div class="filter-bar">
    <div class="chips" role="group" aria-label="{t["filter"]}">{chips}</div>
    <label class="search">{icon("search")}<span class="sr-only">{t["search_sr"]}</span><input type="search" placeholder="{t["search_ph"]}"></label>
  </div>
  <p class="count">{t["count"].format(n=f'<strong data-count-out>{len(listed)}</strong>')}</p>
  <div class="dir-grid">{cards}</div>
  <p class="empty">{t["empty"]}</p>
</div></section>
<section class="section section--soft"><div class="container two-col">
  <figure class="reveal">{img(p, "nthu-campus", t["img_alt"], sizes="(max-width: 860px) 100vw, 580px")}</figure>
  <div class="reveal"><span class="kicker">{t["k2"]}</span><h2>{t["h2"]}</h2>
  <ul class="checklist">{checklist}</ul>
  <a class="btn" href="cam-nang/cach-chon-cong-ty-tu-van-du-hoc-dai-loan.html">{t["btn2"]} {icon("arrow")}</a></div>
</div></section>
""" + footer(p)
    write(path, out)

# ---------------------------------------------------------------------------
# Contact, privacy, credits, 404
# ---------------------------------------------------------------------------
def contact_page():
    p = ""
    t = U["contact"]
    f = U["form"]
    path = "lien-he.html"
    crumbs = [home_crumb(), (U["nav"]["contact"], path)]
    out = head(p, path, t["title"].format(name=NAME), t["desc"], "graduation", [breadcrumbs_ld(crumbs), org_ld()]) + header(p, "contact", path)
    out += page_hero(p, crumbs, t["h1"], t["lead"], "graduation")
    box = 'style="text-decoration:none;color:inherit;padding:22px;display:flex;gap:16px;align-items:center"'
    box2 = 'style="padding:22px;display:flex;gap:16px;align-items:center"'
    out += f"""
<section class="section"><div class="container two-col" style="align-items:start">
  <div class="reveal">
    <form class="lead-form" data-lead data-endpoint="{SITE['form_endpoint']}" novalidate style="box-shadow:var(--shadow-md)">
      <h2 style="font-size:1.5rem">{t["form_t"]}</h2>
      <input type="hidden" name="source" value="contact-{LANG}">
      <div class="grid grid--2" style="gap:0 16px">
        <div class="field"><label for="c-name">{f["name"]} *</label><input id="c-name" name="name" autocomplete="name" required><p class="error"></p></div>
        <div class="field"><label for="c-phone">{f["phone"]} *</label><input id="c-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required><p class="error"></p></div>
      </div>
      <div class="field"><label for="c-email">Email</label><input id="c-email" name="email" type="email" autocomplete="email"><p class="error"></p></div>
      <div class="grid grid--2" style="gap:0 16px">
        <div class="field"><label for="c-prog">{t["prog"]}</label><select id="c-prog" name="program">{options(t["programs"])}</select></div>
        <div class="field"><label for="c-time">{t["intake"]}</label><select id="c-time" name="intake">{options(t["intakes"])}</select></div>
      </div>
      <div class="field"><label for="c-msg">{t["msg"]}</label><textarea id="c-msg" name="message" placeholder="{t["msg_ph"]}"></textarea></div>
      <button class="btn btn--block" type="submit">{t["submit"]} {icon("arrow")}</button>
      <small>{t["agree_pre"]} <a href="chinh-sach-bao-mat.html">{f["privacy_link"]}</a>{t["agree_post"]}</small>
    </form>
  </div>
  <div class="reveal reveal-delay-1">
    <span class="kicker">{t["k2"]}</span><h2>{t["h2"]}</h2>
    <div class="grid" style="gap:14px">
      <a class="card feature" href="tel:{SITE['phone_raw']}" {box}><div class="feature__icon" style="margin:0">{icon("phone")}</div><div><strong>Hotline / Zalo</strong><p>{SITE['phone']}</p></div></a>
      <a class="card feature" href="mailto:{SITE['email']}" {box}><div class="feature__icon" style="margin:0">{icon("mail")}</div><div><strong>Email</strong><p>{SITE['email']}</p></div></a>
      <div class="card feature" {box2}><div class="feature__icon" style="margin:0">{icon("map")}</div><div><strong>{t["office"]}</strong><p>{SITE.get('address_' + LANG, SITE['address'])}</p></div></div>
      <div class="card feature" {box2}><div class="feature__icon" style="margin:0">{icon("clock")}</div><div><strong>{t["hours"]}</strong><p>{t["hours_v"]}</p></div></div>
    </div>
  </div>
</div></section>
""" + footer(p)
    write(path, out)

def simple_page(path, title, desc, image, h1, lead, body):
    p = ""
    crumbs = [home_crumb(), (h1, path)]
    out = head(p, path, title, desc, image, [breadcrumbs_ld(crumbs)]) + header(p, "", path)
    out += page_hero(p, crumbs, h1, lead, image)
    out += f'<section class="section"><div class="container"><div class="prose" style="max-width:900px">{body}</div></div></section>' + footer(p)
    write(path, out)

def credits_page():
    t = U["credits"]
    a = root("")
    rows = ""
    for slug, c in CREDITS.items():
        lic = f'<a href="{esc(c["license_url"])}" rel="noopener nofollow" target="_blank">{esc(c["license"])}</a>' if c["license_url"] else esc(c["license"])
        rows += (f'<tr><td><img src="{a}assets/img/{slug}-800.webp" alt="" width="120" height="68" loading="lazy"></td>'
                 f'<td><a href="{esc(c["page"])}" rel="noopener nofollow" target="_blank">{esc(c["title"].replace("File:", ""))}</a></td>'
                 f'<td>{esc(c["artist"])}</td><td>{lic}</td></tr>')
    th = "".join(f"<th>{x}</th>" for x in t["cols"])
    body = f"""<p>{t["intro"]}</p>
<table class="credits-table"><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table>"""
    simple_page("ban-quyen-hinh-anh.html", f'{t["h1"]} | {NAME}', t["desc"], "lantern", t["h1"], t["lead"], body)

def privacy_page():
    t = U["privacy"]
    mail = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
    body = "".join(f'<h2 id="{i}">{h}</h2><p>{x.format(email=mail)}</p>' for i, h, x in t["sections"])
    simple_page("chinh-sach-bao-mat.html", f'{t["h1"]} | {NAME}', t["desc"], "taipei-city", t["h1"], t["lead"], body)

def not_found():
    # 404 dùng đường dẫn tuyệt đối từ gốc tên miền vì có thể được phục vụ ở bất kỳ URL nào
    from urllib.parse import urlparse  # đường dẫn gốc lấy từ SITE["url"] (vd. "/du-hoc-dai-loan/" trên GitHub Pages)
    p = urlparse(SITE["url"]).path.rstrip("/") + "/" + L["dir"]
    t = U["404"]
    out = head(p, "404.html", f'{t["title"]} | {NAME}', t["text"], "jiufen", [], alternates=False).replace(
        '<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">') + header(p, "", "404.html")
    out += f"""<section class="error-page"><div class="container"><div class="big">404</div><h1 style="font-size:2rem">{t["h1"]}</h1>
<p style="color:var(--ink-2)">{t["text"]}</p>
<p><a class="btn" href="{p}index.html">{t["home"]}</a> <a class="btn btn--outline" href="{p}cam-nang/index.html">{t["blog"]}</a></p></div></section>""" + footer(p)
    write("404.html", out)

PAGES = ["index.html", "truong-dai-hoc.html", "tinh-chi-phi.html", "cong-ty-tu-van.html", "cam-nang/index.html", "hoc-tap/index.html", "lien-he.html",
         "chinh-sach-bao-mat.html", "ban-quyen-hinh-anh.html"]

def seo_files():
    pages = PAGES + [f"cam-nang/{a['slug']}.html" for a in site_data.ARTICLES] + [f"truong/{s}.html" for s in UNI_PAGES]
    prio = {"index.html": "1.0", "cam-nang/index.html": "0.8", "hoc-tap/index.html": "0.8", "tinh-chi-phi.html": "0.8", "truong-dai-hoc.html": "0.8"}
    art_img = {f"cam-nang/{a['slug']}.html": a["image"] for a in site_data.ARTICLES}
    urls = ""
    for code in LANGS:
        for pg in pages:
            imgtag = f'<image:image><image:loc>{SITE["url"]}/assets/img/{art_img[pg]}.webp</image:loc></image:image>' if pg in art_img else ""
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{lg["hreflang"]}" href="{abs_url(pg, c)}"/>' for c, lg in LANGS.items())
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url(pg, "vi")}"/>'
            urls += (f'<url><loc>{abs_url(pg, code)}</loc><lastmod>{BUILD_DATE}</lastmod>'
                     f'<priority>{prio.get(pg, "0.6" if "cam-nang/" not in pg else "0.7")}</priority>{alts}{imgtag}</url>\n')
    urls += f'<url><loc>{abs_url("hoc-bo-thu.html", "vi")}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n'
    urls += f'<url><loc>{abs_url("hoc-tap/bo-thu-thong-dung.html", "vi")}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n'
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        f'{urls}</urlset>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['url']}/sitemap.xml\n", encoding="utf-8")
    (OUT / "site.webmanifest").write_text(json.dumps({"name": site_data.SITE["name"], "short_name": "Khai Trí", "start_url": "./index.html", "display": "standalone",
        "background_color": "#ffffff", "theme_color": "#0b1f3a", "icons": [{"src": "assets/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}, ensure_ascii=False, indent=1), encoding="utf-8")
    (OUT / "assets" / "favicon.svg").write_text(BRAND_MARK.replace(' class="brand__mark"', ' xmlns="http://www.w3.org/2000/svg"'), encoding="utf-8")
    print("wrote sitemap.xml, robots.txt, site.webmanifest, favicon.svg")

def check_parity():
    """Cảnh báo nếu bản dịch thiếu bài viết hoặc khóa giao diện so với tiếng Việt."""
    vi_slugs = [a["slug"] for a in lang_vi.ARTICLES]
    def keys(d, pre=""):
        out = set()
        for k, v in d.items():
            out.add(pre + k)
            if isinstance(v, dict): out |= keys(v, pre + k + ".")
        return out
    vk = keys(lang_vi.UI)
    for code in ("en", "zh"):
        mod = LANGS[code]["mod"]
        missing = vk - keys(mod.UI)
        if missing: raise SystemExit(f"[{code}] thiếu khóa giao diện: {sorted(missing)}")
        if [a["slug"] for a in mod.ARTICLES] != vi_slugs: raise SystemExit(f"[{code}] danh sách bài viết khác bản tiếng Việt")
        if len(mod.SCHOOLS) != len(lang_vi.SCHOOLS) or len(mod.COMPANIES) != len(lang_vi.COMPANIES):
            raise SystemExit(f"[{code}] số trường/công ty khác bản tiếng Việt")

if __name__ == "__main__":
    check_parity()
    for code in LANGS:
        set_lang(code)
        home(); schools_page(); calc_page(); blog_index(); learn_index(); directory_page(); contact_page(); credits_page(); privacy_page(); not_found()
        for a in ARTICLES: article_page(a)
        for u in UNI_PAGES.values(): school_page(u)
    set_lang("vi")
    radicals_page.render(__import__(__name__))
    radicals_page.render_common(__import__(__name__))
    seo_files()
