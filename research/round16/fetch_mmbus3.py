#!/usr/bin/env python3
import time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research16/sources")
dests = ["Chaungzon","Zigon(Htantabin)","Kyonpyaw","Thabaung","Kangyidaunt","Kyaikmaraw","Shwe Ku","Tabayin","Tigyaing","Tilin","Monyo","Kamma","Loilem","Budalin","Hlegu"]
for dst in dests:
    name = "mmbus_Yangon_" + dst.replace("/","_").replace(" ","_").replace("(","").replace(")","") + ".html"
    path = out / name
    if path.exists() and path.stat().st_size > 0:
        text = path.read_text(errors="ignore")
        print(dst, "cached", path.stat().st_size, "none" if "No trip is available" in text else "trips")
        continue
    q = urllib.parse.urlencode({"sourceId":"Yangon","destId":dst,"date":"2026-12-30","numSeats":"1","isForeigner":"false","vehicleType":"express"})
    url = "https://www.mmbusticket.com/main/tripResultsFragment?" + q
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
    print(dst, code, len(body), "none" if "No trip is available" in text else "trips")
    time.sleep(1.0)
