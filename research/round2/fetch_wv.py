import json, sys, urllib.request, urllib.parse, os, time
titles = sys.argv[1:]
out = "sources/wv"
for t in titles:
    fn = os.path.join(out, t.replace(" ", "_").replace("/", "_") + ".txt")
    if os.path.exists(fn) and os.path.getsize(fn) > 200:
        continue
    url = "https://en.wikivoyage.org/w/api.php?" + urllib.parse.urlencode({"action":"query","prop":"extracts|coordinates|revisions","explaintext":1,"format":"json","redirects":1,"rvprop":"timestamp","titles":t})
    try:
        req = urllib.request.Request(url, headers={"User-Agent":"myanmar-route-research/1.0 (research)"})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        pages = d["query"]["pages"]
        for pid, p in pages.items():
            if "missing" in p:
                print("MISSING", t); continue
            txt = p.get("extract", "")
            co = p.get("coordinates", [{}])
            rev = p.get("revisions", [{}])[0].get("timestamp", "")
            hdr = f"TITLE: {p['title']}\nURL: https://en.wikivoyage.org/wiki/{urllib.parse.quote(p['title'].replace(' ','_'))}\nCOORDS: {co[0].get('lat')},{co[0].get('lon')}\nLASTREV: {rev}\nFETCHED: 2026-12-29\n\n"
            open(fn, "w").write(hdr + txt)
            print("OK", t, len(txt), co[0].get('lat'), co[0].get('lon'), rev)
    except Exception as e:
        print("ERR", t, e)
    time.sleep(0.3)
