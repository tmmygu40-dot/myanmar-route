import json, urllib.parse, urllib.request
pages = ["Ngwe_Saung", "Pathein", "Kyaiktiyo", "Hpa-an", "Pyay", "Ye", "Mawlamyine", "Dawei", "Kalaw", "Thazi", "Bagan", "Nyaung_Shwe", "Shwebo", "Mandalay", "Taungoo", "Monywa", "Pakokku", "Katha", "Myawaddy", "Dawei", "Kawthaung", "Bokpyin", "Myaungmya", "Hinthada"]
for p in pages:
    url = "https://en.wikivoyage.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "prop": "revisions", "titles": p, "rvprop": "timestamp|comment", "rvlimit": "3", "format": "json"
    })
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "myanmar-route-research/1.0"})
        data = json.load(urllib.request.urlopen(req, timeout=25))
        pagesd = data["query"]["pages"]
        for pg in pagesd.values():
            revs = pg.get("revisions") or []
            print(p, " | ".join(r["timestamp"] + " " + (r.get("comment") or "")[:80] for r in revs))
    except Exception as e:
        print(p, "ERR", e)
