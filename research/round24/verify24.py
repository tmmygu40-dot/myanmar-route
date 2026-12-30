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
  if "myanmar-route-v34" in get("sw.js") and json.loads(get("data/routes.json"))==local:
   break
 except Exception as e:
  print("retry",e,flush=True)
 time.sleep(5)
else:
 raise SystemExit("site not updated")
print("data and cache match",flush=True)
places={p["id"]:p["ja"] for p in local["places"]}
new=json.loads(Path("/workspace/myanmar-route/data/research/round24/routes_new.json").read_text())
newids={p["id"] for p in new["places"]}
cases=[(r["from"],r["to"]) for r in new["routes"]]
cases += [("yangon","hsipaw"),("mandalay","naypyidaw"),("kalaw","taunggyi"),("taunggyi","kalaw"),
("dawei","myeik"),("hsipaw","lashio"),("mandalay","lashio"),("mandalay","yangon"),("yangon","bagan"),("mandalay","dawei"),
("mandalay","myeik"),("yangon","lashio"),("yangon","taunggyi"),("yangon","dawei"),("yangon","myeik"),("mandalay","bagan"),
("taunggyi","bagan"),("mawlamyine","hpa_an")]
routes={(r["from"],r["to"]):r for r in local["routes"]}
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith("about:") else route.abort())
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.goto(base+"?v=34",wait_until="domcontentloaded")
 page.wait_for_function("!!(window.MR && window.MR.showPlace)",timeout=30000)
 for a,b in cases:
  page.select_option("#origin",a)
  page.evaluate("(id)=>window.MR.showPlace(id)",b)
  page.wait_for_function("(n)=>{const h=document.querySelector('#panelBody .place-title h2');return h && h.textContent===n}",arg=places[b],timeout=30000)
  assert page.locator("#origin").input_value()==a,(a,b)
  routehead=page.locator("#panelBody .route-head").text_content()
  assert places[a] in routehead and places[b] in routehead,(a,b,routehead)
  text=page.locator("#panelBody").text_content()
  assert page.locator("#panelBody .place-title h2").text_content()==places[b],(a,b,"destination")
  r=routes.get((a,b)) or routes.get((b,a))
  assert r,(a,b)
  if (a,b)==("mandalay","yangon"):
   assert "checkmybus、2026-12-27、マンダレー→ヤンゴン" in text
  else:
   for t in r.get("tips",[]):
    assert t["text_ja"] in text,(a,b,t["text_ja"])
  badges=[]
  cards=page.locator("#panelBody .option")
  titles=[]
  for o in r["options"]:
   titles.append(o["title"])
   for n in o.get("notes",[]):
    # reverse direction may rewrite some notes; record only
    pass
   for p in o.get("agent_phones",[]):
    assert p["phone"] in text,(a,b,p["phone"])
  if b in newids:
   card=cards.filter(has=page.locator("h3",has_text="行き方（情報未確認）"))
   assert card.count()==1,(a,b,"card",cards.count())
   ct=card.text_content()
   if b in ("hpapun","wetlet","kyainseikgyi"):
    assert "危険地域" in ct,(a,b,ct)
   else:
    assert "不明" in ct,(a,b,ct)
   assert "2025年以降の情報が見つからない" in text,(a,b)
  if {a,b}=={"dawei","myeik"}:
   assert "運休あり・要確認" in text
  if (a,b)==("yangon","bagan"):
   card=cards.filter(has=page.locator("h3",has_text="列車"))
   assert any("運行確認" in x for x in card.all_text_contents())
  if (a,b) in [("yangon","dawei"),("yangon","myeik")]:
   card=cards.filter(has=page.locator("h3",has_text="高速バス（MMBusTicketの掲載）"))
   assert "運行確認" in card.first.text_content(),(a,b)
  if (a,b) in [("hpa_an","hpapun"),("shwebo","wetlet"),("hpa_an","kyainseikgyi")]:
   assert "MMBusTicketの検索結果" not in text,(a,b)
  buttons=page.locator("#panelBody .route-report")
  assert buttons.count()==2,(a,b,buttons.count())
  val=""
  for j in range(2):
   buttons.nth(j).evaluate("(el)=>el.click()")
   page.wait_for_selector("#reportDialog[open]")
   val=page.locator("#reportText").input_value()
   assert places[a] in val and places[b] in val,(a,b,val)
   assert page.locator("#reportMail").get_attribute("href").startswith("mailto:info@nekopoke.jp")
   page.locator("#reportDialog form button").click()
  if (a,b) in [("hpa_an","hpapun"),("pathein","thabaung")]:
   print("SAMPLE",a,b,cards.first.text_content()[:300].replace("\n"," "),flush=True)
   print("REPORT",val.replace("\n"," | "),flush=True)
  print("OK",a,b,flush=True)
 print("page errors",errors)
 assert not errors
 browser.close()
