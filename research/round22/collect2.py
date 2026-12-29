import json,re,html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
def plain(name):
 raw=(base/name).read_text(errors="ignore")
 t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
 return re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
for n,ks in {
"trip_thazi.html":["cash"],
"dojo_kalaymyo.html":["Fares vary by operator"],
"dojo_amarapura.html":["from Mandalay station a taxi","How to Get Around Amarapura"],
"indo_bagan_inle.html":["around a dozen buses"]
}.items():
 t=plain(n)
 for k in ks:
  i=t.find(k)
  print("\n==",n,k,t[max(0,i-200):i+750] if i>=0 else "NOT FOUND")

r=json.load(open("/workspace/myanmar-route/data/research/round21/routes_new.json"))
print("\nmeta",r["meta"])
print(open("/workspace/myanmar-route/data/research/round21/build_round21.py").read().split("data =")[0][-200:])
