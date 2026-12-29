import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def plain(name):
    raw=(base/name).read_text(errors="ignore")
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t), dates

for name in ["dojo_hpaan.html","dojo_pyay.html","dojo_taungoo.html","dojo_bagan.html","mawlamyine_dojo.html","dojo_monywa.html","dojo_pakokku.html","kyaikkami_dojo.html"]:
    t, dates = plain(name)
    print("\n====", name, dates[:3])
    i = t.find("How to Get")
    if i < 0:
        i = t.find("Getting There")
    print(t[i:i+1600] if i>=0 else t[2000:3200])
