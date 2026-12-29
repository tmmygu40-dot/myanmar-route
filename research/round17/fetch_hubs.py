#!/usr/bin/env python3
import time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research17/sources")
pairs = [
 ("Yangon","Monywa"),
 ("Yangon","Kale"),
 ("Yangon","Myitkyina"),
 ("Yangon","Pakokku"),
 ("Yangon","Magway"),
 ("Yangon","Pathein"),
 ("Yangon","Dawei"),
 ("Yangon","Myeik"),
 ("Yangon","Taunggyi"),
 ("Yangon","Keng Tung"),
 ("Yangon","Tachileik"),
 ("Yangon","Lashio"),
 ("Yangon","Pyay"),
 ("Yangon","Bago"),
 ("Yangon","Hpa-An"),
 ("Yangon","Mawlamyine"),
 ("Yangon","Bogale"),
 ("Yangon","Labutta"),
 ("Yangon","Pyapon"),
 ("Yangon","Maubin"),
 ("Mandalay","Lashio"),
 ("Mandalay","Myitkyina"),
 ("Mandalay","Monywa"),
 ("Mandalay","Kale"),
 ("Pathein","Yangon"),
 ("Mawlamyine","Yangon"),
 ("Yangon","Gangaw"),
 ("Yangon","Kalay"),
 ("Yangon","Shwebo"),
 ("Yangon","YeU"),
]
for src, dst in pairs:
    name = ("hub_" + src + "_" + dst).replace("/","_").replace(" ","_").replace("(","") .replace(")","") + ".html"
    path = out / name
    q = urllib.parse.urlencode({
        "sourceId": src, "destId": dst, "date": "2026-12-30",
        "numSeats": "1", "isForeigner": "false", "vehicleType": "express",
    })
    url = "https://www.mmbusticket.com/main/tripResultsFragment?" + q
    code=None; body=b""
    for attempt in range(4):
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","HX-Request":"true"})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                code=resp.status; body=resp.read()
        except Exception as e:
            code=getattr(e,"code",str(e)); body=b""
        if code == 429:
            time.sleep(12)
            continue
        break
    if body:
        path.write_bytes(body)
    text = body.decode("utf-8","ignore")
    if "No trip is available" in text:
        kind="none"
    elif "BAD_REQUEST" in text:
        kind="bad"
    elif len(body) > 1000:
        kind="trips"
    else:
        kind="other"
    print(src, dst, code, len(body), kind, flush=True)
    time.sleep(2.2)
