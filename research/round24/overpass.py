import json,urllib.parse,urllib.request
q='''[out:json][timeout:60];
(
 nwr["place"~"city|town"]["name:en"~"Thabeikkyin|Thabeik Kyin",i];
 nwr["place"~"city|town"]["name"~"သပိတ်ကျင်း"];
);
out center tags;'''
req=urllib.request.Request("https://overpass-api.de/api/interpreter",data=urllib.parse.urlencode({"data":q}).encode(),headers={"User-Agent":"myanmar-route-research/1.0"})
with urllib.request.urlopen(req,timeout=90) as r:
 d=json.loads(r.read())
for e in d["elements"]:
 lat=e.get("lat",e.get("center",{}).get("lat")); lon=e.get("lon",e.get("center",{}).get("lon"))
 print(e["type"],e["id"],lat,lon,e.get("tags",{}).get("place"),e.get("tags",{}).get("name"),e.get("tags",{}).get("name:en"))
