#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research16/sources")
dests = ["Oak Pho","Padaung","Paukkhaung","Yin Mar Bin","Namsang","Gwa","Kyainseikgyi","Loilem","Kamma","Tilin","Chaungzon","Zigon(Htantabin)","Gyobingauk","Nattalin","Zigon","Thegon","Waw","Hlegu","Sinbaungwe","Myothit","Ngape","Budalin","Myittha","Pyinmana","Monyo","Kyonpyaw","Thabaung","Kangyidaunt","Kyaikmaraw","Tanintharyi","Ywangan","Hsihseng","Shwe Ku","Tabayin","Tigyaing"]
# Pyinmana may not be a city. skip if absent
summary=[]
for dst in dests:
    q = urllib.parse.urlencode({"sourceId":"Yangon","destId":dst,"date":"2026-12-30","numSeats":"1","isForeigner":"false","vehicleType":"express"})
    url = "https://www.mmbusticket.com/main/tripResultsFragment?" + q
    name = "mmbus_Yangon_" + dst.replace("/","_").replace(" ","_").replace("(","").replace(")","")
    path = out / (name + ".html")
    code=None; body=b""
    for attempt in range(3):
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","HX-Request":"true"})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                code=resp.status; body=resp.read()
        except Exception as e:
            code=getattr(e,"code",str(e)); body=b""
        if code==429:
            time.sleep(8); continue
        break
    path.write_bytes(body)
    text=body.decode("utf-8","ignore")
    none = "No trip is available" in text
    summary.append((dst, code, len(body), "none" if none else "trips"))
    time.sleep(1.1)
for s in summary:
    print(*s)
