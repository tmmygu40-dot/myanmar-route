import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

for fn, keys in {
 "wv_Bagan.html": ["Popa", "Kalaw", "Pakokku", "Magway", "Inle"],
 "wv_Mandalay.html": ["Mingun", "Amarapura", "Inwa", "Monywa", "Pakokku"],
 "wv_Amarapura.html": ["Mandalay", "Inwa", "horse"],
 "wv_Kalaw.html": ["Hsipaw", "Shwenyaung", "Thazi"],
 "wv_Inle_Lake.html": ["Heho", "Kalaw", "Bagan"],
 "wv_Ngwe_Saung.html": ["Pathein"],
 "wv_Heho.html": ["Nyaung", "taxi"],
 "wv_Kyaiktiyo.html": ["Bago", "Hpa-An", "Mawlamyine"],
 "wv_Myeik.html": ["Dawei", "Kawthaung"],
 "wv_Hsipaw.html": ["Kalaw"],
 "wv_Twante.html": ["ferry", "Dala"],
}.items():
    t=text(fn)
    print("\n====", fn)
    ups=[]
    for m in re.finditer(r"\( updated [^)]+\)", t):
        if re.search(r"202[56]", m.group(0)):
            ups.append(t[max(0,m.start()-140):m.end()])
    print("recent updated tags", len(ups))
    for u in ups[:6]:
        print("  UPD", u)
    low=t.lower()
    shown=0
    last=-9999
    for k in keys:
        start=0
        while shown<3:
            i=low.find(k.lower(), start)
            if i<0: break
            start=i+len(k)
            if i-last<300: continue
            snippet=t[max(0,i-50):i+240]
            print(" ..", snippet)
            last=i
            shown+=1
