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
    print("\n==", obj["trains"][0]["label"])
    print("cols", len(cols), cols)
    for row in obj["rows"]:
        if row.get("from_station")=="တောင်ငူ":
            cells=[c.get("display") for c in row["cells"]]
            print(row.get("class_name"), len(cells), cells)
