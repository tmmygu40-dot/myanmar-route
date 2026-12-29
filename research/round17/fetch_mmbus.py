#!/usr/bin/env python3
import time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research17/sources")
pairs = [
 ("Yangon","Kyonpyaw"),
 ("Yangon","Kyaikmaraw"),
 ("Yangon","Kangyidaunt"),
 ("Yangon","Thabaung"),
 ("Yangon","Monyo"),
 ("Pathein","Kyonpyaw"),
 ("Hinthada","Kyonpyaw"),
 ("Mawlamyine","Kyaikmaraw"),
 ("Yangon","Kunhing"),
 ("Yangon","Mongping"),
 ("Yangon","Mongyai"),
 ("Yangon","Hseni"),
 ("Yangon","Namhkan"),
 ("Yangon","Mong Khat"),
 ("Yangon","Monghpyak"),
 ("Yangon","Mong Pawn"),
 ("Yangon","Pinlon"),
 ("Yangon","Hopong"),
 ("Mandalay","Budalin"),
 ("Mandalay","Yin Mar Bin"),
 ("Mandalay","Kale"),
 ("Mandalay","Thabeikkyin"),
 ("Monywa","Budalin"),
 ("Monywa","Yin Mar Bin"),
 ("Yangon","Sinbaungwe"),
 ("Magway","Sinbaungwe"),
 ("Yangon","Ngape"),
 ("Yangon","Kamma"),
 ("Yangon","Mindon"),
 ("Yangon","Tanintharyi"),
 ("Dawei","Tanintharyi"),
 ("Myeik","Tanintharyi"),
 ("Yangon","Gwa"),
 ("Yangon","Kyainseikgyi"),
 ("Yangon","Hlegu"),
 ("Yangon","Padaung"),
 ("Pyay","Padaung"),
 ("Yangon","Hsihseng"),
 ("Taunggyi","Hsihseng"),
 ("Yangon","Ywangan"),
 ("Yangon","Nganzun"),
]
for src, dst in pairs:
    name = "mmbus_" + src + "_" + dst
    name = name.replace("/","_").replace(" ","_").replace("(","").replace(")","") + ".html"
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
            time.sleep(10)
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
    time.sleep(2.0)
