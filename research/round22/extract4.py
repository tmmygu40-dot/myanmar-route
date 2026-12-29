import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("jj_home.html")
i=t.find("Ngwe")
print("JJ ngwe", t[max(0,i-300):i+400])
print("--- routes ---")
for m in re.finditer(r"Ngwe Saung|Chaung Tha|Monywa|Pathein|Dawei", t):
    print(t[max(0,m.start()-50):m.start()+70])
