"""SVG/CSS visuals: discipline hub diagram, SEO/AEO/GEO Venn, 3D guide books. Copy is from the content master only."""
from math import cos, pi, radians, sin
from layout import plain_section
from data import PILLARS

# ---------- hub: disciplines -> Artiseon -> discovery surfaces ----------
LEFT = [("SEO", "Search engine optimization"), ("AEO", "Answer engine optimization"), ("GEO", "Generative engine optimization")]
RIGHT = [('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/>', "Search engines"),
         ('<path d="M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-7l-5 4v-4H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><path d="m8.5 10.5 2.5 2.5 4.5-4.5"/>', "Answer engines"),
         ('<path d="M12 2.5c.9 6 3.5 8.6 9.5 9.5-6 .9-8.6 3.5-9.5 9.5-.9-6-3.5-8.6-9.5-9.5 6-.9 8.6-3.5 9.5-9.5z"/>', "Generative AI platforms")]


def _hub_lane(out):
    """Three ribbons, one per 100-unit row, narrowing into the core (mirrored on the way out)."""
    ribbons = pulses = ""
    for i in range(3):
        t, b, ct, cb = i * 100 + 1, i * 100 + 99, 91 + i * 40, 129 + i * 40  # outer top/bottom, core top/bottom
        m, cm = i * 100 + 50, 110 + i * 40
        ribbons += f'<path d="M0,{t}C80,{t} 80,{ct} 160,{ct}V{cb}C80,{cb} 80,{b} 0,{b}Z"/>'
        d = f"M160,{cm}C80,{cm} 80,{m} 0,{m}" if out else f"M0,{m}C80,{m} 80,{cm} 160,{cm}"
        pulses += f'<path d="{d}" class="hub-line"/><path d="{d}" pathLength="100" class="hub-pulse" style="animation-delay:{i * .5 + (1.5 if out else 0):.1f}s"/>'
    gid = "hub-g-out" if out else "hub-g-in"
    flip = ' transform="matrix(-1 0 0 1 160 0)"' if out else ""
    return (f'<svg class="hub-lane" viewBox="0 0 160 300" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" x2="160">'
            f'<stop stop-color="#fff"/><stop offset="1" stop-color="#98FF03"/></linearGradient></defs><g{flip}><g fill="url(#{gid})">{ribbons}</g>{pulses}</g></svg>')


def _hub_weave():
    """The three lane ribbons carry on through the core as a flat braid: y = sin(t), depth = sin(2t), strands 120 degrees apart.
    Wherever two strands cross, one has depth > 0 and the other < 0, so painting back halves then front halves is enough."""
    n, back, front, lines, defs = 96, "", "", "", ""
    for i, (phase, rgb) in enumerate([(240, (152, 255, 3)), (0, (255, 255, 255)), (120, (16, 231, 20))]):
        pts = []
        for k in range(n + 1):
            u = k / n
            t = 4 * pi / 3 * u * u * (3 - 2 * u) + radians(phase)  # eased so strands meet the lanes flat; 240 degrees ends on the same three rows
            swell = sin(pi * u) ** 2
            pts.append((200 * u, 150 + (46.19 + 28 * swell) * sin(t), sin(2 * t), swell))
        edges = []
        for k, (x, y, z, swell) in enumerate(pts):
            (x0, y0, *_), (x1, y1, *_) = pts[max(k - 1, 0)], pts[min(k + 1, n)]
            if k in (0, n): y1 = y0  # square ends, flush with the lanes
            ln = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** .5
            edges.append((x, y, -(y1 - y0) / ln, (x1 - x0) / ln, 19 - 7.5 * swell + 2 * z * swell))  # 19 = half a lane ribbon
        def band(a, b, grow=0):
            up = [f"{x + nx * (w + grow):.1f},{y + ny * (w + grow):.1f}" for x, y, nx, ny, w in edges[a:b + 1]]
            dn = [f"{x - nx * (w + grow):.1f},{y - ny * (w + grow):.1f}" for x, y, nx, ny, w in edges[a:b + 1]]
            return "M" + "L".join(up + dn[::-1]) + "Z"
        stops = ""
        for k in range(0, n + 1, 4):
            _, _, z, swell = pts[k]
            mix, lit = min(1, swell * 1.6), 1 - swell * .3 * (1 - z)  # lane green at the edges, own colour inside, darker when behind
            stops += f'<stop offset="{k / n:.3f}" stop-color="rgb({",".join(str(round((g + (c - g) * mix) * lit)) for g, c in zip((152, 255, 3), rgb))})"/>'
        defs += f'<linearGradient id="hub-w{i}" gradientUnits="userSpaceOnUse" x1="0" x2="200">{stops}</linearGradient>'
        cuts = [0] + [k for k in range(1, n) if (pts[k][2] > 0) != (pts[k + 1][2] > 0)] + [n]
        for a, b in zip(cuts, cuts[1:]):
            if pts[(a + b) // 2][2] > 0: front += f'<path d="{band(a + 1, b - 1, 4)}" fill="#0B0B0B"/><path d="{band(a, b)}" fill="url(#hub-w{i})"/>'
            else: back += f'<path d="{band(max(a - 1, 0), min(b + 1, n))}" fill="url(#hub-w{i})"/>'
    return (f'<svg viewBox="0 0 200 300" preserveAspectRatio="none" role="img" aria-label="SEO, AEO and GEO woven together into one programme">'
            f'<defs>{defs}</defs>{back}{front}</svg>')


def hub(sub="ONE COORDINATED PROGRAMME", title="Coordinates SEO, AEO and GEO <br>in one programme"):
    left = "".join(f'<li><b>{k}</b><span>{l}</span></li>' for k, l in LEFT)
    right = "".join(f'<li><i><svg viewBox="0 0 24 24" aria-hidden="true">{k}</svg></i><span>{l}</span></li>' for k, l in RIGHT)
    inner = (f'<div class="hub"><ul class="hub-col">{left}</ul>{_hub_lane(False)}'
             f'<div class="hub-core">{_hub_weave()}</div>'
             f'{_hub_lane(True)}<ul class="hub-col out">{right}</ul></div>'
             '<p class="hub-caption">The disciplines overlap and are most effective when coordinated.</p>')
    return plain_section(sub, title, inner, center=True)


# ---------- Venn: SEO / AEO / GEO ----------
def venn_svg():
    A, B, C, r = (205, 165), (365, 165), (285, 300), 122
    circ = lambda c, **k: f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" ' + " ".join(f'{a.replace("_", "-")}="{v}"' for a, v in k.items()) + "/>"
    return f"""<svg class="venn-svg" viewBox="0 0 640 450" role="img" aria-label="Venn diagram: SEO, AEO and GEO overlap; coordinated visibility sits where all three meet">
  <defs>
    <pattern id="vh" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#8a8f94" stroke-width="1.2"/></pattern>
    <pattern id="vg" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="7" stroke="#6fbf00" stroke-width="1.4"/></pattern>
    <clipPath id="vA">{circ(A)}</clipPath><clipPath id="vB">{circ(B)}</clipPath>
    <clipPath id="vAB" clip-path="url(#vA)">{circ(B)}</clipPath>
  </defs>
  {circ(B, clip_path="url(#vA)", fill="url(#vh)")}
  {circ(C, clip_path="url(#vA)", fill="url(#vg)")}{circ(C, clip_path="url(#vB)", fill="url(#vg)")}
  {circ(C, clip_path="url(#vAB)", fill="#98FF03")}
  {circ(A, fill="none", stroke="#0b0b0b", stroke_width="1.4")}{circ(B, fill="none", stroke="#0b0b0b", stroke_width="1.4")}
  {circ(C, fill="none", stroke="#5aa800", stroke_width="2.2", stroke_dasharray="3 6", stroke_linecap="round")}
  <text x="150" y="140" class="v-acr" text-anchor="middle">SEO</text><text x="150" y="162" class="v-lbl" text-anchor="middle">Traditional search</text>
  <text x="420" y="140" class="v-acr" text-anchor="middle">AEO</text><text x="420" y="162" class="v-lbl" text-anchor="middle">Answer engines</text>
  <text x="285" y="352" class="v-acr" text-anchor="middle">GEO</text><text x="285" y="374" class="v-lbl" text-anchor="middle">Generative AI search</text>
  <circle cx="285" cy="215" r="5" fill="#0b0b0b"/>
  <path d="M285 215 H500 L530 290" fill="none" stroke="#0b0b0b" stroke-width="1.2"/>
  <text x="500" y="312" class="v-mono">Most effective</text><text x="500" y="332" class="v-mono">when coordinated.</text>
</svg>"""


VENN_BODY = ("SEO improves a website's ability to be discovered through traditional search engines. AEO structures useful information around "
             "questions and direct answers. GEO focuses on how an organisation and its information are understood and represented in "
             "generative AI search experiences. The disciplines overlap and are most effective when coordinated.")


def venn(sub="THREE CONNECTED DISCIPLINES", title="What is the difference between SEO, AEO and GEO?"):
    inner = f'<div class="art-split"><div><p class="split-desc">{VENN_BODY}</p></div><div class="venn-box">{venn_svg()}</div></div>'
    return plain_section(sub, title, inner)


# ---------- 3D guide books ----------
ART = {
    "seo": '<path d="M18 78v-14l9-5 9 5v14l-9 5z M18 64l9 5 9-5 M27 69v14 M42 78V44l9-5 9 5v34l-9 5z M42 44l9 5 9-5 M51 49v34 M66 78V24l9-5 9 5v54l-9 5z M66 24l9 5 9-5 M75 29v54"/>',
    "aeo": '<path d="M16 22h68a6 6 0 0 1 6 6v36a6 6 0 0 1-6 6H44l-16 13V70H16a6 6 0 0 1-6-6V28a6 6 0 0 1 6-6z"/><path d="M41 38a9 9 0 1 1 13 8c-3 2-4 3-4 7 M50 60v1"/>',
    "geo": '<path d="M50 18c3 18 8 23 26 26-18 3-23 8-26 26-3-18-8-23-26-26 18-3 23-8 26-26z"/><circle cx="50" cy="44" r="34" stroke-dasharray="2 5"/><circle cx="82" cy="30" r="3"/><circle cx="20" cy="66" r="3"/>',
    "agentic": '<circle cx="50" cy="22" r="9"/><circle cx="22" cy="72" r="9"/><circle cx="78" cy="72" r="9"/><path d="M45 30 27 64 M55 30l18 34 M31 72h38"/><rect x="42" y="45" width="16" height="16" rx="2"/>',
    "healthcare": '<path d="M40 16h20v24h24v20H60v24H40V60H16V40h24z"/><circle cx="50" cy="50" r="40" stroke-dasharray="2 5"/>',
    "gaming": '<path d="M50 14 84 32v38L50 88 16 70V32z M16 32l34 18 34-18 M50 50v38"/><circle cx="50" cy="31" r="3"/><circle cx="31" cy="62" r="3"/><circle cx="69" cy="56" r="3"/><circle cx="69" cy="72" r="3"/>',
    "printing": '<path d="M20 64 50 80l30-16-30-16z M20 52 50 68l30-16-30-16z M20 40 50 56l30-16-30-16z"/>',
}
SHADES = ["b-green", "b-ink", "b-grey", "b-olive", "b-paper"]
ANCHOR = {"seo": "seo", "aeo": "aeo", "geo": "geo", "agentic": "agentic", "healthcare": "industry", "gaming": "industry", "printing": "industry"}


def book(key, i):
    name, _, titles = PILLARS[key]
    kind = "PILLAR GUIDE" if key in ("seo", "aeo", "geo", "agentic") else "INDUSTRY RESEARCH"
    art = f'<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">{ART[key]}</svg>'
    return f"""<a class="book {SHADES[i % len(SHADES)]}" href="/insights/#{ANCHOR[key]}"><div class="book-cover">
  <p class="book-kicker">{kind}</p><h3 class="book-title">{titles[0]}</h3>
  <p class="book-desc">{len(titles)} articles, including “{titles[1]}”.</p><span class="book-badge">In preparation</span>
  <div class="book-art"><i></i><i></i><i></i><i></i>{art}</div></div></a>"""


def shelf(keys=None):
    keys = keys or list(PILLARS)
    return '<div class="book-shelf">' + "".join(book(k, i) for i, k in enumerate(keys)) + "</div>"
