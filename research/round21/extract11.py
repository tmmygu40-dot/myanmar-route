import re, html, json
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

for fn in ["mawtin_mdn.html","mawtin_gnlm.html"]:
    t=text(fn)
    print("\n====", fn, len(t))
    for k in ["Pathein", "18:00", "6 pm", "6:00", "boat", "festival", "February", "March", "daily"]:
        i=t.lower().find(k.lower())
        if i>=0:
            print(k, ":", t[max(0,i-80):i+280])

for fn in ["famous_route.html","famous_list.html"]:
    t=text(fn)
    print("\n====", fn, len(t))
    for k in ["19:00", "07:00 PM", "20:00", "08:00 PM", "60,000", "70,000", "Aye", "Yangon"]:
        i=t.find(k)
        if i>=0:
            print(k, ":", t[max(0,i-90):i+200])

print("osm", (base/"osm_mawtin.json").read_text()[:200])
print("osm2", (base/"osm_mawtin2.json").read_text()[:200])
