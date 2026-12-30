import sys
from playwright.sync_api import sync_playwright
url = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_timeout(2500)
    for L in ["ja", "en", "my"]:
        pg.click('.lang-switch button[data-lang="%s"]' % L); pg.wait_for_timeout(600)
        pg.select_option("#origin", "yangon")
        pg.evaluate("window.MR.showPlace('taunggyi')"); pg.wait_for_timeout(800)
        txt = pg.inner_text("#panelBody")
        print("=====", L, "html lang=", pg.get_attribute("html", "lang"))
        print(pg.inner_text("header.top").replace("\n", " | "))
        print(txt[:1800])
        btns = pg.query_selector_all(".route-report")
        print("report buttons:", len(btns), [x.inner_text() for x in btns])
        btns[0].click(); pg.wait_for_timeout(400)
        print("dialog open:", pg.evaluate("document.getElementById('reportDialog').open"), "mail href:", (pg.get_attribute("#reportMail", "href") or "")[:60])
        pg.keyboard.press("Escape"); pg.evaluate("document.getElementById('reportDialog').close()")
        pg.screenshot(path="/workspace/myanmar-route-bob-brush/shots/%s_taunggyi.png" % L, full_page=False)
    # mandalay origin bagan / naypyidaw
    for dest in ["bagan", "naypyidaw"]:
        pg.select_option("#origin", "mandalay"); pg.evaluate("window.MR.showPlace('%s')" % dest); pg.wait_for_timeout(600)
        t = pg.inner_text("#panelBody")
        i = t.find("会社ごとの外国人")
        print("==", dest, t[i:i+500] if i >= 0 else "NO FC")
    print("errors:", errs)
    b.close()
