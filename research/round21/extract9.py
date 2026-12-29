import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

raw=(base/"dvb_pathein.html").read_text(errors="ignore")
t=text("dvb_pathein.html")
print("DVB hlaing", "လှိုင်သာယာ" in t, "dagon", "ဒဂုံ" in t)
i=t.find("လှိုင်သာယာ")
print(t[max(0,i-200):i+250] if i>=0 else "no hlaing")

for fn in ["shwe_trip.html","famous_search.html"]:
    t=text(fn)
    print("\n====", fn, len(t))
    for k in ["Kywe", "16:00", "50,000", "Chanmya", "Taunggyi", "19:00", "60,000", "Aye", "terminal", "No trip", "Something went"]:
        i=t.find(k)
        if i>=0:
            print(k, ":", t[max(0,i-80):i+180])
