#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request
from pathlib import Path
qs = {
 "Zalun": "ဇလွန်",
 "Danubyu": "ဓနုဖြူ",
 "Natogyi": "နွားထိုးကြီး",
 "Myinmu": "မြင်းမူ",
 "MinhlaBago": "မင်းလှ သာယာဝတီ",
 "Gyobingauk": "ကြို့ပင်ကောက်",
 "HtantabinBago": "ထန်းတပင် တောင်ငူ",
}
out={}
for k,q in qs.items():
    url="https://nominatim.openstreetmap.org/search?"+urllib.parse.urlencode({"q":q,"format":"jsonv2","limit":8,"countrycodes":"mm"})
    req=urllib.request.Request(url, headers={"User-Agent":"myanmar-route-research/16"})
    try:
        data=json.loads(urllib.request.urlopen(req, timeout=40).read().decode())
    except Exception as e:
        data={"error":str(e)}
    out[k]=data
    time.sleep(1.1)
Path("/workspace/myanmar-route-research16/sources/nominatim2.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for k,data in out.items():
    print("==", k)
    if isinstance(data, dict):
        print(data); continue
    for it in data:
        print(" ", it.get("osm_type"), it.get("osm_id"), it.get("type"), it.get("lat"), it.get("lon"), "|", it.get("display_name","")[:120])
