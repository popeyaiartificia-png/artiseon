"""One small animated scene per FAQ answer, keyed by the question text. Same parts and motion as shift() in home.py:
sh-* classes are the drawing, sa-* classes the animation, --t the start time; artiseon.js plays a scene when its answer opens.
Green is always "You". A question without a scene here simply shows its text."""

t = lambda s: f'style="--t:{round(s, 2)}s"'
bar = lambda x, y, w, h=8: f'<rect class="sh-line" x="{x}" y="{y}" width="{w}" height="{h}"/>'
text = lambda x, y, s, cls="": f'<text class="{cls}" x="{x}" y="{y}">{s}</text>'
tick = lambda x, y, s: (f'<g class="sa-pop" {t(s)}><circle class="sh-ink" cx="{x}" cy="{y}" r="9"/></g>'
                        f'<path class="sh-tick sa-draw" {t(s + .2)} pathLength="1" d="m{x - 4} {y} 3 3 5.5-6"/>')


def _pixels():
    return "".join(f'<rect class="sh-px{" lt" if lt else ""} sa-pop" {t(.1 + i * .07)} x="{x}" y="{y}" width="30" height="30"/>'
                   for i, (x, y, lt) in enumerate([(330, 0, 0), (300, 0, 1), (330, 30, 1), (0, 240, 0), (30, 240, 1), (0, 210, 1)]))


def _overlap():
    circle = lambda cls, x, y, fx, fy, s: f'<circle class="fq-disc {cls} sa-from" style="--t:{s}s;--fx:{fx}px;--fy:{fy}px" cx="{x}" cy="{y}" r="76"/>'
    label = lambda x, y, name, sub, s: f'<g class="sa-pop" {t(s)}>{text(x, y, name, "sh-name big fq-mid")}{text(x, y + 18, sub, "fq-sub fq-mid")}</g>'
    return (circle("seo", 130, 100, -60, -30, .1) + circle("aeo", 230, 100, 60, -30, .25) + circle("geo", 180, 180, 0, 60, .4) +
            label(102, 82, "SEO", "Search results", .7) + label(258, 82, "AEO", "Direct answers", .85) + label(180, 218, "GEO", "AI answers", 1) +
            f'<g class="sa-pop" {t(1.4)}><rect class="sh-you" x="151" y="110" width="58" height="34"/>{text(180, 132.5, "You", "sh-name fq-mid")}</g>')


def _rankings():
    # offsets in rows from the final place; the four rows always fill four different places
    row = lambda i, a, b, c, body: f'<g class="sa-shuffle" style="--t:.3s;--a:{a};--b:{b};--c:{c}"><g transform="translate(0 {32 + i * 30})">{body}</g></g>'
    other = lambda w: f'<rect class="sh-fav" x="62" y="5" width="18" height="18"/>{bar(90, 5, w)}{bar(90, 17, w + 34, 5)}'
    you = f'<rect class="sh-you" x="58" y="0" width="266" height="28"/>{text(70, 19.5, "You", "sh-name")}'
    ranks = "".join(text(42, 51 + i * 30, i + 1, "sh-rank") for i in range(4))
    agreed = "".join(f'<g class="sa-rise" {t(2.6 + i * .15)}><rect class="sh-win" x="{x}" y="200" width="{w}" height="36"/>{text(x + 32, 223, s)}</g>{tick(x + 17, 218, 2.9 + i * .15)}'
                     for i, (x, w, s) in enumerate([(24, 88, "Work"), (120, 112, "Measures"), (240, 96, "Reports")]))
    return (f'{_pixels()}<rect class="sh-win" x="24" y="24" width="312" height="134"/>{ranks}' +
            row(0, 0, 1, 0, other(150)) + row(2, -1, 0, 0, other(120)) + row(3, 0, 0, -2, other(136)) + row(1, 1, -1, 2, you) +
            f'<g class="sa-rise" {t(2.4)}>{text(24, 187, "What we agree", "sh-name")}</g>{agreed}')


def _citations():
    def card(i, day, place):
        x, s = 24 + i * 106, .9 + i * .45
        slots = "".join(f'<g class="sa-pop" {t(s + .3 + n * .1)}><rect class="{"sh-you" if n == place else "sh-chip"}" x="{x + 10}" y="{118 + n * 34}" width="80" height="28"/>' +
                        (text(x + 20, 137.5 + n * 34, "You", "sh-name") if n == place else bar(x + 20, 128 + n * 34, 52 - n * 8)) + "</g>" for n in range(3))
        return f'<g class="sa-rise" {t(s)}><rect class="sh-win" x="{x}" y="86" width="100" height="160"/>{text(x + 10, 107, day)}{bar(x + 10, 226, 64, 5)}</g>{slots}'
    return (f'{_pixels()}<g class="sa-pop from-left" {t(.3)}><path class="sh-ink" d="M24 22H234V60H40L24 72Z"/>{text(40, 46, "Who prints custom boxes?", "on-ink")}</g>' +
            card(0, "Monday", 0) + card(1, "Tuesday", None) + card(2, "Friday", 2))


def _free_audit():
    tag = lambda x, y, w, s, at: f'<g class="sa-pop" {t(at)}><rect class="sh-ink" x="{x}" y="{y}" width="{w}" height="24"/>{text(x + 9, y + 16.5, s, "fq-sub on-ink")}</g>'
    cards = "".join(f'<rect class="sh-field" x="{36 + i * 98}" y="182" width="92" height="64"/>' for i in range(3))
    return (f'{_pixels()}<rect class="sh-win" x="24" y="24" width="312" height="222"/>{bar(36, 38, 40)}{bar(230, 38, 26)}{bar(264, 38, 26)}{bar(298, 38, 26)}'
            f'<rect class="sh-px lt" x="36" y="66" width="152" height="18"/>{bar(36, 96, 140)}{bar(36, 112, 116)}<rect class="sh-px" x="36" y="136" width="84" height="28"/>'
            f'<rect class="sh-field" x="210" y="62" width="114" height="102"/><path class="sh-line" d="m218 156 30-40 20 24 14-16 34 32Z"/>{cards}' +
            tag(36, 54, 70, "Headline", .9) + tag(272, 62, 52, "Image", 1.75) + tag(128, 138, 72, "Next step", 2.6) +
            '<g class="sa-look" style="--t:.3s"><path class="fq-handle" d="m96 170 20 20"/><circle class="fq-glass" cx="78" cy="152" r="26"/></g>')


def _audits():
    def stack(x, w, title, layers, start):
        top = 246 - 28 * len(layers)
        out = f'<g class="sa-rise" {t(start)}>{text(x, top - 9, title, "sh-name")}</g>'
        for i, s in enumerate(layers):  # bottom layer first
            last = s == "Roadmap"
            out += (f'<g class="sa-drop" {t(start + .2 + i * .16)}><g class="sa-pop" {t(start + .2 + i * .16)}><rect class="{"sh-ink" if last else "sh-win"}" x="{x}" y="{221 - i * 28}" width="{w}" height="25"/>'
                    f'{text(x + 12, 238.5 - i * 28, s, "on-ink" if last else "")}</g></g>')
        return out
    return (_pixels() + stack(24, 140, "Free review", ["Observations", "Discussion"], .3) +
            stack(180, 156, "Paid audit", ["Technical SEO", "Search intent", "Content", "Competitors", "AEO and GEO", "Conversion paths", "Roadmap"], .8))


def _managed():
    tiles = "".join(f'<g class="sa-rise" {t(1.5 + i * .15)}><rect class="sh-win" x="{x}" y="{y}" width="152" height="50"/>{text(x + 44, y + 30, s)}</g>{tick(x + 24, y + 25, 2 + i * .25)}'
                    for i, (x, y, s) in enumerate([(24, 122, "Research"), (184, 122, "Content"), (24, 184, "Technical"), (184, 184, "Reporting")]))
    return (f'{_pixels()}<path class="sh-link sa-draw" {t(.6)} pathLength="1" d="M96 50H164"/><path class="sh-link sa-draw" {t(1.1)} pathLength="1" d="M250 70V96H100V122"/>'
            f'<path class="sh-link sa-draw" {t(1.1)} pathLength="1" d="M250 70V122"/><g class="sa-pop" {t(.8)}>{text(130, 42, "approve", "fq-sub fq-mid")}</g>'
            f'<g class="sa-pop" {t(.3)}><rect class="sh-you" x="24" y="30" width="72" height="40"/>{text(60, 55.5, "You", "sh-name fq-mid")}</g>'
            f'<g class="sa-pop" {t(.9)}><rect class="sh-ink" x="164" y="30" width="172" height="40"/>{text(250, 55, "One programme", "on-ink fq-mid")}</g>{tiles}')


# World in 10-degree squares: 80N to 60S, 180W to 180E
WORLD = """
......#####.####.......#..#####.....
.##########.##..#..##.#############.
.....########....#############.###..
......######.....##############.#...
......#####......###############....
.......###......#############.#.....
........##......#######..#.##.#.....
..........###....######...#.##......
..........#####....###......#####...
..........#####....####........##...
...........###.....###.......#####..
...........##......##........#.###.#
...........#......................##
...........#........................
""".split()


def _world():
    at = lambda lon, lat: (lon + 180, 48 + 80 - lat)
    land = "".join(f"M{x * 10 + 1} {49 + y * 10}h8v8h-8z" for y, r in enumerate(WORLD) for x, c in enumerate(r) if c == "#")
    hx, hy = at(73, 22)
    out = ""
    for i, (name, lon, lat, lx, ly, w) in enumerate([("United Kingdom", -2, 53, 106, 32, 114), ("United States", -97, 39, 24, 104, 100),
                                                     ("South Africa", 25, -29, 122, 172, 92), ("Australia", 134, -25, 272, 180, 74)]):
        x, y = at(lon, lat)
        s = 1 + i * .35
        out += (f'<path class="sh-link sa-draw" {t(s)} pathLength="1" d="M{hx} {hy}Q{(hx + x) / 2:g} {min(hy, y) - 26} {x} {y}"/><g class="sa-pop" {t(s + .35)}><circle class="sh-ink" cx="{x}" cy="{y}" r="5"/></g>'
                f'<g class="sa-pop" {t(s + .45)}><rect class="sh-win" x="{lx}" y="{ly}" width="{w}" height="22"/>{text(lx + w / 2, ly + 15.5, name, "fq-sub fq-mid")}</g>')
    chips = "".join(f'<g class="sa-rise" {t(2.7 + i * .15)}><rect class="sh-win" x="{x}" y="222" width="{w}" height="32"/>{text(x + w / 2, 243, s, "fq-mid")}</g>'
                    for i, (x, w, s) in enumerate([(24, 98, "Countries"), (128, 102, "Languages"), (236, 100, "Regulation")]))
    return (f'<path class="sh-px lt" d="{land}"/>{out}<g class="sa-pop" {t(.4)}><circle class="sh-ink" cx="{hx}" cy="{hy}" r="8"/><circle class="sh-spark" cx="{hx}" cy="{hy}" r="3.5"/></g>'
            f'<g class="sa-pop" {t(.6)}><rect class="sh-ink" x="{hx + 12}" y="{hy - 24}" width="72" height="24"/>{text(hx + 48, hy - 7.5, "Vadodara", "fq-sub on-ink fq-mid")}</g>{chips}')


SCENES = {  # question: (colour, what the picture shows, drawing)
    "What is the difference between SEO, AEO and GEO?": ("mix", "SEO, AEO and GEO as three overlapping circles with your business where they meet", _overlap),
    "Do you guarantee first-page rankings?": ("seo", "Search positions changing over time while the agreed work, measures and reports stay in place", _rankings),
    "Can you guarantee that ChatGPT or another AI platform will cite our website?": ("geo", "The same question asked on three days: your business is named first, then not at all, then third", _citations),
    "What is included in the free audit?": ("aeo", "A magnifying glass checking a few visible parts of a web page", _free_audit),
    "What is the difference between a free audit and a paid audit?": ("aeo", "The free review as two layers beside the paid audit as seven, ending in a roadmap", _audits),
    "Can you manage everything for us?": ("geo", "You approve one programme that covers research, content, technical work and reporting", _managed),
    "Do you work internationally?": ("seo", "A world map with lines from Vadodara to client markets", _world),
}


def scene(question):
    if question not in SCENES:
        return ""
    colour, alt, draw = SCENES[question]
    return f'<div class="sh-col fq-art {colour}"><svg viewBox="0 0 360 270" role="img" aria-label="{alt}">{draw()}</svg></div>'


assert len(WORLD) == 14 and all(len(r) == 36 for r in WORLD)
