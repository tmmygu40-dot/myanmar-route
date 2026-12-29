import re, json
from pathlib import Path
raw=Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
data=json.loads(re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", raw, re.S).group(1))

def walk(obj, path=""):
    if isinstance(obj, dict):
        cols=obj.get("columns")
        if isinstance(cols, list) and "တောင်ငူ" in cols and "မန္တလေး" in cols:
            print("ROUTE", obj.get("route_name"), obj.get("route_description"))
            trains=obj.get("trains") or []
            print(" trains", len(trains), "keys", list(trains[0]) if trains else None)
            if trains:
                print(json.dumps(trains[0], ensure_ascii=False)[:1500])
        for k,v in obj.items():
            walk(v, path+"/"+str(k))
    elif isinstance(obj, list):
        for i,v in enumerate(obj[:30]):
            walk(v, path+f"[{i}]")

walk(data)
