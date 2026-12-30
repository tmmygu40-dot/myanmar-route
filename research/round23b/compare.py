import json
from collections import Counter
a=json.load(open("/tmp/routes-before-E.json"))
b=json.load(open("/workspace/myanmar-route/data/routes.json"))
for n,d in [("before",a),("after",b)]:
 o=[o for r in d["routes"] for o in r["options"]]
 print(n,len(d["places"]),len(d["routes"]),len(o),dict(Counter(x.get("verification_status") for x in o)),
 "tagged",sum(any(t.get("text_ja","").startswith("2025年以降の情報が見つからない") for t in r.get("tips") or []) for r in d["routes"]))
A={(r["from"],r["to"]):r for r in a["routes"]}
for r in b["routes"]:
 k=(r["from"],r["to"])
 if r!=A[k]:
  old=A[k]
  print(k,"old options preserved",all(o in r["options"] for o in old["options"]),
   "added",[(o["title"],o["verification_status"],o["status"],o["checked"]) for o in r["options"] if o not in old["options"]],
   "old tips retained",all(t in (r.get("tips") or []) or any(x.get("text_ja","").startswith(t.get("text_ja","")) for x in r.get("tips") or []) for t in old.get("tips") or []))
for r in b["routes"]:
 if (r["from"],r["to"])==("yangon","bagan"):
  print("bagan",[(o["title"],o["verification_status"]) for o in r["options"]])
print("top changes",[k for k in set(a)|set(b) if k!="routes" and a.get(k)!=b.get(k)])
