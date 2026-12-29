#!/usr/bin/env python3
import re, html, subprocess
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources/jj")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
cookie="/tmp/r14jj.txt"
urls=[
 ("iso","https://www.jjexpress.net/buses/Yangon/Mandalay?is_foreigner=false&passenger_type=male&departure_date=2026-12-31&adult=1&type=oneway"),
 ("dmy","https://www.jjexpress.net/buses/Yangon/Mandalay?is_foreigner=false&passenger_type=male&departure_date=31-12-2026&adult=1&type=oneway"),
]
for name,url in urls:
    dest=OUT/f"list_{name}.html"
    p=subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-c",cookie,"-b",cookie,"-e","https://www.jjexpress.net/","-o",str(dest),"-w","%{http_code} %{url_effective} %{size_download}",url],capture_output=True,text=True)
    body=dest.read_text(errors="ignore")
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>"," | ",s))
    s=re.sub(r"(\s*\|\s*)+"," | ",s)
    s=re.sub(r"\s+"," ",s)
    print("====", name, p.stdout, "text", len(s))
    i=s.lower().find("depart")
    print(s[max(0,i-100):i+1800] if i>=0 else s[:1500])
