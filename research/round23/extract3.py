import re,html
from pathlib import Path
base=Path("/workspace/myanmar-route-research23/sources")
for p in sorted((base/"mmbus").glob("*.html")):
 raw=p.read_text(errors="ignore")
 if p.stat().st_size<500:
  msg=re.sub(r"\s+"," ",re.sub("<[^>]+>"," ",raw)).strip()
  if "No trip" not in msg:
   print(p.name,p.stat().st_size,msg[:160])
 else:
  t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
  t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
  print("\nBIG",p.name,p.stat().st_size)
  print(t[:1600])
print("small summary done")
for name in ["mm_ye_dawei.html","mm_myeik_bok.html","mm_dawei_kaw.html"]:
 raw=(base/name).read_text(errors="ignore")
 t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
 t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
 print("\n==",name)
 print(t[:900])
