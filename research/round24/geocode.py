import json,time,urllib.parse,urllib.request
from pathlib import Path

towns=[
("thabaung","Thabaung","Ayeyarwady"),
("padaung","Padaung","Bago"),
("kawa","Kawa","Bago"),
("thanatpin","Thanatpin","Bago"),
("htantabin_bago","Htantabin","Bago"),
("mottama","Mottama","Mon"),
("kyaikmaraw","Kyaikmaraw","Mon"),
("kyainseikgyi","Kyain Seikgyi","Kayin"),
("hlaingbwe","Hlaingbwe","Kayin"),
("hpapun","Hpapun","Kayin"),
("tanintharyi_town","Tanintharyi","Tanintharyi"),
("yebyu","Yebyu","Tanintharyi"),
("thayetchaung","Thayetchaung","Tanintharyi"),
("kyunsu","Kyunsu","Tanintharyi"),
("saw","Saw","Magway"),
("myaing","Myaing","Magway"),
("yesagyo","Yesagyo","Magway"),
("khin_u","Khin-U","Sagaing"),
("wetlet","Wetlet","Sagaing"),
("mawlaik","Mawlaik","Sagaing"),
("yinmabin","Yinmabin","Sagaing"),
("banmauk","Banmauk","Sagaing"),
("thabeikkyin","Thabeikkyin","Mandalay"),
("patheingyi","Patheingyi","Mandalay"),
("ngazun","Ngazun","Mandalay"),
("mong_nai","Mong Nai","Shan"),
("langkho","Langkho","Shan"),
("laihka","Laihka","Shan"),
("hsihseng","Hsihseng","Shan"),
("kyethi","Kyethi","Shan"),
]
out={}
for pid,name,region in towns:
 q=urllib.parse.urlencode({"q":f"{name}, {region}, Myanmar","format":"jsonv2","addressdetails":1,"limit":5,"countrycodes":"mm"})
 req=urllib.request.Request("https://nominatim.openstreetmap.org/search?"+q,headers={"User-Agent":"myanmar-route-research/1.0 (town coordinate check)"})
 try:
  with urllib.request.urlopen(req,timeout=30) as r:
   data=json.loads(r.read())
 except Exception as e:
  data={"error":str(e)}
 out[pid]=data
 time.sleep(1.1)
 print("===",pid,name)
 if isinstance(data,dict):
  print(data)
 else:
  for x in data:
   print(x.get("osm_type"),x.get("osm_id"),x.get("category"),x.get("type"),x.get("lat"),x.get("lon"),"|",x.get("display_name"))
Path("/workspace/myanmar-route-research24/geocode.json").write_text(json.dumps(out,ensure_ascii=False,indent=1))
