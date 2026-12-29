import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def plain(name):
    raw=(base/name).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

for name in ["dojo_dawei.html","dojo_kalaw.html","dojo_pakokku.html","dojo_monywa.html","dojo_katha.html","dojo_hpaan.html","dojo_pyay.html","dojo_taungoo.html","dojo_bagan.html","mawlamyine_dojo.html"]:
    t=plain(name)
    print("\n====", name)
    for m in re.finditer(r"(By Bus|By Train|Getting there|Getting There|By Road|By Boat|By Air|How to get)", t):
        print(t[m.start():m.start()+700])
        print("---")
