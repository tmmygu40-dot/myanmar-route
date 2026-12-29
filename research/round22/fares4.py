import re, json
from pathlib import Path
raw=Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
data=json.loads(re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", raw, re.S).group(1))

found=[]
def walk(obj):
    if isinstance(obj, dict):
        cols=obj.get("columns")
        if isinstance(cols, list) and "တောင်ငူ" in cols and "မန္တလေး" in cols:
            found.append(obj)
        for v in obj.values():
            walk(v)
    elif isinstance(obj, list):
        for v in obj:
            walk(v)
walk(data)
print("found", len(found))
obj=found[0]
print(list(obj))
for k,v in obj.items():
    if k not in ("columns","station_ids"):
        s=json.dumps(v, ensure_ascii=False)
        print(k, type(v).__name__, s[:300])
