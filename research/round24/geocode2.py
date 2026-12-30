import json,time,urllib.parse,urllib.request
qs=[
("kyainseikgyi","Kyainseikgyi"),
("kyainseikgyi","Kya In Seik Kyi"),
("kyainseikgyi","ကြာအင်းဆိပ်ကြီး"),
("thayetchaung","Thayetchaung town"),
("thayetchaung","သရက်ချောင်း"),
("thabeikkyin","Thabeikkyin town"),
("thabeikkyin","သပိတ်ကျင်း"),
("mottama","Martaban"),
]
for pid,name in qs:
 q=urllib.parse.urlencode({"q":name,"format":"jsonv2","limit":6,"countrycodes":"mm"})
 req=urllib.request.Request("https://nominatim.openstreetmap.org/search?"+q,headers={"User-Agent":"myanmar-route-research/1.0 (town coordinate check)"})
 try:
  with urllib.request.urlopen(req,timeout=30) as r: data=json.loads(r.read())
 except Exception as e: data=[]
 print("===",pid,name)
 for x in data:
  print(x.get("osm_type"),x.get("osm_id"),x.get("category"),x.get("type"),x.get("lat"),x.get("lon"),"|",x.get("display_name"))
 time.sleep(1.1)
