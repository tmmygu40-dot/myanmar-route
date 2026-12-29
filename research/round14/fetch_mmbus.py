#!/usr/bin/env python3
import re, html, subprocess, time, urllib.parse
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources/mmbus")
OUT.mkdir(exist_ok=True)
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def textify(body):
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>","\n",s))
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())

pairs=[
 ("Mandalay","Bagan-Nyaung-U"),
 ("Mandalay","Bagan"),
 ("Mandalay","Taunggyi"),
 ("Mandalay","Pyin Oo Lwin"),
 ("Mandalay","Kalaw"),
 ("Mandalay","Monywa"),
 ("Mandalay","Kyaukse"),
 ("Mandalay","Mogok"),
 ("Mandalay","Hsipaw"),
 ("Mandalay","Lashio"),
 ("Mandalay","Pakokku"),
 ("Mandalay","Shwebo"),
 ("Taunggyi","Nyaung Shwe(Inle)"),
 ("Taunggyi","Nyaung Shwe"),
 ("Taunggyi","Mandalay"),
 ("Taunggyi","Kalaw"),
 ("Taunggyi","Bagan-Nyaung-U"),
 ("Taunggyi","Loikaw"),
 ("Mawlamyine","Hpa-An"),
 ("Mawlamyine","Hpa An"),
 ("Mawlamyine","Dawei"),
 ("Mawlamyine","Yangon"),
 ("Mawlamyine","Myawaddy"),
 ("Mawlamyine","Thaton"),
 ("Mawlamyine","Bago"),
 ("Pathein","Ngwe Saung"),
 ("Pathein","Chaung Thar"),
 ("Pathein","Yangon"),
 ("Pathein","Myaungmya"),
 ("Yangon","Mawlamyine"),
 ("Yangon","Bago"),
 ("Yangon","Nyaung Shwe(Inle)"),
 ("Yangon","Pathein"),
 ("Yangon","Myanaung"),
 ("Yangon","Ngwe Saung"),
 ("Yangon","Chaung Thar"),
 ("Yangon","Taungoo"),
 ("Yangon","Chauk"),
 ("Yangon","Magway"),
]
dates=["2026-12-31"]
for date in dates:
  for a,b in pairs:
    q=urllib.parse.urlencode({"sourceId":a,"destId":b,"date":date,"numSeats":"1","isForeigner":"false","vehicleType":"express"})
    url="https://www.mmbusticket.com/main/tripResultsFragment?"+q
    fn=OUT/f"frag_{a}_{b}_{date}.txt".replace(" ","_").replace("(","").replace(")","")
    p=subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-H","HX-Request: true","-o",str(fn)+".html","-w","%{http_code}|%{size_download}",url],capture_output=True,text=True)
    raw=Path(str(fn)+".html").read_text(errors="ignore") if Path(str(fn)+".html").exists() else ""
    txt=textify(raw)
    Path(fn).write_text(txt)
    m=re.search(r"(\d+)\s*Trips", txt)
    trips=m.group(1) if m else "0"
    prices=re.findall(r"\n([0-9,]{4,})\n", "\n"+txt+"\n")
    print(p.stdout, date, a, "->", b, "trips", trips, "prices", prices[:6], "len", len(txt))
    if "429" in p.stdout:
        time.sleep(8)
    else:
        time.sleep(1.6)
print("MMBUS DONE")
