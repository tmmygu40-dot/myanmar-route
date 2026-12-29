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
    ds=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
    ds += re.findall(r"Published\s+(\d{1,2}\s+\w+\s+20\d\d)", text(fn))
    return ds[:6]

for fn, keys in {
 "fromto_monywa.html": ["Rail", "bus", "Monywa", "2026", "train"],
 "dvb_bagan.html": ["Popa", "Chauk", "kidnap", "road"],
 "amarapura_setu.html": ["Mandalay", "bus", "taxi", "pickup"],
 "coastal.html": ["Dawei", "Myeik", "Kawthaung", "vessel", "Published"],
 "idc_kyaik.html": ["Bago", "Hpa", "Mawlamyine", "bus"],
 "gnlm_pilgrim.html": ["bus", "truck", "Kinpun", "Bago", "December"],
 "kupi_heho.html": ["Nyaung", "taxi", "kyat", "MMK"],
 "thanlyin_dojo.html": ["ferry", "bus", "bridge"],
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
            if i-last<220: continue
            print(" ..", t[max(0,i-60):i+240])
            last=i
            shown+=1
