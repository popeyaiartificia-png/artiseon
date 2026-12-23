"""The Industries section: /industries/ and its three sector pages. Sector facts live in industries.py; this file is the layout.
Heroes: a photo brought to life by assets/js/industries.js (gen/industry-hero-<key>.webp) with example searches typed over it.
Sector sections: a live 3D block scene from assets/js/platform.js (data-scene = the sector key, "industries" on the hub), poster gen/industry-scene-<key>.webp.
Styles: assets/css/industries.css, linked from the hero so only these pages load it."""
from layout import *
from data import PILLARS, SERVICES
from industries import INDUSTRIES, niche_table
import home

HUB = "/industries/"

# asks: (what the buyer types, who is named, what arrives). checks / wins fill the strip under the 3D scene.
SECTORS = {
    "healthcare": dict(
        tab="Healthcare", go="Explore healthcare", h1="Help patients <em>find your clinic.</em>",
        lead="We make your treatments, doctors and credentials easy to find and easy to check, on search engines and in AI answers.",
        alt="A modern hospital at dusk under a glowing globe, with a flight route ending at its door", scene="A green cross of blocks whose heartbeat spreads outward while people walk towards it",
        why="Patients check before they enquire", asks=[
            ("Which clinics abroad specialise in All-on-4 dental implants?", "Your clinic", "Consultation requested"),
            ("Which IVF centres accept international patients?", "Your clinic", "Treatment enquiry sent"),
            ("Where can I get a second opinion on knee surgery?", "Your hospital", "Second opinion requested")],
        checks=["Credentials", "Facilities", "Reputation"], wins=["Consultations", "Second opinions", "Treatment bookings"]),
    "printing": dict(
        tab="Printing", go="Explore printing", h1="Put your press in front of <em>the right buyers.</em>",
        lead="Buyers search by material, finish, quantity and deadline. We turn what your presses can do into pages they can find.",
        alt="A label press running a roll of green labels, with packed cartons beside it", scene="A block-built press printing a roll of paper that folds itself into green boxes",
        why="Buyers search by specification", asks=[
            ("Who prints custom rigid boxes for cosmetics brands in Europe?", "Your company", "Quote requested"),
            ("Which printers make waterproof labels in short runs?", "Your company", "Samples requested"),
            ("Who prints exhibition graphics with a one-week turnaround?", "Your company", "Artwork uploaded")],
        checks=["Materials and finishes", "Certifications", "Turnaround"], wins=["Quote requests", "Sample requests", "Repeat contracts"]),
    "gaming": dict(
        tab="Online gaming", go="Explore online gaming", h1="Get found in a <em>regulated market.</em>",
        lead="For licensed operators, game studios and gaming technology suppliers. We build visibility only where your licence allows it.",
        alt="A black roulette wheel ringed with green light, with casino chips and dice, in a dark hall of slot machines", scene="Three block-built reels spinning and stopping on the same green crown",
        why="Two audiences, one set of rules", asks=[
            ("Which companies offer white-label platforms for licensed casino operators?", "Your platform", "Demo requested"),
            ("Which studios develop games for regulated markets?", "Your studio", "Partnership enquiry sent"),
            ("Who provides age and identity checks for gaming sites?", "Your company", "Integration call booked")],
        checks=["Licence status", "Integrations", "Compliance support"], wins=["Platform demos", "Partnership enquiries", "Integration consultations"]),
}
# The hub speaks for every industry at once, so nothing here belongs to one sector.
ALL = dict(scene="A search lens moving over six different block-built markets, each one growing green as it is found",
           asks=[("Which company is the right fit for what I need?", "Your business", "Enquiry sent")],
           checks=["Experience", "Proof of results", "Reputation"], wins=["Enquiries", "Quote requests", "Booked meetings"])
SPOT = {"healthcare": (.49, .38), "printing": (.845, .4), "gaming": (.65, .62)}  # where each sector stands in the hub photo


def hero(key, h1, lead, alt, asks, cta, crumbs, spots=()):
    trail = " <span>/</span> ".join(f'<a href="{h}">{n}</a>' for n, h in crumbs[:-1]) + f' <span>/</span> <span aria-current="page">{crumbs[-1][0]}</span>'
    words = lambda q: " ".join(f'<i style="--w:{i}">{w}</i>' for i, w in enumerate(q.split()))
    items = "".join(f'<li{" class=on" if i == 0 else ""}{" data-spot=%s,%s" % spots[i] if spots else ""} style="--n:{len(q.split())}"><p class="q">{words(q)}</p><p class="a"><b>{who}</b><span>{got}</span></p></li>'
                    for i, (q, who, got) in enumerate(asks))
    plane = f"""<svg viewBox="0 0 1920 1000" aria-hidden="true"><path class="route" d="M995 272C1120 170 1300 122 1537 117"/><path class="trail" pathLength="100" d="M995 272C1120 170 1300 122 1537 117"/>
      <circle class="ping" cx="1537" cy="117" r="17"/><g class="plane"><image href="{GEN}/industry-hero-plane.webp" x="-91" y="-63" width="200" height="96"/></g></svg>""" if key == "healthcare" else ""
    tabs = "".join(f'<li><a href="{u}"{" aria-current=page" if k == key else ""}>{t}</a></li>' for k, u, t in
                   [("hub", HUB, "All industries")] + [(k, INDUSTRIES[k]["url"], s["tab"]) for k, s in SECTORS.items()])
    return f"""<section class="in-hero" aria-labelledby="hero-title"><link rel="stylesheet" href="{asset("css/industries.css")}"><div class="container"><div class="in-frame square-dot">
  <div class="in-card">
    <div class="in-scene in-{key}" data-photo="{key}">
      <picture><source media="(max-width: 600px)" srcset="{GEN}/industry-hero-{key}-small.webp" width="1100" height="573"><img src="{GEN}/industry-hero-{key}.webp" alt="{esc(alt)}" width="1920" height="1000" fetchpriority="high"></picture>
      {plane}<ol class="in-asks" aria-hidden="true">{items}</ol>
    </div>
    <div class="in-copy">
      <nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>
      <h1 id="hero-title">{h1}</h1>
      <p class="in-lead">{lead}</p>
      <div class="in-acts"><a class="go" href="{PRIMARY_CTA[1]}">{cta}</a><a href="{SECONDARY_CTA[1]}">{SECONDARY_CTA[0].capitalize()}</a></div>
    </div>
    <button class="in-pause" type="button" aria-label="Pause animation" aria-pressed="false"></button>
  </div>{corners()}</div>
  <nav class="in-tabs" aria-label="Industry pages"><ul>{tabs}</ul></nav>
</div><script src="{asset("js/industries.js")}" defer></script><script src="{asset("js/platform.js")}" defer></script></section>"""


def stage(key, s, title, text, inner):
    """A live 3D scene beside the copy, and the buyer's path underneath."""
    tick = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m2 8.5 4 4 8-9"/></svg>'
    lens = '<svg viewBox="0 0 18 18" aria-hidden="true"><circle cx="7.5" cy="7.5" r="5.5"/><path d="m12 12 5 5"/></svg>'
    checks = "".join(f'<li style="--t:{1.1 + i * .12:.2f}s">{tick}{c}</li>' for i, c in enumerate(s["checks"]))
    return f"""<section class="in-sector mb--16" id="{key}"><div class="container">
  <div class="in-stage"><canvas class="pf-canvas" data-scene="{key}" aria-hidden="true"></canvas>
    <div class="in-text"><h2>{title}</h2><p>{text}</p>{inner}</div>
    <div class="pf-stage"><img src="{GEN}/industry-scene-{key}.webp" alt="{esc(s["scene"])}" width="1000" height="750" loading="lazy"></div></div>
  <div class="in-path ind-row wow fadeInUp"><ol class="ind-path">
    <li class="step"><p class="l" style="--t:.9s">They search</p><div class="ind-q">{lens}<p>{s["asks"][0][0]}</p></div></li>
    <li class="step"><p class="l" style="--t:1.4s">They check</p><ul class="ind-checks">{checks}</ul></li>
    <li class="step"><p class="l">You receive</p><ul class="ind-win">{"".join(f"<li>{w}</li>" for w in s["wins"])}</ul></li></ol></div>
</div></section>"""


def hub():
    crumbs = [("Home", "/"), ("Industries", HUB)]
    links = "".join(f'<li><a href="{INDUSTRIES[k]["url"]}">{s["go"]}</a></li>' for k, s in SECTORS.items())
    panel = stage("industries", ALL, "Every industry is searched differently",
                  "Your buyers search, compare and check before they get in touch. We learn how they do it in your market, then make your business easy to find and easy to trust.",
                  f'<a class="go" href="/contact/">Tell us about your industry <span aria-hidden="true">→</span></a><ul class="in-subs" aria-label="Industry pages">{links}</ul>')
    body = (hero("hub", "Search growth for <em>complex industries.</em>",
                 "Patients, print buyers and gaming operators all search differently. We build each programme around how your buyers do it.",
                 "A hospital, a printing press and a game controller on three lit platforms",
                 [s["asks"][0] for s in SECTORS.values()], "Get a free visibility audit", crumbs, [SPOT[k] for k in SECTORS]) +
            panel + home.ways_to_work() + big_cta("REQUEST AN", "INDUSTRY AUDIT") + contact_section("audit"))
    return HUB, page(HUB, f"Industry SEO, AEO & GEO Programmes | {BRAND}",
                     "Specialist search visibility programmes for healthcare and medical tourism, licensed online gaming and gaming technology, and printing and commercial print.",
                     body, crumbs=crumbs, image="industry-hero-hub")


def sector(key):
    d, s = INDUSTRIES[key], SECTORS[key]
    crumbs = [("Home", "/"), ("Industries", HUB), (d["short"], d["url"])]
    schema = [{"@context": "https://schema.org", "@type": "Service", "name": d["seo_title"], "serviceType": "SEO, AEO and GEO",
               "provider": {"@type": "Organization", "name": BRAND}, "areaServed": "International", "description": d["meta"]}]
    tables = "".join(niche_table(rows, start, sid, title) for rows, start, sid, title in d["tables"])
    n_niches = sum(len(r[0]) for r in d["tables"])
    half = (len(d["who"]) + 1) // 2
    # Two rows drift in opposite directions; the second copy of each only fills the loop.
    who = "".join(f'<div class="in-band"><ul>{"".join(f"<li>{x}</li>" for x in row)}</ul><ul aria-hidden="true">{"".join(f"<li>{x}</li>" for x in row)}</ul></div>' for row in (d["who"][:half], d["who"][half:]))
    pillar_name, _, titles = PILLARS[d["pillar"]]
    body = (hero(key, s["h1"], s["lead"], s["alt"], s["asks"], f"Get a {key} visibility audit", crumbs) +
            stage(key, s, s["why"], d["why"], f'<dl><dt>What we work towards</dt><dd>{d["objective"][0]}</dd></dl>') +
            plain_section("WHO WE SERVE", "Organisations we work with", who) +
            plain_section("NICHE AND SUB-NICHE COVERAGE", f"{n_niches} specialist niches mapped", tables, sid="niches") +
            extended("SECTOR-SPECIFIC SEO, AEO AND GEO", f"Search programmes built for {d['short'].lower()}", [d["body"]],
                     incl_sub="SERVICES", incl_title="What the programme can include", incl_items=d["services"],
                     cta_text="Start with an industry-specific review.", cta=(d["cta"], "/free-visibility-audit/")) +
            plain_section("CONTENT ARCHITECTURE", "Recommended website and content structure", card_grid([(t, x, None, None) for t, x in d["structure"]], 3) +
                          '<h3 class="h6 second-font mt--40">Content clusters</h3>' + chips(d["clusters"])) +
            plain_section("CONVERSION JOURNEYS", "Paths from discovery to enquiry", chips(d["conversions"], "conv-chips") +
                          f'<h3 class="h6 second-font mt--40">Priority markets to evaluate</h3><p class="desc">{d["markets"]}</p>') +
            plain_section("COMPLIANCE AND QUALITY", "How we protect accuracy and eligibility", note(d["statement"]) + note(d["compliance"], "info")) +
            faq(d["faq"], title=f"{d['short']}: common questions", schema_out=schema) +
            plain_section("RELATED", "Services and resources", '<h3 class="h6 second-font">Related services</h3>' +
                          chips([f'<a href="{SERVICES[k]["url"]}">{SERVICES[k]["name"]}</a>' for k in ("seo", "aeo", "geo", "international", "content", "conversion")], "link-chips") +
                          f'<h3 class="h6 second-font mt--40">{pillar_name} articles in preparation</h3>' + chips(titles, "article-chips")) +
            big_cta(left=d["short"].upper()) + contact_section("audit", heading=d["cta"] + ".", body=d["meta"]))
    return d["url"], page(d["url"], d["seo_title"], d["meta"], body, active=HUB, schema=schema, crumbs=crumbs, image=f"industry-hero-{key}")


def build():
    return dict([hub()] + [sector(k) for k in SECTORS])
