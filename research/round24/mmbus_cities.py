import re,urllib.request
from pathlib import Path
url="https://www.mmbusticket.com/"
req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
try:
 with urllib.request.urlopen(req,timeout=30) as r:
  s=r.read().decode("utf-8","replace"); code=r.status
except Exception as e:
 s=""; code=str(e)
Path("/workspace/myanmar-route-research24/mmbus_home.html").write_text(s)
print(code,len(s))
opts=re.findall(r'<option[^>]*value="([^"]*)"[^>]*>([^<]*)</option>',s)
print("options",len(opts))
names=sorted(set(v or t for v,t in opts))
print(", ".join(names[:400]))
