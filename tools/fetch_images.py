"""Search Wikimedia Commons for freely-licensed landscape photos, download, convert to WebP, record credits."""
import json, sys, re, urllib.parse, urllib.request, pathlib, io, html
from PIL import Image

RAW = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); CREDITS = pathlib.Path(sys.argv[3])
UA = {"User-Agent": "StaticSiteImageFetcher/1.0 (educational static website build)"}
OK_LIC = re.compile(r"^(CC0|Public domain|CC BY(-SA)? [234]\.0|CC BY(-SA)? 2\.5)", re.I)

QUERIES = {
  "hero-taipei":     "File:Taipei Night Skyline from Hongludi 20240113.jpg",
  "taipei-101":      "File:Taipei 101 20230401.jpg",
  "taipei-city":     "File:Taipei Skyline April 2019.jpg",
  "ntu-library":     "File:National Taiwan University Library 08.23.jpg",
  "ntu-fu-bell":     "File:Fu Bell, College of Liberal Arts Building, Administration Building Fountain 20220714.jpg",
  "ncku-campus":     "File:Campus of National Cheng Kung University 02.jpg",
  "nthu-campus":     "File:In the Campus of National Tsing Hua University 01.jpg",
  "nccu-library":    "File:NCCU Main Library Atrium 20240411.jpg",
  "night-market":    "File:Shilin Night Market 02.jpg",
  "lantern":         "File:Pingxi Sky Lantern Festival 2014 in Taiwan.jpg",
  "sun-moon-lake":   "File:Nantou-County Taiwan Sun-Moon-Lake-Ropeway-02.jpg",
  "taipei-mrt":      "File:2017-10-23 MRT train at Platform, Tamsui Line.jpg",
  "alishan":         "File:Alishan Taiwan Alishan-Forest-Railway-03c.jpg",
  "taichung":        "File:Cityscape in downtown Taichung toward northeast.jpg",
  "graduation":      "File:National Chengchi University Graduation Ceremony 20090613 1.jpg",
  "airport":         "search:Taoyuan International Airport Terminal 1 departure",
  "jiufen":          "search:Jiufen Taiwan mountain town",
  "kaohsiung":       "search:Kaohsiung Love River",
  # Bài "Danh sách trường đại học & viện nghiên cứu" (12/2026)
  "academia-sinica": "File:2016-10-29 由中央研究院人文社會科學館俯瞰院區.jpg",
  "tunghai-chapel":  "File:東海大學 路思義教堂 Tunghai University The Luce Chapel.jpg",
  "nycu-aerial":     "File:NYCU and NTHU Aerial view.jpg",
  "synchrotron":     "File:Taiwan Photon Source 2013.jpg",
  "fju-campus":      "File:Fu Jen Catholic University 2018 (cropped).jpg",
  "ntnu-campus":     "File:National Taiwan Normal University Main Campus Buildings (cropped).jpg",
}

def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return json.load(r)

def strip(s): return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()

# Giữ ảnh đã có, chỉ tải ảnh mới (không ghi đè credits.json)
credits = json.loads(CREDITS.read_text(encoding="utf-8")) if CREDITS.exists() else {}
import time
for slug, q in QUERIES.items():
    if slug in credits and (OUT / f"{slug}.webp").exists(): continue
    time.sleep(3)
    base = {"action":"query","format":"json","prop":"imageinfo","iiprop":"url|size|extmetadata|mime","iiurlwidth":1600}
    for attempt in range(4):
        try:
            if q.startswith("File:"): data = api({**base, "titles": q})
            else: data = api({**base, "generator":"search","gsrsearch":q[7:]+" filetype:bitmap","gsrnamespace":6,"gsrlimit":25})
            break
        except Exception as e:
            print("retry", slug, e); time.sleep(5*(attempt+1))
    pages = sorted(data.get("query",{}).get("pages",{}).values(), key=lambda p: p.get("index",0))
    chosen = None
    for p in pages:
        ii = p.get("imageinfo",[{}])[0]
        if ii.get("mime") not in ("image/jpeg","image/png"): continue
        w,h = ii.get("width",0), ii.get("height",0)
        if w < 1600 or not (1.25 <= w/h <= 2.2): continue
        m = ii.get("extmetadata",{})
        lic = strip(m.get("LicenseShortName",{}).get("value"))
        if not OK_LIC.match(lic): continue
        chosen = (p, ii, lic, m); break
    if not chosen:
        print("NO MATCH", slug); continue
    p, ii, lic, m = chosen
    raw = RAW / f"{slug}.bin"
    with urllib.request.urlopen(urllib.request.Request(ii["thumburl"], headers=UA), timeout=120) as r:
        raw.write_bytes(r.read())
    im = Image.open(raw); im = im.convert("RGB")
    for width, suffix in ((1600,""),(800,"-800")):
        im2 = im.copy(); im2.thumbnail((width, 10000), Image.LANCZOS)
        # crop to 16:9 centered for consistent layout
        tw = im2.width; th = round(tw*9/16)
        if im2.height > th:
            top = (im2.height-th)//2; im2 = im2.crop((0,top,tw,top+th))
        im2.save(OUT/f"{slug}{suffix}.webp","WEBP",quality=78, method=6)
    credits[slug] = {"title": p["title"], "page": ii.get("descriptionurl"),
                     "artist": strip(m.get("Artist",{}).get("value"))[:120] or "Unknown",
                     "license": lic, "license_url": strip(m.get("LicenseUrl",{}).get("value")),
                     "w": im2.width, "h": im2.height}
    print("OK", slug, p["title"], lic)
CREDITS.write_text(json.dumps(credits, ensure_ascii=False, indent=1), encoding="utf-8")
