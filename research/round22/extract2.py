import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("trip_thazi.html")
i=t.find("I took the local train")
print("THAZI", t[i:i+1400])
print("---dates---")
raw=(base/"trip_thazi.html").read_text(errors="ignore")
for m in re.finditer(r"datePublished[^,]{0,40}|dateModified[^,]{0,40}|Posted", raw):
    print(raw[m.start():m.start()+80].replace("\n"," "))
    break

t=text("indo_bagan_inle.html")
i=t.find("Traveling from Bagan to Inle Lake by bus")
print("\nINLE", t[i:i+1600])

t=text("rail_list.html")
print("\nRAIL", t[:2500])

t=text("ngwe_howto.html")
print("\nNGWE", t[:1500])
