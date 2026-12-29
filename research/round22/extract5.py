import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

def dates(fn):
    raw=(base/fn).read_text(errors="ignore")
    return re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)[:4]

for fn, keys in {
 "boots_bagan.html": ["Inle", "Kalaw", "Pakokku", "Magway", "Popa", "Nyaung Shwe"],
 "pathein_dojo.html": ["Ngwe", "Myaungmya", "bus", "Hinthada", "ferry"],
 "mawlamyine_dojo.html": ["Dawei", "Ye", "Kyaikkami", "Myawaddy", "bus"],
 "indo_bagan_inle.html": ["daily", "hour", "USD", "kyat", "night"],
}.items():
    print("\n====", fn, dates(fn))
    t=text(fn)
    low=t.lower()
    shown=0
    last=-9999
    for k in keys:
        start=0
        while shown<4:
            i=low.find(k.lower(), start)
            if i<0: break
            start=i+len(k)
            if i-last<180: continue
            print(" ..", t[max(0,i-60):i+240])
            last=i
            shown+=1
