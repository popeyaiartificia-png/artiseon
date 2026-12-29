"""Check the chat assistant (ART_CHAT in artiseon.js) in Chrome.   python tools/check_chat.py [screenshot folder]"""
import functools, http.server, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parent.parent / "artiseon-website"
SHOTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
# typed question -> index in ART_CHAT, or None: goes to the team
TYPED = {"what is GEO?": 0, "SEO vs AEO": 0, "can you get me on page one": 1, "do you guarantee chatgpt mentions": 1, "tell me about the free audit": 2, "what is an seo audit": 2,
         "is the paid audit better": 3, "difference between free and paid audit": 3, "can you handle everything": 4,
         "how much does seo cost": None, "what is your seo pricing": None, "do you build mobile apps": None, "<img src=x onerror=alert(1)>": None}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


http.server.ThreadingHTTPServer.request_queue_size = 128  # the default of 5 refuses connections when three browsers load at once
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{srv.server_port}"


def check(size):
    name, w, h = size
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome")
        pg = b.new_page(viewport={"width": w, "height": h})
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("requestfailed", lambda r: "ERR_ABORTED" in (r.failure or "") or errs.append(f"{r.failure} {r.url}")); pg.set_default_timeout(10000)
        sent = []; pg.on("request", lambda r: sent.append(r.url))
        shot = lambda n: SHOTS and pg.screenshot(path=str(SHOTS / f"{name}-{n}.png"))
        pg.goto(URL + "/about/", wait_until="load"); pg.evaluate("localStorage.setItem('art-offer', Date.now())"); pg.reload(wait_until="load"); pg.wait_for_timeout(900)
        pg.mouse.wheel(0, 900); pg.wait_for_timeout(1200); shot("closed")
        assert not errs, errs
        top, chat = pg.locator("#goTop").bounding_box(), pg.locator(".ac-launch").bounding_box()
        assert top["y"] + top["height"] < chat["y"], "back-to-top overlaps the chat button"
        # round button; its bubble says "Chat with us" (always beside it on wide screens, for a few seconds above it on phones)
        assert chat["width"] == chat["height"] and pg.evaluate("getComputedStyle(document.querySelector('.ac-launch')).borderRadius") == "50%"
        pg.reload(wait_until="load"); pg.wait_for_timeout(2600); shot("bubble")
        say, tab = pg.locator(".ac-say").bounding_box(), pg.locator(".hp-tab").bounding_box()
        said = lambda: pg.evaluate("getComputedStyle(document.querySelector('.ac-say'), '::before').content")
        assert pg.locator(".ac-say").is_visible() and said() == '"Chat with us"', said()
        assert say["x"] >= 0 and (say["x"] > tab["x"] + tab["width"] or say["y"] + say["height"] < tab["y"]), "bubble overlaps the Cut costs tab"
        pg.evaluate("scrollTo(0, document.body.scrollHeight / 2)"); pg.wait_for_timeout(500); shot("scrolled")
        assert w > 767 or not pg.locator("#goTop").is_visible(), "back-to-top covers the bubble"
        pg.hover(".ac-launch"); pg.wait_for_timeout(300); assert said() == '"Talk with us"', said(); shot("hover")
        pg.wait_for_timeout(6500); assert pg.locator(".ac-say").is_visible() == (w > 767)
        pg.click(".ac-launch")
        done = lambda n: pg.wait_for_function("n => document.querySelectorAll('.ac-msg.bot:not(.typing)').length === n && !!document.querySelector('.ac-log .ac-chips')", arg=n)
        done(1); pg.wait_for_timeout(500); shot("open"); n = 1; sent.clear()
        # five answers in a row: four different ones, then round again
        seen = []
        for _ in range(5):
            pg.locator(".ac-chips button").nth(1).evaluate("b => b.click()"); n += 1; done(n)
            seen.append(pg.locator(".ac-msg.bot").last.text_content())
        assert len(set(seen)) == 4 and seen[0] == seen[4], seen
        pg.click(".ac-chips button >> nth=2"); pg.wait_for_timeout(300); shot("typing"); n += 1; done(n); pg.wait_for_timeout(600); shot("answer")
        for q, want in TYPED.items():
            got = pg.evaluate("q => { const i = ART_CHAT.indexOf(artChatFind(q)); return i < 0 ? null : i }", q)
            assert got == want, (q, got, want)
        for q in (list(TYPED)[0], list(TYPED)[-1]):  # one it knows and one it does not, through the real input
            pg.fill(".ac-form input", q); pg.press(".ac-form input", "Enter"); n += 1; done(n)
            text = pg.locator(".ac-msg.bot").last.evaluate("e => e.firstChild.textContent")
            assert pg.evaluate("([q, t]) => artChatFind(q).a.includes(t)", [q, text]), (q, text)
        assert pg.locator(".ac-log img").count() == 0, "typed text became markup"
        assert not [u for u in sent if "ask" in u or "onerror" in u], sent
        assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), "page scrolls sideways"
        pg.wait_for_timeout(600); shot("unknown")
        pg.keyboard.press("Escape"); assert pg.locator(".ac-panel").is_hidden()
        assert pg.evaluate("document.activeElement.className") == "ac-launch", "focus did not return"
        pg.click(".ac-launch"); pg.locator(".ac-link").last.click(); pg.wait_for_url("**/contact/#ask=*"); pg.wait_for_timeout(1200)
        assert pg.input_value("#f-message") == list(TYPED)[-1]; shot("contact")
        pg.click(".ac-launch"); done(1); pg.click(".ac-chips button >> nth=2"); done(2); pg.locator(".ac-link").last.click(); pg.wait_for_url("**route=*"); pg.wait_for_load_state()
        assert pg.input_value("#f-route") == "Free Visibility Audit"
        assert not errs, errs
        print(name, "ok"); pg.close()
        b.close()


# One browser per screen size, side by side.
with ThreadPoolExecutor() as pool:
    list(pool.map(check, (("desktop", 1440, 900), ("phone", 390, 844), ("small", 320, 568))))
