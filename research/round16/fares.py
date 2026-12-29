#!/usr/bin/env python3
import json, re
from pathlib import Path
t = Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
m = re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", t, re.S)
data = json.loads(m.group(1))
want = ["မင်းလှ","အုတ်ဖို","ကြို့ပင်ကောက်","ဇီးကုန်း","နတ္တလင်း","သဲကုန်း","မြို့သစ်","ဝေါ","ပျဉ်းမနား","မြစ်သား","နတ်မောက်","တပ်ကုန်း","ပုဂံ"]
print("top", len(data))
for rid, sections in data.items():
    for sid, mat in sections.items():
        cols = mat.get("columns") or []
        rows = mat.get("rows") or mat.get("data") or []
        name = mat.get("route_name","")
        desc = mat.get("route_description","")
        hit = [c for c in cols if c in want]
        if not hit:
            continue
        print("---", rid, sid, name, "|", desc)
        print(" keys", list(mat.keys()))
        print(" cols", cols)
        if isinstance(rows, list) and rows:
            print(" row0", json.dumps(rows[0], ensure_ascii=False)[:400])
            print(" nrows", len(rows))
