import json,time,urllib.request
from collections import Counter
from pathlib import Path
from playwright.sync_api import sync_playwright

base="https://tmmygu40-dot.github.io/myanmar-route/"
local=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
new=json.loads(Path("/workspace/myanmar-route/data/research/round23b/routes_new.json").read_text())
SRC="ハットリくん調べ（Facebook投稿、2026-12-30受け取り、URL未確認）"

def get(p):
 req=urllib.request.Request(base+p+"?v="+str(time.time()),headers={"Cache-Control":"no-cache"})
 return urllib.request.urlopen(req,timeout=30).read().decode()

for i in range(36):
 if "myanmar-route-v30" in get("sw.js") and json.loads(get("data/routes.json"))==local and "if (!s.url)" in get("app.js"):
  break
 time.sleep(5)
else:
 raise SystemExit("live site not updated")
live=json.loads(get("data/routes.json"))
opts=[o for r in live["routes"] for o in r["options"]]
print("counts",len(live["places"]),len(live["routes"]),len(opts),dict(Counter(o.get("verification_status") for o in opts)))
places={p["id"]:p["ja"] for p in live["places"]}
cases=[(r["from"],r["to"],r["options"][0]["title"]) for r in new["routes"]]
cases += [(u["from"],u["to"],u["tip"]["text_ja"]) for u in new["option_updates"]]

with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 for a,b,expected in cases:
  page.goto("about:blank")
  page.goto(base+"?v=30#"+a+"/"+b,wait_until="domcontentloaded")
  page.wait_for_selector("#panelBody .route-report",timeout=30000)
  text=page.locator("#panelBody").inner_text()
  assert expected in text,(a,b,"missing content",text[:600])
  assert SRC in text,(a,b,"missing source")
  assert "2026年のFB投稿の報告はあります。未確認です" in text,(a,b,"tag")
  assert SRC not in " ".join(page.locator("#panelBody a").all_inner_texts()),(a,b,"source rendered as link")
  if (a,b)==("mawlamyine","myawaddy"):
   assert "ミャワディ〜パアン" in text
  buttons=page.locator("#panelBody .route-report")
  assert buttons.count()==2,(a,b,buttons.count())
  for j in range(2):
   buttons.nth(j).evaluate("(el)=>el.click()")
   page.wait_for_selector("#reportDialog[open]")
   val=page.locator("#reportText").input_value()
   href=page.locator("#reportMail").get_attribute("href")
   assert places[a] in val and places[b] in val,(a,b,val)
   assert href.startswith("mailto:info@nekopoke.jp"),href
   page.locator("#reportDialog form button").click()
  print("OK",a,b,"reports",buttons.count())
 print("page errors",errors)
 assert not errors
 browser.close()
