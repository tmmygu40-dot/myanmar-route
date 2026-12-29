import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("shwe_trip.html")
print("SHWE")
for k in ["04:00 PM", "06:00 PM", "Chan Mya", "Kywe", "50,000", "45,000"]:
    start=0
    n=0
    while n<2:
        i=t.find(k, start)
        if i<0: break
        print(k, ":", t[max(0,i-100):i+220])
        start=i+len(k)
        n+=1

t=text("famous_search.html")
print("\nFAMOUS SEARCH")
print(t[:1800])
