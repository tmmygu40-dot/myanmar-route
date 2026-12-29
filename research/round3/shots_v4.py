import asyncio
from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:8793/"
OUT = "/workspace/myanmar-route-shots/"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True, service_workers="block")
        pg = await ctx.new_page()
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        await pg.goto(BASE)
        await pg.wait_for_timeout(1500)
        txt = await pg.inner_text("#panelBody")
        print("home has common:", "よくある困りごと" in txt)
        await pg.screenshot(path=OUT + "v4_phone_home_common_problems.png")
        # open the details
        await pg.click("details.common-problems summary")
        await pg.wait_for_timeout(300)
        await pg.locator("details.common-problems").scroll_into_view_if_needed()
        await pg.screenshot(path=OUT + "v4_phone_common_problems_open.png")
        for name, h in [("circular", "yangon/yangon_circular"), ("taungoo", "yangon/taungoo"), ("aung_mingalar_mandalay", "yangon/mandalay"), ("bilin", "yangon/bilin")]:
            await pg.goto(BASE + "#" + h)
            await pg.reload()
            await pg.wait_for_timeout(1500)
            t = await pg.inner_text("#panelBody")
            print(name, "tips:", "よくある困りごと・ヒント" in t, "| head:", t[:80].replace("\n", " "))
            tips = pg.locator("details.tips").first
            if await tips.count():
                await tips.scroll_into_view_if_needed()
            await pg.screenshot(path=OUT + "v4_phone_" + name + ".png")
        print("errors", errors)
        await b.close()

asyncio.run(main())
