import re, json
from pathlib import Path
raw=Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
m=re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", raw, re.S)
print("found", bool(m), "len", len(raw))
if not m:
    i=raw.find("MR_FARE_MATRICES")
    print(raw[i:i+200])
else:
    data=json.loads(m.group(1))
    print(type(data), list(data)[:12] if isinstance(data, dict) else len(data))
