import re,html
from pathlib import Path
base=Path("/workspace/myanmar-route-research23/sources")
def plain(name):
 raw=(base/name).read_text(errors="ignore")
 t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
 t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
 return raw,t
for name in ["mm_routes.html","elite_today.html","famous_mdy_monywa.html","shwe_bago_hpaan.html","boots_bagan.html"]:
 raw,t=plain(name)
 print("\n====",name,len(raw))
 print(t[:1800])
