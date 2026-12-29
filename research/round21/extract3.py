import re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research21/sources")

def text(fn):
    raw=(base/fn).read_text(errors="ignore")
    t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw, flags=re.I)
    t=html.unescape(re.sub(r"<[^>]+>"," ",t))
    return re.sub(r"\s+"," ",t)

t=text("aung_arrivals.html")
print(t[:7000])
print("\n---- DVB ----")
print(text("dvb_pathein.html")[:2500])
print("\n---- SHWE ----")
print(text("shwe_mdy_ygn.html")[:1500])
print((base/"shwe_mdy_ygn.html").read_text(errors="ignore")[:500])
print("\n---- YT ----")
print((base/"twante_yt.html").read_text(errors="ignore")[:200])
print("\n---- GNLM search ----")
print(text("gnlm_aung.html")[:800])
