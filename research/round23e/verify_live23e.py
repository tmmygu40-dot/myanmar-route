import json,time,urllib.request,os
from pathlib import Path
from playwright.sync_api import sync_playwright

base=os.environ.get("LOCAL_BASE","https://tmmygu40-dot.github.io/myanmar-route/")
local=json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())

def get(p):
 req=urllib.request.Request(base+p+"?v="+str(time.time()),headers={"Cache-Control":"no-cache"})
 return urllib.request.urlopen(req,timeout=30).read().decode()

for i in range(36):
 if "myanmar-route-v33" in get("sw.js") and json.loads(get("data/routes.json"))==local and "direction_cautions" in get("app.js"):
  break
 time.sleep(5)
else:
 raise SystemExit("site not updated")
print("data and cache match",flush=True)
places={p["id"]:p["ja"] for p in local["places"]}
routes={(r["from"],r["to"]):r for r in local["routes"]}
cases=[("pathein","ngwe_saung"),("bagan","kalaw"),("kyaiktiyo","mawlamyine"),("hpa_an","kyaiktiyo"),
("thaton","hpa_an"),("ye","mawlamyine"),("yangon","nyaungdon"),("yangon","mawlamyinegyun"),
("taungoo","meiktila"),("katha","bhamo"),("pyay","shwedaung"),("mandalay","tada_u"),
("dawei","kawthaung"),("kawthaung","dawei"),("yangon","kalaw"),("bagan","yangon"),("magway","yangon"),
("yangon","pyay"),("yangon","lashio"),("mandalay","monywa")]
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
 ctx=browser.new_context(service_workers="block")
 ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith("about:") else route.abort())
 page=ctx.new_page()
 errors=[]
 page.on("pageerror",lambda e:errors.append(str(e)))
 page.goto(base+"?v=33",wait_until="domcontentloaded")
 page.get_by_text("外国人は乗れない便が多い。予約サイトで確認を",exact=False).first.wait_for(state="attached",timeout=30000)
 print("OK common problems",flush=True)
 for a,b in cases:
  page.goto("about:blank")
  page.goto(base+"?v=33#"+a+"/"+b,wait_until="domcontentloaded")
  page.wait_for_selector("#panelBody .route-report",timeout=30000)
  text=page.locator("#panelBody").text_content()
  r=routes.get((a,b))
  if r is None:
   r=routes.get((b,a))
   if r is not None and not r.get("both"): r=None
  if r:
   for t in r.get("tips",[]):
    assert t["text_ja"] in text,(a,b,t["text_ja"])
   for p in r.get("operator_phones",[]):
    assert p["phone"] in text,(a,b,p["phone"])
  if (a,b) in [("bagan","yangon"),("magway","yangon")]:
   assert "外国人は乗れない、という報告があります" in text,(a,b)
  if (a,b)==("pathein","ngwe_saung"):
   card=page.locator("#panelBody .option").filter(has=page.locator("h3",has_text="ハイエース（Star Palace Travelなど）"))
   assert "運行確認" in card.text_content()
  if (a,b)==("mandalay","tada_u"):
   assert "17:30" in text
  if {a,b}=={"dawei","kawthaung"}:
   assert "運休あり・要確認" in text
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
