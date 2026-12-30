import subprocess,time
from pathlib import Path
from urllib.parse import quote
out=Path("/workspace/myanmar-route-research24/sources/mmbus")
out.mkdir(parents=True,exist_ok=True)
pairs=[
("Pathein","Thabaung"),
("Yangon","Thabaung"),
("Pyay","Padaung"),
("Yangon","Padaung"),
("Bago","Kawa"),
("Yangon","Kawa"),
("Bago","Thanatpin"),
("Yangon","Thanatpin"),
("Taungoo","Zigon(Htantabin)"),
("Yangon","Zigon(Htantabin)"),
("Mawlamyine","Moke Ta Ma"),
("Yangon","Moke Ta Ma"),
("Mawlamyine","Kyaikmaraw"),
("Yangon","Kyaikmaraw"),
("Hpa-An","Kyainseikgyi"),
("Mawlamyine","Kyainseikgyi"),
("Yangon","Kyainseikgyi"),
("Hpa-An","Hlaingbwe"),
("Yangon","Hlaingbwe"),
("Hpa-An","Hpapun"),
("Yangon","Hpapun"),
("Myeik","Tanintharyi"),
("Dawei","Tanintharyi"),
("Yangon","Tanintharyi"),
("Dawei","Yebyu"),
("Yangon","Yebyu"),
("Dawei","Thayetchaung"),
("Yangon","Thayetchaung"),
("Myeik","Kyunsu"),
("Yangon","Kyunsu"),
("Magway","Saw"),
("Yangon","Saw"),
("Pakokku","Myaing"),
("Yangon","Myaing"),
("Pakokku","Yesagyo"),
("Yangon","Yesagyo"),
("Shwebo","Khin-U"),
("Mandalay","Khin-U"),
("Yangon","Khin-U"),
("Shwebo","Wetlet"),
("Mandalay","Wetlet"),
("Monywa","Mawlaik"),
("Yangon","Mawlaik"),
("Monywa","Yin Mar Bin"),
("Mandalay","Yin Mar Bin"),
("Yangon","Yin Mar Bin"),
("Katha","Banmauk"),
("Mandalay","Banmauk"),
("Yangon","Banmauk"),
("Mandalay","Thabeikkyin"),
("Yangon","Thabeikkyin"),
("Mandalay","Patheingyi"),
("Yangon","Patheingyi"),
("Mandalay","Ngazun"),
("Mandalay","Nganzun"),
("Yangon","Ngazun"),
("Taunggyi","Mong Nai"),
("Yangon","Mong Nai"),
("Taunggyi","Langkho"),
("Yangon","Langkho"),
("Taunggyi","Laihka"),
("Yangon","Laihka"),
("Taunggyi","Hsihseng"),
("Yangon","Hsihseng"),
("Taunggyi","Kyethi"),
("Loilem","Kyethi"),
("Yangon","Kyethi"),
]
ua="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
limited=0
for src,dst in pairs:
 name=(src+"_"+dst).replace("/","_").replace(" ","_").replace("(","").replace(")","")
 dest=out/(name+".html")
 if dest.exists() and dest.stat().st_size>0:
  text=dest.read_text(errors="ignore")
  kind="none" if "No trip is available" in text else ("bad" if "BAD_REQUEST" in text else ("trips" if len(text)>1500 else "other"))
  print(src,"->",dst,"cached",kind,flush=True)
  continue
 url=("https://www.mmbusticket.com/main/tripResultsFragment?sourceId="+quote(src)
      +"&destId="+quote(dst)+"&date=2026-12-31&numSeats=1&isForeigner=false&vehicleType=express")
 p=subprocess.run(["curl","-sL","-A",ua,"-H","HX-Request: true","--max-time","25","-o",str(dest),"-w","%{http_code} %{size_download}",url],capture_output=True,text=True)
 code=p.stdout.strip()
 text=dest.read_text(errors="ignore") if dest.exists() else ""
 kind="none" if "No trip is available" in text else ("bad" if "BAD_REQUEST" in text else ("trips" if len(text)>1500 else "other"))
 print(src,"->",dst,code,kind,flush=True)
 if code.startswith("429"):
  limited+=1
  if limited>=2:
   print("STOP repeated 429"); break
  time.sleep(25)
 else:
  limited=0
  time.sleep(3.2)
