#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research16/sources")
pairs = [
 ("Yangon","Hinthada"),
 ("Yangon","Zalun"),
 ("Yangon","Danubyu"),
 ("Yangon","Ingapu"),
 ("Yangon","Waw"),
 ("Yangon","Oktwin"),
 ("Yangon","Gyobingauk"),
 ("Yangon","Nattalin"),
 ("Yangon","Zigon"),
 ("Yangon","Thegon"),
 ("Yangon","Hlegu"),
 ("Yangon","Lewe"),
 ("Yangon","Tatkon"),
 ("Yangon","Myittha"),
 ("Yangon","Sintgaing"),
 ("Yangon","Mahlaing"),
 ("Yangon","Natogyi"),
 ("Yangon","Taungtha"),
 ("Yangon","Thabeikkyin"),
 ("Yangon","Natmauk"),
 ("Yangon","Pwintbyu"),
 ("Yangon","Sinbaungwe"),
 ("Yangon","Myothit"),
 ("Yangon","Ngape"),
 ("Yangon","Ayadaw"),
 ("Yangon","Budalin"),
 ("Yangon","ChaungU"),
 ("Yangon","Myinmu"),
 ("Yangon","Ywangan"),
 ("Yangon","Hsihseng"),
 ("Yangon","Lawksawk"),
 ("Yangon","Tanintharyi"),
 ("Yangon","Mogaung"),
 ("Yangon","Kale"),
 ("Mandalay","Myittha"),
 ("Mandalay","Natogyi"),
 ("Mandalay","Taungtha"),
 ("Mandalay","Thabeikkyin"),
 ("Mandalay","Ayadaw"),
 ("Mandalay","Budalin"),
 ("Mandalay","Myinmu"),
 ("Pyay","Gyobingauk"),
 ("Pathein","Hinthada"),
]
summary = []
for src, dst in pairs:
    q = urllib.parse.urlencode({
        "sourceId": src, "destId": dst, "date": "2026-12-30",
        "numSeats": "1", "isForeigner": "false", "vehicleType": "express",
    })
    url = "https://www.mmbusticket.com/main/tripResultsFragment?" + q
    name = f"mmbus_{src}_{dst}".replace("/", "_").replace(" ", "_")
    path = out / (name + ".html")
    code = None
    body = b""
    for attempt in range(3):
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","HX-Request":"true"})
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                code = resp.status
                body = resp.read()
        except Exception as e:
            code = getattr(e, "code", str(e))
            body = b""
        if code == 429:
            time.sleep(8)
            continue
        break
    path.write_bytes(body)
    text = body.decode("utf-8", "ignore")
    summary.append({"src": src, "dst": dst, "code": code, "bytes": len(body), "file": path.name, "snippet": " ".join(text.split())[:180]})
    time.sleep(1.2)
Path("/workspace/myanmar-route-research16/mmbus_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1))
print("done", len(summary))
for s in summary:
    print(s["src"], s["dst"], s["code"], s["bytes"], s["snippet"][:120])
