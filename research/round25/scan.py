from playwright.sync_api import sync_playwright
JS = r"""(()=>{const out=new Set();const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;while(n=w.nextNode()){const p=n.parentNode;if(!p||['SCRIPT','STYLE'].includes(p.nodeName))continue;const t=n.nodeValue.trim();if(/[\u3040-\u30ff\u4e00-\u9fff]/.test(t)){const skip=p.closest('.notes,.vreasons,.sources,.evidence,.tip-list,.tip-item p,.caution,.vcorr,.driver-sub,#reportDiagnostics');out.add((skip?'[note] ':'')+t.slice(0,80))}}return [...out]})()"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844})
    pg.goto('http://127.0.0.1:8799/'); pg.wait_for_timeout(2500)
    pg.click('.lang-switch button[data-lang="en"]'); pg.wait_for_timeout(700)
    res=set(pg.evaluate(JS))
    for o,d in [('yangon','taunggyi'),('yangon','myawaddy'),('yangon','bagan'),('mandalay','bagan'),('hpa_an','myawaddy'),('yangon','dawei'),('yangon','kyaikkami')]:
        pg.evaluate("document.getElementById('origin').value='%s'; document.getElementById('origin').dispatchEvent(new Event('change'))" % o)
        pg.evaluate("window.MR.showPlace('%s')" % d); pg.wait_for_timeout(700)
        res|=set(pg.evaluate(JS))
    pg.click('#aboutBtn'); pg.wait_for_timeout(300); res|=set(pg.evaluate(JS))
    pg.keyboard.press('Escape')
    pg.locator('.report-open').first.click(); pg.wait_for_timeout(300); res|=set(pg.evaluate(JS))
    for x in sorted(res):
        if not x.startswith('[note]'): print(x)
    print('note-lines', sum(1 for x in res if x.startswith('[note]')))
    b.close()
