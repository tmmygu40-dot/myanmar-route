#!/usr/bin/env python3
# Nominatim geocoding, <=1 req/sec, results cached in sources/geo/nominatim_cache.json
import json, time, urllib.parse, urllib.request, os, sys
CACHE="sources/geo/nominatim_cache.json"
os.makedirs("sources/geo",exist_ok=True)
cache=json.load(open(CACHE)) if os.path.exists(CACHE) else {}
UA="MyanmarRouteResearch/1.0 (research for a free travel guide; contact via github tmmygu40-dot)"
def q(query, extra=""):
    key=query+"|"+extra
    if key in cache: return cache[key]
    url="https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&limit=5&countrycodes=mm&q="+urllib.parse.quote(query)+extra
    req=urllib.request.Request(url,headers={"User-Agent":UA,"Accept-Language":"en"})
    try:
        with urllib.request.urlopen(req,timeout=30) as r: res=json.load(r)
    except Exception as e:
        print("ERR",query,e); return None
    cache[key]=res
    json.dump(cache,open(CACHE,"w"),ensure_ascii=False,indent=1)
    time.sleep(1.2)
    return res
queries=json.load(open(sys.argv[1]))
for item in queries:
    for qq in item["q"]:
        res=q(qq)
        print("==",item["id"],"|",qq)
        for x in (res or []):
            print("   ",x.get("lat"),x.get("lon"),"|",x.get("category"),x.get("type"),"|",x.get("display_name")[:110],"| osm",x.get("osm_type"),x.get("osm_id"))
