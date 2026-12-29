#!/usr/bin/env python3
import urllib.request, re, html, json
from pathlib import Path
pages = [
"Kyonpyaw_Township","Kyaikmaraw_Township","Budalin_Township","Yinmabin_Township","Hlegu_Township",
"Monyo_Township","Kangyidaunt_Township","Thabaung_Township","Lemyethna_Township","Yekyi_Township",
"Thayetchaung_Township","Yebyu_Township","Sinbaungwe_Township","Ngape_Township","Kamma_Township",
"Mindon_Township","Nganzun_Township","Thabeikkyin_Township","Kawa_Township","Thanatpin_Township",
"Htantabin_Township,_Bago","Pandaung_Township","Tanintharyi_Township","Kyunsu_Township",
"Hsihseng_Township","Ywangan_Township","Mong_Pan_Township","Kyain_Seikgyi_Township","Hlaingbwe_Township",
"Kale_Township","Mawlaik_Township","Tabayin_Township","Mogaung_Township","Kyethi_Township",
"Salingyi_Township","Myaung_Township","Hpapun_Township","Gwa_Township","Pantanaw_Township"
]
out = Path("/workspace/myanmar-route-research17/sources/wiki_extracts.txt")
chunks=[]
for p in pages:
    url="https://en.wikipedia.org/wiki/"+p
    req=urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    try:
        t=urllib.request.urlopen(req, timeout=30).read().decode("utf-8","ignore")
        code=200
    except Exception as e:
        chunks.append("==== "+p+" ERR "+str(getattr(e,"code",e)))
        continue
    text=html.unescape(re.sub(r"<script[\s\S]*?</script>"," ", t))
    text=re.sub(r"<style[\s\S]*?</style>"," ", text)
    text=re.sub(r"<[^>]+>"," ", text)
    text=re.sub(r"\s+"," ", text)
    hits=[]
    for m in re.finditer(r"[^.]{0,140}(?:bus|train|railway|road|highway|ferry|boat|transport|connected)[^.]{0,180}\.", text, re.I):
        s=m.group(0).strip()
        if s not in hits:
            hits.append(s)
    chunks.append("==== "+p+" hits "+str(len(hits)))
    for h in hits[:6]:
        chunks.append("  "+h[:320])
out.write_text("\n".join(chunks))
print(out, "bytes", out.stat().st_size)
