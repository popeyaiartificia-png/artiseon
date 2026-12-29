"""Image manifest (single source for the brief, placeholders and import),
plus SVG 'illustrative dashboard' charts drawn in code.

    python images.py placeholders   # create missing placeholder webp files
    python images.py import DIR     # crop+resize generated images named <key>.(png|jpg|jpeg|webp)
    python images.py brief          # write IMAGE-BRIEF.md
"""
import re, sys, math
from pathlib import Path
from xml.dom import minidom
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent / "artiseon-website"
GEN = ROOT / "assets" / "images" / "artiseon" / "gen"
MASCOT = ROOT / "assets" / "images" / "artiseon" / "mascot.png"

STYLE = ("House style for every image: premium dark-tech 3D render, matte black (#0B0B0B) and graphite "
         "surfaces with neon green (#98FF03 / #10E714) emissive accents, soft studio light, subtle square "
         "grid or pixel-block motifs (matching the Agenio template's green pixel squares), shallow depth of "
         "field. NO text, NO letters, NO numbers, NO real logos or brand marks, NO real people. Where the "
         "mascot appears, use the Artiseon mascot (attach artiseon-website/assets/images/artiseon/mascot.png "
         "as reference): a robot with a rounded green helmet head, ribbed neck, dark business suit with green "
         "accents, often holding a laptop.")

# key: (width, height, priority, where it is used, prompt)
IMAGES = {
    # ---------- Homepage ----------
    "hero-center": (910, 910, "P1", "Home hero, centre tile between the big headline words",
        "Single glossy 3D emblem on a pure white background: a neon-green magnifying lens fused with a "
        "speech/answer bubble and a small four-point AI sparkle, soft shadow below. Minimal, centred, "
        "product-render style, lots of white space (it sits in a white circular tile)."),
    "platform-pill": (423, 240, "P1", "Home 'platform' headline, small inline image between words",
        "Wide close-up of a dark glass panel showing a glowing green network of connected nodes (AI agents "
        "linked together), abstract, no UI text."),
    "service-seo": (704, 1360, "P1", "Home services card 01 (SEO), tall portrait",
        "Tall portrait: a dark architectural 3D 'site structure' tree of floating glass page tiles connected by "
        "green light lines, rising like a building; conveys technical foundations and site architecture."),
    "service-aeo": (704, 1360, "P1", "Home services card 02 (AEO), tall portrait",
        "Tall portrait: stacked floating question-mark and answer-card shapes in dark glass, the top card glowing "
        "green as the chosen answer; conveys questions turning into direct answers."),
    "service-geo": (704, 1360, "P1", "Home services card 03 (GEO), tall portrait",
        "Tall portrait: an abstract generative-AI core (glowing green orb inside a dark lattice) with thin "
        "citation threads reaching out to small floating document tiles; conveys being referenced by AI."),
    "service-agentic": (704, 1360, "P1", "Home services card 04 (Agentic AI Search Operations), tall portrait",
        "Tall portrait: the Artiseon robot mascot standing in a dark control room in front of tall screens of "
        "abstract green charts, calmly supervising several smaller helper robots; human-supervised automation."),
    **{f"process-0{i}": (1208, 640, "P1", f"Home + Platform workflow step {i} ({n})", p) for i, (n, p) in enumerate([
        ("Discover", "Wide shot: a dark desk with a laptop being plugged into glowing green data cables that flow into a central hub; connecting a website and data sources."),
        ("Diagnose", "Wide shot: a green scanning beam sweeping across a dark 3D wireframe of a website, highlighting a few nodes; a site crawl."),
        ("Prioritise", "Wide shot: floating dark glass cards arranged in ranked rows, the top row glowing brightest green; ranking opportunities."),
        ("Plan", "Wide shot: a dark roadmap timeline floating in space with milestone markers lit in green; a search roadmap."),
        ("Execute", "Wide shot: small robot arms assembling glowing page tiles on a dark production line; approved workflows running."),
        ("Review", "Wide shot: the Artiseon mascot at a desk with a green 'approve' light and a stack of documents waiting; human approval queue."),
        ("Measure", "Wide shot: a dark dashboard surface with rising abstract green line and bar shapes (no numbers); measurement."),
        ("Improve", "Wide shot: a glowing green circular loop arrow made of light over a dark grid, with small gears; continuous improvement cycle."),
    ], start=1)},
    **{f"team-{k}": (612, 764, "P1", f"Home + About delivery-team card: {n}", f"Portrait: the Artiseon robot mascot as {p}, dark studio background with green rim light.") for k, n, p in [
        ("strategist", "SEO Strategists", "an SEO strategist pointing at a floating green strategy map"),
        ("technical", "Technical SEO Specialists", "a technical specialist holding a glowing wrench beside a server rack"),
        ("aeo-geo", "AEO/GEO Practitioners", "an AEO/GEO practitioner arranging floating answer cards and an AI orb"),
        ("content", "Content Researchers & Writers", "a writer with an open notebook and floating document pages"),
        ("developer", "Developers", "a developer at a laptop with green code-like light lines (no readable text)"),
        ("automation", "Automation Engineers", "an automation engineer connecting glowing workflow nodes"),
        ("analyst", "Analysts", "an analyst studying a floating holographic chart (abstract, no numbers)"),
        ("manager", "Dedicated Account Managers", "a friendly account manager with a headset and a tablet, welcoming pose"),
    ]},
    "industry-healthcare": (612, 612, "P1", "Home industries accordion: healthcare (square)",
        "Square: a clean dark-glass hospital building icon with a glowing green medical cross and a small globe "
        "with flight path (international patients). Calm, trustworthy, no people."),
    "industry-gaming": (612, 612, "P1", "Home industries accordion: gaming (square)",
        "Square: a dark game controller and server stack on a grid with a green shield/lock (compliance), "
        "licensed and regulated feel; no casino chips, no gambling imagery, no money."),
    "industry-printing": (612, 612, "P1", "Home industries accordion: printing (square)",
        "Square: a dark industrial printing press with sheets and a folded packaging carton and label rolls, "
        "green light accents on the rollers."),
    **{f"agent-{i:02d}": (1600, 910, "P2", f"Platform page: {n}", f"Landscape: {p}") for i, (n, p) in enumerate([
        ("Strategy and Opportunity Agent", "a small robot on a dark plinth studying a glowing green opportunity map with highlighted zones"),
        ("Keyword and Intent Research Agent", "a robot sorting floating question bubbles and search-bar shapes into green-lit groups"),
        ("Technical Audit Agent", "a robot with a scanning visor inspecting a dark 3D website wireframe"),
        ("Content Brief Agent", "a robot laying out an outline of blank cards and source tiles on a dark table"),
        ("Content Operations Agent", "a robot at a dark editorial desk with stacks of page drafts moving on a conveyor"),
        ("On-Page Optimisation Agent", "a robot fine-tuning glowing sliders on a floating web page"),
        ("Schema and Entity Agent", "a robot building a 3D knowledge graph of connected green nodes"),
        ("Internal Linking Agent", "a robot connecting floating page tiles with green link threads"),
        ("Visibility Intelligence Agent", "a robot watching several floating AI chat windows (blank) with green signal markers"),
        ("Reporting Agent", "a robot presenting an abstract green chart on a dark screen"),
    ], start=1)},
    # ---------- Inner page banners (wide) ----------
    **{f"banner-{k}": (1920, 1000, "P2", f"Banner image on {u}", f"Wide banner: {p}") for k, u, p in [
        ("platform", "/platform/", "a dark futuristic operations room with a large curved screen of abstract green node networks, the Artiseon mascot supervising"),
        ("services", "/services/", "three upright dark-glass screens with thin graphite frames standing side by side on a glossy black desk, seen straight on from slightly above, joined at their feet by one thin glowing green light line. Their centres sit at 53%, 70% and 88% of the image width, with clear dark gaps between them. The middle screen is the largest, its top edge at 26% of the image height; the side screens start at 32% and turn slightly inwards; all stand on the desk at about 80%. Above the screens is only empty near-black space. Left screen, a search results page: a rounded search bar with a small magnifier icon, then four stacked results drawn as plain grey bars, the first result glowing green. Middle screen, a direct answer: one large bright neon-green answer card with a tick icon and three dark bars, and smaller dim grey rows below it. Right screen, an AI chat: a grey question bubble at the top right, a larger reply bubble with a small four-point sparkle icon and three short rows, one row glowing green. All writing is replaced by plain solid bars; icons are simple and crisp. Deep, clean, uncluttered scene with soft green reflections on the desk"),
        ("seo", "/services/seo/", "a dark city-like 3D site architecture of page blocks connected by green light roads"),
        ("aeo", "/services/answer-engine-optimization/", "floating question bubbles converging into one bright green answer card"),
        ("geo", "/services/generative-engine-optimization/", "a generative AI orb surrounded by orbiting document tiles with citation threads"),
        ("ai-search", "/services/ai-search-visibility/", "several blank AI chat windows floating in a dark space with green visibility markers on some"),
        ("technical", "/services/technical-seo/", "a dark server and website wireframe being scanned, a few nodes flagged green"),
        ("local", "/services/local-seo/", "a dark 3D map with glowing green location pins and a small storefront"),
        ("international", "/services/international-seo/", "a dark globe with green connection arcs between countries"),
        ("content", "/services/content-strategy/", "an organised wall of dark content cards with a few highlighted green"),
        ("pr", "/services/digital-pr-authority/", "dark publication pages and a green trust badge/shield, credibility network"),
        ("programmatic", "/services/programmatic-seo/", "a grid of identical-template page tiles being generated from a glowing data cube"),
        ("conversion", "/services/search-conversion-systems/", "a funnel of light turning search signals into green enquiry envelopes reaching a CRM box"),
        ("industries", "/industries/", "three dark plinths holding a hospital icon, a controller icon and a printing press icon, green lit"),
        ("healthcare", "/industries/healthcare-medical-tourism/", "a modern dark hospital exterior at dusk with green accent lighting and a globe flight path"),
        ("gaming", "/industries/online-gaming/", "a dark server room with game-controller hologram and a green compliance shield (no gambling imagery)"),
        ("printing", "/industries/printing-commercial-print/", "an industrial print hall with presses, cartons and label rolls, green accent lights"),
        ("free-audit", "/free-visibility-audit/", "a magnifying lens hovering over a dark website wireframe, green highlights"),
        ("paid-audit", "/comprehensive-search-audit/", "a detailed dark blueprint of a website with layered green annotations and a roadmap"),
        ("managed-ai", "/managed-ai-search-growth/", "a team of small robots running coordinated workflows under one supervising mascot"),
        ("dedicated", "/dedicated-search-growth-management/", "the Artiseon mascot as account manager leading a small team of specialist robots around a table"),
        ("technology", "/technology-and-automation/", "connected dark devices (CRM screen, ERP dashboard, website) linked by green data flows"),
        ("resources", "/resources/ and /insights/", "a dark library of floating glowing books and guide cards"),
        ("case-studies", "/case-studies/", "a dark lab bench with a magnifier over an abstract chart, methodical feel"),
        ("about", "/about/", "a modern dark office workspace with green accent lighting and a world map wall (no people)"),
        ("contact", "/contact/ and /book-a-strategy-meeting/", "a dark desk with a laptop showing a blank calendar and a green message icon"),
    ]},
    # ---------- Blog / resource category cards ----------
    **{f"blog-{k}": (1200, 864, "P3", f"Resource library card: {n}", f"Card image: {p}") for k, n, p in [
        ("seo", "SEO pillar", "a dark search bar shape with green light lines spreading into a site tree"),
        ("aeo", "AEO pillar", "question bubbles and a single green answer card"),
        ("geo", "GEO and AI search pillar", "an AI orb with citation threads to document tiles"),
        ("agentic", "Agentic AI SEO pillar", "small robots running workflows on a dark board"),
        ("healthcare", "Healthcare cluster", "a calm dark medical icon set with green cross"),
        ("gaming", "Gaming cluster", "a game controller with a compliance shield"),
        ("printing", "Printing cluster", "packaging cartons, labels and a press roller"),
    ]},
    # ---------- People: photographs, not renders, so full_prompt() leaves the house 3D style out ----------
    "people-patient": (900, 900, "P1", "Home AI visibility showcase, buyers row 1",
        "a woman in her late fifties with short silver hair in an armchair at home in the evening, reading her phone "
        "(screen not visible) with a soft, relieved half-smile, dark olive cardigan, houseplant behind."),
    "people-print-buyer": (900, 900, "P1", "Home AI visibility showcase, buyers row 2",
        "a South Asian brand owner in his late thirties leaning back at his desk after hours, hand on chin, looking "
        "at a plain laptop (screen not visible) with a calm, satisfied expression, black jumper, blurred city lights."),
    "people-gamer": (900, 900, "P1", "Home AI visibility showcase, buyers row 3",
        "a bearded man in his late twenties in a gaming headset, playing a video game at home at night with a controller, "
        "relaxed smile, soft green screen glow. Must look clearly over 25: this sector includes licensed casino operators. "
        "No chips, cards, slot machines, roulette or money."),
    "people-review": (2000, 851, "P1", "Spare: not used on the site at the moment",
        "wide 21:9 shot of two colleagues, a woman in her forties and a man in his fifties, sharing a relaxed laugh over "
        "coffee in a quiet dark office lounge, both in the right half, left half empty shadow for a headline."),
    "people-website-review": (1600, 1200, "P1", "Home enquiry section, left half beside the form",
        "a web consultant and a business owner side by side at a dark desk in the evening, reviewing a website on a large "
        "monitor. She points a pen at one section of an abstract page layout; printed pages on the desk have sections circled "
        "in lime green. Monitor and both faces in the left three quarters of the frame, seen from behind and to the side."),
    "crew-manager": (1000, 1250, "P1", "Home team section, centre: dedicated manager (and the hero's small round photos)",
        "an Indian woman in her late thirties, a senior account manager, arms loosely crossed, warm confident smile, tailored "
        "black suit jacket over a white top, shoulder-length dark hair. Backdrop: vivid lime green #98FF03."),
    "crew-seo": (1000, 1250, "P1", "Home team section, left: dedicated SEO expert",
        "an Indian man in his early thirties, an SEO specialist, holding a closed slim graphite laptop against his side, thoughtful "
        "friendly half-smile, thin black glasses, short beard, charcoal knit polo. Backdrop: very pale cool grey #E3E6EB."),
    "crew-sales": (1000, 1250, "P1", "Home team section, right: dedicated sales contact",
        "an Indian man in his mid forties, a client sales lead, one hand mid-gesture as if explaining something, open easy smile, "
        "clean shaven, greying temples, dark navy blazer over an open-collar white shirt. Backdrop: very pale cool grey #E3E6EB."),
    "og-image": (1200, 630, "P1", "Social share image (Open Graph) for every page",
        "Wide: the Artiseon mascot on the left on a matte black background with neon green pixel squares in the "
        "corners; leave the right two-thirds empty dark space (the logo is overlaid later)."),
    **{f"stat-{k}": (800, 640, "P1", f"Home and About stats strip: {n}", p) for k, n, p in [
        ("disciplines", "3 connected disciplines",
         "Photorealistic candid editorial photo. Three diverse colleagues around a small dark table in a "
         "contemporary creative studio, sharing a genuine laugh after a good idea. A South Asian woman and "
         "a Black man in particular have clear, warmly lit smiling faces in natural three-quarter views, "
         "and a third colleague smiles between them. Waist-up group compactly framed in the central area, "
         "faces positioned in the middle vertically with generous empty charcoal headroom. Soft "
         "warm-neutral key light and natural skin tones, a single faint lime accent behind them. Avoid "
         "stock-photo posing, eye contact with camera, or green light on faces."),
        ("agents", "10 specialised agent modules",
         "Photorealistic premium 3D product still-life of specialized AI modules. A compact, architectural "
         "cluster of distinct small machined graphite and translucent smoked-glass compute modules "
         "arranged in stepped rows on a single circuit board. One central module in crisp focus, fine lime "
         "light channels connecting it to its neighbors, tasteful technical textures and clean "
         "silhouettes. Camera at an elevated three-quarter angle. The entire cluster concentrated in lower "
         "middle on black. No robot, people, faces, or hands."),
        ("stages", "8 workflow stages",
         "Photorealistic premium 3D product still-life of a workflow. An elegant continuous track of eight "
         "distinct machined graphite segments forming a low ascending loop in perspective, the lime "
         "pathway passing from segment to segment through small glowing milestones; one end rising subtly. "
         "Clean geometric design, gentle reflections on a charcoal tabletop, visually clear under "
         "directional studio light. Center the complete loop, with upper dark headroom. No gears, robots, "
         "large arrow icons, people, faces, or hands."),
        ("markets", "21 core international markets",
         "Photorealistic candid editorial business photo of two international partners sealing a "
         "productive meeting with a single anatomically natural right-hand handshake. A South Asian man "
         "and a Mediterranean woman both visible from the waist up, turned three-quarters toward one "
         "another so both warmly smiling, clearly lit faces can be seen. Their clasped hands are visible "
         "in lower center and contained in the frame. Place both faces just below the empty dark top "
         "margin. Dark modern office and a subtle out-of-focus evening skyline in the background, natural "
         "warm skin tones, tiny lime light accent on an architectural detail only. No green cast on skin."),
        ("niches", "55 sector niches mapped",
         "Photorealistic editorial still-life of three sectors on a matte graphite workbench. A brushed "
         "steel stethoscope, a premium black game controller, and an upright roll of blank cream paper "
         "labels with one paper strip curling gently toward the viewer. Compose the three actual objects "
         "into one meaningful arrangement, generously separated so their silhouettes read instantly, "
         "photographed from a slightly elevated three-quarter angle, soft neutral key light and carefully "
         "controlled lime edge highlights. Keep all essential objects centered in the lower portion with "
         "charcoal headroom. No miniature buildings, people, hands, or faces."),
    ]},
}


def placeholder(key, w, h):
    im = Image.new("RGB", (w, h), (17, 17, 17))
    d = ImageDraw.Draw(im)
    step = max(24, min(w, h) // 14)
    for x in range(0, w, step):
        d.line([(x, 0), (x, h)], fill=(30, 30, 30))
    for y in range(0, h, step):
        d.line([(0, y), (w, y)], fill=(30, 30, 30))
    # green pixel blocks in two corners, like the template
    for (cx, cy) in [(0, 0), (w - 3 * step, h - 2 * step)]:
        for i, j in [(0, 0), (1, 0), (0, 1), (2, 1)]:
            d.rectangle([cx + i * step, cy + j * step, cx + (i + 1) * step - 1, cy + (j + 1) * step - 1], fill=(152, 255, 3))
    m = Image.open(MASCOT).convert("RGBA")
    s = int(min(w, h) * 0.42)
    m = m.resize((s, s), Image.LANCZOS)
    m.putalpha(m.getchannel("A").point(lambda a: a * 0.55))
    im.paste(m, ((w - s) // 2, (h - s) // 2 - h // 14), m)
    try:
        f = ImageFont.truetype("arial.ttf", max(14, min(w, h) // 22))
    except OSError:
        f = ImageFont.load_default()
    label = f"{key}  {w}x{h}"
    tw = d.textlength(label, font=f)
    d.text(((w - tw) / 2, (h + s) // 2), label, fill=(152, 255, 3), font=f)
    return im


def make_placeholders(force=False):
    GEN.mkdir(parents=True, exist_ok=True)
    n = 0
    for key, (w, h, *_ ) in IMAGES.items():
        p = GEN / f"{key}.webp"
        if force or not p.exists():
            placeholder(key, w, h).save(p, quality=80); n += 1
    print("placeholders written:", n)


def import_images(src):
    """Centre-crop each generated image to its slot ratio, resize, save as webp."""
    done = []
    for f in Path(src).iterdir():
        if f.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp") or f.stem not in IMAGES:
            continue
        w, h = IMAGES[f.stem][:2]
        im = Image.open(f).convert("RGB")
        r = w / h
        if im.width / im.height > r:
            nw = int(im.height * r); box = ((im.width - nw) // 2, 0, (im.width + nw) // 2, im.height)
        else:
            nh = int(im.width / r); box = (0, (im.height - nh) // 2, im.width, (im.height + nh) // 2)
        im = im.crop(box).resize((w, h), Image.LANCZOS)
        im.save(GEN / f"{f.stem}.webp", quality=82)
        if f.stem.startswith("crew-"):  # the round photo in the home hero: head and shoulders
            im.crop((230, 290, 770, 830)).resize((132, 132), Image.LANCZOS).save(GEN / f"{f.stem}-face.webp", quality=85)
        done.append(f.stem)
    print("imported:", ", ".join(sorted(done)) or "nothing (file names must match the brief keys)")


COMPOSITION = {
    "hero-center": "Composition: single centred hero object occupying ~60% of the frame, generous even padding on all sides, pure white #FFFFFF seamless background, soft contact shadow directly beneath. Camera: 85mm product lens, slight 15-degree top-down angle. Lighting: large soft key from top-left, white bounce fill, thin green rim light on the right edge.",
    "platform-pill": "Composition: very wide and shallow crop, subject centred and readable at small size (it is shown about 150px wide inline with headline text), high contrast, no fine detail at the edges.",
    "service": "Composition: tall vertical card (roughly 1:2). Main subject in the lower-middle two-thirds; keep the top 25% calm dark gradient because a label and paragraph sit over it on hover; strong vertical lines that lead the eye upward. Camera: 35mm, low angle looking slightly up.",
    "process": "Composition: wide 16:9-ish thumbnail; subject centred-left, simple silhouette that still reads at 300px wide; dark background with a soft green glow behind the subject; no clutter at the edges.",
    "team": "Composition: 4:5 portrait, mascot framed from mid-thigh up, centred, facing three-quarters toward camera, head in the upper third, consistent framing and eye-line across all eight role portraits so the grid looks like one set. Camera: 70mm portrait lens, eye level. Lighting: dark charcoal studio backdrop with soft vignette, warm-neutral key light, strong neon-green rim light from behind-right.",
    "industry": "Composition: square 1:1, single iconic 3D still-life centred on a dark plinth, 15% padding all round, isometric-leaning 3/4 view, clean negative space. Camera: 50mm, slightly elevated.",
    "agent": "Composition: landscape ~16:9, the small robot agent on the left third doing its task, the task object/hologram filling the right two-thirds; cinematic depth of field; consistent robot design across all ten agent images (same compact robot, green visor) so the slider feels like one series.",
    "banner": "Composition: wide cinematic banner ~1.9:1. Keep the main subject in the right 60% and the left 40% as calmer dark negative space; avoid important detail in the outer 8% (it is cropped on mobile). Camera: 24-35mm wide, eye level, cinematic depth of field.",
    "blog": "Composition: ~4:3 editorial card thumbnail, one clear central subject that reads at 400px wide, simple background, consistent lighting across all seven cards.",
    "stat": (
        "Generate a single website card image, landscape 5:4, with no text, logos, frames, or borders. "
        "This is artwork at the bottom of a nearly black #0B0B0B SEO agency stats card. The upper 20% of "
        "the image will fade into the card, so keep that band nearly black, and center all essential "
        "details within the middle 80% of width and between 25% and 93% down the image. Art direction: "
        "premium editorial, graphite and charcoal environment with small acid-lime #98FF03 lighting "
        "accents, expressive subjects that read at thumbnail scale, sophisticated soft lighting, "
        "restrained saturation."
    ),
    "og-image": "Composition: 1.91:1 social card. Mascot occupies the left third, framed waist-up; right two-thirds is clean matte black with only faint grid (a logo and headline are overlaid later); green pixel squares in the top-left and bottom-right corners only.",
}
NEGATIVE = ("Negative prompt: text, letters, words, numbers, captions, watermark, signature, logo, brand marks, UI with readable "
            "words, real people, faces of humans, hands with extra fingers, distorted robot anatomy, casino chips, slot machines, "
            "playing cards, money, syringes, blood, gore, clutter, oversaturated rainbow colours, purple or blue dominant palette, "
            "cartoonish flat clip-art, low resolution, jpeg artefacts, noise.")


def _comp(key):
    for prefix, text in COMPOSITION.items():
        if key == prefix or key.startswith(prefix):
            return text
    return ""


def full_prompt(key):
    w, h, _, _, subject = IMAGES[key]
    if key.startswith("stat-"):
        return f"{_comp(key)}\n{subject}"
    if key.startswith("people-"):
        return (f"Candid editorial photograph of {subject} Warm low-key lamp light, deep charcoal surroundings, 50mm f/2, "
                f"natural film-like colour, real skin texture, unposed, not looking at camera. Output {w}x{h}px. "
                "No text, no logos, no readable screens.")
    if key.startswith("crew-"):
        return (f"Studio portrait photograph of {subject} The backdrop is one seamless sheet of paper in that single flat colour, evenly lit, "
                "filling the whole frame. Waist-up, body centred, eyes to camera at eye level, head in the middle third of the height, "
                "generous empty backdrop above the head (at least a quarter of the height). 85mm f/5.6, large soft key light from the left, "
                f"neutral colour on the skin, real skin texture, natural retouching. Portrait format, will be cropped to {w}x{h}px. No text, no logos, no props other than those named.")
    std = {"1:1": 1, "4:5": .8, "2:3": 2/3, "1:2": .5, "16:9": 16/9, "1.91:1": 1.91, "4:3": 4/3, "2:1": 2}
    ratio = min(std, key=lambda k: abs(std[k] - w / h))
    palette = ("Palette: white background with matte black and neon green #98FF03 accents only."
               if key == "hero-center" else
               "Palette: matte black #0B0B0B and graphite #1F1F25 surfaces, neon green #98FF03 / #10E714 as the only "
               "accent colour (emissive glow, rim light, small details), touches of off-white #F9FAFB. ")
    mascot = (" Character: the Artiseon mascot. Attach mascot.png as the reference image and keep it on-model: a "
              "humanoid robot with a rounded neon-green helmet-style head with a single dark round sensor and small "
              "vent lines, a ribbed segmented green neck, wearing a sharp dark business suit, white shirt and dark tie "
              "with green accents; friendly, professional, never menacing." if ("mascot" in subject or key.startswith("team-")) else "")
    return (f"{subject}{mascot} {_comp(key)} {palette}Materials: satin-matte plastics, smoked dark glass, brushed "
            f"graphite metal, soft emissive green light strips; premium 3D render look (Octane / Redshift quality), "
            f"crisp detail, subtle film grain, high dynamic range. Mood: confident, precise, trustworthy, "
            f"next-generation search technology. Output {w}x{h}px, aspect ratio {ratio}. {NEGATIVE}")


def write_brief():
    sections = {"P1": "Priority 1: homepage and site-wide (generate these first)",
                "P2": "Priority 2: platform agents and inner-page banners",
                "P3": "Priority 3: resource library cards"}
    out = ["# Artiseon website: image brief and generation prompts", "",
           f"{len(IMAGES)} images in total. Every prompt below is self-contained: paste it as-is into the image model, "
           "one image per prompt. Where a prompt mentions the mascot, attach "
           "`artiseon-website/assets/images/artiseon/mascot.png` as the reference image.", "",
           "**How to hand them back:** save each image with the exact file name shown (PNG or JPG is fine), put them all "
           "in one folder, then run `python tools/images.py import <folder>`. The script centre-crops each image to "
           "its slot and replaces the placeholder that is on the site now.", "",
           "## Art direction (applies to every image)", "",
           "- **Base skin:** the Agenio template: light grey grid pages, white bordered boxes, neon-green pixel-block "
           "motifs, big confident type. Images are the dark, premium counterpoint inside those boxes.",
           "- **Brand:** Artiseon (`Arti` + green `seon`), tagline 'Experts in SEO, AEO & GEO.' Neon green on black.",
           "- **One series:** same lighting rig (soft key, green rim), same materials and same mascot model across all "
           "images, so the site reads as one designed system rather than a stock collage.",
           "- **No text in images.** Headlines, labels and numbers are live HTML for SEO and accessibility. Charts and "
           "dashboards are drawn in code as SVG and labelled 'illustrative', as the content master requires, so "
           "they are not in this list.",
           "- **No client logos or proof.** The content master forbids implying team members, clients "
           "or results that are not verified. The mascot stands in for the team roles. The `people-` photos show "
           "generic buyers. The statistics card photos depict fictional professionals. Keep both sets of photos free of "
           "client, staff or testimonial captions.",
           "- **Regulated sectors:** healthcare imagery stays calm and non-clinical (no procedures, no before/after). "
           "Gaming imagery shows technology and compliance only (no chips, cards, slot machines or money).", ""]
    for pr, title in sections.items():
        out += [f"## {title}", ""]
        for i, (k, (w, h, p, use, _)) in enumerate([x for x in IMAGES.items() if x[1][2] == pr], 1):
            out += [f"### {pr}.{i:02d}  `{k}.png`  ({w} x {h})", "", f"**Used on:** {use}", "", "```",
                    full_prompt(k), "```", ""]
    path = ROOT.parent / "IMAGE-BRIEF.md"
    path.write_text("\n".join(out), encoding="utf-8")
    print("wrote", path, len(IMAGES), "images")


# ---------------- SVG illustrative dashboards ----------------
G, G2, BG, PANEL, LINE, MUTED, WHITE = "#98FF03", "#10E714", "#0B0B0B", "#161616", "#2C2C2C", "#9A9A9A", "#F9FAFB"
FONT = "font-family='Urbanist, Inter, Segoe UI, Arial, sans-serif'"


def _frame(w, h, title, body, tag="ILLUSTRATIVE INTERFACE CONCEPT - NOT CLIENT DATA"):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' {FONT} role='img' aria-label='{title} (illustrative concept)'>"
            f"<rect width='{w}' height='{h}' rx='18' fill='{BG}'/>"
            f"<rect x='0.5' y='0.5' width='{w-1}' height='{h-1}' rx='18' fill='none' stroke='{LINE}'/>"
            f"<circle cx='28' cy='28' r='5' fill='#FF5F57'/><circle cx='46' cy='28' r='5' fill='#FEBC2E'/><circle cx='64' cy='28' r='5' fill='{G}'/>"
            f"<text x='88' y='33' fill='{WHITE}' font-size='15' font-weight='700'>{title}</text>"
            f"<rect x='{w-370}' y='14' width='350' height='26' rx='13' fill='{G}' fill-opacity='.12' stroke='{G}' stroke-opacity='.5'/>"
            f"<text x='{w-195}' y='32' fill='{G}' font-size='11' font-weight='700' text-anchor='middle' letter-spacing='.5'>{tag}</text>"
            f"<line x1='0' y1='54' x2='{w}' y2='54' stroke='{LINE}'/>{body}</svg>")


def _panel(x, y, w, h, title):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='12' fill='{PANEL}' stroke='{LINE}'/>"
            f"<text x='{x+16}' y='{y+26}' fill='{MUTED}' font-size='12' font-weight='600' letter-spacing='.6'>{title.upper()}</text>")


def _line_chart(x, y, w, h, series, labels):
    out = []
    for i in range(5):
        yy = y + h - i * h / 4
        out.append(f"<line x1='{x}' y1='{yy:.1f}' x2='{x+w}' y2='{yy:.1f}' stroke='{LINE}' stroke-dasharray='3 4'/>")
    n = len(labels)
    for i, lab in enumerate(labels):
        out.append(f"<text x='{x + i * w / (n-1):.1f}' y='{y+h+18}' fill='{MUTED}' font-size='11' text-anchor='middle'>{lab}</text>")
    for name, color, vals, dash in series:
        pts = " ".join(f"{x + i * w / (n-1):.1f},{y + h - v / 100 * h:.1f}" for i, v in enumerate(vals))
        if not dash:
            out.append(f"<polygon points='{x},{y+h} {pts} {x+w},{y+h}' fill='{color}' fill-opacity='.08'/>")
        dasharr = "stroke-dasharray='6 5'" if dash else ""
        out.append(f"<polyline points='{pts}' fill='none' stroke='{color}' stroke-width='2.5' {dasharr} stroke-linejoin='round'/>")
        lx, ly = pts.split()[-1].split(",")
        out.append(f"<circle cx='{lx}' cy='{ly}' r='4' fill='{color}'/>")
    return "".join(out)


def _legend(x, y, items):
    out, cx = [], x
    for name, color in items:
        out.append(f"<rect x='{cx}' y='{y-9}' width='10' height='10' rx='2' fill='{color}'/><text x='{cx+16}' y='{y}' fill='{WHITE}' font-size='12'>{name}</text>")
        cx += 24 + len(name) * 6.6
    return "".join(out)


def _hbars(x, y, w, rows, color=G):
    out = []
    for i, (lab, v) in enumerate(rows):
        yy = y + i * 34
        out.append(f"<text x='{x}' y='{yy+12}' fill='{WHITE}' font-size='12'>{lab}</text>"
                   f"<rect x='{x+150}' y='{yy}' width='{w-150}' height='14' rx='7' fill='{LINE}'/>"
                   f"<rect x='{x+150}' y='{yy}' width='{(w-150)*v/100:.1f}' height='14' rx='7' fill='{color}'/>")
    return "".join(out)


def _donut(cx, cy, r, parts):
    out, a0, circ = [], -90, 2 * math.pi * r
    for lab, v, color in parts:
        out.append(f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{color}' stroke-width='22' "
                   f"stroke-dasharray='{circ*v/100:.1f} {circ:.1f}' transform='rotate({a0:.1f} {cx} {cy})'/>")
        a0 += 360 * v / 100
    return "".join(out)


def _tiles(x, y, w, tiles):
    out, tw = [], (w - 16 * (len(tiles) - 1)) / len(tiles)
    for i, (lab, val) in enumerate(tiles):
        tx = x + i * (tw + 16)
        out.append(f"<rect x='{tx:.1f}' y='{y}' width='{tw:.1f}' height='84' rx='12' fill='{PANEL}' stroke='{LINE}'/>"
                   f"<text x='{tx+16:.1f}' y='{y+28}' fill='{MUTED}' font-size='11' font-weight='600' letter-spacing='.5'>{lab.upper()}</text>"
                   f"<text x='{tx+16:.1f}' y='{y+64}' fill='{WHITE}' font-size='26' font-weight='700'>{val}</text>")
    return "".join(out)


def _rows(x, y, w, rows, badge_cols):
    out = []
    for i, (txt, badge) in enumerate(rows):
        yy = y + i * 38
        c = badge_cols.get(badge, MUTED)
        out.append(f"<line x1='{x}' y1='{yy+26}' x2='{x+w}' y2='{yy+26}' stroke='{LINE}'/>"
                   f"<text x='{x}' y='{yy+14}' fill='{WHITE}' font-size='12.5'>{txt}</text>"
                   f"<rect x='{x+w-130}' y='{yy}' width='130' height='20' rx='10' fill='{c}' fill-opacity='.15' stroke='{c}' stroke-opacity='.6'/>"
                   f"<text x='{x+w-65}' y='{yy+14}' fill='{c}' font-size='11' font-weight='700' text-anchor='middle'>{badge}</text>")
    return "".join(out)


WEEKS = ["Baseline", "W2", "W4", "W6", "W8", "W10", "W12"]


def svg_visibility():
    w, h = 1200, 680
    body = _panel(24, 74, 740, 400, "AI visibility observations - defined query set")
    body += _legend(48, 128, [("Brand mentioned", G), ("Own URL cited", WHITE), ("Competitor mentioned", MUTED)])
    body += _line_chart(60, 150, 670, 270, [
        ("m", G, [12, 15, 21, 26, 30, 37, 41], False),
        ("c", WHITE, [5, 6, 9, 13, 15, 19, 22], False),
        ("k", MUTED, [44, 45, 43, 44, 42, 43, 41], True)], WEEKS)
    body += _panel(784, 74, 392, 400, "Observations by platform")
    body += _hbars(804, 124, 350, [("Google AI Overviews", 58), ("ChatGPT", 46), ("Perplexity", 52), ("Gemini", 34), ("Copilot", 28)])
    body += f"<text x='804' y='316' fill='{MUTED}' font-size='11.5'>Share of prompts in the query set where the brand</text>"
    body += f"<text x='804' y='334' fill='{MUTED}' font-size='11.5'>appeared. AI outputs vary by platform, query,</text>"
    body += f"<text x='804' y='352' fill='{MUTED}' font-size='11.5'>user, location and time: directional evidence.</text>"
    body += _panel(24, 494, 1152, 164, "Prompt log (sample rows)")
    body += _rows(48, 536, 1104, [
        ("Prompt · Platform · Date · Brand mentioned · Cited URL", "LOGGED"),
        ("Who supplies food-grade folding cartons to the UK?  ·  Perplexity  ·  Week 8", "MENTIONED"),
        ("Questions to ask before dental implant treatment abroad  ·  ChatGPT  ·  Week 8", "NOT MENTIONED"),
    ], {"LOGGED": MUTED, "MENTIONED": G, "NOT MENTIONED": "#FF8F3C"})
    return _frame(w, h, "AI Visibility Intelligence", body)


def svg_technical():
    w, h = 1200, 680
    body = _tiles(24, 74, 1152, [("Pages crawled", "Crawl"), ("Indexable", "Index"), ("Open issues", "Register"), ("Awaiting approval", "Queue")])
    body += _panel(24, 178, 560, 480, "Technical health by area")
    body += _hbars(48, 224, 512, [("Crawlability", 82), ("Indexation", 74), ("Site structure", 66), ("Metadata", 58),
                                  ("Structured data", 49), ("Performance", 61), ("Mobile usability", 88), ("Internal links", 54),
                                  ("Redirects & canonicals", 70), ("Image alt text", 45), ("Hreflang (if used)", 63), ("Sitemap & robots", 91)])
    body += _panel(604, 178, 572, 480, "Issue register - priority, impact, effort, risk")
    body += _rows(628, 222, 524, [
        ("Duplicate titles on product templates", "HIGH"), ("Canonical points to redirected URL", "HIGH"),
        ("FAQ schema not matching visible text", "MEDIUM"), ("Orphan treatment pages (no internal links)", "MEDIUM"),
        ("Hreflang missing return tags", "MEDIUM"), ("Large hero images on mobile", "LOW"),
        ("Missing alt text on gallery", "LOW"), ("Thin location page variants", "REVIEW"),
        ("Robots rule blocks /resources/", "HIGH"), ("Breadcrumb schema absent", "LOW"),
        ("Slow server response on search", "MEDIUM")],
        {"HIGH": "#FF5F57", "MEDIUM": "#FEBC2E", "LOW": G, "REVIEW": "#89D6FF"})
    return _frame(w, h, "Technical Audit Agent - findings workspace", body)


def svg_governance():
    w, h = 1200, 680
    body = _panel(24, 74, 470, 584, "Workflow queue by route")
    body += _donut(259, 300, 130, [("a", 58, G), ("b", 27, WHITE), ("c", 15, "#FF8F3C")])
    body += f"<text x='259' y='296' fill='{WHITE}' font-size='22' font-weight='700' text-anchor='middle'>Routed</text>"
    body += f"<text x='259' y='320' fill='{MUTED}' font-size='12' text-anchor='middle'>by risk and permissions</text>"
    body += _legend(48, 492, [("Low-risk, reversible", G)])
    body += _legend(48, 520, [("Needs human approval", WHITE)])
    body += _legend(48, 548, [("Escalated to specialist", "#FF8F3C")])
    body += f"<text x='48' y='600' fill='{MUTED}' font-size='11.5'>Structure, legal, clinical, regulated, security, data</text>"
    body += f"<text x='48' y='618' fill='{MUTED}' font-size='11.5'>and brand-critical changes always need approval.</text>"
    body += _panel(514, 74, 662, 300, "Approval queue")
    body += _rows(538, 118, 614, [
        ("Treatment page update - clinical claims", "CLINICAL REVIEW"), ("New gaming market page - eligibility", "LEGAL CHECK"),
        ("Title and meta refresh - 24 pages", "AUTO-APPROVED"), ("Internal links added - 18 suggestions", "AWAITING YOU"),
        ("Site structure change - /products/", "AWAITING YOU"), ("Schema update - Organization", "VALIDATED")],
        {"CLINICAL REVIEW": "#FF8F3C", "LEGAL CHECK": "#FF8F3C", "AUTO-APPROVED": G, "AWAITING YOU": WHITE, "VALIDATED": G})
    body += _panel(514, 394, 662, 264, "Activity log")
    body += _rows(538, 438, 614, [
        ("Crawl completed · technical baseline refreshed", "LOGGED"), ("Schema validated against visible page content", "LOGGED"),
        ("Change published · rollback point saved", "ROLLBACK READY"), ("Monthly report drafted for manager review", "LOGGED"),
        ("Exception raised · canonical conflict", "ESCALATED")],
        {"LOGGED": MUTED, "ROLLBACK READY": G, "ESCALATED": "#FF8F3C"})
    return _frame(w, h, "Human-Supervised Delivery - governance", body)


def svg_reporting():
    w, h = 1200, 680
    body = _tiles(24, 74, 1152, [("Technical health", "Tracked"), ("Impressions & clicks", "Tracked"), ("AI observations", "Logged"), ("Qualified enquiries", "Attributed*")])
    body += _panel(24, 178, 740, 480, "Search performance vs baseline")
    body += _legend(48, 230, [("Impressions (indexed to baseline)", G), ("Clicks (indexed)", WHITE)])
    body += _line_chart(60, 252, 670, 340, [("i", G, [20, 24, 29, 35, 44, 52, 61], False), ("c", WHITE, [10, 12, 15, 19, 24, 27, 33], False)],
                        ["M0", "M1", "M2", "M3", "M4", "M5", "M6"])
    body += _panel(784, 178, 392, 480, "Programme delivery this cycle")
    body += _hbars(804, 230, 350, [("Technical fixes", 80), ("Content delivered", 65), ("Schema validated", 90), ("Links reviewed", 55), ("Approvals cleared", 72)])
    body += f"<text x='804' y='430' fill='{MUTED}' font-size='11.5'>* Attribution limitations are disclosed.</text>"
    body += f"<text x='804' y='452' fill='{MUTED}' font-size='11.5'>Reporting is tied to a defined measurement</text>"
    body += f"<text x='804' y='470' fill='{MUTED}' font-size='11.5'>baseline and programme scope.</text>"
    return _frame(w, h, "Client Reporting - monthly view", body)


def write_svgs():
    GEN.mkdir(parents=True, exist_ok=True)
    for name, fn in [("dash-visibility", svg_visibility), ("dash-technical", svg_technical),
                     ("dash-governance", svg_governance), ("dash-reporting", svg_reporting)]:
        svg = re.sub(r"&(?!#?\w+;)", "&amp;", fn())  # labels are plain text: a bare & makes browsers reject the whole image
        minidom.parseString(svg.encode())  # fails the build instead of shipping a broken image
        (GEN / f"{name}.svg").write_text(svg, encoding="utf-8")
    print("svg dashboards written")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "placeholders"
    if cmd == "placeholders":
        make_placeholders("--force" in sys.argv); write_svgs()
    elif cmd == "import":
        import_images(sys.argv[2])
    elif cmd == "brief":
        write_brief()
