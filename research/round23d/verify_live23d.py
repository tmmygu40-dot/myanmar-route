import json, time, urllib.request, sys, os
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0,"/workspace/myanmar-route/data/research/round23d")
import apply_round23d as m

base="https://tmmygu40-dot.github.io/myanmar-route/"
local=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
before=json.loads(Path("/tmp/routes-before-23d.json").read_text())
def get(p):
 req=urllib.request.Request(base+p+"?v="+str(time.time()),headers={"Cache-Control":"no-cache"})
 return urllib.request.urlopen(req,timeout=30).read().decode()

if os.environ.get("LOCAL_BASE"):
 base=os.environ["LOCAL_BASE"]
for i in range(36):
 if "myanmar-route-v32" in get("sw.js") and json.loads(get("data/routes.json"))==local:
  break
 time.sleep(5)
else:
 raise SystemExit("site not updated")
print("data and cache match",flush=True)
places={p["id"]:p["ja"] for p in local["places"]}
cases=[(x,y) for x,y in zip(before["routes"],local["routes"]) if x!=y]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith("about:") else route.abort())
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 for old,r in cases:
  a,b=r["from"],r["to"]
  page.goto("about:blank")
  page.goto(base+"?v=32#"+a+"/"+b,wait_until="domcontentloaded")
  page.wait_for_selector("#panelBody .route-report",timeout=30000)
  text=page.locator("#panelBody").text_content()
  hrefs=page.locator("#panelBody a").evaluate_all("(els)=>els.map(e=>e.href)")
  for t in r.get("tips",[]):
   assert t["text_ja"] in text,(a,b,t["text_ja"])
   u=(t.get("source") or {}).get("url")
   if u: assert u in hrefs,(a,b,u)
  for oi,o in enumerate(r["options"]):
   if o!=old["options"][oi]:
    assert o["title"] in text,(a,b,o["title"])
    for n in o["notes"]:
     assert n in text,(a,b,n)
    for s in o["sources"]:
     if s.get("url"): assert s["url"] in hrefs,(a,b,s["url"])
  if (a,b) in m.REMOVE:
   assert m.TAG not in text,(a,b,"tag remains")
  else:
   assert m.TAG in text,(a,b,"tag missing")
  if (a,b)==("mawlamyine","myawaddy"):
   assert "100,000" not in text
   assert "ミヤワディ〜パアン" in text or "ミャワディ〜パアン" in text
  if (a,b)==("mandalay","tada_u"):
   assert "要確認" in text
  buttons=page.locator("#panelBody .route-report")
  assert buttons.count()==2,(a,b,buttons.count())
  for j in range(2):
   buttons.nth(j).evaluate("(el)=>el.click()")
   page.wait_for_selector("#reportDialog[open]")
   val=page.locator("#reportText").input_value()
   assert places[a] in val and places[b] in val,(a,b,val)
   assert page.locator("#reportMail").get_attribute("href").startswith("mailto:info@nekopoke.jp")
   page.locator("#reportDialog form button").click()
  print("OK",a,b,flush=True)
 print("page errors",errors)
 assert not errors
 browser.close()
