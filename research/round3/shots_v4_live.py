import asyncio
from playwright.async_api import async_playwright
BASE = "https://tmmygu40-dot.github.io/myanmar-route/"
OUT = "/workspace/myanmar-route-shots/"
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, service_workers="block")
        pg = await ctx.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.goto(BASE)
        await pg.wait_for_timeout(2500)
        print("home common:", "よくある困りごと" in await pg.inner_text("#panelBody"))
        await pg.screenshot(path=OUT + "v4_live_home.png")
        for name, h in [("circular", "yangon/yangon_circular"), ("taungoo", "yangon/taungoo"), ("aung_mingalar_mandalay", "yangon/mandalay")]:
            await pg.goto(BASE + "#" + h)
            await pg.reload()
            await pg.wait_for_timeout(2500)
            t = await pg.inner_text("#panelBody")
            print(name, "tips:", "よくある困りごと・ヒント" in t)
            tips = pg.locator("details.tips").first
            if await tips.count():
                await tips.scroll_into_view_if_needed()
            await pg.screenshot(path=OUT + "v4_live_" + name + ".png")
        d = await pg.evaluate("() => ({p: window.MR.data.places.length, r: window.MR.data.routes.length, s: window.MR.data.stops.length})")
        print("live counts", d)
        print("errors", errors)
        await b.close()
asyncio.run(main())
