"""/pricing/: the 50% offer in the hero, then the spend form, the pricing cards and an enquiry form.
The form and the cards are the homepage's own (home.half_price, home.ways_to_work).
Styles: assets/css/platform.css for the hero frame, assets/css/pricing.css for the rest."""
from layout import *
from data import WAYS
import home

URL = "/pricing/"
TABS = [("#half-price", "Cut costs by 50%", "You already pay for search"), ("#pricing", "Pricing", "Audits and managed programmes"),
        ("#enquiry", "Enquiry", "Ask before you choose")]


def block():
    """100 cubes, 5 x 5 x 4: your spend today. The top 50 lift off, the 50 left turn green (pricing.css). Only visible faces are drawn."""
    at = lambda i, j, k: f"{210 + (i - j) * 34},{226 + (i + j) * 19 - k * 36}"
    face = lambda cls, quads: f'<path class="{cls}" d="' + "".join("M" + "L".join(at(*p) for p in q) + "Z" for q in quads) + '"/>'
    half = lambda lo: (face("t", [((i, j, lo + 2), (i + 1, j, lo + 2), (i + 1, j + 1, lo + 2), (i, j + 1, lo + 2)) for i in range(5) for j in range(5)]) +
                       face("l", [((i, 5, k), (i + 1, 5, k), (i + 1, 5, k + 1), (i, 5, k + 1)) for i in range(5) for k in (lo, lo + 1)]) +
                       face("r", [((5, j, k), (5, j + 1, k), (5, j + 1, k + 1), (5, j, k + 1)) for j in range(5) for k in (lo, lo + 1)]))
    label = lambda y, text: f'<g class="lab"><path d="M392 {y}h34"/><text x="440" y="{y - 14}">{text}</text><text class="n" x="437" y="{y + 40}">50%</text></g>'
    return f"""<svg class="pr-block" viewBox="0 0 600 440" role="img" aria-label="A block of 100 cubes stands for what you spend now. We cut 50 of them. You pay us for the other 50.">
      <g class="keep">{half(0)}</g><g transform="translate(0 -84)"><g class="cut">{half(2)}</g></g>{label(88, "We cut")}{label(296, "You pay us")}</svg>"""


def hero():
    tabs = "".join(f'<li><a href="{h}"><b>{t}</b><span>{d}</span></a></li>' for h, t, d in TABS)
    return f"""<section class="pf-hero pr-hero" aria-labelledby="hero-title"><link rel="stylesheet" href="{asset("css/platform.css")}"><link rel="stylesheet" href="{asset("css/pricing.css")}"><div class="container">
  <div class="pf-frame square-dot"><div class="pf-card">
    <div class="pf-copy">
      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> <span>/</span> <span aria-current="page">Pricing</span></nav>
      <h1 id="hero-title">Whatever you spend on search, <em>we cut it by 50%.*</em></h1>
      <p class="pf-desc">Show us proof of what you pay now and we will cut it down. Not paying anyone yet? See our pricing, or send an enquiry.</p>
      <div class="pf-acts"><a class="pf-go" href="#half-price">Cut my costs by 50%</a><a href="#pricing">See pricing</a></div>{HP_TERMS}
    </div>
    <div class="pf-stage">{block()}</div>
  </div>
  <nav class="pr-tabs" aria-label="On this page"><ul>{tabs}</ul></nav>{corners()}</div>
</div></section>"""


def build():
    routes = [r["name"] for w in WAYS for r in w["routes"]] + ["Not sure yet"]
    body = (hero() +
            f'<section id="half-price" class="pr-offer mb--16"><div class="container"><div class="section-inner bg-white">{home.half_price()}</div></div></section>' +
            home.ways_to_work(enquire=True) +
            enquiry("Ask us about pricing", "Tell us which option you are considering and what you need from it. We agree the scope with you before you commit.", routes))
    return {URL: page(URL, f"Pricing: Cut Your Search Spend by 50% | {BRAND}",
                      "Show us what you spend on SEO, AEO or GEO now and we cut it by 50%. Compare our audits and managed programmes, or send a pricing enquiry.",
                      body, crumbs=[("Home", "/"), ("Pricing", URL)])}
