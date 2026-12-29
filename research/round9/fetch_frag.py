#!/usr/bin/env python3
import re, html, os, json, urllib.request, urllib.parse, time
OUT="/workspace/myanmar-route-research9/sources/mmbus"
os.makedirs(OUT, exist_ok=True)
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
pairs=[
 ("Yangon","Kyauk Gyi"),("Yangon","Kawkareik"),("Yangon","Hopong"),("Yangon","Pekon"),
 ("Yangon","Pinlaung"),("Yangon","Palaw"),("Yangon","Nyaung Lay Pin"),("Yangon","Taungoo"),
 ("Yangon","Thaton"),("Yangon","Kyaikto"),("Yangon","Mudon"),("Yangon","Thanbyuzayat"),
 ("Yangon","Ye"),("Yangon","Bilin"),("Yangon","Dawei"),("Yangon","Myeik"),
 ("Yangon","Kawthaung"),("Yangon","Bokpyin"),("Yangon","Hpa-An"),("Yangon","Myawaddy"),
 ("Yangon","Kalaw"),("Yangon","Pindaya"),("Yangon","Aungpan"),("Yangon","Nyaung Shwe(Inle)"),
 ("Yangon","Chaungzon"),("Yangon","Bilu Island"),("Yangon","Kyauktaga"),("Yangon","Pyay"),
 ("Yangon","Bago"),("Yangon","Tharrawaddy"),("Yangon","Letpadan"),
 ("Hpa-An","Kawkareik"),("Mawlamyine","Kawkareik"),("Mawlamyine","Mudon"),
 ("Dawei","Palaw"),("Myeik","Palaw"),("Taunggyi","Hopong"),("Taunggyi","Pinlaung"),
 ("Nyaung Shwe(Inle)","Pekon"),("Kalaw","Pinlaung"),("Yangon","Paung"),
 ("Yangon","Waw"),("Yangon","Gyobingauk"),("Yangon","Nattalin"),
 ("Yangon","Kyainseikgyi"),("Hpa-An","Kyainseikgyi"),
]
def textify(t):
  s=re.sub(r'<script.*?</script>|<style.*?</style>','',t,flags=re.S|re.I)
  s=html.unescape(re.sub(r'<[^>]+>','\n',s))
  return '\n'.join(l.strip() for l in s.splitlines() if l.strip())

for a,b in pairs:
  q=urllib.parse.urlencode({"sourceId":a,"destId":b,"date":"2026-12-30","numSeats":"1","isForeigner":"false","vehicleType":"express"})
  url="https://www.mmbusticket.com/main/tripResultsFragment?"+q
  safe=(a+"_"+b).replace(" ","_").replace("("," ").replace(")"," ").replace("/","-").strip()
  fn=os.path.join(OUT,"frag_"+safe+".txt")
  for attempt in range(3):
    try:
      resp=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA,"HX-Request":"true"}),timeout=35)
      body=resp.read().decode("utf-8","ignore")
      txt=textify(body)
      open(fn,"w").write(txt)
      flag="EMPTY" if len(txt)<80 else str(len(txt))
      print(resp.status, flag, a, "->", b)
      break
    except Exception as e:
      print("retry", a, b, e)
      time.sleep(3)
  time.sleep(0.8)
