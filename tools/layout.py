"""Shared page shell + reusable sections, built on the Agenio template markup."""
import json, html
from pathlib import Path
from faq_art import scene

# ---- Placeholders from the content master: replace before publishing ----
BRAND = "Artiseon"
DOMAIN = "https://[DOMAIN]"
EMAIL = "[EMAIL]"
PHONE = "+91 91044 88859"
BOOKING_URL = "[BOOKING URL]"
FORM_ENDPOINT = "[FORM ENDPOINT]"

A = "/assets"
IMG = f"{A}/images"
GEN = f"{IMG}/artiseon/gen"

PRIMARY_CTA = ("Request a Free Visibility Audit", "/free-visibility-audit/")
SECONDARY_CTA = ("Book a Strategy Meeting", "/book-a-strategy-meeting/")

# ---------------- navigation (content master section 4) ----------------
SEARCH_SERVICES = [
    ("SEO Services", "/services/seo/"),
    ("AEO Services", "/services/answer-engine-optimization/"),
    ("GEO Services", "/services/generative-engine-optimization/"),
    ("AI Search Visibility", "/services/ai-search-visibility/"),
    ("LLM Ads", "/services/llm-ads/"),
    ("Technical SEO", "/services/technical-seo/"),
    ("Local SEO", "/services/local-seo/"),
    ("International SEO", "/services/international-seo/"),
    ("Content Strategy", "/services/content-strategy/"),
    ("Digital PR and Authority", "/services/digital-pr-authority/"),
    ("Programmatic SEO", "/services/programmatic-seo/"),
    ("Conversion and Lead Systems", "/services/search-conversion-systems/")]
ENGAGEMENT = [
    ("Free Visibility Audit", "/free-visibility-audit/"),
    ("Comprehensive Paid Audit", "/comprehensive-search-audit/"),
    ("Managed AI Search Programme", "/managed-ai-search-growth/"),
    ("Dedicated Manager Programme", "/dedicated-search-growth-management/"),
    ("Enterprise and Multi-location Programme", "/services/#programmes")]

# /services/ sections (not the menu): the taxonomy's three sectors and the 12 sub-niches of its "first-wave focus" table.
SERVICE_SECTORS = [
    ("Specialised healthcare and medical tourism", [
        ("Dental implant centres", "/services/#dental-implant-centres"),
        ("IVF groups", "/services/#ivf-groups"),
        ("Cosmetic surgery groups", "/services/#cosmetic-surgery-groups"),
        ("Medical tourism facilitators", "/services/#medical-tourism-facilitators")], "/services/#healthcare"),
    ("Printing and commercial print", [
        ("Packaging printers", "/services/#packaging-printers"),
        ("Label manufacturers", "/services/#label-manufacturers"),
        ("Commercial printers", "/services/#commercial-printers"),
        ("Large-format and display printers", "/services/#large-format-printers")], "/services/#printing"),
    ("Online casino and online gaming", [
        ("B2B platform providers", "/services/#b2b-platform-providers"),
        ("Game studios", "/services/#game-studios"),
        ("Identity and compliance technology", "/services/#identity-compliance-technology"),
        ("Payment and data suppliers", "/services/#payment-data-suppliers")], "/services/#gaming")]

# (label, url, columns); a column is (title, links) or (title, links, title url).
# Industries: the three sectors, each with its main sub-industries. The #anchors are the niche names in industries.py, slugged by niche_table().
NAV = [
    ("Platform", "/platform/", [("Platform", [
        ("Autonomous Search Visibility Engine", "/platform/"),
        ("AI SEO Agents", "/platform/ai-seo-agents/"),
        ("AI Visibility Intelligence", "/platform/ai-visibility-intelligence/"),
        ("Content Operations", "/platform/content-operations/"),
        ("Technical SEO Automation", "/platform/technical-seo-automation/"),
        ("Client Reporting", "/platform/client-reporting/"),
        ("Human-Supervised Delivery", "/platform/human-supervised-delivery/")])]),
    ("Services", "/services/", [
        ("Services", SEARCH_SERVICES),
        ("Engagement", ENGAGEMENT),
        ("Technology", [
            ("AI Automation", "/technology-and-automation/#ai-automation"),
            ("CRM and ERP Systems", "/technology-and-automation/#crm-erp"),
            ("Business Process Automation", "/technology-and-automation/#erp"),
            ("Custom Websites and Web Applications", "/technology-and-automation/#websites"),
            ("Integrations and Data Systems", "/technology-and-automation/#integrations")])]),
    ("Industries", "/industries/", [
        ("Healthcare and Medical Tourism", [
            ("Cosmetic and plastic surgery", "/industries/healthcare-medical-tourism/#cosmetic-and-plastic-surgery-centres"),
            ("Dental implants", "/industries/healthcare-medical-tourism/#dental-implant-and-full-mouth-rehabilitation-centres"),
            ("Hair restoration", "/industries/healthcare-medical-tourism/#hair-restoration-clinics"),
            ("IVF and fertility", "/industries/healthcare-medical-tourism/#ivf-and-fertility-centres"),
            ("Orthopaedics", "/industries/healthcare-medical-tourism/#orthopaedic-and-musculoskeletal-hospitals"),
            ("Cancer care", "/industries/healthcare-medical-tourism/#oncology-and-specialist-cancer-centres"),
            ("Medical tourism facilitators", "/industries/healthcare-medical-tourism/#medical-tourism-facilitators-and-patient-coordinators"),
            ("All healthcare sub-industries", "/industries/healthcare-medical-tourism/#niches")], "/industries/healthcare-medical-tourism/"),
        ("Online Gaming and Gaming Technology", [
            ("Licensed casino operators", "/industries/online-gaming/#licensed-online-casino-operators"),
            ("Sportsbook and betting operators", "/industries/online-gaming/#licensed-sportsbook-and-betting-operators"),
            ("iGaming platform providers", "/industries/online-gaming/#igaming-platform-and-turnkey-providers"),
            ("Game studios", "/industries/online-gaming/#game-studios-and-content-developers"),
            ("Affiliate publishers", "/industries/online-gaming/#affiliate-publishers-and-comparison-websites"),
            ("Identity and compliance technology", "/industries/online-gaming/#player-identity-verification-and-compliance-technology"),
            ("Gaming payments", "/industries/online-gaming/#payments-and-financial-technology-for-gaming"),
            ("All gaming sub-industries", "/industries/online-gaming/#niches")], "/industries/online-gaming/"),
        ("Printing and Commercial Print", [
            ("Commercial printing", "/industries/printing-commercial-print/#commercial-printing-companies"),
            ("Packaging printing", "/industries/printing-commercial-print/#packaging-printing-companies"),
            ("Label printing", "/industries/printing-commercial-print/#label-printing-companies"),
            ("Large-format and display printing", "/industries/printing-commercial-print/#large-format-and-display-printing-companies"),
            ("Screen and specialty printing", "/industries/printing-commercial-print/#screen-and-specialty-printing-companies"),
            ("Textile and fabric printing", "/industries/printing-commercial-print/#textile-and-fabric-printing-companies"),
            ("Industrial 3D printing", "/industries/printing-commercial-print/#industrial-and-commercial-3d-printing-companies"),
            ("All printing sub-industries", "/industries/printing-commercial-print/#niches")], "/industries/printing-commercial-print/")]),
    ("Pricing", "/pricing/", None),
    ("Resources", "/resources/", [("Resources", [
        ("Insights and Blog", "/insights/"),
        ("SEO Guides", "/insights/#seo"),
        ("AEO Guides", "/insights/#aeo"),
        ("GEO Guides", "/insights/#geo"),
        ("Industry Research", "/insights/#industry"),
        ("Case Studies", "/case-studies/"),
        ("FAQs", "/resources/#faqs"),
        ("Glossary", "/resources/#glossary")])]),
    ("About", "/about/", None),
    ("Contact", "/contact/", None),
]

# One line under a dropdown title, keyed by its label. Labels not listed here show the title only.
NAV_DESC = {
    "Autonomous Search Visibility Engine": "Coordinates SEO, AEO and GEO workflows across your website.",
    "AI SEO Agents": "Ten specialised agents for research, audits, content and reporting.",
    "AI Visibility Intelligence": "Tracks brand mentions and cited URLs in AI answers.",
    "Content Operations": "Supports briefs, drafts, updates and content refreshes.",
    "Technical SEO Automation": "Finds technical issues and ranks them by impact, effort and risk.",
    "Client Reporting": "Shows completed work, approvals and search performance in one place.",
    "Human-Supervised Delivery": "Sensitive changes need human review and explicit approval.",
}


def esc(s):
    return html.escape(s, quote=True)


def arrows(n=5, fixed=True, img="button-arrow-2.svg"):
    first = f'<span class="fixed-arrow"><img src="{IMG}/icon/button-arrow-fixed.svg" alt=""></span>' if fixed else ""
    rest = "".join(f'<span><img src="{IMG}/icon/{img}" alt=""></span>' for _ in range(n - (1 if fixed else 0)))
    return f'<div class="inner"><div class="icon">{first}{rest}</div></div>'


def btn(label, href, kind="primary", icon=True, cls=""):
    if kind == "white":
        return f'<a href="{href}" class="wpr-btn btn-white {cls}">{label}</a>'
    if not icon:
        return f'<a href="{href}" class="wpr-btn btn-primary {cls}">{label}</a>'
    return f'<a href="{href}" class="wpr-btn btn-primary with-icon {cls}">{arrows()}{label}</a>'


def corners(*pos):
    pos = pos or ("top-left", "bottom-left", "top-right", "bottom-right")
    return "".join(f'<span class="square-shape {p}"></span>' for p in pos)


def bottom_shape():
    return f'<div class="bottom-shape-area square-dot"><img src="{IMG}/about/shape-02.svg" alt="">{corners()}</div>'


def title_area(sub, title, center=False, cls="", extra=""):
    c = " center-style" if center else ""
    return (f'<div class="section-title-area{c}"><p class="sub-title">{sub}</p>'
            f'<h2 class="section-title second-font font-semi-bold text-normal {cls}">{title}</h2>{extra}</div>')


CHECK = (f'<img src="{IMG}/why-choose/check-01.svg" alt="">')
CHECK_DARK = (f'<img src="{IMG}/why-choose/check-03.svg" alt="">')


def check_list(items, dark=False):
    c = CHECK_DARK if dark else CHECK
    return "<ul>" + "".join(f"<li>{c} {i}</li>" for i in items) + "</ul>"


GREEN_TICK = ('<span class="included-check"><svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 20 20" fill="none">'
              '<path d="M19.94 7.34c.34 1.26-.92 2.61-1.08 3.83-.17 1.26.68 2.89.05 3.98-.62 1.09-2.47 1.17-3.47 1.94-.98.75-1.52 2.52-2.78 2.85-1.26.34-2.61-.92-3.83-1.08-1.26-.17-2.89.68-3.98.05-1.09-.62-1.17-2.47-1.94-3.47-.75-.97-2.52-1.52-2.85-2.78-.34-1.26.92-2.61 1.08-3.83.17-1.26-.68-2.89-.05-3.98.62-1.09 2.47-1.17 3.47-1.94C5.53 2.16 6.08.39 7.34.06c1.26-.34 2.61.92 3.83 1.08 1.26.17 2.89-.68 3.98-.05 1.09.62 1.17 2.47 1.94 3.47.75.97 2.52 1.52 2.85 2.78Z" fill="#98FF03"/>'
              '<path d="M12.85 8.18 8.31 12.73l-2.07-2.07" stroke="#111" stroke-width="1.36" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')


def included_list(items):
    return '<ul class="included-list">' + "".join(f"<li>{GREEN_TICK}{i}</li>" for i in items) + "</ul>"


def img(key, alt, cls="", w=None, lazy=True):
    width = f' width="{w}"' if w else ""
    ext = "svg" if key.startswith("dash-") else "webp"
    ld = ' loading="lazy"' if lazy else ""
    return f'<img src="{GEN}/{key}.{ext}" alt="{esc(alt)}"{width} class="{cls}"{ld}>'


# ---------------- head / header / footer ----------------
CSS = ["plugins/swiper.min.css", "plugins/metismenu.css", "vendor/bootstrap.min.css", "vendor/animate.css",
       "plugins/odometer.css", "style.css", "artiseon.css"]
FONTS = ["urbanist", "space-grotesk"]  # preloaded on every page; functions.php has the same list
JS = ["plugins/jquery.min.js", "plugins/bootstrap.min.js", "plugins/metismenu.js", "vendor/jqueryui.js",
      "vendor/waypoint.js", "plugins/swiper.js", "plugins/gsap.min.js", "plugins/scrolltigger.js",
      "plugins/smoothscroll.js", "vendor/split-text.js", "vendor/split-type.js", "vendor/wow.js",
      "vendor/text-plugin.js", "plugins/odometer.js", "main.js", "artiseon.js"]


def asset(path):
    """Asset URL tagged with the file's modified time, so browsers never reuse a stale cached copy."""
    f = Path(__file__).resolve().parent.parent / "artiseon-website" / "assets" / path
    return f"{A}/{path}?v={int(f.stat().st_mtime)}"


def head(title, desc, path, schema, image="og-image"):
    css = "".join(f'<link rel="stylesheet" href="' + asset("css/" + c) + '">' for c in CSS)
    fonts = "".join(f'<link rel="preload" href="{A}/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in FONTS)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{DOMAIN}{path}">
<meta property="og:image" content="{DOMAIN}{GEN}/{image}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{IMG}/artiseon/favicon.png">
<link rel="apple-touch-icon" href="{IMG}/artiseon/mascot.png">
{fonts}{css}
{ld}
</head>
"""


def _nav_desc(label):
    return f'<br><span class="item-desc">{NAV_DESC[label]}</span>' if label in NAV_DESC else ""


def _desktop_nav(active):
    link = '<a href="{1}">{0}</a>'.format
    out = []
    for label, href, sub in NAV:
        cls = "menu-item" + (" active" if href == active else "") + (" has-dropdown" if sub else "")
        a = f'<a class="main-element wpr-dropdown-main-element" href="{href}">{label.upper()}</a>'
        if not sub:
            out.append(f'<li class="{cls}">{a}</li>'); continue
        cols = "".join(
            f'<li class="mega-col"><p class="mega-title">{link(t, u[0]) if u else t}</p><ul>' +
            "".join(f'<li class="sub-menu-item"><a href="{h}" class="item-link link1">{l}{_nav_desc(l)}</a></li>' for l, h in links) +
            "</ul></li>" for t, links, *u in sub)
        out.append(f'<li class="{cls}">{a}<ul class="sub-menu mega cols-{len(sub)}">{cols}</ul></li>')
    return "".join(out)


def _mobile_nav():
    out = []
    for i, (label, href, sub) in enumerate(NAV):
        if not sub:
            out.append(f'<li class="menu-item"><a class="main-element" href="{href}">{label.upper()}</a></li>'); continue
        links = f'<li><a href="{href}" class="sub-menu">{label} overview</a></li>' + "".join(
            (f'<li class="m-group"><a href="{u[0]}" class="sub-menu">{t}</a></li>' if u else "") +
            "".join(f'<li><a href="{h}" class="sub-menu">{l}</a></li>' for l, h in ls) for t, ls, *u in sub)
        out.append(f'<li class="menu-item"><button class="main-element collapsed w-100 text-start bg-transparent border-0" '
                   f'data-bs-toggle="collapse" data-bs-target="#m{i}" aria-expanded="false" aria-controls="m{i}">{label.upper()}</button>'
                   f'<ul id="m{i}" class="collapse list-unstyled ps-3" data-bs-parent="#mobile-menu">{links}</ul></li>')
    return "".join(out)


def header(active):
    return f"""<a class="skip-link" href="#main">Skip to content</a>
<header class="header-style-one">
  <div class="header-top"><div class="container"><div class="header-top-inner"><p class="text text-center">International SEO, AEO and GEO programmes for businesses competing in modern search.</p></div></div></div>
  <div class="container"><div class="header-style-one-wrapper">
    <div class="left-area square-dot"><div class="logo-area"><a href="/" class="logo"><img src="{IMG}/artiseon/logo-dark-text.png" alt="{BRAND} - Experts in SEO, AEO and GEO" width="190"></a></div>{corners()}</div>
    <nav class="main-nav-area" aria-label="Main"><ul class="list-unstyled wpr-desktop-menu">{_desktop_nav(active)}</ul></nav>
    <div class="button-area-start square-dot">
      <a href="/free-visibility-audit/" class="wpr-btn btn-primary">Request Free Audit</a>
      <div class="menu-btn d-flex d-lg-none d-md-flex d-sm-flex" id="menu-btn" role="button" aria-label="Open menu"><span class="line one"></span><span class="line two"></span></div>
      {corners()}
    </div>
    <div id="side-bar" class="side-bar"><div class="sidebar-inner">
      <div class="mobile-menu-main"><nav class="nav-main mainmenu-nav" aria-label="Mobile"><ul class="list-unstyled wpr-desktop-menu" id="mobile-menu">{_mobile_nav()}</ul></nav></div>
      <div class="button-area"><a href="/free-visibility-audit/" class="wpr-btn btn-primary">Request Free Audit</a></div>
    </div></div>
  </div></div>
</header>
<main id="main">
"""


_MENU = {label: sub for label, _, sub in NAV}
FOOTER_COLS = [
    ("Search services", SEARCH_SERVICES),
    ("Engagement", ENGAGEMENT),
    ("Industries", [(t, u) for t, _, u in _MENU["Industries"]]),
    ("Platform & Technology", [("Autonomous Search Visibility Engine", "/platform/"), ("AI SEO Agents", "/platform/ai-seo-agents/"),
                               ("AI Visibility Intelligence", "/platform/ai-visibility-intelligence/"), ("Content Operations", "/platform/content-operations/"),
                               ("Technical SEO Automation", "/platform/technical-seo-automation/"), ("Human-Supervised Delivery", "/platform/human-supervised-delivery/"),
                               ("Client Reporting", "/platform/client-reporting/"), ("Technology and Automation", "/technology-and-automation/")]),
    ("Company & Resources", [("Pricing", "/pricing/"), ("About", "/about/"), ("Contact", "/contact/"), ("Book a Strategy Meeting", "/book-a-strategy-meeting/"),
                             ("Resources", "/resources/"), ("Insights", "/insights/"), ("Case Studies", "/case-studies/"),
                             ("FAQs", "/resources/#faqs"), ("Glossary", "/resources/#glossary")]),
]


def footer():
    cols = "".join(f'<div class="f-col"><p class="f-title">{t}</p><ul>' + "".join(f'<li><a href="{h}">{l}</a></li>' for l, h in links) + "</ul></div>"
                   for t, links in FOOTER_COLS)
    js = "".join(f'<script defer src="' + asset("js/" + j) + '"></script>' for j in JS)
    return f"""</main>
<footer class="wpr-footer-area">
  <div class="container"><div class="section-inner border-1">
    <div class="foot-cta square-dot">
      <h2 class="second-font font-semi-bold text-normal">Ready to understand your search visibility?</h2>
      <div class="foot-actions">{btn("Request a Free Audit", "/free-visibility-audit/")}{btn("Book a Strategy Meeting", "/book-a-strategy-meeting/", "white")}</div>
      {corners("bottom-left", "bottom-right")}
    </div>
    <div class="foot-main">
      <div class="foot-brand">
        <img src="{IMG}/artiseon/logo-light-text.png" alt="{BRAND}" width="210" loading="lazy">
        <p>{BRAND} is an international search visibility and AI technology company headquartered in Vadodara, Gujarat, India. We help organisations improve discoverability through SEO, AEO, GEO and AI-enabled search operations, supported by complementary automation and technology services.</p>
        <ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE.replace(" ", "")}">{PHONE}</a></li><li>Vadodara, Gujarat, India</li></ul>
      </div>
      <nav class="foot-links" aria-label="Footer">{cols}</nav>
    </div>
    <div class="foot-legal">
      <p>&copy; <span class="js-year">2026</span> {BRAND}. All Rights Reserved</p>
      <ul>
        <li><a href="/privacy-policy/">Privacy Policy</a></li>
        <li><a href="/terms/">Terms</a></li>
        <li><a href="/cookie-policy/">Cookie Policy</a></li>
        <li><a href="/disclaimers/">Regulated-sector Disclaimers</a></li>
      </ul>
    </div>
  </div></div>
</footer>
<button id="goTop" class="show" aria-label="Back to top"><span class="border-progress" style="--progress-angle: 360deg;"></span><span class="ic-wrap"><span class="icon"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M12 21V3M6 9l6-6 6 6"/></svg></span></span></button>
{offer_popup()}
{js}
</body>
</html>
"""


def page(path, title, desc, body, active=None, schema=(), crumbs=None, body_cls="home-bg", image="og-image"):
    schema = list(schema)
    if crumbs:
        schema.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{DOMAIN}{h}"} for i, (n, h) in enumerate(crumbs)]})
    return head(title, desc, path, schema, image) + f'<body class="{body_cls} overflow-x-visible">' + header(active or path) + body + footer()


# ---------------- reusable sections ----------------
def breadcrumb_banner(h1, desc, crumbs, eyebrow=None, extra=""):
    trail = " <span>/</span> ".join(f'<a href="{h}">{n}</a>' if i < len(crumbs) - 1 else f'<span aria-current="page">{n}</span>'
                                     for i, (n, h) in enumerate(crumbs))
    eb = f'<p class="hero-eyebrow">{eyebrow}</p>' if eyebrow else ""
    return f"""<section class="wpr-banner-area breadcrumb"><div class="container"><div class="banner-content-area">
  <nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>{eb}
  <h1 class="section-title text-normal wow scaleIn" data-wow-delay=".3s">{h1}</h1>
  <p class="desc">{desc}</p>{extra}
  <div class="bg-shape"><img src="{IMG}/banner/shape/bg-shape.svg" alt=""></div>
  <div class="banner-shape-area"><img src="{IMG}/banner/shape/shape-01.svg" width="200" alt="" class="one wow fadeInLeft" data-wow-delay=".3s"><img src="{IMG}/banner/shape/shape-02.svg" width="220" alt="" class="two wow fadeInLeft" data-wow-delay=".3s"></div>
</div></div></section>"""


def detail_intro(image_key, image_alt, paragraphs=(), sub_title=None, features=None, aside=""):
    """Render a wide image with an optional overview."""
    paras = "".join(f'<p class="desc mb--30">{p}</p>' for p in paragraphs)
    st = f'<h2 class="h5 wpr-service-details-title mb-30">{sub_title}</h2>' if sub_title else ""
    feats = included_list(features) if features else ""
    content = st + paras + feats + aside
    overview = f'<div class="service-overview"><div class="wpr-service-details-content mb-40">{content}</div></div>' if content else ""
    image_class = "image-area" if content else "image-area mb-0"
    return f"""<div class="services-details-banner"><div class="container"><div class="section-inner border-1 mb--16">
  <div class="{image_class}">{img(image_key, image_alt, lazy=False)}</div>
  {overview}
</div></div></div>"""


def extended(sub, title, right_paras, deliver_sub=None, deliver_title=None, cards=(), incl_sub=None, incl_title=None,
             incl_items=(), cta_text=None, cta=None, tags=(), sid=""):
    tags_html = ('<div class="service-tags-row">' + "".join(f'<a class="service-tag" href="{h}">{t}</a>' for t, h in tags) + "</div>") if tags else ""
    paras = "".join(f'<p class="desc{" mt--20" if i else ""}">{p}</p>' for i, p in enumerate(right_paras))
    deliver = ""
    if cards:
        deliver = (f'<div class="service-deliverables"><div class="service-deliverables-header"><p class="sub-title">{deliver_sub}</p>'
                   f'<h3 class="h5 second-font font-semi-bold text-normal">{deliver_title}</h3></div><div class="service-deliverables-grid">' +
                   "".join(f'<div class="deliverable-card"><div class="deliverable-number">{i:02d}</div><h4 class="deliverable-title">{t}</h4>'
                           f'{f"<p class=desc>{d}</p>" if d else ""}</div>' for i, (t, d) in enumerate(cards, 1)) + "</div></div>")
    incl = ""
    if incl_items:
        half = (len(incl_items) + 1) // 2
        cta_html = (f'<div class="included-cta"><p class="desc">{cta_text}</p>{btn(*cta)}</div>') if cta else ""
        incl = (f'<div class="service-included"><div class="service-included-header"><p class="sub-title">{incl_sub}</p>'
                f'<h3 class="h5 second-font font-semi-bold text-normal">{incl_title}</h3></div><div class="service-included-wrapper">'
                f'<div class="included-list-col">{included_list(incl_items[:half])}</div><div class="included-list-col">{included_list(incl_items[half:])}</div>{cta_html}</div></div>')
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<section class="wpr-service-extended-area mb--16"{id_attr}><div class="container"><div class="section-inner bg-white border-1">
  {tags_html}
  <div class="service-what-we-do"><div class="service-what-left"><p class="sub-title">{sub}</p><h2 class="section-title second-font font-semi-bold text-normal">{title}</h2></div>
  <div class="service-what-right">{paras}</div></div>
  {deliver}{incl}
</div></div></section>"""


def process(sub, title, desc, steps, cta=PRIMARY_CTA, sid=""):
    """steps: (title, desc, image_key)"""
    items = "".join(f"""<div class="working-process-wrapper"><div class="image-area">{img(k, t)}</div>
      <div class="content-area"><div class="number">//{i:02d}</div><div class="wrapper-content"><h3 class="title second-font h6">{t}</h3><p class="desc">{d}</p></div></div></div>"""
                    for i, (t, d, k) in enumerate(steps, 1))
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<section class="wpr-working-process mb--16"{id_attr}><div class="container"><div class="section-inner bg-white border-1"><div class="row">
  <div class="col-lg-6"><div class="working-process-left">{title_area(sub, title, cls="quote")}<div class="text-area"><p class="desc">{desc}</p>{btn(*cta)}</div></div></div>
  <div class="col-lg-6"><div class="right-content-area">{items}</div></div>
</div></div>{bottom_shape()}</div></section>"""


def faq(items, sub="FAQS", title="Questions, answered directly", schema_out=None, sid=""):
    acc = []
    for i, (q, a) in enumerate(items):
        uid = f"faq{abs(hash(q)) % 10**8}"
        acc.append(f"""<div class="accordion-item wow fadeInUp" data-wow-delay="{min(i, 4) / 10}s"><h3 class="accordion-header" id="h{uid}">
  <button class="accordion-button{'' if i == 0 else ' collapsed'}" type="button" data-bs-toggle="collapse" data-bs-target="#c{uid}" aria-expanded="{'true' if i == 0 else 'false'}" aria-controls="c{uid}">{q}</button></h3>
  <div id="c{uid}" class="accordion-collapse collapse{' show' if i == 0 else ''}" role="region" aria-labelledby="h{uid}" data-bs-parent="#acc-{sid or 'faq'}"><div class="accordion-body"><p class="desc">{a}</p>{scene(q)}</div></div></div>""")
    if schema_out is not None:
        schema_out.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]})
    squares = "".join(f'<rect class="{c} sa-pop" style="--t:{i / 10}s" x="{x}" y="{y}" width="{w}" height="{h}"/>' for i, (c, x, y, w, h) in enumerate([
        ("grey", 0, 0, 103.4, 103.4), ("grey", 155.1, 0, 206.9, 103.4), ("grey", 103.4, 103.4, 103.4, 103.4), ("grey", 0, 206.8, 103.4, 103.4),
        ("seo", 206.8, 103.4, 51.7, 51.7), ("aeo", 103.4, 206.8, 51.7, 51.7), ("geo", 0, 310.2, 51.7, 51.7)]))
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<section class="wpr-faq-area mb--16"{id_attr}><div class="container"><div class="section-inner bg-white border-1"><div class="section-content-area">
  {title_area(sub, title, center=True)}<div class="accordion-one" id="acc-{sid or 'faq'}">{''.join(acc)}</div>
  <div class="top-left-shape sh-col fq-squares" aria-hidden="true"><svg viewBox="0 0 362 362">{squares}</svg></div><div class="bg-shape"><img src="{IMG}/faq/grid.svg" alt=""></div>
</div>{bottom_shape()}</div></div></section>"""


def big_cta(line1="REQUEST A", line2="FREE AUDIT", left="SEO · AEO · GEO", right="INTERNATIONAL DELIVERY"):
    al = "".join(f'<div class="arrow"><img src="{IMG}/cta/arrow-left.svg" alt=""></div>' for _ in range(3))
    ar = "".join(f'<div class="arrow"><img src="{IMG}/cta/arrow-right.svg" alt=""></div>' for _ in range(3))
    return f"""<section class="wpr-cta-area"><div class="container"><div class="section-inner border-1">
  <div class="section-title-area"><h2 class="section-title"><a href="/free-visibility-audit/">{line1} <br> {line2}</a></h2>
  <div class="logo"><img src="{IMG}/artiseon/mascot.png" alt="" width="64"></div>
  <div class="arrow-track right">{al}</div><div class="arrow-track left">{ar}</div></div>
  <div class="bg-shape"><img src="{IMG}/cta/grid.svg" alt=""></div>
  <div class="section-bottom-shape"><img src="{IMG}/cta/graphic.svg" alt=""><span class="tag left">{left}</span><span class="tag right">{right}</span></div>
</div></div></section>"""


INDUSTRY_OPTS = ["Healthcare and medical tourism", "Online gaming (licensed operators)", "Gaming technology and B2B suppliers",
                 "Printing and commercial print", "Packaging and label printing", "Large-format and specialist printing", "Other"]
SERVICE_OPTS = ["SEO", "AEO", "GEO", "AI search visibility", "LLM ads", "Technical SEO", "Local SEO", "International SEO", "Content strategy",
                "Digital PR and authority", "Programmatic SEO", "Conversion and lead systems", "AI automation, CRM, ERP or websites"]
ROUTE_OPTS = ["Free Visibility Audit", "Comprehensive Paid Audit", "Managed AI Search Programme", "Dedicated Manager Programme",
              "Enterprise and Multi-location Programme", "Not sure yet"]
CURRENCY_OPTS = ["INR", "USD", "GBP", "EUR", "AED", "AUD", "CAD", "SGD"]


# ---------------- half-price offer: shared by the section (home.half_price) and the popup ----------------
HP_PIXELS = '<svg class="hp-px" viewBox="0 0 136 102" aria-hidden="true">' + "".join(
    f'<rect class="{c}" x="{x * 34}" y="{y * 34}" width="34" height="34"/>' for c, x, y in
    [("dk", 1, 0), ("lt", 2, 0), ("ink", 3, 0), ("dk", 3, 1), ("lt", 2, 1), ("lt", 3, 2)]) + "</svg>"
HP_TERMS = '<p class="hp-terms">*<a href="/terms/">Terms and conditions</a> apply.</p>'  # wherever the 50% is a headline
HP_SCISSORS = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.1 8.1 20 20M20 4 8.1 15.9"/></svg>'
_rows = "".join(f'<i style="--a:{x}%;--b:{y}%"></i>' for x, y in [(46, 18), (34, 14), (52, 20)])
HP_BILL = f"""<div class="hp-bill" aria-hidden="true">
      <div class="hp-full"><p class="hp-head"><b>Invoice</b><span>Every month</span></p>{_rows}<p class="hp-sum"><span>You pay now</span><strong>100%</strong></p><em class="hp-stamp">Proof attached</em></div>
      <div class="hp-cut">{HP_SCISSORS}</div>
      <div class="hp-half"><p class="hp-sum"><span>You pay us</span><strong style="--n:8">50% less</strong></p></div></div>"""


def offer_popup():
    """On every page: the tab that opens the popup, and the popup. artiseon.js opens it and carries the amount to the offer form.
    build_wp.py saves this same markup for the theme's footer.php."""
    return f"""<button type="button" class="hp-tab" aria-haspopup="dialog" hidden>{HP_SCISSORS}Cut costs by 50%</button>
<dialog class="hp-pop" aria-labelledby="hp-pop-title"><div class="hp-copy">{HP_PIXELS}
  <div class="hp-ask"><p class="sub-title">COST-CUT OFFER</p><h2 id="hp-pop-title" tabindex="-1" autofocus>Cut your search costs by 50%.*</h2>
    <p class="hp-lead">Send us your monthly search spend with proof. We check it, then cut it down by 50%.</p>
    <label for="pop-spend">What do you pay a month now?</label>
    <div class="hp-amount"><input type="number" id="pop-spend" min="1" max="1000000000" step="0.01" inputmode="decimal" placeholder="e.g. 2000">
      <select id="pop-currency" aria-label="Currency"><option value="">Currency</option>{"".join(f"<option>{c}</option>" for c in CURRENCY_OPTS)}</select></div>
    <a class="hp-go" href="/pricing/#half-price">Cut my costs by 50%</a>{HP_TERMS}</div>
  {HP_BILL}
  <button type="button" class="hp-close" aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg></button></div></dialog>"""


def _field(label, name, kind="text", req=True, opts=None, ph="", full=False, pre="f-", attrs=""):
    """pre: id prefix, so a field never shares an id with a section or with a second form on the page."""
    fid = pre + name
    r = " required" if req else ""
    star = "" if req else " (optional)"
    cls = "single-input" + (" full" if full else "")
    lab = f'<label for="{fid}">/{label.upper()}{star}</label>'
    if kind == "select":
        o = '<option value="">Select…</option>' + "".join(f"<option>{x}</option>" for x in opts)
        return f'<div class="{cls}">{lab}<select id="{fid}" name="{name}"{r}>{o}</select></div>'
    if kind == "textarea":
        return f'<div class="{cls}">{lab}<textarea id="{fid}" name="{name}" placeholder="{ph}"{r}></textarea></div>'
    return f'<div class="{cls}">{lab}<input type="{kind}" id="{fid}" name="{name}" placeholder="{ph}"{r}{attrs}></div>'


def form(kind="contact", routes=()):
    """Fields exactly as content master section 8 (free audit) and section 15 (contact)."""
    success = "Thank you. Your enquiry has been received. Our team will review the information and contact you using the details provided."
    if kind == "audit":
        fields = [_field("Name", "name", ph="Your full name"), _field("Business email", "email", "email", ph="name@company.com"),
                  _field("Company", "company", ph="Company name"), _field("Website URL", "website", "url", ph="https://"),
                  _field("Country or target market", "market", ph="e.g. United Kingdom"),
                  _field("Industry", "industry", "select", opts=INDUSTRY_OPTS),
                  _field("Primary service or product", "primary_service", ph="What do you want to be found for?"),
                  _field("Preferred contact method", "contact_method", "select", opts=["Email", "Phone", "Video call"]),
                  _field("Message", "message", "textarea", req=False, ph="Anything we should know", full=True)]
        submit, consent = "Request My Free Audit", "I agree to be contacted about this request."
    elif kind == "enquiry":  # short version for the homepage; the full contact form is on /contact/. The pricing page passes its options as routes.
        fields = [_field("Full name", "name", ph="Your full name", pre="enq-"),
                  _field("Work email", "email", "email", ph="name@company.com", pre="enq-"),
                  _field("Website", "website", ph="yourcompany.com", pre="enq-"),
                  _field("Pricing option", "route", "select", opts=routes, pre="enq-") if routes else
                  _field("Service", "services", "select", opts=SERVICE_OPTS + ["Not sure yet"], pre="enq-"),
                  _field("Message", "message", "textarea", ph="What should customers find you for, and in which countries?", full=True, pre="enq-")]
        submit, consent = "Send My Enquiry", "I agree to be contacted about this enquiry."
    elif kind == "half":  # pricing: spend and proof first, then artiseon.js fills {half} in. enquiries.php checks both again.
        fields = ['<input type="hidden" name="offer" value="half">',
                  _field("Full name", "name", ph="Your full name", pre="half-"),
                  _field("Work email", "email", "email", ph="name@company.com", pre="half-"),
                  _field("Current monthly spend", "spend", "number", ph="e.g. 2000", pre="half-", attrs=' min="1" max="1000000000" step="0.01" inputmode="decimal"'),
                  _field("Currency", "currency", "select", opts=CURRENCY_OPTS, pre="half-"),
                  _field("Website", "website", ph="yourcompany.com", full=True, pre="half-"),
                  """<div class="single-input full"><label for="half-proof">/PROOF OF SPEND</label><div class="hp-drop">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16V4M7 9l5-5 5 5M4 15v5h16v-5"/></svg>
    <p><b data-empty="Drop an invoice or receipt here, or choose a file">Drop an invoice or receipt here, or choose a file</b><span id="half-proof-hint">PDF, JPG, PNG or WebP, up to 5 MB</span></p>
    <input type="file" id="half-proof" name="proof" accept=".pdf,.jpg,.jpeg,.png,.webp" aria-describedby="half-proof-hint" required></div></div>"""]
        submit, consent = "Submit My Spend", "I agree that my details and proof may be used to check this request and contact me."
        success = "Thank you. We can cut your cost down by 50%, to {half} a month. We will check your proof and contact you to confirm it."
    else:
        fields = [_field("Full name", "name", ph="Your full name"), _field("Work email", "email", "email", ph="name@company.com"),
                  _field("Company", "company", ph="Company name"), _field("Website", "website", "url", ph="https://"),
                  _field("Country", "country", ph="Where you are based"), _field("Industry", "industry", "select", opts=INDUSTRY_OPTS),
                  _field("Target markets", "markets", ph="Countries or regions you want to win"),
                  _field("Services of interest", "services", "select", opts=SERVICE_OPTS),
                  _field("Preferred engagement route", "route", "select", opts=ROUTE_OPTS),
                  _field("Approximate project scope", "scope", req=False, ph="Optional"),
                  _field("Message", "message", "textarea", ph="Tell us what you want your business to be discovered for", full=True)]
        submit, consent = "Send My Enquiry", "I agree to be contacted about this enquiry."
    return f"""<form class="artiseon-form" action="{FORM_ENDPOINT}" method="POST" novalidate>
  <div class="form-grid">{''.join(fields)}</div>
  <div class="single-input consent"><label class="consent-label"><input type="checkbox" name="consent" required><span>{consent} See our <a href="/privacy-policy/">privacy policy</a>.</span></label></div>
  <div class="form-btn-area"><button type="submit" class="wpr-btn">{submit}</button></div>
  <div class="form-messages" role="status" aria-live="polite"
       data-success="{success}"
       data-error="We could not submit your enquiry. Please check the required fields and try again."></div>
</form>"""


def contact_section(kind="contact", heading="Find out where your business is visible today, and where the next opportunities are.",
                    body="Start with an initial visibility review or arrange a strategy meeting to discuss a search programme built around your business, markets and growth objectives."):
    return f"""<section id="contact" class="wpr-contact-area mb--16"><div class="container"><div class="section-inner">
  <div class="left-content-area">
    <div class="get-in-touch"><p class="sub-title">CONTACT</p><div class="contact-copy"><h2 class="h4 contact-heading">{heading}</h2><p class="contact-body">{body}</p>
      <ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE.replace(" ", "")}">{PHONE}</a></li></ul></div></div>
    <div class="location-area"><p class="sub-title">HEADQUARTERS</p><ul>
      <li><h3 class="h4">Vadodara</h3><p>Gujarat, India<br>Headquarters</p></li>
      <li><h3 class="h4">International</h3><p>Engagements delivered remotely<br>through agreed communication and<br>project-management processes</p></li></ul></div>
  </div>
  <div class="contact-form-area">{form(kind)}</div>
</div></div></section>"""


def enquiry(title="Now let's look at your pages", lead="Tell us what you sell and where. We will come back with the first things we would fix.", routes=()):
    """Half image, half short form. Homepage (after "How it works") and the end of every platform page."""
    return f"""<section id="enquiry" class="art-enquiry mb--16"><div class="container"><div class="section-inner border-1 square-dot">
  <div class="enq-media">{img("people-website-review", "A consultant points out a section of a web page to a business owner, with marked-up page printouts on the desk")}
    <p>Rather talk it through? <a href="{SECONDARY_CTA[1]}">{SECONDARY_CTA[0]} <span aria-hidden="true">→</span></a></p></div>
  <div class="enq-form">{title_area("ENQUIRY", title)}
    <p class="enq-lead">{lead}</p>
    {form("enquiry", routes)}</div>{corners()}
</div></div></section>"""


def chips(items, cls=""):
    return f'<ul class="chip-list {cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def plain_section(sub, title, inner, sid="", dark=False, center=False):
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<section class="art-section mb--16{' dark' if dark else ''}"{id_attr}><div class="container"><div class="section-inner border-1 {'' if dark else 'bg-white'}">
  {title_area(sub, title, center=center)}<div class="art-body">{inner}</div>{bottom_shape()}
</div></div></section>"""


def card_grid(cards, cols=3):
    """cards: (title, desc, href or None, tag or None)"""
    out = []
    for t, d, h, tag in cards:
        tg = f'<p class="tag">{tag}</p>' if tag else ""
        link = f'<a class="card-link" href="{h}">Learn more <span aria-hidden="true">→</span></a>' if h else ""
        title = f'<a href="{h}">{t}</a>' if h else t
        out.append(f'<div class="art-card">{tg}<h3 class="h6 second-font font-semi-bold">{title}</h3><p class="desc">{d}</p>{link}</div>')
    return f'<div class="art-grid cols-{cols}">' + "".join(out) + "</div>"


def note(text, kind="compliance"):
    return f'<div class="art-note {kind}"><p>{text}</p></div>'


def dashboard(key, caption):
    return f'<figure class="art-dashboard">{img(key, caption)}<figcaption>{caption} <strong>Illustrative interface concept: not a live product screen or client result.</strong></figcaption></figure>'
