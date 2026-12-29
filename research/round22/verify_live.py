import json,time,urllib.request
from collections import Counter
from pathlib import Path
from playwright.sync_api import sync_playwright

base="https://tmmygu40-dot.github.io/myanmar-route/"
local=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())
new=json.loads(Path("/workspace/myanmar-route/data/research/round22/routes_new.json").read_text())
def get(p):
 req=urllib.request.Request(base+p+"?v="+str(time.time()),headers={"Cache-Control":"no-cache"})
 return urllib.request.urlopen(req,timeout=30).read().decode()

for i in range(24):
 sw=get("sw.js")
 live=json.loads(get("data/routes.json"))
 if 'myanmar-route-v28' in sw and live==local:
   break
 time.sleep(5)
else:
 raise SystemExit("live site not updated")

print("live equals local",live==local)
opts=[o for r in live["routes"] for o in r["options"]]
print("counts",len(live["places"]),len(live["routes"]),len(opts),dict(Counter(o.get("verification_status") for o in opts)))
print("tagged",sum(any(t.get("text_ja")=="2025年以降の情報が見つからない" for t in r.get("tips") or []) for r in live["routes"]))
places={p["id"]:p["ja"] for p in live["places"]}

with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 cases=[(r["from"],r["to"],r["options"][0]["title"]) for r in new["routes"]]
 cases.append(("pyay","pathein",None))
 for a,b,title in cases:
   page.goto("about:blank")
   page.goto(base+"?v=28#"+a+"/"+b,wait_until="domcontentloaded")
   page.wait_for_selector("#panelBody .route-report",timeout=30000)
   text=page.locator("#panelBody").inner_text()
   if title:
     assert title in text,(a,b,"missing title",text[:500])
     assert "2025年以降の情報が見つからない" not in text,(a,b,"tag remains")
     assert "目安" in text
   else:
     assert "2025年以降の情報が見つからない" in text
   if a=="taunggyi":
     assert "外国人は乗れない" in text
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
 browser.close()
