#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request
from pathlib import Path
towns = [
 "Zalun","Danubyu","Ingapu","Oktwin","Lewe","Tatkon","Sintgaing","Mahlaing","Natogyi","Taungtha",
 "Natmauk","Pwintbyu","Ayadaw","Chaung-U","Myinmu","Lawksawk","Nansang","Paukkaung","Loilem",
 "Minhla","Okpho","Gyobingauk","Zigon","Nattalin","Thegon","Myothit","Waw","Pyinmana","Myittha",
 "Htantabin","Kyonpyaw","Chaungzon","Kyaikmaraw","Monyo","Pandaung","Budalin","Hlegu","Yinmabin",
 "Kawa","Thanatpin","Thabaung","Kangyidaunt","Tanintharyi","Ywangan","Hsi Hseng"
]
out = {}
for town in towns:
    q = urllib.parse.urlencode({"q": town + ", Myanmar", "format": "jsonv2", "limit": 6, "addressdetails": 1})
    url = "https://nominatim.openstreetmap.org/search?" + q
    req = urllib.request.Request(url, headers={"User-Agent": "myanmar-route-research/16 (contact: research)"})
    try:
        with urllib.request.urlopen(req, timeout=40) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        data = {"error": str(e)}
    out[town] = data
    time.sleep(1.1)
Path("/workspace/myanmar-route-research16/sources/nominatim.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for town, data in out.items():
    print("==", town)
    if isinstance(data, dict):
        print(" ERR", data)
        continue
    for it in data:
        print(" ", it.get("osm_type"), it.get("osm_id"), it.get("category"), it.get("type"), it.get("lat"), it.get("lon"), "|", it.get("display_name","")[:110])
