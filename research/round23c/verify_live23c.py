import json, time, urllib.request, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
sys.path.insert(0, "/workspace/myanmar-route-research23c")
from apply_round23c import PAIRS, NOTE

base = "https://tmmygu40-dot.github.io/myanmar-route/"
local = json.loads(Path("/workspace/myanmar-route/data/routes.json").read_text())

def get(p):
    req = urllib.request.Request(base+p+"?v="+str(time.time()), headers={"Cache-Control":"no-cache"})
    return urllib.request.urlopen(req, timeout=30).read().decode()

for i in range(36):
    if "myanmar-route-v31" in get("sw.js") and json.loads(get("data/routes.json")) == local:
        break
    time.sleep(5)
else:
    raise SystemExit("live site not updated")
print("live data and cache match")
places = {p["id"]: p["ja"] for p in local["places"]}
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = browser.new_context(service_workers="block")
    # 地図タイルは不要なので読み込まない
    ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base) or route.request.url.startswith("about:") else route.abort())
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    for idx, (a, b) in enumerate(PAIRS):
        page.goto("about:blank")
        page.goto(base+"?v=31#"+a+"/"+b, wait_until="domcontentloaded")
        page.wait_for_selector("#panelBody .route-report", timeout=30000)
        text = page.locator("#panelBody").inner_text()
        assert NOTE in text, (a, b, text[:800])
        assert "2025年以降の情報が見つからない" in text, (a, b)
        buttons = page.locator("#panelBody .route-report")
        assert buttons.count() == 2, (a, b, buttons.count())
        for j in range(2):
            buttons.nth(j).evaluate("(el)=>el.click()")
            page.wait_for_selector("#reportDialog[open]")
            val = page.locator("#reportText").input_value()
            href = page.locator("#reportMail").get_attribute("href")
            assert places[a] in val and places[b] in val, (a, b, val)
            assert href.startswith("mailto:info@nekopoke.jp"), href
            page.locator("#reportDialog form button").click()
        print("OK", a, b, flush=True)
    print("page errors", errors)
    assert not errors
    browser.close()
