#!/usr/bin/env python3
import time, urllib.parse, urllib.request
from pathlib import Path
out = Path("/workspace/myanmar-route-research20/sources")
pairs = [
("Pathein","Ngwe Saung"),
("Pyay","Pathein"),
("Yangon","Kinpun"),
("Yangon","Kyaikto"),
("Bago","Kyaikto"),
("Hpa-An","Kyaikto"),
("Mawlamyine","Dawei"),
("Ye","Mawlamyine"),
("Yangon","Kyaikkami"),
("Bagan","Kalaw"),
("Nyaung-U","Kalaw"),
("Mandalay","Monywa"),
("Yangon","Nyaungdon"),
("Pathein","Ngathaingchaung"),
("Pathein","Thandwe"),
("Bago","Mawlamyine"),
("Bago","Hpa-An"),
("Bago","Nyaung Shwe"),
("Bago","Naypyitaw"),
("Ye","Dawei"),
("Dawei","Myeik"),
("Myeik","Kawthaung"),
("Dawei","Kawthaung"),
("Myeik","Bokpyin"),
("Thaton","Hpa-An"),
("Mawlamyine","Myawaddy"),
("Hpa-An","Dawei"),
("Magway","Bagan"),
("Magway","Nyaung-U"),
("Bagan","Nyaung Shwe"),
("Taunggyi","Bagan"),
("Mandalay","Tamu"),
("Mandalay","Kalay"),
("Yangon","Tamu"),
("Kalaw","Hsipaw"),
("Yangon","Myaungmya"),
("Pathein","Myaungmya"),
("Myanaung","Hinthada"),
("Mandalay","Shwebo"),
("Mandalay","Pakokku"),
("Bagan","Pakokku"),
("Mawlamyine","Thaton"),
("Mawlamyine","Kyaikto"),
("Mawlamyine","Bago"),
("Taungoo","Mandalay"),
("Taungoo","Meiktila"),
("Taungoo","Kalaw"),
("Mandalay","Kyaukse"),
("Kawkareik","Yangon"),
("Yangon","Kayan"),
("Magway","Taungdwingyi"),
]
skipped=[]
for src, dst in pairs:
    q = urllib.parse.urlencode({
        "sourceId": src, "destId": dst, "date": "2026-12-30",
        "numSeats": "1", "isForeigner": "false", "vehicleType": "express",
    })
    url = "https://www.mmbusticket.com/main/tripResultsFragment?" + q
    name = f"mmbus_{src}_{dst}.html".replace(" ", "_").replace("/", "_")
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0","HX-Request":"true"})
    try:
        with urllib.request.urlopen(req, timeout=25) as resp:
            body = resp.read()
            code = resp.status
    except Exception as e:
        code = getattr(e, "code", None)
        body = b""
        if code == 429:
            skipped.append(f"{src}->{dst}")
            print("429", src, dst)
            time.sleep(2)
            continue
        print("ERR", code, src, dst, type(e).__name__)
        time.sleep(1)
        continue
    (out/name).write_bytes(body)
    text = body.decode("utf-8", "ignore")
    kind = "trip"
    if b"No trip is available" in body or "No trip is available" in text:
        kind = "notrip"
    elif len(body) < 200:
        kind = "short"
    print(code, len(body), kind, src, "->", dst)
    time.sleep(1.2)
print("SKIPPED", skipped)
