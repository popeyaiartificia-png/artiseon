"""/services/: the twelve services in brief, in three groups of four, then the ready-made programmes.
Hero: the photo gen/banner-services.webp brought to life by assets/js/industries.js (data-photo="services"), one screen lit per discipline
(data-spot: x, y of the light, how far the rest dims).
Styles: assets/css/industries.css for the hero frame, assets/css/services.css for the rest. Thumbnails: gen/svc-<key>.webp, 4:3 crops of the service banners."""
from layout import *
from data import FAQ_GENERAL, PROGRAMMES, SERVICES
import re
import home

HUB = "/services/"

# id, tab, heading, line, services: (key in data.SERVICES, title, one plain sentence). The first of each four is the large card.
GROUPS = [
    ("search-engines", "Search engines", "Get found on search engines", "The groundwork that helps Google find, read and rank your pages.", [
        ("seo", "Search engine optimisation (SEO)", "We improve your pages, structure and links so the right buyers can find you."),
        ("technical", "Technical SEO", "We fix the speed, crawling and indexing problems that hold your pages back."),
        ("local", "Local SEO", "We help nearby customers find each of your locations."),
        ("international", "International SEO", "We plan the countries, languages and pages you need to sell abroad.")]),
    ("answers", "Answers and content", "Give buyers a clear answer", "Useful pages that settle a buyer's questions and make it easy to get in touch.", [
        ("aeo", "Answer engine optimisation (AEO)", "We turn your expertise into clear answers that search and AI tools can find and use."),
        ("content", "Content strategy", "We plan the guides, comparisons and service pages your buyers look for."),
        ("programmatic", "Programmatic SEO", "We build useful pages at scale from your product or location data."),
        ("conversion", "Conversion and lead systems", "We improve landing pages, forms and follow-up so more visits become enquiries.")]),
    ("ai-search", "AI search", "Show up in AI search", "Buyers now ask ChatGPT and Gemini who to use. We work on what those tools can learn about you.", [
        ("geo", "Generative engine optimisation (GEO)", "We make your facts, sources and expertise consistent, so AI tools can describe you accurately."),
        ("ai-search", "AI search visibility", "We record where AI answers name you, cite you or leave you out."),
        ("llm-ads", "LLM ads", "We run paid placements in AI assistants, where the platform and your market allow them."),
        ("pr", "Digital PR and authority", "We build mentions and references in publications your buyers trust.")]),
]
# One per screen, left to right: what the buyer types, the discipline, what happens, where its light is centred (the outer two sit wide, so the middle screen dims).
ASKS = [("custom box printer", "SEO", "Found in the results", (.44, .60)), ("Who prints custom boxes?", "AEO", "Given as the answer", (.71, .58)),
        ("Shortlist three box printers", "GEO", "Named by AI", (.98, .60))]


def hero():
    words = lambda q: " ".join(f'<i style="--w:{i}">{w}</i>' for i, w in enumerate(q.split()))
    asks = "".join(f'<li{" class=on" if i == 0 else ""} data-spot="{x},{y},.75" style="--n:{len(q.split())}"><p class="q">{words(q)}</p><p class="a"><b>{who}</b><span>{got}</span></p></li>'
                   for i, (q, who, got, (x, y)) in enumerate(ASKS))
    tabs = f'<li><a href="{HUB}" aria-current="page">All services</a></li>' + "".join(f'<li><a href="#{sid}">{tab}</a></li>' for sid, tab, *_ in GROUPS)
    return f"""<section class="in-hero" aria-labelledby="hero-title"><link rel="stylesheet" href="{asset("css/industries.css")}"><link rel="stylesheet" href="{asset("css/services.css")}"><div class="container"><div class="in-frame square-dot">
  <div class="in-card">
    <div class="in-scene in-services" data-photo="services">
      <picture><source media="(max-width: 600px)" srcset="{GEN}/banner-services-small.webp" width="1100" height="573"><img src="{GEN}/banner-services.webp" alt="Three glass screens on a desk: a search results page, a highlighted answer card and an AI chat reply" width="1920" height="1000" fetchpriority="high"></picture>
      <ol class="in-asks" aria-hidden="true">{asks}</ol>
    </div>
    <div class="in-copy">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Services</span></nav>
      <h1 id="hero-title">Get found wherever <em>buyers search.</em></h1>
      <p class="in-lead">Twelve services to help you show up on search engines, in direct answers and in AI tools.</p>
      <div class="in-acts"><a class="go" href="{PRIMARY_CTA[1]}">Get a free visibility audit</a><a href="{SECONDARY_CTA[1]}">{SECONDARY_CTA[0].capitalize()}</a></div>
    </div>
    <button class="in-pause" type="button" aria-label="Pause animation" aria-pressed="false"></button>
  </div>{corners()}</div>
  <nav class="in-tabs" aria-label="Service groups"><ul>{tabs}</ul></nav>
</div><script src="{asset("js/industries.js")}" defer></script></section>"""


def group(sid, _, title, line, items):
    (key, name, brief), *rest = items
    s = SERVICES[key]
    rows = "".join(f"""<li class="wow fadeInUp" data-wow-delay=".{i}s"><a class="sv-row" href="{SERVICES[k]["url"]}"><span class="sv-pic"><img src="{GEN}/svc-{k}.webp" alt="" width="480" height="360" loading="lazy"></span>
      <span><h3>{n}</h3><p>{b}</p></span><i aria-hidden="true">→</i></a></li>""" for i, (k, n, b) in enumerate(rest, 1))
    return f"""<section class="sv-group mb--16" id="{sid}"><div class="container"><div class="section-inner bg-white border-1">
  <div class="sv-head"><h2>{title}</h2><p>{line}</p></div>
  <div class="sv-cols"><a class="sv-lead" href="{s["url"]}"><img src="{GEN}/{s["banner"]}.webp" alt="" width="1920" height="1000" loading="lazy">
    <span class="sv-copy"><h3>{name}</h3><p>{brief}</p><b>See the service <i aria-hidden="true">→</i></b></span></a>
  <ul class="sv-rows">{rows}</ul></div>
</div></div></section>"""


def programmes():
    whole = lambda n: re.sub(r"(\w+-\w+)", r"<span>\1</span>", n)  # "Multi-Location" never breaks at its hyphen
    cards = "".join(f'<li class="wow fadeInUp" data-wow-delay=".{i}s"><h3>{whole(n)}</h3><p>{who}</p>{check_list(items, True)}</li>' for i, (n, who, items) in enumerate(PROGRAMMES, 1))
    sectors = "".join(f'<a href="{u}">{t} <span aria-hidden="true">→</span></a>' for t, u in
                      [("Healthcare", "/industries/healthcare-medical-tourism/"), ("Printing", "/industries/printing-commercial-print/"), ("Online gaming", "/industries/online-gaming/")])
    return f"""<section class="sv-group sv-progs mb--16" id="programmes"><div class="container"><div class="section-inner border-1">
  <div class="sv-head"><h2>Or combine them in one programme</h2><p>Four starting points. We agree the scope and price with you after an audit.</p></div>
  <ul class="sv-prog">{cards}</ul>
  <div class="sv-foot"><a class="go" href="{SECONDARY_CTA[1]}">{SECONDARY_CTA[0].capitalize()}</a><p>See how it works in your sector: {sectors}</p></div>
</div></div></section>"""


def build():
    schema = [{"@context": "https://schema.org", "@type": "ItemList", "name": f"{BRAND} services", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "url": DOMAIN + SERVICES[k]["url"]} for i, (k, n, _) in enumerate([x for g in GROUPS for x in g[4]], 1)]}]
    body = hero() + "".join(group(*g) for g in GROUPS) + programmes() + home.ways_to_work() + faq(FAQ_GENERAL[:6], schema_out=schema) + enquiry()
    return {HUB: page(HUB, f"SEO, AEO & GEO Services | {BRAND}",
                      "Twelve search services in brief: SEO, AEO, GEO, AI search visibility, LLM ads, technical, local and international SEO, content, digital PR, programmatic SEO and conversion systems.",
                      body, schema=schema, crumbs=[("Home", "/"), ("Services", HUB)], image="banner-services")}
