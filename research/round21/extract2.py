import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

def show(fn, keys, n=4, width=280):
    p=base/fn
    if not p.exists():
        print("missing", fn); return
    t=text(fn)
    print("\n====", fn, "len", len(t))
    dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,20}(20\d\d-\d\d-\d\d)", p.read_text(errors="ignore"))
    print("meta dates", dates[:6])
    low=t.lower()
    shown=0
    last=-9999
    for k in keys:
        start=0
        while shown<n:
            i=low.find(k.lower(), start)
            if i<0: break
            start=i+len(k)
            if i-last<220: continue
            print(" ..", t[max(0,i-70):i+width])
            last=i
            shown+=1

show("aung_arrivals.html", ["Aung Mingalar", "YBS", "taxi", "215", "Mandalay", "kyat"], 8)
show("dvb_pathein.html", ["25,000", "၁၂", "၂၅", "ဒဂုံ", "ပုသိမ်", "March", "2026"], 8)
show("shwe_mdy_ygn.html", ["Kywe", "16:00", "50,000", "terminal", "Chanmya"], 6)
show("eleven_kalaw.html", ["Kalaw", "Shwenyaung", "February", "Published"], 5)
show("kyaiktiyo_tyb.html", ["Kinpun", "Bago", "Hpa-An", "Mawlamyine", "truck", "2026"], 8)
show("twante_yt.html", ["400", "Twante", "kyat", "uploadDate", "2026"], 6)
