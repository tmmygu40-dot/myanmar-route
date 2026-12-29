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
    ds=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    ds += re.findall(r"Published\s+(\d{1,2}\s+\w+\s+20\d\d)", text(fn))
    return ds[:5]

for fn, keys in {
 "eleven_pathein_rail.html": ["Pathein", "Hinthada", "reopen", "train", "Published"],
 "trip_thazi.html": ["Thazi", "Kalaw", "train", "2026", "kyat"],
 "indo_bagan_inle.html": ["Bagan", "Nyaung", "bus", "depart", "kyat", "2026"],
 "ngwe_howto.html": ["Pathein", "bus", "pickup", "Yangon"],
 "kyaikkami_dojo.html": ["bus", "Yangon", "Mawlamyine", "ferry"],
 "eleven_beach.html": ["Ngwe", "Pathein", "bus", "Chaung"],
 "rail_list.html": ["section", "Thazi", "Kalaw", "Hinthada"],
}.items():
    p=base/fn
    if not p.exists():
        print("missing", fn); continue
    print("\n====", fn, dates(fn), p.stat().st_size)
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
            if i-last<200: continue
            print(" ..", t[max(0,i-70):i+260])
            last=i
            shown+=1
