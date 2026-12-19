import json, sys, re, urllib.parse, urllib.request, html
UA = {"User-Agent": "StaticSiteImageFetcher/1.0 (educational static website build)"}
OK_LIC = re.compile(r"^(CC0|Public domain|CC BY(-SA)? [234]\.0|CC BY(-SA)? 2\.5)", re.I)
import time
for q in sys.argv[1:]:
    time.sleep(4)
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrsearch":f"{q} filetype:bitmap","gsrnamespace":6,"gsrlimit":30,"prop":"imageinfo","iiprop":"size|extmetadata|mime"})
    d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
    print("==", q)
    for p in sorted(d.get("query",{}).get("pages",{}).values(), key=lambda p:p.get("index",99)):
        ii=p["imageinfo"][0]; w,h=ii["width"],ii["height"]
        lic=re.sub(r"<[^>]+>","",ii.get("extmetadata",{}).get("LicenseShortName",{}).get("value",""))
        if w>=1600 and 1.25<=w/h<=2.2 and OK_LIC.match(lic): print("  ",p["title"],w,h,lic)
