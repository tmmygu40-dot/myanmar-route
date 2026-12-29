#!/usr/bin/env python3
import re, html, subprocess, time
from pathlib import Path
OUT=Path("/workspace/myanmar-route-research14/sources/sme")
OUT.mkdir(exist_ok=True)
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def textify(body):
    s=re.sub(r"<script.*?</script>|<style.*?</style>","",body,flags=re.S|re.I)
    s=html.unescape(re.sub(r"<[^>]+>"," | ",s))
    s=re.sub(r"(\s*\|\s*)+"," | ",s)
    return re.sub(r"\s+"," ",s)

pairs=[
 ("Mandalay","Taunggyi"),("Mandalay","Hpa-An"),("Mandalay","Mawlamyine"),("Mandalay","Thaton"),
 ("Mandalay","Kyaikto"),("Mandalay","Naypyitaw(Bawga)"),("Mandalay","Yangon"),
 ("Yangon","Mawlamyine"),("Yangon","Hpa-An"),("Yangon","Lashio"),("Yangon","Kyaukse"),
 ("Yangon","Meiktila"),("Yangon","Pyawbwe"),("Yangon","Taunggyi"),
 ("Mawlamyine","Yangon"),("Taunggyi","Yangon"),("Taunggyi","Mandalay"),
 ("PyinOoLwin","Bago"),("Kalaw","Mawlamyine"),
 ("Yangon","Bagan~Nyaung-U"),("Yangon","Pakokku"),
]
for date in ["2026-12-30","2026-12-31"]:
  for a,b in pairs:
    url=f"https://shwemandalarexpress.com.mm/buses/{a}/{b}?departureDate={date}&passenger=local&seat=1"
    fn=OUT/f"{a}__{b}__{date}.html".replace("/","-")
    p=subprocess.run(["curl","-sS","-L","-m","30","-A",UA,"-o",str(fn),"-w","%{http_code}|%{url_effective}|%{size_download}",url],capture_output=True,text=True)
    s=textify(fn.read_text(errors="ignore")) if fn.exists() else ""
    prices=re.findall(r"([0-9,]{4,})\s*(?:MMK|Ks|Kyats)", s)
    if not prices:
        prices=re.findall(r"(?:MMK|Ks)\s*([0-9,]{4,})", s)
    home = p.stdout.split("|")[1].rstrip("/") in ("https://shwemandalarexpress.com.mm","https://shwemandalarexpress.com.mm/")
    i=s.find("Route Details")
    snippet=s[i:i+280] if i>=0 else s[:160]
    print(date, a, "->", b, p.stdout, "prices", prices[:6], "routeDetails", i>=0)
    print("   ", snippet[:240])
    time.sleep(0.8)
