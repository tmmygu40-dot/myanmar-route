import json,time,urllib.request,os
from pathlib import Path
from playwright.sync_api import sync_playwright

base=os.environ.get("LOCAL_BASE","https://tmmygu40-dot.github.io/myanmar-route/")
local=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())

def get(p):
 req=urllib.request.Request(base+p+"?v="+str(time.time()),headers={"Cache-Control":"no-cache"})
 return urllib.request.urlopen(req,timeout=30).read().decode()

for i in range(36):
 try:
  if "myanmar-route-v35" in get("sw.js") and json.loads(get("data/routes.json"))==local:
   break
 except Exception as e:
  print("retry",e,flush=True)
 time.sleep(5)
else:
 raise SystemExit("site not updated")
print("data and cache match",flush=True)

places={p["id"]:p["ja"] for p in local["places"]}
ids={p["id"] for p in json.loads(Path("/workspace/myanmar-route/data/research/round24/routes_new.json").read_text())["places"]}
danger={"thabaung","padaung","kyainseikgyi","hpapun","saw","myaing","khin_u","yinmabin","ngazun","wetlet"}
dated=danger|{"banmauk","yesagyo","thanatpin","yebyu","thayetchaung","kyunsu","mong_nai","langkho","kyethi"}
cases=[r for r in local["routes"] if r["to"] in ids]
cases.append(next(r for r in local["routes"] if (r["from"],r["to"])==("yangon","bagan")))

with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith("about:") else route.abort())
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.goto(base+"?v=35",wait_until="domcontentloaded")
 page.wait_for_function("!!(window.MR && window.MR.showPlace)",timeout=30000)
 for r in cases:
  a,b=r["from"],r["to"]
  page.select_option("#origin",a)
  page.evaluate("(id)=>window.MR.showPlace(id)",b)
  page.wait_for_function("(n)=>{const h=document.querySelector('#panelBody .place-title h2');return h && h.textContent===n}",arg=places[b],timeout=30000)
  assert page.locator("#origin").input_value()==a,(a,b)
  text=page.locator("#panelBody").text_content()
  for t in r.get("tips",[]):
   assert t["text_ja"] in text,(a,b,t["text_ja"])
  cards=page.locator("#panelBody .option").all_text_contents()
  if b in danger:
   assert any("危険地域" in c for c in cards),(a,b,"danger",cards)
   assert "出典日：" in text,(a,b)
  if b=="yesagyo":
   assert any("運休" in c for c in cards),(a,b,cards)
  if b in ids and b not in danger and b!="yesagyo":
   assert not any("危険地域" in c for c in cards),(a,b,"unexpected danger")
  if b in ids:
   tag="2025年以降の情報が見つからない" in text
   assert tag==(b not in dated),(a,b,"tag",tag)
  for o in r["options"]:
   assert any(o["title"] in c for c in cards),(a,b,o["title"])
   for p in o.get("agent_phones",[]):
    assert p["phone"] in text,(a,b,p["phone"])
  if (a,b)==("yangon","bagan"):
   assert any("列車" in c and "運行確認" in c for c in cards)
  buttons=page.locator("#panelBody .route-report")
  assert buttons.count()==2,(a,b,buttons.count())
  for j in range(2):
   buttons.nth(j).evaluate("(el)=>el.click()")
   page.wait_for_selector("#reportDialog[open]")
   val=page.locator("#reportText").input_value()
   assert f"{places[a]} → {places[b]}" in val,(a,b,val)
   assert page.locator("#reportMail").get_attribute("href").startswith("mailto:info@nekopoke.jp")
   page.locator("#reportDialog form button").click()
  print("OK",a,b,flush=True)
 print("page errors",errors)
 assert not errors
 browser.close()
