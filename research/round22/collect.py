import json, re, html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")

def plain(name):
 raw=(base/name).read_text(errors="ignore")
 meta={}
 for k in ["dateModified","datePublished"]:
   meta[k]=list(dict.fromkeys(re.findall(r'"'+k+r'"\s*:\s*"([^"]+)"',raw)))[:3]
 t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
 t=html.unescape(re.sub(r"<[^>]+>"," ",t))
 return re.sub(r"\s+"," ",t),meta

queries={
"trip_thazi.html":[("5 AM",1200)],
"indo_bagan_inle.html":[("Bagan to Inle Lake by Bus",500),("hours",250)],
"mawlamyine_dojo.html":[("Regular express and private coaches",500)],
"dojo_monywa.html":[("Bus / Express coach",800)],
"dojo_pakokku.html":[("Bus: Regular buses",700)],
"dojo_kalaymyo.html":[("By Train & Bus Train",600)],
"dojo_amarapura.html":[("How to Get to Amarapura",1400)],
}
for n,qs in queries.items():
 t,m=plain(n)
 print("\n=====",n,m)
 for k,l in qs:
  i=t.find(k)
  print("--",k, t[max(0,i-100):i+l] if i>=0 else "NOT FOUND")

d=json.load(open("/workspace/myanmar-route/data/routes.json"))
want=[("taunggyi","bagan"),("hinthada","pathein"),("thazi","kalaw"),("bagan","nyaung_shwe"),("mawlamyine","dawei"),("yangon","kyaikkami"),("mandalay","monywa"),("mandalay","pakokku"),("mandalay","kalay"),("mandalay","amarapura"),("bagan","pakokku"),("taungoo","mandalay")]
places={p["id"]:p for p in d["places"]}
print("\n===== routes")
for r in d["routes"]:
 if (r["from"],r["to"]) in want:
  ps=[places.get(r["from"],{}),places.get(r["to"],{})]
  names=[p.get("name") or p.get("name_ja") or p.get("ja") for p in ps]
  print(r["from"],r["to"],"both",r.get("both"),names,[(o["title"],o.get("verification_status"),o["steps"][0].get("from"),o["steps"][-1].get("to")) for o in r["options"]])
