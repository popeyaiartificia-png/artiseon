"""Full-page screenshot split into viewport-height slices for review.
usage: python shot.py URL OUTPREFIX [width] [wait_ms]"""
import sys, asyncio
from playwright.async_api import async_playwright
from PIL import Image

url, out = sys.argv[1], sys.argv[2]
width = int(sys.argv[3]) if len(sys.argv) > 3 else 1440
wait = int(sys.argv[4]) if len(sys.argv) > 4 else 2500

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        pg = await b.new_page(viewport={"width": width, "height": 900})
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("requestfailed", lambda r: errs.append("FAILED " + r.url))
        pg.on("response", lambda r: errs.append(f"{r.status} {r.url}") if r.status >= 400 else None)
        await pg.goto(url, wait_until="networkidle")
        # scroll through so wow/gsap reveal animations fire
        h = await pg.evaluate("document.body.scrollHeight")
        for y in range(0, h, 600):
            await pg.evaluate(f"window.scrollTo(0,{y})"); await pg.wait_for_timeout(120)
        await pg.evaluate("window.scrollTo(0,0)"); await pg.wait_for_timeout(wait)
        await pg.screenshot(path=out + "_full.png", full_page=True)
        await b.close()
        im = Image.open(out + "_full.png"); n = 0
        for top in range(0, im.height, 1800):
            im.crop((0, top, im.width, min(im.height, top + 1800))).save(f"{out}_{n:02d}.png"); n += 1
        print("height", im.height, "slices", n)
        for e in errs: print("ERR", e)

asyncio.run(main())
