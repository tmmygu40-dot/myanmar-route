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
for obj in found:
    cols=obj["columns"]
    ti=cols.index("တောင်ငူ")
    mi=cols.index("မန္တလေး")
    print("\n", obj["route_description"], "taungoo", ti, "mdy", mi)
    for row in obj["rows"]:
        if row.get("from_station")=="တောင်ငူ":
            cells=row.get("cells") or []
            # cells align with columns? maybe columns after from?
            val=cells[mi]["display"] if mi < len(cells) else None
            print(row.get("class_name"), "cells", len(cells), "to mdy", val)
            if mi-1 < len(cells) and mi>0:
                print("  alt", cells[mi-1].get("display"))
