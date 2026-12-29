#!/usr/bin/env python3
import json, time, urllib.request, urllib.parse, os
HERE=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(HERE,"sources/geo/nominatim_round6.json")
os.makedirs(os.path.dirname(OUT),exist_ok=True)
Q = {
 "myingyan":"Myingyan","kyaukse":"Kyaukse","mogok":"Mogok","singu":"Singu, Mandalay","madaya":"Madaya",
 "wundwin":"Wundwin","yamethin":"Yamethin","pyawbwe":"Pyawbwe","tada_u":"Tada-U",
 "minbu":"Minbu","salay":"Salay, Magway","chauk":"Chauk","yenangyaung":"Yenangyaung",
 "taungdwingyi":"Taungdwingyi","gangaw":"Gangaw","aunglan":"Aunglan","thayet":"Thayet",
 "kanbalu":"Kanbalu","ye_u":"Ye-U","mingin":"Mingin",
}
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for k,q in Q.items():
    if k in res and res[k].get("place") in ("town","city","village"): continue
    url="https://nominatim.openstreetmap.org/search?"+urllib.parse.urlencode({"q":q,"format":"jsonv2","limit":8,"countrycodes":"mm","addressdetails":0})
    req=urllib.request.Request(url,headers={"User-Agent":"myanmar-route-research/1.0 (route data research)"})
    try:
        data=json.load(urllib.request.urlopen(req,timeout=30))
    except Exception as e:
        print(k,"ERR",e); time.sleep(1.2); continue
    pick=None
    for d in data:
        if d.get("category")=="place" and d.get("type") in ("town","city"):
            pick=d;break
    if not pick:
        for d in data:
            if d.get("category")=="place": pick=d;break
    if not pick and data: pick=data[0]
    if pick:
        res[k]={"lat":float(pick["lat"]),"lng":float(pick["lon"]),"display":pick["display_name"],
                "osm":f'{pick["osm_type"]} {pick["osm_id"]}',"place":pick.get("type"),"query":q,
                "cands":[(d.get("type"),d["display_name"][:60]) for d in data[:5]]}
        print(k, pick.get("type"), pick["osm_type"], pick["osm_id"], pick["lat"], pick["lon"], pick["display_name"][:90])
    else:
        print(k,"NONE")
    time.sleep(1.2)
json.dump(res,open(OUT,"w"),ensure_ascii=False,indent=1)
