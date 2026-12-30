import json
from collections import Counter
from pathlib import Path
a=json.loads(Path("/tmp/routes-before-23e.json").read_text())
b=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
changes=[]
for x,y in zip(a["routes"],b["routes"]):
 assert (x["from"],x["to"])==(y["from"],y["to"])
 for i,o in enumerate(x["options"]):
  n=y["options"][i]
  if o.get("verification_status")!=n.get("verification_status"):
   print("status",x["from"],x["to"],o["title"],o.get("verification_status"),"->",n.get("verification_status"))
  if o.get("verification_status")=="運休/危険":
   assert n.get("verification_status")=="運休/危険"
 for o in y["options"][len(x["options"]):]:
  print("new",x["from"],x["to"],o["title"],o["verification_status"])
 if x!=y: changes.append([x["from"],x["to"]])

def tags(d):
 return { (r["from"],r["to"]) for r in d["routes"] if any(t.get("text_ja","").startswith("2025年以降の情報が見つからない") for t in r.get("tips",[]))}
opts=[o for r in b["routes"] for o in r["options"]]
print("changed",len(changes))
print("other",[k for k in set(a)|set(b) if k!="routes" and a.get(k)!=b.get(k)])
print("tags",len(tags(a)),len(tags(b)),sorted(tags(a)-tags(b)))
print("totals",len(b["places"]),len(b["routes"]),len(opts),dict(Counter(o.get("verification_status") for o in opts)))
print("confirmed routes",sum(any(o.get("verification_status")=="運行確認" for o in r["options"]) for r in b["routes"]))
phones={}
for r in b["routes"]:
 for p in r.get("operator_phones") or []:
  if p.get("label","").endswith("切符売り場") or "切符売り場（この路線" in p.get("label",""):
   if p.get("checked")=="2026-12-30":
    phones[(p["operator"],p["phone"])]=phones.get((p["operator"],p["phone"]),0)+1
print("phone numbers",Counter(k[0] for k in phones))
s=json.dumps(b,ensure_ascii=False)
assert "09-776676620" not in s and "09-251005010" not in s
