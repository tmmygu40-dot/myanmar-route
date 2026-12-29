#!/usr/bin/env python3
import re, html, subprocess, time
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources/jj")
OUT.mkdir(exist_ok=True)
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
cookie="/tmp/r14jj.txt"
home=OUT/"home_session.html"
subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-o",str(home),"https://www.jjexpress.net/"], check=False)
t=home.read_text(errors="ignore")
m=re.search(r'name="_token"\s+type="hidden"\s+value="([^"]+)"', t)
if not m:
    m=re.search(r'name="_token"[^>]*value="([^"]+)"', t)
print("token", bool(m), "csrf meta", bool(re.search(r'csrf-token', t)))
token=m.group(1) if m else ""
# date format?
i=t.find('departure_date')
print(t[i-200:i+400])

def post(frm, to, date, foreign="false"):
    dest=OUT/f"jj_{frm.strip().replace(' ','_')}_{to.strip().replace(' ','_')}_{date}.html"
    data=[
        ("_token", token),
        ("is_foreigner", foreign),
        ("passenger_type", "male"),
        ("bus_from", frm),
        ("bus_to", to),
        ("departure_date", date),
        ("adult", "1"),
        ("type", "oneway"),
        ("promo", ""),
    ]
    cmd=["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/","-o",str(dest),"-w","%{http_code} %{url_effective} %{size_download}"]
    for k,v in data:
        cmd += ["--data-urlencode", f"{k}={v}"]
    cmd.append("https://www.jjexpress.net/find_bus")
    p=subprocess.run(cmd, capture_output=True, text=True)
    body=dest.read_text(errors="ignore") if dest.exists() else ""
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>"," | ",s))
    s=re.sub(r"(\s*\|\s*)+"," | ",s)
    s=re.sub(r"\s+"," ",s)
    print("====", frm, "->", to, date, p.stdout)
    print(s[:1200])
    return dest

post("Yangon", "Mandalay", "2026-12-31")
time.sleep(1)
post("Yangon", "Mandalay", "31-12-2026")
