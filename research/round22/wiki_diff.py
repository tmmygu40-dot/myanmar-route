import json, urllib.parse, urllib.request, re, html

def api(params):
    url = "https://en.wikivoyage.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "myanmar-route-research/1.0"})
    return json.load(urllib.request.urlopen(req, timeout=30))

def revs(title, n=8):
    data = api({"action":"query","prop":"revisions","titles":title,"rvprop":"ids|timestamp|comment|user","rvlimit":str(n),"format":"json"})
    for pg in data["query"]["pages"].values():
        return pg.get("revisions") or []
    return []

for title in ["Kyaiktiyo", "Kawthaung", "Pathein", "Kalaw"]:
    print("\n====", title)
    for r in revs(title, 6):
        print(r["timestamp"], r.get("user"), r["revid"], (r.get("comment") or "")[:100])

# diff Kyaiktiyo get in edit 2026-04-08
rs = revs("Kyaiktiyo", 6)
target = [r for r in rs if r["timestamp"].startswith("2026-04-08")]
if target:
    rid = target[0]["revid"]
    parent = target[0].get("parentid")
    cmp = api({"action":"compare","fromrev": str(rid), "torelative":"prev", "format":"json", "prop":"diff"})
    diff = cmp.get("compare", {}).get("*", "")
    text = html.unescape(re.sub(r"<[^>]+>", " ", diff))
    text = re.sub(r"\s+", " ", text)
    print("\nDIFF Kyaiktiyo", text[:2500])
