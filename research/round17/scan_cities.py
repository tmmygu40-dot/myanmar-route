#!/usr/bin/env python3
import time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research17/sources")
dests = [
"Banmauk","Danai","Demoso","Gwa","Hseni","Hsihseng","Kamma","Kale","Kyainseikgyi","Kyun Hla",
"Mabein","MinBya","Mogaung","Mong Hsu","Mong Ton","Mong Yang","Mongmit","Mongyawng","Myaing",
"Namhkan","Ngape","Pale","Pauk","Pauktaw","Ponnagyun","Shwe Ku","Sinbaungwe","Tabayin",
"Tanintharyi","Thabeikkyin","Tigyaing","Tilin","Yin Mar Bin","Ywangan","Budalin","Hlegu",
"Paung","Kyauk Gyi","Palauk","Mong Khat","Namhkok","Mong Pawn","Pinlon","Kho Lam","Kar Li",
"Tarlay","Monghpyak","Kunhing","Mongping","Mongyai","Yedashe","Swar","Myo Hla","Kaytumadi",
"Zeyawaddy","Nyaung Chay Htauk","Pyuntasa","Hpayargyi","Inn Ta Kaw","Kume","Myitnge",
"Saku","Sin Hpyu Kyun","Seikphyu","Yesagyo","Mindon","Malun","Migyaungye","Satthwa",
"Ngathayauk","Popa","Kyunchaung","Letpanhla","Tabayin","Wetpoat","Ayetharyar","Naungtayar",
"Moebyel","Pekon","Pinlaung","Hopong","Loikaw","Demoso"
]
seen=set()
for dst in dests:
    if dst in seen:
        continue
    seen.add(dst)
    name = "scan_" + dst.replace(" ","_").replace("/","_") + ".html"
    path = out / name
    if path.exists() and path.stat().st_size > 0:
        text = path.read_text(errors="ignore")
        kind = "none" if "No trip is available" in text else ("bad" if "BAD_REQUEST" in text else ("trips" if path.stat().st_size>1000 else "other"))
        print(dst, "cached", path.stat().st_size, kind, flush=True)
        continue
    q = urllib.parse.urlencode({"sourceId":"Yangon","destId":dst,"date":"2026-12-30","numSeats":"1","isForeigner":"false","vehicleType":"express"})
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
            time.sleep(16)
            continue
        break
    if body:
        path.write_bytes(body)
    text=body.decode("utf-8","ignore")
    kind = "none" if "No trip is available" in text else ("bad" if "BAD_REQUEST" in text else ("trips" if len(body)>1000 else "other"))
    print(dst, code, len(body), kind, flush=True)
    time.sleep(2.4)
