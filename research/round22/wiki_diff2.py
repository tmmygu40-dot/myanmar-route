import json, urllib.parse, urllib.request, re, html

def api(params):
    url = "https://en.wikivoyage.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "myanmar-route-research/1.0"})
    return json.load(urllib.request.urlopen(req, timeout=30))

def show(title, rev, label):
    cmp = api({"action":"compare","fromrev": str(rev), "torelative":"prev", "format":"json", "prop":"diff"})
    diff = cmp.get("compare", {}).get("*", "")
    # keep added text
    added = re.findall(r'<ins[^>]*>([\s\S]*?)</ins>', diff)
    deleted = re.findall(r'<del[^>]*>([\s\S]*?)</del>', diff)
    def clean(xs):
        t = " ".join(xs)
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
        return re.sub(r"\s+", " ", t)
    print("\n====", label, title, rev)
    print("ADDED:", clean(added)[:1800])
    print("DELETED:", clean(deleted)[:800])

show("Kawthaung", 5278562, "2026-05-18")
show("Pathein", 5069228, "2025-05-29 bus")
