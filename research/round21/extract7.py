import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

def dates(fn):
    raw=(base/fn).read_text(errors="ignore")
    return re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)[:6]

for fn, keys in {
 "ngwe_myanmar.html": ["Pathein", "bus", "pickup", "Yangon"],
 "thanlyin_dojo.html": ["bus", "ferry", "Yangon", "taxi"],
 "kyaik_myanmar.html": ["Bago", "Hpa", "Mawlamyine", "Kinpun", "truck", "bus"],
 "gnlm_aung2.html": ["Aungmingala", "Aung Mingalar", "bus lines", "Dagon", "215", "March"],
 "boots_bagan.html": ["Popa", "Pakokku", "Kalaw", "Magway", "Inle"],
 "pakokku_tyb.html": ["Bagan", "ferry", "boat", "bus"],
 "kyaiktiyo_tyb.html": ["Bago", "Hpa", "Mawlamyine", "Kinpun"],
}.items():
    print("\n====", fn, "dates", dates(fn))
    t=text(fn)
    low=t.lower()
    shown=0
    last=-9999
    for k in keys:
        start=0
        while shown<5:
            i=low.find(k.lower(), start)
            if i<0: break
            start=i+len(k)
            if i-last<240: continue
            print(" ..", t[max(0,i-70):i+260])
            last=i
            shown+=1
