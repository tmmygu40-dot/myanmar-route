#!/usr/bin/env python3
import json, urllib.parse, urllib.request, time
from pathlib import Path
qs=['Mongping','Monghpayak','Mong Hpayak','Budalin','Kangyidaunt','Lemyethna','Yekyi','Myaung','Hlegu','Yinmabin','Monyo','Kawa','Thanatpin','Nganzun','Thabeikkyin','Sinbaungwe','Htantabin','Pandaung','Tanintharyi','Kyunsu','Ywangan','Hsihseng','Thabaung','Tabayin','Kale','Kyethi','Salingyi','Thayetchaung','Mong Pawn']
out={}
for q in qs:
    url='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode({'q':q+' Myanmar','format':'jsonv2','limit':5,'countrycodes':'mm'})
    req=urllib.request.Request(url, headers={'User-Agent':'myanmar-route-research/17'})
    try:
        data=json.loads(urllib.request.urlopen(req, timeout=30).read().decode())
    except Exception as e:
        data={'error':str(e)}
    out[q]=data
    time.sleep(1.05)
Path('/workspace/myanmar-route-research17/sources/nominatim.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
for q,data in out.items():
    print('==', q)
    if isinstance(data, dict):
        print(data); continue
    for it in data:
        print(' ', it.get('osm_type'), it.get('osm_id'), it.get('type'), it.get('lat'), it.get('lon'), '|', (it.get('display_name') or '')[:110])
