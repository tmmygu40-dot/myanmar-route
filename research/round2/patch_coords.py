import json
s=open('build_research.py').read()
marker='json.dump(out,open("routes_new.json","w")'
assert marker in s
if 'coords_overrides.json' not in s:
    hook='''# --- T-2: 緯度経度の補完（coords_overrides.json、出典つき）---
import os as _os
if _os.path.exists("coords_overrides.json"):
    _co=json.load(open("coords_overrides.json"))
    for _p in places:
        _c=_co["places"].get(_p["id"])
        if _c and _p.get("lat") is None:
            _p["lat"],_p["lng"],_p["coord_source"]=_c
    for _s in stops:
        _c=_co["stops"].get(_s["id"])
        if _c and _s.get("lat") is None:
            _s["lat"],_s["lng"],_s["coord_source"]=_c
        elif _s.get("lat") is None:
            _s["coord_source"]="未取得："+_co["not_found"].get(_s["id"],"")
'''
    s=s.replace(marker, hook+marker,1)
    open('build_research.py','w').write(s)
print("patched")
