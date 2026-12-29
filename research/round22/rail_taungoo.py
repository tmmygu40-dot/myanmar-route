import re, html
from pathlib import Path
raw=Path("/workspace/myanmar-route-research16/sources/mr_ygn-mdy_grid.html").read_text(errors="ignore")
t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
t=html.unescape(re.sub(r"<[^>]+>"," | ",t))
t=re.sub(r"\s+"," ",t)
print("updated", re.findall(r"Updated[^<]{0,40}|updated[^<]{0,40}|29\.12\.2026|29/12/2026", raw)[:6])
for k in ["Taungoo", "Meiktila", "Mandalay"]:
    print(k, t.lower().count(k.lower()))
i=t.find("Taungoo")
print(t[max(0,i-200):i+900])
