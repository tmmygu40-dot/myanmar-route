import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("aung_arrivals.html")
i=t.find("Getting there")
print(t[i:i+3500])
print("\nYBS", "YBS" in t, "200" in t)
for kw in ["YBS", "15,000", "20,000", "taxi", "36"]:
    j=t.find(kw)
    print(kw, j, t[max(0,j-80):j+180] if j>=0 else "")

raw=(base/"twante_yt.html").read_text(errors="ignore")
for pat in ["uploadDate", "publishDate", "400", "Twante", "5,000"]:
    print("yt", pat, raw.find(pat))
m=re.search(r'"uploadDate":"([^"]+)"', raw)
print("upload", m.group(1) if m else None)
m=re.search(r'"title":"([^"]{0,200})"', raw)
print("title", m.group(1) if m else None)
# captions?
print("captionTracks", "captionTracks" in raw)
