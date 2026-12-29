import re,html
from pathlib import Path
base=Path("/workspace/myanmar-route-research23/sources")
for name in ["mandalarminn.html","elite.html","famous.html","shwe.html","jj.html","dojo_ngwe.html","rail_list.html"]:
 raw=(base/name).read_text(errors="ignore")
 opts=re.findall(r"<option\b([^>]*)>(.*?)</option>",raw,flags=re.I|re.S)
 labels=[]
 for attrs,lab in opts:
  lab=html.unescape(re.sub("<[^>]+>","",lab)).strip()
  m=re.search(r'value="([^"]*)"',attrs)
  val=m.group(1) if m else ""
  if lab and (val,lab) not in labels: labels.append((val,lab))
 print("\n====",name,"options",len(labels))
 print("; ".join(((v+"=") if v else "")+l for v,l in labels[:90]))
 links=sorted(set(re.findall(r'href="([^"]+)"',raw)))
 interesting=[l for l in links if any(k in l.lower() for k in ["bus","route","ticket","book","schedule"])]
 print("links",len(links),"interesting",len(interesting))
 for l in interesting[:30]: print(" ",l[:200])
