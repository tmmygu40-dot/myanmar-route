import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
raw=(base/"shwebo_dojo.html").read_text(errors="ignore")
t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
t=html.unescape(re.sub(r"<[^>]+>"," ",t))
t=re.sub(r"\s+"," ",t)
dates=re.findall(r"(?:dateModified|datePublished|article:modified_time|article:published_time)[^0-9]{0,40}(20\d\d-\d\d-\d\d)", raw)
print("dates", dates[:4])
low=t.lower()
for k in ["bus", "mandalay", "monywa", "train", "ye-u", "kanbalu"]:
    i=low.find(k)
    print("\n", k, i)
    if i>=0:
        print(t[max(0,i-80):i+280])
