import re, html, json
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text_of(raw):
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

raw=(base/"tastes_mandalay.html").read_text(errors="ignore")
t=text_of(raw)
print("tastes len", len(t))
dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,30}(20\d\d-\d\d-\d\d)", raw)
print("dates", dates[:8])
low=t.lower()
for k in ["mingun","amarapura","inwa","ferry","horse","boat","popa","monywa"]:
    i=low.find(k)
    print("\nKEY", k, i)
    if i>=0:
        print(t[max(0,i-80):i+320])

raw=(base/"twante_yt.html").read_text(errors="ignore")
i=raw.find("attributedDescription")
print("\nYT attributed", i)
if i<0:
    i=raw.find("shortDescription")
print(raw[i:i+1800] if i>=0 else "no desc")
