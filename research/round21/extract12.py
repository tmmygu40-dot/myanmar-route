import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("mawtin_gnlm.html")
i=t.find("K12,000")
print("GNLM fare context:", t[max(0,i-500):i+400])
print("\nMDN:")
t=text("mawtin_mdn.html")
i=t.find("Normally")
print(t[i:i+900])

t=text("famous_list.html")
print("\nFAMOUS LIST trips")
i=t.find("Yangon - Taunggyi")
print(t[i:i+1600])
