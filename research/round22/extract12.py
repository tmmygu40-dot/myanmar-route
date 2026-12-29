import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
names=["dojo_magwe.html","dojo_bago.html","dojo_taunggyi.html","dojo_hinthada.html","dojo_amarapura.html","dojo_meiktila.html","dojo_myingyan.html","dojo_kyaiktiyo.html","dojo_myawaddy.html","dojo_thaton.html","dojo_kalaymyo.html","dojo_bhamo.html","dojo_hsipaw.html","dojo_shwenyaung.html","dojo_kyauktan.html","dojo_thandwe.html","eleven_hinthada_rail.html"]
for name in names:
    raw=(base/name).read_text(errors="ignore")
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    t=re.sub(r"\s+"," ",t)
    print("\n====", name, dates[:4])
    i=t.find("How to Get")
    if i<0:
        i=t.find("By Bus")
    if name.startswith("eleven"):
        print(t[:400])
        for k in ["2024","2025","2026","ပုသိမ်","ဟင်္သာတ"]:
            j=t.find(k)
            if j>=0:
                print(k, t[max(0,j-80):j+220])
        continue
    print((t[i:i+1400] if i>=0 else "NO GET") )
