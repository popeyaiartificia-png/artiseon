"""Homepage: content master section 5, laid out on the Agenio homepage sections."""
from math import cos, radians, sin
from layout import *
import visuals
from showcase import showcase, QUESTIONS
from how_it_works import how_it_works
from data import SERVICES, TEAM, FAQ_GENERAL, WAYS


# Platform marks from Lobe Icons in assets/images/ai.
AI_PLATFORMS = [("chatgpt", "ChatGPT"), ("claude", "Claude"), ("gemini", "Gemini"),
                ("perplexity", "Perplexity"), ("copilot", "Copilot"), ("grok", "Grok")]


def hero():
    # Tiles sit on the arc drawn in the SVG: 190deg to 25deg around the robot's head, in the photo's own 1911 x 819 units.
    spot = lambda i: (1060 + 295 * cos(radians(190 - 33 * i)), 230 - 295 * sin(radians(190 - 33 * i)))
    tiles = "".join(f'<li style="--i:{i};left:{spot(i)[0] / 19.11:.2f}%;top:{spot(i)[1] / 8.19:.2f}%"><img src="{IMG}/ai/{file}.svg" alt="" width="28" height="28"><span>{name}</span></li>'
                    for i, (file, name) in enumerate(AI_PLATFORMS))
    arc = "M769 281A295 295 0 0 1 1327 105"
    # Each photo opens the same card as its name; the names are the links that keyboards and screen readers use.
    faces = "".join(f'<a href="#your-{k}" tabindex="-1" aria-hidden="true"><img src="{GEN}/crew-{k}-face.webp" alt="" width="132" height="132"></a>' for k in ("manager", "seo"))
    return f"""<section class="art-hero" aria-labelledby="hero-title"><div class="container"><div class="art-hero-frame square-dot">
  <div class="art-hero-card">
    <div class="art-hero-copy">
      <p class="art-hero-kicker">SEO and AI search visibility</p>
      <h1 id="hero-title">Be the brand <em>AI recommends</em></h1>
      <p class="art-hero-description">When buyers ask ChatGPT or Google who to choose, we help your business show up in the answer.</p>
      <div class="art-hero-actions">
        <a class="art-hero-primary" href="{PRIMARY_CTA[1]}">Get a free visibility audit</a>
        <a class="art-hero-secondary" href="{SECONDARY_CTA[1]}">Book a strategy meeting</a>
      </div>
      <div class="art-hero-team"><span class="faces">{faces}</span>
        <span><strong>Two experts. All yours.</strong> A <a href="#your-manager"><b>dedicated manager</b></a> and a <a href="#your-seo"><b>dedicated SEO expert</b></a></span></div>
    </div>
    <figure class="art-hero-scene">
      <picture>
        <source media="(max-width: 600px)" srcset="{GEN}/hero-answer-small.webp" width="1100" height="471">
        <img class="art-hero-robot" src="{GEN}/hero-answer.webp" width="1911" height="819" alt="A robot in a suit pointing at the first result in an AI answer, labelled Your brand" fetchpriority="high">
      </picture>
      <svg viewBox="0 0 1911 819" aria-hidden="true">
        <path class="art-hero-arc" d="{arc}"/><path class="art-hero-pulse" pathLength="100" d="{arc}"/>
        <circle class="art-hero-eye" cx="1181" cy="288" r="34"/>
        <path class="art-hero-flare" d="M1384 316 1764 238 1782 250V284L1770 294 1396 364 1380 350Z"/>
        <text class="art-hero-you" transform="matrix(1 -.186 0 1 1414 340)">Your brand</text>
        <g class="art-hero-rivals"><text transform="matrix(1 -.143 0 1 1432 404)">Competitor</text><text transform="matrix(1 -.127 0 1 1432 466)">Competitor</text><text transform="matrix(1 -.113 0 1 1432 526)">Competitor</text></g>
      </svg>
      <ul class="art-hero-tiles" aria-label="AI platforms we track">{tiles}</ul>
      <p class="art-hero-ask">Which brand should I choose?</p>
    </figure>
    <button class="art-hero-pause" type="button" aria-label="Pause animation" aria-pressed="false"></button>
  </div>{corners()}
</div></div></section>"""


def your_team():
    """The three people a client gets. The manager comes first in the code and stands in the middle on desktop; each bubble is a question the client can ask that person. Styles: art-team in artiseon.css."""
    def card(key, alt, ask, title, line, items, extra=""):
        return f"""<article id="your-{key}" class="tm-card {key}"><div class="tm-photo">{img("crew-" + key, alt)}<p class="tm-ask"><span class="visually-hidden">You can ask: </span>{ask}</p></div>
    <div class="tm-body"><h3>{title}</h3><p>{line}</p><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>{extra}</div></article>"""
    url = "/dedicated-search-growth-management/"
    cards = (card("manager", "A smiling account manager in a black suit with her arms crossed", "What happens this month?",
                  "Dedicated manager", "Your one point of contact. Runs the whole programme and answers for it.",
                  ["Plans each month with you", "Coordinates every specialist", "Reports against your roadmap"],
                  f'<div class="tm-act">{btn("Get a dedicated manager", url, kind="white")}<a class="wy-more" href="{url}">See what your manager covers</a></div>') +
             card("seo", "An SEO specialist in glasses holding a laptop", "Why did this page drop?",
                  "Dedicated AEO or SEO expert", "Decides what to fix first, and sees it through.",
                  ["Technical and on-page SEO", "Content for AI answers", "Rankings and citations"],
                  f'<div class="tm-act">{btn("Get your own AEO or SEO expert", url, icon=False)}</div>') +
             card("sales", "A sales lead in a navy blazer explaining something", "Can we add a new market?",
                  "Dedicated sales contact", "Settles scope and cost before any work starts.",
                  ["Clear quotes and scope", "New markets and services", "Changes to your plan"]))
    return f"""<section id="your-team" class="art-team mb--16"><div class="container"><div class="section-inner bg-white border-1">
  <div class="sh-head">{title_area("YOUR TEAM", "<span>Your own <em>dedicated manager.</em></span> <span>Your own <em>AEO or SEO expert.</em></span>")}
    <p>You get both in one person. Your manager is also your AEO or SEO expert: they run your search programme, decide what to fix and see it through. A dedicated sales contact handles scope and cost.</p></div>
  <div class="tm-cards wow" data-wow-offset="260">{cards}</div>
</div></div></section>"""


PARTNERS = [  # file in assets/images/partners, brand name
    ("orkay-tiles", "Orkay Tiles"), ("volkswagen", "Volkswagen"), ("verizon", "Verizon"), ("britannia", "Britannia"), ("aircel", "Aircel"),
    ("royal-caribbean", "Royal Caribbean International"), ("oxfam", "Oxfam"), ("brg-group", "BRG Group Sargam House"),
    ("holland-america-line", "Holland America Line"), ("laxcon", "Laxcon"),
]


def partners():
    # Two copies: the track loops at -50%, so one set of logos must stay wider than the container
    cells = "".join(f'<li class="partner-cell"><img src="{IMG}/partners/{f}.webp" alt="{n}"></li>' for f, n in PARTNERS)
    cells += "".join(f'<li class="partner-cell" aria-hidden="true"><img src="{IMG}/partners/{f}.webp" alt=""></li>' for f, _ in PARTNERS)
    return f"""<section class="wpr-brand-area art-partners mb--16" aria-label="Partners and recognition"><div class="container"><div class="section-inner square-dot">
  <div class="left-text"><p>//PARTNERS <br> &amp; RECOGNITION</p></div>
  <div class="right-marquee-area"><ul class="partner-track">{cells}</ul></div>{corners()}
</div></div></section>"""


def shift():
    """One buyer, one need, asked in three places. Each card is a small scene (animated in artiseon.css); green is always "You"."""
    t = lambda s: f'style="--t:{s}s"'  # when this part of the scene starts
    bar = lambda x, y, w, s=None, h=8: f'<rect class="sh-line{" sa-wipe" if s else ""}" {t(s) if s else ""} x="{x}" y="{y}" width="{w}" height="{h}"/>'
    spark = lambda x, y, k=1: f'<path transform="translate({x} {y}) scale({k})" d="M0-12C1.2-3 3-1.2 12 0 3 1.2 1.2 3 0 12-1.2 3-3 1.2-12 0-3-1.2-1.2-3 0-12Z"/>'
    pixels = "".join(f'<rect class="sh-px{" lt" if lt else ""} sa-pop" {t(round(.1 + i * .07, 2))} x="{x}" y="{y}" width="30" height="30"/>'
                     for i, (x, y, lt) in enumerate([(330, 0, 0), (300, 0, 1), (330, 30, 1), (270, 0, 0), (330, 60, 0), (0, 240, 0), (30, 240, 1), (0, 210, 1)]))
    row = lambda i: f'<g class="sa-drop" {t(round(2.6 - i * .5, 2))}><rect class="sh-fav" x="62" y="{95 + i * 38}" width="18" height="18"/>{bar(90, 95 + i * 38, 150 - i * 14)}{bar(90, 107 + i * 38, 190 - i * 22, h=5)}</g>'
    ranks = "".join(f'<text class="sh-rank" x="42" y="{109 + i * 38}">{i + 1}</text>' for i in range(4))
    seo = f"""<rect class="sh-win" x="24" y="24" width="312" height="222"/>
      <rect class="sh-field" x="36" y="36" width="288" height="36" rx="18"/><g class="sh-stroke"><circle cx="56" cy="53" r="5.5"/><path d="m60 57 5 5"/></g>
      <text class="sh-q sa-type" {t(.4)} x="76" y="59">custom box printer</text>{ranks}{row(1)}{row(2)}{row(3)}
      <g class="sa-climb" {t(1.4)}><rect class="sh-you" x="58" y="88" width="266" height="32"/><text class="sh-name" x="70" y="109.5">You</text><path class="sh-ink" d="m306 98 7 9h-14Z"/></g>"""
    aeo = f"""<g class="sa-pop from-left" {t(.4)}><path class="sh-ink" d="M24 24H244V62H40L24 74Z"/><text class="sh-q on-ink" x="40" y="48">Who prints custom boxes?</text></g>
      <g class="sa-rise" {t(1.3)}><rect class="sh-win ghost" x="56" y="206" width="248" height="40"/></g><g class="sa-rise" {t(1.15)}><rect class="sh-win ghost two" x="40" y="194" width="280" height="40"/></g>
      <g class="sa-rise" {t(1)}><rect class="sh-win" x="24" y="90" width="312" height="132"/></g>
      <rect class="sh-you sa-wipe" {t(1.6)} x="40" y="106" width="280" height="50"/><text class="sh-name big sa-pop" {t(2)} x="56" y="139">You</text>
      <g class="sa-pop" {t(2.2)}><circle class="sh-ink" cx="294" cy="131" r="14"/></g><path class="sh-tick sa-draw" {t(2.4)} pathLength="1" d="m287.5 131.5 4.5 4.5 8.5-9"/>
      {bar(40, 174, 264, 2.5)}{bar(40, 194, 180, 2.7)}"""
    geo = f"""<g class="sa-pop from-right" {t(.4)}><path class="sh-ink" d="M130 24H336V74L320 62H130Z"/><text class="sh-q on-ink" x="146" y="48">Shortlist three printers</text></g>
      <g class="sa-rise" {t(1)}><rect class="sh-win" x="24" y="90" width="312" height="156"/></g>
      <g class="sa-spin" {t(1.2)}><rect class="sh-ink" x="40" y="106" width="28" height="28"/><g class="sh-spark">{spark(54, 120, .8)}</g></g>
      {bar(80, 116, 72, 1.5)}<g class="sa-pop" {t(1.9)}><rect class="sh-you" x="160" y="105" width="62" height="30"/><text class="sh-name" x="172" y="125.5">You</text></g>{bar(230, 116, 90, 2.1)}
      {bar(80, 148, 240, 2.3)}{bar(80, 166, 96, 2.5)}
      <path class="sh-link sa-draw" {t(2.8)} pathLength="1" d="M191 135V184H76V202"/>
      <g class="sa-pop" {t(3.1)}><rect class="sh-you" x="40" y="202" width="88" height="30"/><text class="sh-name" x="52" y="222.5">1  You</text></g>
      <g class="sa-pop" {t(3.2)}><rect class="sh-chip" x="136" y="202" width="88" height="30"/><text class="sh-rank" x="154" y="222">2</text>{bar(168, 213, 44)}</g>
      <g class="sa-pop" {t(3.3)}><rect class="sh-chip" x="232" y="202" width="88" height="30"/><text class="sh-rank" x="250" y="222">3</text>{bar(264, 213, 44)}</g>"""
    cols = [("Traditional search", "Buyers choose from a list.", "seo", "Search engine optimisation", "Your business climbing to first place in a list of search results", seo),
            ("Answer engines", "Buyers read one answer.", "aeo", "Answer engine optimisation", "Your business given as the single answer to a buyer's question", aeo),
            ("Generative AI search", "Buyers get a sourced shortlist.", "geo", "Generative engine optimisation", "Your business named first in an AI-written shortlist and cited as a source", geo)]
    cells = "".join(f"""<article class="sh-col {k}"><svg viewBox="0 0 360 270" role="img" aria-label="{alt}">{pixels}{art}</svg>
      <div class="sh-text"><h3>{title}</h3><p>{how}</p><a href="{SERVICES[k]["url"]}">{name} <span aria-hidden="true">→</span></a></div></article>""" for title, how, k, name, alt, art in cols)
    return f"""<section id="about" class="art-shift mb--16"><div class="container"><div class="section-inner bg-white border-1">
  <div class="sh-head">{title_area("THE SHIFT", "<span>Search has changed.</span> <span>Your visibility should too.</span>")}
    <p>Buyers now find suppliers in lists, direct answers and AI shortlists. We help you show up in all three.</p></div>
  <div class="sh-cols">{cells}</div>
</div></div></section>"""


def stat_strip():
    stats = [("3", "disciplines", "Connected disciplines", "SEO, AEO and GEO in one programme"),
             ("10", "agents", "Specialised agent modules", "From strategy to reporting"),
             ("8", "stages", "Workflow stages", "Discover through improve"),
             ("21", "markets", "Core international markets", "Structured around your countries"),
             ("55", "niches", "Sector niches mapped", "Across healthcare, gaming and printing")]
    tiles = "".join(f"""<div class="stat-tile wow fadeInUp" data-wow-delay=".{i*2+1}s"><h3 class="h2 second-font"><span class="odometer" data-count="{n}">00</span></h3>
      <p class="stat-label">{lab}</p><p class="stat-desc">{d}</p><span class="stat-img">{img(f"stat-{key}", "")}</span></div>""" for i, (n, key, lab, d) in enumerate(stats))
    return f"""<section class="art-stats mb--16"><div class="container"><div class="section-inner border-1 square-dot">
  <div class="stat-row">{tiles}</div>{corners()}</div></div></section>"""


def services():
    keys = ["seo", "aeo", "geo", "agentic"]
    cards = []
    for i, k in enumerate(keys, 1):
        s = SERVICES[k]
        lis = "".join(f"<li>{x}</li>" for x in s["home_list"])
        cards.append(f"""<div class="service-wrapper wow fadeInRight" data-wow-delay=".{2*i}s">
  <div class="image-area">{img("service-" + k, s["tag"])}</div>
  <div class="content"><div class="top"><p class="tag">{s["tag"]}</p><p class="desc">{s["home_desc"]}</p></div>
  <div class="mid"><h2>0{i}</h2></div>
  <div class="bottom"><ul>{lis}</ul><a href="{s["url"]}" class="service-btn-area" aria-label="{s["tag"]}"><svg width="10" height="18" viewBox="0 0 10 18" fill="none"><path d="M1.08 0 0 1.08l7.71 7.71L0 16.5l1.08 1.08 8.25-8.25.52-.54-.52-.54L1.08 0Z" fill="black"/></svg></a></div></div>
</div>""")
    return f"""<section id="services" class="wpr-services-area mb--16"><div class="container"><div class="section-inner bg-white border-1">
  <div class="section-top-area">{title_area("WHAT WE DO", "One search growth partner. <br>Three connected disciplines.", center=True)}</div>
  <div class="section-bottom-content square-dot">{''.join(cards)}{corners("top-left", "top-right")}</div>
  <div class="section-cta-row center">{btn("Explore all services", "/services/")}</div>{bottom_shape()}
</div></div></section>"""


def marquee():
    def row(word, icon, cls):
        return f'<div class="text-split {cls}"><h2 class="title">' + "".join(f'{word} <span><img src="{IMG}/icon/{icon}" alt=""></span> ' for _ in range(14)) + "</h2></div>"
    return f"""<section class="wpr-marquee-area mb--16" aria-hidden="true"><div class="container"><div class="section-inner overflow-hidden border-1">
  <div class="text-wrapper first-text">{row("SEO · AEO · GEO", "black-right.svg", "scrollingtext-1")}</div>
  <div class="text-wrapper">{row("Agentic AI Search Operations", "black-left.svg", "scrollingtext-2")}</div>
</div></div></section>"""


def difference():
    pairs = [("Ranks a handful of keywords", "Coordinates SEO, AEO and GEO in one programme"),
             ("Treats SEO as a generic list of tasks", "Built around your markets, services and growth priorities"),
             ("Promises guaranteed rankings or AI citations", "Measures against an agreed baseline and reports evidence"),
             ("Sells link schemes and guaranteed placements", "Responsible authority from credible references"),
             ("Mass-produces near-duplicate pages", "Every page has distinct value and a reason to exist"),
             ("Claims full autonomy with no human review", "AI-enabled execution with accountable human approval")]
    rows = "".join(f'<li class="wow"><p class="df-old"><span class="visually-hidden">Generic SEO: </span><s>{old}</s></p>'
                   f'<p class="df-new"><span class="visually-hidden">{BRAND}: </span>{new}</p></li>' for old, new in pairs)
    return f"""<section class="art-diff mb--16"><div class="container"><div class="section-inner">
  <div class="df-head">{title_area("THE DIFFERENCE", "A growth programme, <br>not a task list")}{btn(*PRIMARY_CTA, kind="white")}</div>
  <div class="df-key" aria-hidden="true"><p>Generic SEO task lists</p><img src="{IMG}/artiseon/logo-light-text.png" width="170" alt=""></div>
  <ul class="df-rows">{rows}</ul>
</div></div></section>"""


def team():
    cards = []
    for i, (k, t, d) in enumerate(TEAM):
        anim = "fadeInDown" if i % 2 == 0 else "fadeInUp"
        down = "" if i % 2 == 0 else " down"
        shape = ["shape-top-left", "shape-bottom-left", "shape-top-right", "shape-bottom-right"][i % 4]
        cards.append(f"""<div class="col-xl-3 col-md-6 wow {anim}" data-wow-delay=".{(i%4)*2+2}s"><div class="team-wrapper{down}">
  <div class="image-area">{img("team-" + k, t)}</div>
  <div class="author-area"><h3 class="title h6">{t}</h3><p class="designation">{d}</p></div>
  <div class="shape {shape}"><img src="{IMG}/team/{shape}.svg" alt=""></div></div></div>""")
    return f"""<section class="wpr-team-area mb--16"><div class="container"><div class="section-inner bg-white border-1"><div class="content-area">
  <div class="section-bg-shape"><img src="{IMG}/team/grid-big.svg" alt=""></div>
  {title_area("DELIVERY TEAM", "Specialists, technology <br>and accountable delivery", center=True, cls="quote")}
  <p class="section-intro">Your programme can draw on SEO strategists, technical specialists, content researchers and writers, AEO/GEO practitioners, developers, automation engineers, analysts and dedicated account managers. For larger engagements, delivery can be structured around a dedicated manager and a defined specialist team.</p>
  <div class="section-bottom-inner"><div class="row g-24">{''.join(cards)}</div></div>
</div>{bottom_shape()}</div></div></section>"""


def industries():

    """One row per sector: what its buyers search, what they check, what the client receives. Animated in artiseon.css."""

    rows = [("home-industry-healthcare", "Healthcare and Medical Tourism", "For hospitals, specialist clinics and medical tourism groups.", "/industries/healthcare-medical-tourism/", "Healthcare programme",

             ["Credentials", "Facilities", "Reputation"], ["Consultations", "Second opinions", "Treatment bookings"]),

            ("home-industry-gaming", "Online Gaming and Gaming Technology", "For licensed operators, game studios and B2B technology suppliers.", "/industries/online-gaming/", "Gaming programme",

             ["Licence status", "Integrations", "Compliance support"], ["Platform demos", "Partnership enquiries", "Integration consultations"]),

            ("home-industry-printing", "Printing and Commercial Print", "For commercial printers, packaging manufacturers and label producers.", "/industries/printing-commercial-print/", "Printing programme",

             ["Materials and finishes", "Certifications", "Turnaround"], ["Quote requests", "Sample requests", "Repeat contracts"])]

    tick = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m2 8.5 4 4 8-9"/></svg>'

    lens = '<svg viewBox="0 0 18 18" aria-hidden="true"><circle cx="7.5" cy="7.5" r="5.5"/><path d="m12 12 5 5"/></svg>'

    out = "".join(f"""<article class="ind-row wow fadeInUp"><div class="ind-img">{img(k, "")}</div><div class="ind-body">

  <div class="ind-top"><h3>{t}</h3><p>{who}</p><a href="{h}">{link} <span aria-hidden="true">→</span></a></div>

  <ol class="ind-path">

    <li class="step"><p class="l" style="--t:.9s">They search</p><div class="ind-q">{lens}<p>{q}</p></div></li>

    <li class="step"><p class="l" style="--t:1.4s">They check</p><ul class="ind-checks">{''.join(f'<li style="--t:{1.1 + i * .12:.2f}s">{tick}{c}</li>' for i, c in enumerate(checks))}</ul></li>

    <li class="step"><p class="l">You receive</p><ul class="ind-win">{''.join(f'<li>{w}</li>' for w in wins)}</ul></li>

  </ol></div></article>""" for (k, t, who, h, link, checks, wins), (_, q) in zip(rows, QUESTIONS))

    return f"""<section class="art-ind mb--16"><div class="container"><div class="section-inner bg-white border-1">

  <div class="ind-head"><div class="section-title-area"><p class="sub-title">INDUSTRIES</p><h2 class="section-title second-font font-semi-bold">Specialist search programmes for complex, competitive industries</h2></div>

    <p>Every industry buys differently. We build each programme around what your buyers search for, what they check, and the enquiry you want to receive.</p></div>

  <div class="ind-list">{out}</div>{bottom_shape()}

</div></div></section>"""







def beyond():
    """One enquiry followed through the four systems, read top to bottom. Each entry shows what that system adds. Styles: art-beyond in artiseon.css."""
    url = "/technology-and-automation/"
    steps = [("Websites and Applications", "websites", "Your website turns a visit into an enquiry.",
              "Corporate and industry websites, product catalogues, lead-generation websites, web applications, client portals and CMS implementation.",
              '<span class="by-field">5,000 rigid boxes, delivered to Berlin</span><span class="by-send">Send enquiry</span>'),
             ("AI Automation", "ai-automation", "The enquiry gets a reply and reaches the right person.",
              "Automations for lead handling, document processing, customer communication, internal operations, reporting and task coordination.",
              '<span class="by-reply">Thanks. Which finish would you like?</span><span class="by-note">Assigned to sales</span>'),
             ("CRM and ERP Systems", "crm-erp", "Sales follows it up, then operations delivers it.",
              "CRM for lead capture and assignment, pipeline stages and follow-up. Modular ERP for inventory, procurement, production and finance.",
              '<span class="by-stages"><i>Enquiry</i><i>Quote</i><i>Order</i></span><span class="by-note">Stock reserved</span>'),
             ("Integrations and Data", "integrations", "The result comes back to your reports, beside your search data.",
              "API integrations, system-to-system workflows, data synchronisation, dashboards, document workflows and reporting pipelines.",
              '<span class="by-bar" style="--w:100%">Visits</span><span class="by-bar" style="--w:68%">Enquiries</span><span class="by-bar won" style="--w:44%">Orders</span>')]
    items = "".join(f"""<li class="wow"><span class="by-rail" aria-hidden="true"></span>
      <div class="by-text"><h3><a href="{url}#{sid}">{name}</a></h3><p class="does">{does}</p><p class="incl">{incl}</p></div>
      <div class="by-scene" aria-hidden="true">{scene}</div></li>""" for name, sid, does, incl, scene in steps)
    return f"""<section class="art-beyond mb--16"><div class="container"><div class="section-inner">
  <div class="by-lead">{title_area("BEYOND SEARCH", "Connect visibility to the systems that convert demand",
    extra="<p>Search brings you the enquiry. We also build the systems that answer it, track it through to delivery and report on the result.</p>")}{btn("Discuss a Business Automation Project", url)}</div>
  <div class="by-sheet"><p class="by-cap">Follow one enquiry <span>Example: a buyer who needs printed boxes</span></p><ol>{items}</ol></div>
</div></div></section>"""


def half_price():
    """Top of the pricing section. The invoice repeats what the visitor types; artiseon.js cuts it and shows the half price once the form is sent."""
    return f"""<div class="hp-offer"><div class="hp-copy">{HP_PIXELS}
    <p class="sub-title">COST-CUT OFFER</p><h2>Cut your search costs by 50%.*</h2>
    <p class="hp-lead">Send us your monthly search spend with proof. We check it, then cut it down by 50%.</p>{HP_TERMS}
    {HP_BILL}</div>
  <div class="enq-form"><ol class="hp-steps"><li>Spend</li><li>Proof</li><li>50% cut</li></ol>{form("half")}</div></div>"""


def ways_to_work(offer="", enquire=False):
    """Other pages reuse this section; only the homepage passes the half-price offer. enquire (pricing page): bespoke options say "Enquire" and link to their full scope. artiseon.js sends every one of these buttons to the form on /contact/ with the option picked. Two cards, two options each. The radios pick which option's inclusions and button show (CSS only: art-ways in artiseon.css)."""
    def act(r, dark):
        ask = enquire and r["price"] == "Bespoke"
        return ((f'<a class="wy-more" href="{r["url"]}">See the full scope</a>' if ask else "") +
                btn("Enquire About This Option" if ask else r["cta"], "#enquiry" if ask else r["url"], kind="white" if dark else "primary", icon=False))
    cards = ""
    for n, w in enumerate(WAYS):
        dark = w.get("dark")
        opts = "".join(f"""<label><input type="radio" name="way-{n}"{' checked' if i == 0 else ''}><span class="name">{r["name"]}</span>
      <span class="price">{r["price"]}</span><span class="lead">{r["lead"]}</span></label>""" for i, r in enumerate(w["routes"]))
        panels = "".join(f"""<div class="wy-panel"><h4>What's included</h4>{check_list(r["items"], dark)}
      {act(r, dark)}</div>""" for r in w["routes"])
        cards += f"""<article class="wy-card{' dark' if dark else ''}"><h3>{w["title"]}</h3><p>{w["line"]}</p>
    <fieldset><legend class="visually-hidden">{w["choose"]}</legend>{opts}</fieldset>
    <div class="wy-panels">{panels}</div></article>"""
    return f"""<section id="pricing" class="art-ways mb--16"><div class="container"><div class="section-inner bg-white border-1">
  {offer}
  <div class="sh-head">{title_area("WAYS TO WORK", "<span>Choose the level of support</span> <span>your business needs</span>")}
    <p>Bespoke means we agree the scope, responsibilities and timeline with you first. <a href="/book-a-strategy-meeting/">Book a Strategy Meeting <span aria-hidden="true">→</span></a></p></div>
  <div class="wy-cards">{cards}</div>
  <div class="wy-promise"><div><h3>Evidence over promises</h3>
    <p>No responsible provider can guarantee a specific ranking or AI citation. Every programme starts from a measurement baseline, agrees the indicators that matter, reports progress and adjusts based on evidence.</p></div>
    {check_list(["Defined measurement baseline", "Agreed performance indicators", "AI visibility observations logged", "Attribution limitations disclosed"])}</div>
</div></div></section>"""


def build():
    schema = [{"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": DOMAIN + "/",
               "logo": DOMAIN + IMG + "/artiseon/logo-dark-text.png", "slogan": "Experts in SEO, AEO & GEO.",
               "description": "International search visibility and AI technology company delivering SEO, AEO, GEO and agentic AI search operations. Headquartered in Vadodara, Gujarat, India.",
               "address": {"@type": "PostalAddress", "addressLocality": "Vadodara", "addressRegion": "Gujarat", "addressCountry": "IN"}},
              {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": DOMAIN + "/"}]
    body = (hero() + partners() + your_team() + showcase() + how_it_works() + enquiry() + shift() + visuals.hub() +
            marquee() + industries() + ways_to_work(half_price()) +
            faq(FAQ_GENERAL[:7], schema_out=schema))
    return page("/", f"{BRAND} | International SEO, AEO, GEO & AI Search Growth",
                "Improve your visibility across Google and AI search. Explore managed SEO, AEO, GEO, agentic AI search operations and dedicated growth programmes.",
                body, active="/", schema=schema, body_cls="home-bg main-home onepage")
