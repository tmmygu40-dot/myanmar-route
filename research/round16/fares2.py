#!/usr/bin/env python3
import json, re
from pathlib import Path
t = Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
m = re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", t, re.S)
data = json.loads(m.group(1))
want = ["မင်းလှ","အုတ်ဖို","ကြို့ပင်ကောက်","ဇီးကုန်း","နတ္တလင်း","သဲကုန်း","မြို့သစ်","ဝေါ","ပျဉ်းမနား","မြစ်သား","နတ်မောက်","တပ်ကုန်း","ပုဂံ"]
for rid, sections in data.items():
    for sid, mat in sections.items():
        cols = mat.get("columns") or []
        desc = mat.get("route_description","")
        if "ရန်ကုန် -" not in desc and not desc.startswith("အမှတ်") :
            pass
        rows = mat.get("rows") or []
        yangon_rows = [r for r in rows if r.get("from_station") == "ရန်ကုန်"]
        if not yangon_rows:
            continue
        if not any(c in want for c in cols):
            continue
        print("===", desc)
        for r in yangon_rows:
            vals = []
            for c, cell in zip(cols, r.get("cells") or []):
                if c in want:
                    vals.append(f"{c}:{cell.get('display')}")
            print(" ", r.get("class_name"), r.get("class_code"), " | ".join(vals))
