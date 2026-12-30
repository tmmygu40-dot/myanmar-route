import re, json, urllib.request, html, concurrent.futures, datetime
from pathlib import Path
raw=Path("/workspace/myanmar-route-research23/hattori_F_2026-12-30.md").read_text()
urls=list(dict.fromkeys(re.findall(r'https://[^\s()]+',raw)))
urls += ["https://www.facebook.com/groups/236005362081413/permalink/1391240736557864/"]
urls=list(dict.fromkeys(urls))
out=Path("/workspace/myanmar-route-research23e/sources")
out.mkdir(parents=True,exist_ok=True)

def fetch(pair):
 i,u=pair
 try:
  req=urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"})
  with urllib.request.urlopen(req,timeout=20) as r:
   b=r.read(); status=r.status
 except urllib.error.HTTPError as e:
  b=e.read(); status=e.code
 except Exception as e:
  return i,u,str(e),""
 s=b.decode("utf-8","replace")
 (out/f"{i}.html").write_text(s)
 if "facebook.com" in u:
  meta=[html.unescape(m) for m in re.findall(r'<meta[^>]+(?:property|name)="(?:og:title|og:description|description)"[^>]*>',s)]
  times=set(re.findall(r'"(?:creation_time|publish_time|published_time)"\s*:\s*(\d+)',s))
  dates=[str(datetime.datetime.fromtimestamp(int(t))) for t in times]
  return i,u,status,"\n".join(meta[:4])+"\ndates:"+str(dates)
 t=re.sub(r'<(script|style)[\s\S]*?</\1>',' ',s,flags=re.I)
 t=html.unescape(re.sub(r'<[^>]+>',' ',t))
 return i,u,status,re.sub(r'\s+',' ',t)[:3500]

with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
 res=list(ex.map(fetch,enumerate(urls)))
(out/"index.json").write_text(json.dumps(res,ensure_ascii=False,indent=1))
for i,u,st,t in res:
 print("=====",i,st,u)
 print(t)
