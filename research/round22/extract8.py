import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def text(name):
    raw=(base/name).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t), raw

for name, keys in [
    ("wiki_kyaiktiyo.html", ["Hpa-An", "Hpa-an", "bus", "2025", "2026"]),
    ("wiki_ngwe.html", ["Pathein", "bus", "2025", "2026"]),
    ("fromto_ye.html", ["bus", "2025", "2026", "train", "Updated", "updated"]),
]:
    t, raw = text(name)
    print("\n====", name, "len", len(t))
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time)[^0-9]{0,30}(20\d\d-\d\d-\d\d)", raw)
    print("dates", dates[:4])
    low=t.lower()
    for k in keys:
        start=0
        hits=0
        while hits<2:
            i=low.find(k.lower(), start)
            if i<0: break
            print("--", k, i, t[max(0,i-90):i+260])
            start=i+len(k)
            hits+=1
