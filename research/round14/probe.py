#!/usr/bin/env python3
import re, html, subprocess, time, os, urllib.parse
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources")
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def curl(url, dest, extra=None):
    cmd=["curl","-sS","-L","-m","30","-A",UA,"-c","/tmp/r14cookies.txt","-b","/tmp/r14cookies.txt","-o",str(dest),"-w","%{http_code} %{url_effective} %{size_download}"]
    if extra:
        cmd[1:1]=extra
    cmd.append(url)
    p=subprocess.run(cmd, capture_output=True, text=True)
    return p.stdout, p.stderr.strip()[:180]

def textify(t):
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",t,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>","\n",s))
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())

# Elite pages
for start in [0,20,40,60,80,100,120,140,160]:
    dest=OUT/"elite"/f"today_{start}.html"
    dest.parent.mkdir(exist_ok=True)
    url=f"https://www.eliteexpressmyanmar.com/en/today-trips/todaybus?start={start}"
    print("ELITE", start, curl(url, dest)[0])
    time.sleep(0.6)

# JJ GET probe
dest=OUT/"jj"/"find_get.html"
dest.parent.mkdir(exist_ok=True)
print("JJ GET", curl("https://www.jjexpress.net/find_bus", dest)[0])

# Easybook alternatives
for name,url in [
    ("easy_root.html","https://www.easybook.com/"),
    ("easy_mm.html","https://www.easybook.com/en-mm"),
    ("easy_monywa.html","https://www.easybook.com/en-mm/bus/booking/yangon-to-monywa"),
]:
    dest=OUT/"easybook"/name
    dest.parent.mkdir(exist_ok=True)
    print("EASY", name, curl(url, dest)[0])
    time.sleep(0.5)
