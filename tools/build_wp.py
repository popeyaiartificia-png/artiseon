"""Package ../artiseon-website as a WordPress theme.   python tools/build_wp.py
Fills artiseon-wordpress/artiseon/{assets,content} from the built static site, then zips the theme.
The PHP files in that folder are hand-written and are not touched."""
import html, json, re, shutil, zipfile
from html.parser import HTMLParser
from pathlib import Path
from layout import NAV, NAV_DESC, FOOTER_COLS, PHONE, offer_popup

ROOT = Path(__file__).resolve().parent.parent
SITE, OUT = ROOT / "artiseon-website", ROOT / "artiseon-wordpress"
THEME = OUT / "artiseon"
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}


class Top(HTMLParser):
    """Offsets where each top-level element of <main> ends."""
    def __init__(self, text):
        super().__init__(convert_charrefs=False)
        self.lines = [0]
        for l in text.split("\n"): self.lines.append(self.lines[-1] + len(l) + 1)
        self.depth, self.ends = 0, []
        self.feed(text)
        assert self.depth == 0, "unbalanced markup"

    def handle_starttag(self, tag, attrs):
        if tag not in VOID: self.depth += 1

    def handle_startendtag(self, tag, attrs): pass  # <path/> and friends

    def handle_endtag(self, tag):
        self.depth -= 1
        if self.depth == 0:
            row, col = self.getpos()
            self.ends.append(self.lines[row - 1] + col + len(f"</{tag}>"))


def text(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def blocks(main):
    """One Custom HTML block per section, named so the editor's List View reads like the page."""
    out, start = [], 0
    ends = Top(main).ends
    for i, end in enumerate(ends):
        part = main[start:end if i < len(ends) - 1 else len(main)].strip("\n"); start = end
        m = (re.search(r'<p class="sub-title[^"]*">(.*?)</p>', part, re.S) or re.search(r"<h[1-3][^>]*>(.*?)</h[1-3]>", part, re.S))
        name = text(m.group(1)) if m else "Section"
        name = name[:1] + name[1:].lower() if name.isupper() and "SEO" not in name else name
        if name == "Section" and (a := re.search(r'aria-label="([^"]+)"', part)): name = text(a.group(1))
        if name.isdigit(): name = "Statistics"
        if part.count(name.split("  ")[0][:12].upper()) > 6: name = "Scrolling ticker"
        if 'wpr-banner-area' in part[:200]: name = "Banner"
        if 'class="services-details-banner"' in part[:200]: name = "Main image"
        attrs = json.dumps({"metadata": {"name": name[:60]}}, ensure_ascii=False).replace("--", "\\u002d\\u002d")
        assert "<!-- wp:" not in part and "<!-- /wp:" not in part
        out.append(f"<!-- wp:html {attrs} -->\n{part}\n<!-- /wp:html -->")
    return out


def read(f):
    s = f.read_text(encoding="utf-8")
    grab = lambda p: html.unescape(re.search(p, s, re.S).group(1))
    main = s[s.index('<main id="main">') + len('<main id="main">'):s.rindex("</main>")].strip("\n")
    main = main.replace(PHONE.replace(" ", ""), "[PHONE]").replace(PHONE, "[PHONE]")  # The theme fills it in from its Customizer setting.
    return {"title": grab(r"<title>(.*?)</title>"), "desc": grab(r'<meta name="description" content="(.*?)">'), "main": main,
            "schema": [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)], "raw": s}


def pages():
    out = []
    for f in sorted(SITE.rglob("index.html"), key=lambda f: (len(f.parts), f)):
        rel = f.parent.relative_to(SITE).as_posix()
        path = "/" if rel == "." else f"/{rel}/"
        p = read(f)
        b = blocks(p["main"])
        if path == "/insights/": b.insert(2, "<!-- wp:shortcode -->\n[artiseon_posts]\n<!-- /wp:shortcode -->")
        crumb = re.search(r'<span aria-current="page">(.*?)</span>', p["main"])
        out.append({"path": path, "name": text(crumb.group(1)) if crumb else "Home", "title": p["title"], "desc": p["desc"],
                    "schema": json.dumps(p["schema"], ensure_ascii=False, indent=1) if p["schema"] else "", "content": "\n\n".join(b)})
    return out


def menus():
    link = lambda l, h: {"label": html.unescape(l), "url": h, **({"desc": NAV_DESC[l]} if l in NAV_DESC else {})}
    col = lambda t, ls, h="#": {**link(t, h), "items": [link(*x) for x in ls]}
    legal = re.search(r'<div class="foot-legal">.*?<ul>(.*?)</ul>', (SITE / "index.html").read_text(encoding="utf-8"), re.S).group(1)
    return {"primary": [{**link(l, h), "items": [col(*c) for c in sub or []]} for l, h, sub in NAV],
            "footer": [col(t, ls) for t, ls in FOOTER_COLS],
            "legal": [link(l, h) for h, l in re.findall(r'<a href="([^"]+)">(.*?)</a>', legal)]}


def assets():
    """Copy only files the site really uses: the template ships many that no page loads."""
    dest = THEME / "assets"
    shutil.rmtree(dest, ignore_errors=True)
    php = "".join(f.read_text(encoding="utf-8") for f in THEME.rglob("*.php"))
    # Existing imports can still contain the original hero block.
    seen = set()
    todo = {SITE / "assets/images" / name for name in (
        "artiseon/gen/hero-agent.webp", "artiseon/gen/crew-sales-face.webp", "artiseon/gen/industry-hero-wheel.webp", "banner/icon/arrow-left.svg", "banner/icon/arrow-right.svg")}
    for s in [f.read_text(encoding="utf-8") for f in SITE.rglob("*.html")] + [php]:
        todo |= {SITE / u for u in re.findall(r'/(assets/[^"?\')\s]+\.\w+)', s)}
    while todo:
        f = todo.pop()
        if f in seen or not f.is_file(): continue
        seen.add(f)
        if f.suffix == ".css":
            for u in re.findall(r"url\(\s*['\"]?([^'\")?#]+)", f.read_text(encoding="utf-8")):
                if not u.startswith(("data:", "http", "//")): todo.add((f.parent / u).resolve())
    for f in seen:
        if f.suffix in {".eot", ".svg", ".ttf", ".woff"} and f.with_suffix(".woff2") in seen: continue  # every supported browser takes the woff2
        t = dest / f.relative_to(SITE / "assets"); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, t)


def main():
    assets()
    (THEME / "content").mkdir(exist_ok=True)
    data = {"pages": pages(), "menus": menus()}
    (THEME / "content/site.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    (THEME / "content/404.html").write_text(read(SITE / "404.html")["main"], encoding="utf-8")
    (THEME / "content/offer-popup.html").write_text(offer_popup(), encoding="utf-8")  # printed by footer.php
    z = OUT / "artiseon-theme.zip"
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for f in sorted(THEME.rglob("*")):
            if f.is_file(): zf.write(f, f.relative_to(OUT).as_posix())
    print(len(data["pages"]), "pages,", sum(p["content"].count("<!-- wp:") for p in data["pages"]), "blocks ->", z, f"{z.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
