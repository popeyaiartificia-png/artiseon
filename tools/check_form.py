"""Send every kind of form with the server faked: the thank-you must replace the form.   python tools/check_form.py [screenshot folder]"""
import asyncio, functools, http.server, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

SITE = Path(__file__).resolve().parent.parent / "artiseon-website"
SHOTS = sys.argv[1] if len(sys.argv) > 1 else None
FORMS = [("contact", "/contact/", "#contact"), ("audit", "/free-visibility-audit/", "#contact"), ("home", "/", "#enquiry"), ("half", "/pricing/", ".hp-offer")]
FILL = """f => { for (const e of f.elements) {
  if (e.type === "checkbox") e.checked = true; else if (e.tagName === "SELECT") e.selectedIndex = 1;
  else if (["text", "textarea", "email", "url", "number"].includes(e.type)) e.value = { email: "asha@example.com", url: "https://example.com", number: "1200" }[e.type] || "Test";
} f.dispatchEvent(new Event("input", { bubbles: true })); }"""


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128  # the default 5 drops scripts when several pages load at once


async def check(browser, base, name, path, box, width):
    pg = await browser.new_page(viewport={"width": width, "height": 900})
    answer, posts = {"status": 400, "body": '{"message":"Server says no."}'}, []
    async def fake(route):
        if route.request.method != "POST": return await route.continue_()
        posts.append(1); await asyncio.sleep(.2); await route.fulfill(content_type="application/json", **answer)
    await pg.route("**/*", fake)
    lost = []; pg.on("requestfailed", lambda r: lost.append(r.url) if r.resource_type in ("script", "stylesheet") else None)
    await pg.add_init_script("localStorage.setItem('art-offer', Infinity)")  # no popup over the form
    await pg.goto(base + path); assert not lost, f"test server dropped {lost}"
    form, done, send = (pg.locator(f"{box} {s}") for s in (".artiseon-form", ".form-done", ".artiseon-form [type=submit]"))
    async def shot(state):
        if SHOTS: await pg.wait_for_timeout(900); await pg.screenshot(path=f"{SHOTS}/{name}-{width}-{state}.png")
    await send.click(); assert not posts and await form.is_visible(), "an empty form was sent"
    await form.evaluate("f => { f.querySelectorAll('[aria-invalid]').forEach(e => e.removeAttribute('aria-invalid')); f.querySelector('.form-messages').textContent = ''; f.scrollIntoView({ block: 'center' }); }")
    await shot("form")
    await form.evaluate(FILL)
    if name == "half": await form.locator("[type=file]").set_input_files({"name": "invoice.pdf", "mimeType": "application/pdf", "buffer": b"%PDF"})
    await send.click(); await form.get_by_text("Server says no.").wait_for()
    assert await form.is_visible() and not await done.count() and await send.is_enabled(), "a refused form must stay"
    answer.update(status=200, body='{"ok":true}'); posts.clear()
    await send.dblclick(); await done.wait_for()
    text = await done.inner_text()
    assert len(posts) == 1, f"{len(posts)} enquiries from a double click"
    assert not await form.is_visible() and "Thanks for responding" in text and "asha@example.com" in text and "{half}" not in text, text
    assert name != "half" or "$600" in text or "600" in text, text
    await shot("sent")
    r = await done.evaluate("d => { const r = d.getBoundingClientRect(); return [r.top, r.bottom, document.documentElement.scrollWidth - innerWidth, document.activeElement.tagName]; }")
    assert r[0] >= 0 and r[1] <= 900 and r[2] <= 0 and r[3] == "H2", f"off screen, too wide or not focused: {r}"
    await done.get_by_role("button").click()
    assert await form.is_visible() and not await done.count() and await form.locator("[name=email]").input_value() == "asha@example.com", "edit must bring the filled form back"
    print("ok", name, width); await pg.close()


async def main():
    srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe")
        gate = asyncio.Semaphore(6)
        async def run(*job):
            async with gate: await check(b, f"http://127.0.0.1:{srv.server_port}", *job)
        await asyncio.gather(*(run(*f, w) for w in (1440, 1024, 390) for f in FORMS))
        await b.close()

asyncio.run(main())
