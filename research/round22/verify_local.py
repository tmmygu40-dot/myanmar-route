import json
from collections import Counter
from pathlib import Path
a=json.load(open("/tmp/routes-before22.json"))
b=json.load(open("/workspace/myanmar-route/data/routes.json"))
def tags(r):
 return any(isinstance(t,dict) and t.get("text_ja")=="2025年以降の情報が見つからない" for t in r.get("tips") or [])
for name,d in [("before",a),("after",b)]:
 opts=[o for r in d["routes"] for o in r["options"]]
 print(name,"places",len(d["places"]),"routes",len(d["routes"]),"options",len(opts),dict(Counter(o.get("verification_status") for o in opts)),"tagged",sum(tags(r) for r in d["routes"]),"confirmed routes",sum(any(o.get("verification_status")=="運行確認" for o in r["options"]) for r in d["routes"]))
A={(r["from"],r["to"]):r for r in a["routes"]}
B={(r["from"],r["to"]):r for r in b["routes"]}
print("same route keys",A.keys()==B.keys())
for k in A:
 if A[k]!=B.get(k):
  old={o["title"]:o for o in A[k]["options"]}
  existing=[o for o in B[k]["options"] if o in A[k]["options"]]
  added=[o for o in B[k]["options"] if o not in A[k]["options"]]
  print("changed",k,"tag",tags(A[k]),"->",tags(B[k]),"preserved",len(existing),"/",len(A[k]["options"]),"added:",[(o["title"],o.get("verification_status"),o.get("checked"),o.get("status")) for o in added])
print("other top-level changes",[k for k in set(a)|set(b) if k!="routes" and a.get(k)!=b.get(k)])
for r in b["routes"]:
 if (r["from"],r["to"])==("yangon","bagan"):
  print("bagan",[(o["title"],o.get("verification_status")) for o in r["options"]])
