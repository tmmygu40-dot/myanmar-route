import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

for fn in ["jj_home.html","shwe_home.html"]:
    t=text(fn)
    print("\n====", fn)
    for k in ["Monywa","Kalaw","Pathein","Dawei","Pakokku","Shwebo","Bagan","Taungoo","Mawlamyine","Hpa-An","Kalay","Tamu","Nyaung"]:
        i=t.find(k)
        if i>=0:
            print(k, ":", t[max(0,i-40):i+80])
