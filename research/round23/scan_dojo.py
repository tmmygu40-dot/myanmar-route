import re,html
from pathlib import Path
base=Path("/workspace/myanmar-route-research22/sources")
pairs={
"pathein":["ngwe","pyay","ngathaing","thandwe","myaungmya","kyaunggon","hinthada"],
"pyay":["pathein","shwedaung"],
"hpaan":["kyaiktiyo","bago","thaton","dawei","mawlamyine"],
"ye":["mawlamyine","dawei"],
"bagan":["kalaw","magway"],
"thanlyin":["kyauktan","thongwa"],
"ngathaingchaung":["thandwe"],
"thandwe":["pathein","ngathaing"],
"bago":["hpa","nyaung","inle"],
"dawei":["ye","kawthaung","hpa"],
"kawthaung":["dawei","myeik"],
"myeik":["bokpyin","dawei"],
"thaton":["hpa"],
"myawaddy":["mawlamyine"],
"mawlamyine":["myawaddy","kyaiktiyo","ye"],
"kyaiktiyo":["hpa","mawlamyine"],
"magwe":["bagan","popa","taungdwingyi"],
"popa":["magway","mandalay","kyaukpadaung"],
"kyaukpadaung":["popa"],
"tamu":["mandalay","yangon"],
"kalaymyo":["tamu","mandalay"],
"katha":["naba","bhamo"],
"bhamo":["katha"],
"hsipaw":["kalaw"],
"shwenyaung":["thazi"],
"nyaungdon":["yangon"],
"taungoo":["meiktila","kalaw"],
"meiktila":["taungoo"],
"shwebo":["mandalay","ye","kanbalu"],
"myaungmya":["pathein","wakema","yangon"],
"wakema":["myaungmya"],
"myanaung":["hinthada"],
"hinthada":["myanaung","pathein"],
"mawlamyinegyun":["yangon"],
"myingyan":["thazi"],
"madaya":["mandalay"],
"singu":["mandalay"],
"taungdwingyi":["magway"],
"ye-u":["monywa","shwebo"],
"kanbalu":["shwebo"],
"mingin":["monywa"],
"monywa":["ye","mingin"],
"salay":["chauk"],
"chauk":["salay"],
"kawkareik":["yangon"],
"kawhmu":["yangon"],
"kungyangon":["yangon"],
"thongwa":["thanlyin"],
"kayan":["yangon"],
"shwedaung":["pyay"],
"kyaunggon":["pathein"],
"ngwe":["pathein"],
}
for town,keys in pairs.items():
 p=base/f"dojo_{town}.html"
 if not p.exists():
  print("missing",town); continue
 raw=p.read_text(errors="ignore")
 if p.stat().st_size<2000 or "404" in raw[:400]:
  print("small",town,p.stat().st_size); continue
 dates=re.findall(r'"dateModified"\s*:\s*"([^"]+)"',raw)[:1]
 t=re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>"," ",raw,flags=re.I)
 t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",t)))
 i=t.find("How to Get")
 sec=t[i:i+2200] if i>=0 else ""
 hits=[]
 low=sec.lower()
 for k in keys:
  j=low.find(k)
  if j>=0:
   hits.append(k+": "+sec[max(0,j-90):j+220])
 print("\n==",town,dates,"get",i>=0)
 for h in hits: print(" ",h)
 if not hits and sec:
  print("  section:",sec[:280])
