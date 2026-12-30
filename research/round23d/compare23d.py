import json
from collections import Counter
from pathlib import Path

a=json.loads(Path("/tmp/routes-before-23d.json").read_text())
b=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
assert len(a["routes"])==len(b["routes"])
changed=[]
for x,y in zip(a["routes"],b["routes"]):
 assert (x["from"],x["to"])==(y["from"],y["to"])
 assert [o.get("verification_status") for o in x["options"]]==[o.get("verification_status") for o in y["options"]]
 if x!=y:
  changed.append((x["from"],x["to"]))
print("changed",len(changed),changed)
print("other",[k for k in a if k!="routes" and a[k]!=b.get(k)])
def tags(d):
 return {(r["from"],r["to"]) for r in d["routes"] if any(t.get("text_ja","").startswith("2025年以降の情報が見つからない") for t in r.get("tips",[]))}
print("tags",len(tags(a)),len(tags(b)),"removed",sorted(tags(a)-tags(b)))
opts=[o for r in b["routes"] for o in r["options"]]
print(len(b["places"]),len(b["routes"]),len(opts),dict(Counter(o.get("verification_status") for o in opts)))
for r in b["routes"]:
 if (r["from"],r["to"])==("mawlamyine","myawaddy"):
  assert "100,000" not in json.dumps(r,ensure_ascii=False)
 print_new=None
 if (r["from"],r["to"]) in [("kyaiktiyo","mawlamyine"),("hpa_an","kyaiktiyo")]:
  print([t["text_ja"] for t in r["tips"]])
