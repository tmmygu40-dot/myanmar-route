import re, json
from pathlib import Path
raw=Path("/workspace/myanmar-route-research15/sources/mr_fares.html").read_text(errors="ignore")
m=re.search(r"window\.MR_FARE_MATRICES\s*=\s*(\{.*?\});", raw, re.S)
data=json.loads(m.group(1))
# inspect one
k=next(iter(data))
v=data[k]
print("key", k, type(v))
if isinstance(v, dict):
    print(list(v)[:10])
    print(json.dumps(v, ensure_ascii=False)[:600])
elif isinstance(v, list):
    print(json.dumps(v[:2], ensure_ascii=False)[:800])

# search taungoo and mandalay
blob=json.dumps(data, ensure_ascii=False)
print("taungoo", blob.count("တောင်ငူ"), "mandalay", blob.count("မန္တလေး"))
