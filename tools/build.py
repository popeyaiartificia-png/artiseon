"""Build the Artiseon site into ../artiseon-website.   python tools/build.py"""
from pathlib import Path
from layout import *
from data import *
import home, industries, industry_pages, platform_pages, pricing_page, services_page
import visuals
from industries import INDUSTRIES

OUT = Path(__file__).resolve().parent.parent / "artiseon-website"
PAGES = {}


def add(path, title, desc, body, active=None, schema=(), crumbs=None):
    PAGES[path] = page(path, title, desc, body, active=active, schema=schema, crumbs=crumbs)


def agent_cards(idx):
    return card_grid([(AGENTS[i][0], AGENTS[i][1], f"/platform/ai-seo-agents/#{AGENTS[i][2]}", "PLATFORM WORKFLOW") for i in idx], min(len(idx), 4))


def related_industries():
    return card_grid([(INDUSTRIES[k]["short"], INDUSTRIES[k]["meta"], INDUSTRIES[k]["url"], "INDUSTRY") for k in INDUSTRIES], 3)


def workflow_steps():
    return [(t, d, f"process-0{i}") for i, (t, d) in enumerate(STEPS, 1)]


# ---------------- Services ----------------
def service_pages():
    for k in SERVICE_ORDER:
        s = SERVICES[k]
        crumbs = [("Home", "/"), ("Services", "/services/"), (s["name"], s["url"])]
        schema = [{"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"],
                   "provider": {"@type": "Organization", "name": BRAND}, "areaServed": "International", "description": s["body"][0]}]
        pname, _, titles = PILLARS[s["pillar"]]
        dash = dashboard(s["dash"], s["name"] + ":") if s.get("dash") else ""
        markets = plain_section("MARKETS", "Core international markets", chips(MARKETS_CORE) + note(
            "Country and regional pages are created only where delivery capability, language support, legal eligibility and commercial relevance can be demonstrated. We do not imply a physical office in a country unless one exists.", "info")) if s.get("markets") else ""
        body = (breadcrumb_banner(s["h1"], s["body"][0], crumbs, eyebrow=s["tag"]) +
                detail_intro(s["banner"], s["name"], s["body"], sub_title=f"{s['name']}: scope and deliverables", features=s["deliverables"], aside=dash) +
                extended("METHODOLOGY", "How the work is delivered", [
                    "Each engagement follows the same operating model: discover, diagnose, prioritise, plan, execute, review, measure and improve. Work is prioritised by business relevance, impact, effort and risk, and sensitive changes are routed for human approval.",
                    "AI search visibility is variable by platform, query, user, geography and time. We never promise guaranteed rankings, citations or placement; we agree measurable work and indicators and report progress against a baseline."],
                    deliver_sub="WORKFLOW", deliver_title="From discovery to continuous optimisation.", cards=STEPS,
                    tags=[(SERVICES[x]["name"], SERVICES[x]["url"]) for x in SERVICE_ORDER]) +
                plain_section("RELATED PLATFORM WORKFLOWS", "Agent modules that support this service", agent_cards(s["agents"])) +
                markets +
                plain_section("RELEVANT INDUSTRIES", "Specialist sector programmes", related_industries()) +
                faq(faqs(*s["faqs"]), schema_out=schema) +
                plain_section("RELATED RESOURCES", f"{pname} guides in preparation", chips(titles, "article-chips") +
                              f'<div class="section-cta-row">{btn("Discuss This Service", "/contact/")}</div>') +
                big_cta() + contact_section())
        add(s["url"], f"{s['name']} | International {s['name'].replace(' Services', '')} | {BRAND}",
            s["body"][0][:155].rsplit(" ", 1)[0] + "…", body, active="/services/", schema=schema, crumbs=crumbs)


# ---------------- Engagement routes (CM s8) ----------------
def engagement_pages():
    ad_note = note("Advertising and AI platform campaigns: where advertising inventory, platform policies, local law and account eligibility permit, we can assess paid campaigns across search and relevant AI-enabled discovery environments. Availability is platform-specific and must be confirmed.", "info")
    defs = [
        ("/free-visibility-audit/", "Free Visibility Audit", "banner-free-audit", "Start with a clearer picture of your search visibility.",
         "Request an initial review of your website and search presence. We will examine selected visible elements of your digital footprint and identify areas that may deserve closer attention across SEO, AEO and GEO. If the opportunity warrants deeper investigation, we will discuss the next steps with you.",
         None, None, None, None, note("The free review is an initial assessment, not a full technical audit, exhaustive competitor study or guarantee of rankings, AI citations or business results. Scope and availability are confirmed after submission."),
         "audit", "Request My Free Audit"),
        ("/comprehensive-search-audit/", "Comprehensive Search Audit", "banner-paid-audit", "Know what is limiting visibility, and what to do next.",
         "Our Comprehensive Search Audit is a structured diagnostic engagement for organisations that need a deeper understanding of their organic search and AI discovery position. We assess technical foundations, search intent, content coverage, competitor visibility, answer readiness, generative search signals and conversion paths. The findings are translated into a prioritised roadmap aligned with your commercial goals.",
         "SCOPE", ["Technical crawl and indexation review", "Site architecture", "Keyword and search-intent mapping", "Priority-page analysis", "Competitor review", "Content gap analysis", "AEO question coverage", "GEO entity and source assessment", "Selected AI visibility testing", "Local or international search review where relevant", "Conversion-path assessment", "Measurement and analytics review"],
         "OUTPUTS", ["Executive findings summary", "Issue register with priority and impact", "Keyword and page opportunity map", "AEO/GEO findings", "Competitor observations", "Conversion recommendations", "90-day action roadmap", "Review meeting with the client team"],
         dashboard("dash-technical", "Example issue-register layout:"), "contact", "Discuss a Comprehensive Audit"),
        ("/managed-ai-search-growth/", "Managed AI Search Programme", "banner-managed-ai", "Scale search execution with agentic AI and specialist oversight.",
         "For organisations seeking a technology-led operating model, our managed AI search programme coordinates recurring SEO, AEO and GEO work through specialised workflows. AI-enabled processes support research, audits, content briefs, draft production, on-page recommendations, schema validation, internal-link opportunities, monitoring and reporting. Human specialists supervise strategy, review exceptions and approve changes according to agreed permissions.",
         "SCOPE", ["Defined search strategy and baseline", "Multi-workflow AI operations", "Technical monitoring", "Keyword and competitor research", "Content planning and assisted production", "On-page recommendations", "Structured data workflows", "Internal-link analysis", "Visibility tracking", "Reporting", "Exception handling", "Human approval queues"],
         None, None, dashboard("dash-governance", "How approvals are routed:") + ad_note, "contact", "Explore the AI-Led Programme"),
        ("/dedicated-search-growth-management/", "Dedicated Manager Programme", "banner-dedicated", "A dedicated manager. A coordinated team. One accountable search programme.",
         "For organisations that want direct human oversight, we assign a dedicated search growth manager to coordinate the programme. Your manager works with SEO specialists, technical teams, content professionals, AEO/GEO practitioners and developers as required. The team manages agreed on-page and off-page work, tracks progress, coordinates approvals and reports against the programme roadmap.",
         "SCOPE", ["Dedicated point of contact", "Monthly planning", "Technical and on-page SEO coordination", "Content calendar", "Off-page and authority activity", "AEO/GEO workstreams", "AI visibility observations", "Analytics and reporting", "Coordination with internal marketing and development teams", "Escalation of technical and specialist requirements"],
         None, None, dashboard("dash-reporting", "Monthly reporting view:") + ad_note, "contact", "Discuss Dedicated Management"),
    ]
    for url, name, banner, h1, txt, s1, l1, s2, l2, extra, fkind, cta in defs:
        crumbs = [("Home", "/"), ("Services", "/services/"), (name, url)]
        sections = detail_intro(banner, name, [txt], sub_title=name, aside=extra + f'<div class="mt--30">{btn(cta, "#contact")}</div>')
        if l1:
            sections += extended(s1, "What the engagement covers", [txt], incl_sub=s2 or s1, incl_title="Included" if not s2 else "What you receive",
                                 incl_items=l2 or l1, cards=[(x, "") for x in l1] if s2 else (), deliver_sub=s1, deliver_title="Scope of work",
                                 cta_text="Ready to talk scope?", cta=(cta, "#contact"))
        sections += home.ways_to_work()
        if url == "/free-visibility-audit/":
            sections += faq(faqs("What is included in the free audit?", "What is the difference between a free audit and a paid audit?", "Do you guarantee first-page rankings?"))
        elif url == "/comprehensive-search-audit/":
            sections += faq(faqs("What is the difference between a free audit and a paid audit?", "How long does SEO or GEO take?", "How do you measure results?"))
        else:
            sections += faq(faqs("Can you manage everything for us?", "Can we have a dedicated manager?", "Can you run paid advertising on AI platforms?", "Do you create content using AI?"))
        sections += contact_section(fkind, heading=h1, body=txt.split(". ")[0] + ".")
        add(url, f"{name} | {BRAND}", txt[:155].rsplit(" ", 1)[0] + "…",
            breadcrumb_banner(h1, txt.split(". ")[0] + ".", crumbs, eyebrow=name.upper()) + sections, active="/services/", crumbs=crumbs)


def booking():
    crumbs = [("Home", "/"), ("Book a Strategy Meeting", "/book-a-strategy-meeting/")]
    qs = ["Which exact services, treatments, products or platforms generate the highest gross profit?", "Which countries and customer types are commercially important?",
          "What is the typical order value, patient value, contract value or customer lifetime value, where you can disclose it?", "Which enquiries are genuinely qualified, and what percentage become customers?",
          "Does the business have a functioning website, analytics, Search Console and conversion tracking?", "Who approves marketing spend and who owns clinical, regulatory, technical or product claims?",
          "Which languages can the organisation support operationally, not just publish online?", "Are there licences, certifications, accreditations or advertising restrictions that must be checked?",
          "Can you provide subject-matter experts, product data, clinical reviewers, artwork specifications or technical documentation?",
          "What does success mean: patient consultations, qualified RFQs, partner demos, distributor enquiries or another measurable outcome?"]
    body = (breadcrumb_banner("Let's examine your search opportunity.",
                              "Use this meeting to discuss your website, priority markets, search challenges and business objectives. We will use the conversation to determine whether an initial review, comprehensive audit or managed programme is the right next step.", crumbs, eyebrow="STRATEGY MEETING") +
            detail_intro("banner-contact", "Book a strategy meeting", ["Every business has a different search position, competitive environment and commercial objective. In a strategy meeting, we review your priority markets, services, website, current activity and growth requirements. We then define a bespoke scope, delivery model, responsibilities, timeline and measurement framework."],
                         sub_title="Bespoke programme meeting", aside=f'<div class="booking-box"><p class="sub-title">CHOOSE A TIME</p><p class="desc">Online booking calendar</p>{btn("Book a Strategy Meeting", BOOKING_URL)}</div>') +
            plain_section("PREPARE", "Questions we will explore together", '<ol class="q-list">' + "".join(f"<li>{q}</li>" for q in qs) + "</ol>") +
            home.ways_to_work() + contact_section())
    add("/book-a-strategy-meeting/", f"Book a Search Strategy Meeting | {BRAND}",
        "Discuss your website, priority markets, search challenges and objectives, and find the right next step: initial review, comprehensive audit or managed programme.", body, crumbs=crumbs)


# ---------------- Technology (CM s12) ----------------
def technology():
    crumbs = [("Home", "/"), ("Technology and Automation", "/technology-and-automation/")]
    blocks = [("ai-automation", "AI automation", "We identify repeatable workflows and design AI-enabled automations for lead handling, document processing, customer communication, internal operations, reporting and task coordination. Each workflow includes defined inputs, permissions, exception handling and human review where required.", None),
              ("crm-erp", "CRM systems", None, T_("CRM implementation and customisation; lead capture and assignment; pipeline stages; customer communication; follow-up workflows; sales activity tracking; reporting; integrations with websites and approved messaging channels")),
              ("erp", "ERP and business systems", None, T_("Business process discovery; requirements mapping; modular ERP development; inventory and procurement workflows; production and operations modules; finance and reporting integrations; role-based access; dashboards; implementation and support")),
              ("websites", "Websites and applications", None, T_("Corporate websites; industry websites; product catalogues; lead-generation websites; web applications; client portals; CMS implementation; performance and technical foundations; analytics and CRM integrations")),
              ("integrations", "Integrations and data", None, T_("API integrations; system-to-system workflows; data synchronisation; dashboards; document workflows; reporting pipelines; migration planning; access control and operational monitoring"))]
    secs = "".join(plain_section(f"0{i}", t, f'<p class="desc">{p}</p>' if p else chips(items), sid=sid) for i, (sid, t, p, items) in enumerate(blocks, 1))
    body = (breadcrumb_banner("Connect digital visibility with the systems that run your business.",
                              f"Beyond search growth, {BRAND} designs and implements technology that helps organisations connect enquiries, teams, data and business processes. Our technology work is scoped around operational requirements, integration needs, security and long-term ownership.", crumbs, eyebrow="TECHNOLOGY AND AUTOMATION") +
            detail_intro("banner-technology", "Technology and automation", ["Search performance creates value when the resulting enquiries are handled effectively. We also build and integrate AI automations, CRM and ERP systems, websites, business applications and lead workflows that connect digital acquisition with business operations."],
                         sub_title="Beyond search", aside=note("These are complementary technology services. They are scoped separately according to requirements and support the central search-visibility proposition.", "info")) +
            home.beyond() + secs + faq(faqs("Do you also build websites, CRM and ERP systems?", "Do you create content using AI?")) +
            big_cta("DISCUSS AN", "AUTOMATION PROJECT", "AUTOMATION · CRM · ERP", "INTEGRATIONS") + contact_section(heading="Discuss a Business Automation Project", body="Tell us about the workflows, systems and integrations you want to connect."))
    add("/technology-and-automation/", f"AI Automation, CRM, ERP & Web Development | {BRAND}",
        "AI workflow automation, CRM and ERP systems, custom websites, web applications, integrations and data systems that connect search visibility with business operations.", body, crumbs=crumbs)


def T_(s):
    return [x.strip() for x in s.split(";")]


# ---------------- Resources ----------------
GLOSSARY = [("SEO (Search Engine Optimization)", "Improves a website's ability to be discovered through traditional search engines."),
            ("AEO (Answer Engine Optimization)", "Structures useful information around questions and direct answers."),
            ("GEO (Generative Engine Optimization)", "Focuses on how an organisation and its information are understood and represented in generative AI search experiences."),
            ("Local SEO", "A related workstream that improves location relevance and consistency for the areas a business actually serves."),
            ("AI search visibility", "A repeatable measurement of how selected AI search experiences respond to relevant questions. It is variable by platform, query, user, geography and time."),
            ("Agentic AI search operations", "Coordinated AI workflows for research, audits, briefs, content operations, schema validation, monitoring and reporting, with defined human approvals."),
            ("Programmatic SEO", "Uses structured datasets, repeatable page templates and quality controls to create useful pages for distinct search needs."),
            ("Hreflang", "A signal used for genuine equivalent language or regional pages in international SEO.")]


def resources():
    crumbs = [("Home", "/"), ("Resources", "/resources/")]
    gl = '<dl class="glossary">' + "".join(f"<dt>{t}</dt><dd>{d}</dd>" for t, d in GLOSSARY) + "</dl>"
    schema = []
    body = (breadcrumb_banner("Research, guidance and practical insights for modern search visibility.",
                              "Explore practical guidance on SEO, answer engines, generative search, AI visibility and industry-specific digital growth. Our resources explain what is changing, what businesses should evaluate and how to build a more structured approach to search.", crumbs, eyebrow="RESOURCES") +
            detail_intro("banner-resources", "") +
            plain_section("CATEGORIES", "Browse by topic", chips(BLOG_CATEGORIES, "cat-chips")) +
            plain_section("LIBRARY", "Pillar guides and industry clusters", visuals.shelf() + f'<div class="section-cta-row">{btn("Go to Insights", "/insights/")}</div>') +
            plain_section("GLOSSARY", "Key terms", gl, sid="glossary") +
            faq(FAQ_GENERAL, title="Frequently asked questions", schema_out=schema, sid="faqs") +
            plain_section("CASE STUDIES", "Measured work. Clear methodology.", f'<p class="desc">Our case studies explain the challenge, the work undertaken, the measurement approach and the outcomes observed.</p><div class="section-cta-row">{btn("View case studies", "/case-studies/")}</div>') +
            contact_section())
    add("/resources/", f"SEO, AEO & GEO Resources, FAQs and Glossary | {BRAND}",
        "Practical guidance on SEO, answer engines, generative search, AI visibility and industry-specific digital growth, plus FAQs and a glossary.", body, schema=schema, crumbs=crumbs)


def insights():
    crumbs = [("Home", "/"), ("Resources", "/resources/"), ("Insights", "/insights/")]
    groups = [("seo", ["seo"]), ("aeo", ["aeo"]), ("geo", ["geo"]), ("agentic", ["agentic"]), ("industry", ["healthcare", "gaming", "printing"])]
    secs = ""
    for gid, keys in groups:
        cards = ""
        for k in keys:
            name, imgkey, titles = PILLARS[k]
            for t in titles:
                cards += f"""<div class="article-blog no-div"><div class="blog-image img-style">{img(imgkey, name)}</div>
  <div class="blog-content"><div class="infor"><p class="infor_sub text-secondary">{name}</p><h3 class="h6 fw-semibold">{t}</h3></div><span class="soon-badge">In preparation</span></div></div>"""
        title = {"seo": "SEO guides", "aeo": "AEO guides", "geo": "GEO and AI search guides", "agentic": "Agentic AI SEO", "industry": "Industry research"}[gid]
        secs += f"""<section class="wpr-blog-area mb--16" id="{gid}"><div class="container"><div class="section-inner border-1 bg-white">{title_area("INSIGHTS", title)}
  <div class="tf-grid-layout md-col-2 xl-col-3">{cards}</div></div></div></section>"""
    body = (breadcrumb_banner("Insights and guides", "Each article will satisfy a distinct search intent, carry author and reviewer details, and link to a relevant service or industry page. The library below is in preparation.", crumbs, eyebrow="INSIGHTS AND BLOG") +
            detail_intro("banner-resources", "") +
            plain_section("LIBRARY", "Pillar guides and industry research", visuals.shelf()) +
            secs + contact_section())
    add("/insights/", f"Insights: SEO, AEO, GEO and AI Search Guides | {BRAND}",
        "Pillar guides on SEO, AEO, GEO and agentic AI SEO, plus healthcare, gaming and printing search research.", body, active="/resources/", crumbs=crumbs)


def case_studies():
    crumbs = [("Home", "/"), ("Case Studies", "/case-studies/")]
    tpl = ["Client and sector", "Target market", "Initial situation", "Business objective", "Audit findings", "Strategy", "Implementation", "Timeline",
           "Baseline and measurement window", "SEO metrics", "AEO/GEO observations", "Qualified enquiry outcomes where attributable", "Constraints and external factors", "Related services"]
    body = (breadcrumb_banner("Measured work. Clear methodology. Business-relevant outcomes.",
                              "Every organisation starts from a different position. Our case studies explain the challenge, the work undertaken, the measurement approach and the outcomes observed. We distinguish between activity delivered, visibility changes and business outcomes so that results are presented in context.", crumbs, eyebrow="CASE STUDIES") +
            detail_intro("banner-case-studies", "") +
            plain_section("HOW WE DELIVER", "Workflow examples and interface concepts",
                          note("Published case studies will appear here once client work is documented and approved. Until then, this page shows how we deliver. The dashboards below are clearly labelled illustrative concepts, not client results.", "info") +
                          dashboard("dash-visibility", "AI visibility observations:") + dashboard("dash-reporting", "Reporting against a baseline:")) +
            process("METHOD", "The same eight stages <br>in every engagement", "Each case study will document what happened at each stage.", workflow_steps()) +
            plain_section("WHAT EACH CASE STUDY INCLUDES", "Context, not just numbers", chips(tpl)) +
            big_cta() + contact_section())
    add("/case-studies/", f"Case Studies & How We Deliver | {BRAND}",
        "How we deliver SEO, AEO and GEO programmes: methodology, measurement approach and illustrative reporting concepts.", body, active="/resources/", crumbs=crumbs)


# ---------------- About / Contact / Legal ----------------
def about():
    crumbs = [("Home", "/"), ("About", "/about/")]
    body = (breadcrumb_banner("An international search and technology team, built to solve complex discovery challenges.",
                              f"{BRAND} is headquartered in Vadodara, Gujarat, India, and works with organisations across international markets.", crumbs, eyebrow="ABOUT " + BRAND.upper()) +
            detail_intro("banner-about", f"About {BRAND}", [
                f"{BRAND} is headquartered in Vadodara, Gujarat, India, and works with organisations across international markets. Our work brings together search strategy, technical execution, content operations, AI-enabled workflows and business technology. We organise delivery around the requirements of each engagement, combining specialist expertise with structured processes and accountable management.",
                f"{BRAND} is an international search visibility and AI technology company helping organisations become easier to discover, understand and trust across search engines, answer engines and generative AI platforms."],
                sub_title="Search visibility engineered for the next era of discovery.",
                aside=f'<div class="promise"><p class="sub-title">BRAND PROMISE</p><p>A structured search growth programme, built around your business, measured against meaningful visibility and enquiry outcomes, and continuously improved through technology and specialist oversight.</p></div>') +
            home.stat_strip() + home.team() +
            plain_section("LOCATION", "Headquarters and international delivery",
                          '<p class="desc">Our headquarters: Vadodara, Gujarat, India. International engagements are delivered remotely and through agreed communication and project-management processes.</p>' +
                          f'<h3 class="h6 second-font mt--40">Core international markets</h3>' + chips(MARKETS_CORE) +
                          note("From our base in Vadodara, India, we work with businesses seeking stronger visibility in local, national and international markets. Engagements are structured around the countries, languages, audiences and customer journeys that matter to each organisation.", "info")) +
            home.difference() +
            "<!-- LEADERSHIP: insert verified founder and leadership biographies, credentials and approved photographs here (CM s14). Do not publish unverified years of experience or client history. -->" +
            big_cta() + contact_section())
    add("/about/", f"About {BRAND} | International Search Visibility Company",
        f"{BRAND} is an international search visibility and AI technology company headquartered in Vadodara, Gujarat, India.", body, crumbs=crumbs)


def contact():
    crumbs = [("Home", "/"), ("Contact", "/contact/")]
    routing = card_grid([("Healthcare enquiries", "Reviewed by a healthcare-capable reviewer.", None, "ROUTING"),
                         ("Gaming enquiries", "Compliance screening before sales qualification.", None, "ROUTING"),
                         ("Printing enquiries", "A B2B/manufacturing-focused manager.", None, "ROUTING"),
                         ("General SEO, AEO and GEO", "Our search growth team.", None, "ROUTING")], 4)
    body = (breadcrumb_banner("Tell us what you want your business to be discovered for.",
                              "Share your website, industry, target markets and growth priorities. Our team will review the information and identify the most relevant next step, whether that is an initial visibility audit, a comprehensive assessment or a strategy discussion.", crumbs, eyebrow="CONTACT") +
            contact_section(heading="Tell us what you want your business to be discovered for.", body="Share your website, industry, target markets and growth priorities.") +
            plain_section("WHAT HAPPENS NEXT", "Every enquiry goes to the right reviewer", routing + note("Regulated-sector campaigns do not begin before eligibility checks.", "info")) +
            home.ways_to_work())
    add("/contact/", f"Contact {BRAND} | SEO, AEO & GEO Enquiries",
        "Share your website, industry, target markets and growth priorities, and we will identify the most relevant next step.", body, crumbs=crumbs)


def legal():
    pages = [
        ("/privacy-policy/", "Privacy Policy", ["Personal data collected through forms, booking tools, analytics and communications", "Purposes and lawful basis", "Processors and integrations", "Retention", "Security", "International transfers", "Data subject rights", "Cookies", "Contact details", "Jurisdiction-specific requirements"]),
        ("/terms/", "Terms", ["Service scope", "Proposals and statements of work", "Payment terms", "Client responsibilities", "Approvals", "Third-party platform dependencies", "Intellectual property", "Confidentiality", "Liability", "Termination", "Governing law"]),
        ("/cookie-policy/", "Cookie Policy", ["Cookies and tracking technologies actually used", "Their purposes", "Consent controls", "Preference management"]),
    ]
    for url, name, heads in pages:
        crumbs = [("Home", "/"), (name, url)]
        secs = "".join(f'<h2 class="h6 second-font mt--40">{h}</h2><p class="desc">[To be completed after legal review for {BRAND}\'s actual entity, jurisdictions, data practices and services.]</p>' for h in heads)
        add(url, f"{name} | {BRAND}", f"{BRAND} {name.lower()}.",
            breadcrumb_banner(name, "Legal text must be reviewed for the company's actual entity, jurisdictions, data practices and services before publication.", crumbs) +
            plain_section("LEGAL", name, secs), crumbs=crumbs)
    crumbs = [("Home", "/"), ("Disclaimers", "/disclaimers/")]
    add("/disclaimers/", f"Regulated-sector and Results Disclaimers | {BRAND}", "Healthcare, gaming and results disclaimers.",
        breadcrumb_banner("Regulated-sector disclaimers", "Healthcare, gaming and results disclaimers that apply across this website.", crumbs) +
        plain_section("HEALTHCARE", "Healthcare disclaimer", note("Website content is informational and does not replace consultation with a qualified healthcare professional. Clinical decisions, treatment suitability and outcomes must be determined by qualified providers. Client approval and applicable local law govern medical content and advertising.")) +
        plain_section("GAMING", "Gaming disclaimer", note("Services are considered only for legally eligible and appropriately licensed businesses and markets. The client is responsible for maintaining required licences and regulatory compliance. Campaigns are subject to applicable law and advertising-platform policies.")) +
        plain_section("RESULTS", "Results disclaimer", note("Search rankings, traffic, AI citations, leads and revenue are influenced by third-party platforms, competition, market conditions, client implementation and other factors. Past performance does not guarantee future outcomes.")),
        crumbs=crumbs)


def not_found():
    PAGES["/404.html"] = page("/404.html", f"Page not found | {BRAND}", "This page could not be found.",
                              breadcrumb_banner("This page could not be found.", "Try one of the main sections instead.", [("Home", "/"), ("404", "/404.html")]) +
                              plain_section("NAVIGATE", "Where would you like to go?", card_grid([(n, "", h, None) for n, h, _ in NAV], 3)))


def write():
    for path, html_ in PAGES.items():
        f = OUT / (path.lstrip("/") if path.endswith(".html") else path.strip("/") + "/index.html" if path != "/" else "index.html")
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(html_, encoding="utf-8")
    urls = [p for p in PAGES if not p.endswith(".html")]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                     "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in sorted(urls)) + "</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    print(f"built {len(PAGES)} pages -> {OUT}")


if __name__ == "__main__":
    PAGES["/"] = home.build()
    PAGES.update(platform_pages.build()); PAGES.update(services_page.build()); service_pages(); engagement_pages(); booking()
    PAGES.update(industry_pages.build()); PAGES.update(pricing_page.build())
    technology(); resources(); insights(); case_studies(); about(); contact(); legal(); not_found()
    write()
