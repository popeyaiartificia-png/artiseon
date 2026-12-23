"""The Platform section: /platform/ and its six pages. Copy follows content master section 6 (and 7, 8, 16 where noted).
Each hero runs its own 3D scene (assets/js/platform.js, data-scene = the page key); the poster in gen/platform-<key>.webp shows until it starts.
Styles: assets/css/platform.css, linked from the hero so only these pages load it."""
from layout import *
from data import AGENTS, STEPS, FAQ, SERVICES

HUB = "/platform/"
CONSULT = ("Book a platform consultation", "/book-a-strategy-meeting/")

# key: (url, menu name, short tab name, poster alt, one line for cards)
MODULES = {
    "engine": (HUB, "Autonomous Search Visibility Engine", "Overview", "Eight workflow stages arranged in a loop around one central engine", "The operating model behind every programme."),
    "agents": (HUB + "ai-seo-agents/", "AI SEO Agents", "AI SEO agents", "Ten block-built AI agents passing one green parcel of work between them", "Ten agents, each with one defined job."),
    "visibility": (HUB + "ai-visibility-intelligence/", "AI Visibility Intelligence", "AI visibility", "A globe made of AI answers, with the answers that name your brand in green", "See when AI answers name and cite you."),
    "content": (HUB + "content-operations/", "Content Operations", "Content", "Web pages moving along a line from outline to draft to published", "Briefs, drafts, reviews and refreshes in one flow."),
    "technical": (HUB + "technical-seo-automation/", "Technical SEO Automation", "Technical SEO", "A website drawn as a tree of pages while a scan marks the faulty ones in amber", "Find issues, rank them, fix them safely."),
    "reporting": (HUB + "client-reporting/", "Client Reporting", "Reporting", "A 3D bar chart with the starting baseline in white and the growth since in green", "Work, approvals and results in one place."),
    "supervised": (HUB + "human-supervised-delivery/", "Human-Supervised Delivery", "Human review", "Two lanes of changes: routine ones pass, sensitive ones wait for a person to lift the bar", "People approve the changes that carry risk."),
}


# ---------- shared parts ----------
def hero(key, h1, desc, crumbs):
    trail = " <span>/</span> ".join(f'<a href="{h}">{n}</a>' for n, h in crumbs[:-1]) + f' <span>/</span> <span aria-current="page">{crumbs[-1][0]}</span>'
    tabs = "".join(f'<li><a href="{url}"{" aria-current=page" if k == key else ""}>{tab}</a></li>' for k, (url, _, tab, _, _) in MODULES.items())
    return f"""<section class="pf-hero" aria-labelledby="hero-title"><link rel="stylesheet" href="{asset("css/platform.css")}"><div class="container">
  <div class="pf-frame square-dot"><div class="pf-card"><canvas class="pf-canvas" data-scene="{key}" aria-hidden="true"></canvas>
    <div class="pf-copy">
      <nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>
      <h1 id="hero-title">{h1}</h1>
      <p class="pf-desc">{desc}</p>
      <div class="pf-acts"><a class="pf-go" href="{CONSULT[1]}">{CONSULT[0]} <span aria-hidden="true">↗</span></a>
        <a href="{PRIMARY_CTA[1]}">Get a free visibility audit <span aria-hidden="true">→</span></a></div>
    </div>
    <div class="pf-stage"><img src="{GEN}/platform-{key}.webp" alt="{esc(MODULES[key][3])}" width="1000" height="750" fetchpriority="high"></div>
  </div>
  <nav class="pf-tabs" aria-label="Platform pages"><ul>{tabs}</ul></nav>{corners()}</div>
</div><script src="{asset("js/platform.js")}" defer></script></section>"""


def answer(question, reply, inner):
    """The page's main question, answered in one short paragraph search and answer engines can lift."""
    return f"""<section class="pf-sec pf-answer mb--16"><div class="container"><div class="section-inner border-1 bg-white">
  <div class="pf-reply"><h2>{question}</h2><p>{reply}</p></div>{inner}
</div></div></section>"""


def block(title, lead, inner, cls="", dark=False, sid=""):
    id_attr = f' id="{sid}"' if sid else ""
    return f"""<section class="pf-sec {cls}{' dark' if dark else ''} mb--16"{id_attr}><div class="container"><div class="section-inner border-1{'' if dark else ' bg-white'}">
  <div class="pf-head"><h2>{title}</h2><p>{lead}</p></div>{inner}
</div></div></section>"""


def module_cards(keys):
    return '<div class="pf-mods">' + "".join(
        f'<a class="pf-mod" href="{MODULES[k][0]}"><img src="{GEN}/platform-{k}.webp" alt="" width="1000" height="750" loading="lazy">'
        f'<span><strong>{MODULES[k][1]}</strong><em>{MODULES[k][4]}</em></span></a>' for k in keys) + "</div>"


def explore(keys, links):
    row = "".join(f'<li><a href="{h}">{t} <span aria-hidden="true">→</span></a></li>' for t, h in links)
    return block("Keep exploring", "The modules share one workflow, so each page picks up where another leaves off.", module_cards(keys) + f'<ul class="pf-links" aria-label="Related services">{row}</ul>', dark=True)


def tag(text="Example"):
    return f'<span class="pf-tag">{text}</span>'


def render(key, title, desc, h1, lead, body, questions, contact, more=None):
    url, name = MODULES[key][:2]
    crumbs = [("Home", "/"), ("Platform", HUB)] + ([] if key == "engine" else [(name, url)])
    schema = [{"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": name, "url": DOMAIN + url, "description": desc,
               "image": f"{DOMAIN}{GEN}/platform-{key}.webp", "provider": {"@type": "Organization", "name": BRAND, "url": DOMAIN + "/"}, "areaServed": "International"}]
    qs = [(q, FAQ[q]) if isinstance(q, str) else q for q in questions]
    html_ = hero(key, h1, lead, crumbs) + body + faq(qs, schema_out=schema) + (explore(*more) if more else "") + enquiry(*contact)
    return url, page(url, f"{title} | {BRAND}", desc, html_, active=HUB, schema=schema, crumbs=crumbs, image=f"platform-{key}")


# ---------- 1. the engine ----------
def engine():
    layers = [("People", "Set the strategy and approve sensitive changes."), ("AI agents", "Research, draft and recommend."),
              ("Fixed tools", "Crawl, validate and measure. Same input, same result."), ("Your website and data", "The site, analytics and sources you approve.")]
    stack = ('<div class="pf-stack"><div class="pf-planes" aria-hidden="true">' + "".join(f'<i style="--z:{3 - i}"><b></b></i>' for i in range(4)) + "</div><ol>" +
             "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t, d in layers) + "</ol></div>")
    steps = '<ol class="pf-steps">' + "".join(
        f'<li class="wow">{img(f"process-0{i}", "")}<h3><span>{i}</span>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS, 1)) + "</ol>"
    body = (answer("What is the Autonomous Search Visibility Engine?",
                   f"It is the operating system {BRAND} uses to run SEO, AEO and GEO work. AI agents handle the repeatable tasks, fixed tools check the results, and people approve anything sensitive.", stack) +
            block("Eight stages, then round again", "Every programme follows the same loop. What we measure in one cycle decides what we do in the next.", steps, sid="workflow") +
            block("Six modules, one workflow", "Open a module to see what it does, what you receive and where people stay in control.", module_cards([k for k in MODULES if k != "engine"]), dark=True, sid="modules"))
    return render("engine", "AI SEO Platform & Autonomous Search Operations",
                  "Explore AI-enabled SEO, AEO and GEO workflows for audits, research, content operations, structured data, visibility monitoring and reporting.",
                  "A smarter operating system for <em>search visibility.</em>",
                  "One engine coordinates your SEO, AEO and GEO work, from the first crawl to the monthly report, with people in control.", body,
                  [("Is the engine fully autonomous?", "No. It automates repeatable work such as crawling, checking and drafting. Changes to site structure, legal or clinical claims, regulated products, security, customer data or key brand messages need a person's explicit approval."),
                   ("Do we need to replace our CMS or analytics?", "No. The first stage connects your existing website, analytics and approved data sources. We agree what the workflows can read and change before any work begins."),
                   ("Is our data kept separate from other clients?", "Yes. Client data is separated by workspace and permissions, so each programme has its own sources, approvals and activity log."),
                   "What is the difference between SEO, AEO and GEO?"],
                  ("See how the engine would work on your website.", "Book a platform consultation. We will walk through the workflows, approvals and reporting using your site and markets."))


# ---------- 2. agents ----------
HANDS_OVER = ["A ranked list of opportunities", "A map of keywords, questions and entities", "A list of technical issues", "A brief a writer can work from", "A draft or refresh, ready to review",
              "Page-by-page recommendations", "Structured data that matches the page", "Suggested links between your pages", "A log of rankings, mentions and citations", "A report with next actions"]


def agents():
    groups = [("Find", "What should we work on?", (0, 1)), ("Fix", "What is holding pages back?", (2, 5, 6, 7)), ("Create", "What should we publish?", (3, 4)), ("Measure", "What changed?", (8, 9))]
    card = lambda i: (f'<article class="agent-card" id="{AGENTS[i][2]}"><div class="agent-img">{img(f"agent-{i + 1:02d}", "")}</div><div class="agent-txt">'
                      f'<h4>{AGENTS[i][0]}</h4><p>{AGENTS[i][1]}</p><p class="pf-out"><span>Hands over</span>{HANDS_OVER[i]}</p></div></article>')
    roster = "".join(f'<div class="pf-group"><div class="pf-job"><h3>{t}</h3><p>{q}</p></div><div class="pf-cards">{"".join(card(i) for i in idx)}</div></div>' for t, q, idx in groups)
    relay = [("Keyword and Intent Research Agent", "Finds the buyer questions the page never answers."), ("Content Brief Agent", "Plans the missing sections and lists the sources needed."),
             ("Content Operations Agent", "Drafts the update."), ("Schema and Entity Agent", "Adds structured data that matches the page."),
             ("You", "Read the change and approve it."), ("Visibility Intelligence Agent", "Asks the same questions again and logs the answers.")]
    path = '<ol class="pf-relay">' + "".join(f'<li class="wow{" you" if t == "You" else ""}" style="--i:{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(relay)) + "</ol>"
    body = (answer("What is an AI SEO agent?",
                   "An AI SEO agent is software that does one defined search task, such as auditing pages or mapping keywords. Each one has set inputs, set outputs and rules for when a person must review the work.", "") +
            block("Ten agents, grouped by the job they do", "Each agent finishes its part and hands something specific to the next.", roster, cls="pf-roster", sid="agents") +
            block("Follow one page through the relay", "Example: a product page that AI answers ignore.", path, dark=True))
    return render("agents", "AI SEO Agents for Research, Audits & Content",
                  "Meet the ten AI SEO agents behind our programmes: strategy, keywords, technical audits, briefs, content, on-page, schema, links, visibility and reporting.",
                  "Ten AI SEO agents. <em>One workflow.</em>",
                  "Each agent has one job, from keyword research to reporting. They pass work along, and people review what matters.", body,
                  [("Can AI agents replace an SEO team?", "No. Agents take on repeatable work so specialists can spend more time on judgement. People still set the strategy, review exceptions and approve changes."),
                   ("Do the agents publish changes on their own?", "Only low-risk, reversible tasks can run through an approved workflow, within permissions you agree. Everything else waits in an approval queue."),
                   "Do you create content using AI?",
                   ("Do we get all ten agents?", "The agents used depend on your scope. A technical project may need four, while a managed programme can use all ten. We confirm this in the roadmap.")],
                  ("Find out which agents your website needs.", "Tell us about your site and goals. We will show you which workflows apply and which can wait."),
                  (["supervised", "content", "technical"], [("Managed AI Search Programme", "/managed-ai-search-growth/"), ("SEO Services", SERVICES["seo"]["url"]), ("AEO Services", SERVICES["aeo"]["url"])]))


# ---------- 3. AI visibility ----------
PLATFORMS = [("chatgpt", "ChatGPT"), ("claude", "Claude"), ("gemini", "Gemini"), ("perplexity", "Perplexity"), ("copilot", "Copilot"), ("grok", "Grok")]
# one letter per platform, month 1 then month 6. c = cited, m = mentioned, n = not named
PROMPTS = [("Best rigid box printer for cosmetics", "nnnmnn", "mncccn"), ("Who prints custom boxes in Europe?", "nnnnnn", "cmmcnm"), ("FSC-certified packaging suppliers", "mnncnn", "cccccm"),
           ("Minimum order for rigid boxes", "nnnnnn", "nmccmn"), ("Compare luxury packaging printers", "nnmnnn", "mnmcnn")]
STATE = {"c": "Cited", "m": "Mentioned", "n": "Not named"}


def visibility():
    record = [("Prompt", "Who prints rigid boxes for cosmetics brands?"), ("Platform", "Perplexity"), ("Date", "Logged with every check"), ("Brand mention", "Yes, named first"),
              ("Cited URL", "yourbrand.com/rigid-boxes"), ("Observation", "Lead time is missing from the answer")]
    anatomy = f"""<div class="pf-anatomy"><figure class="pf-chat wow">{tag("Example answer")}
    <p class="q">Who prints rigid boxes for cosmetics brands?</p>
    <p class="a">For short runs, <mark>Your brand</mark> makes rigid boxes with soft-touch finishes and delivers across the EU. Competitor A suits larger orders.</p>
    <p class="src"><mark>1 yourbrand.com/rigid-boxes</mark><span>2 competitor-a.com</span></p></figure>
  <div class="pf-record wow"><h3>What we log from it</h3><dl>{"".join(f'<div style="--i:{i}"><dt>{k}</dt><dd>{v}</dd></div>' for i, (k, v) in enumerate(record))}</dl></div></div>"""
    heads = "".join(f'<th scope="col"><img src="{IMG}/ai/{f}.svg" alt="" width="20" height="20">{n}</th>' for f, n in PLATFORMS)
    cell = lambda a, b: "<td>" + "".join(f'<span class="{m} {s}">{STATE[s]}</span>' for m, s in (("m1", a), ("m6", b))) + "</td>"
    rows = "".join(f'<tr><th scope="row">{p}</th>{"".join(cell(a, b) for a, b in zip(one, six))}</tr>' for p, one, six in PROMPTS)
    count = lambda k: sum(ch != "n" for r in PROMPTS for ch in r[k])
    total = len(PROMPTS) * len(PLATFORMS)
    grid = f"""<div class="pf-matrix"><fieldset><legend class="visually-hidden">Month shown</legend>
    <label><input type="radio" name="pf-month">Month 1</label><label><input type="radio" name="pf-month" checked>Month 6</label></fieldset>{tag("Sample data")}
    <p class="score"><span class="m1"><strong>{count(1)} of {total}</strong> answers name the brand</span><span class="m6"><strong>{count(2)} of {total}</strong> answers name the brand</span></p>
    <div class="table-wrap" tabindex="0" role="region" aria-label="Brand visibility by prompt and platform"><table><thead><tr><th scope="col">Prompt</th>{heads}</tr></thead><tbody>{rows}</tbody></table></div>
    <p class="fine">AI answers change with the platform, wording, user, place and time. We treat these results as directional evidence, not a fixed ranking.</p></div>"""
    body = (answer("What is AI visibility tracking?",
                   "AI visibility tracking means asking AI platforms the questions your buyers ask, on a repeatable schedule, and recording whether the answers mention your brand or cite your website.", anatomy) +
            block("Same questions, every platform, over time", "One answer proves little. A fixed set of prompts shows the direction you are moving in.", grid, dark=True))
    return render("visibility", "AI Visibility Tracking: Mentions & Citations",
                  "Track how ChatGPT, Claude, Gemini, Perplexity, Copilot and Grok talk about your brand. We log prompts, mentions, cited URLs and changes over time.",
                  "See when AI answers <em>name your brand.</em>",
                  "We ask AI platforms the questions your buyers ask, then log every mention and every cited page.", body,
                  [("Which AI platforms do you track?", "We track ChatGPT, Claude, Gemini, Perplexity, Copilot and Grok. The set used for your programme depends on where your buyers search and which platforms are available in your markets."),
                   ("How is this different from rank tracking?", "Rank tracking records a page's position in a list of search results. AI visibility tracking records whether a written answer mentions your brand, how it describes you and which pages it cites."),
                   "Can you guarantee that ChatGPT or another AI platform will cite our website?",
                   ("What happens when an answer leaves us out?", "We look at which sources the answer used and what your pages are missing. That becomes a task for content, technical or authority work, ranked against everything else in the roadmap.")],
                  ("Find out what AI says about your business.", "Share your website and the questions your buyers ask. We will talk through how tracking would work for your market."),
                  (["reporting", "content", "agents"], [("AI Search Visibility service", SERVICES["ai-search"]["url"]), ("GEO Services", SERVICES["geo"]["url"]), ("AEO Services", SERVICES["aeo"]["url"])]))


# ---------- 4. content ----------
def content():
    stages = [("Brief", "The outline, the questions to cover and the sources needed. You see it before writing starts."),
              ("Draft", "AI assists with research and a first draft, written to your brand voice and editorial standard."),
              ("Review", "An editor checks facts and sources. Clinical, gaming and technical claims go to a qualified reviewer."),
              ("Publish", "The approved page goes live with its titles, internal links and structured data in place."),
              ("Refresh", "Measured findings show what to update next, so good pages stay useful.")]
    opts = "".join(f'<label><input type="radio" name="pf-stage"{" checked" if i == 2 else ""}><span><strong>{t}</strong>{d}</span></label>' for i, (t, d) in enumerate(stages))
    para = lambda *w: '<span class="ln">' + "".join(f'<i style="width:{x}%"></i>' for x in w) + "</span>"
    sheet = f"""<div class="pf-desk" aria-hidden="true"><i class="under"></i><i class="under two"></i><div class="pf-sheet"><p class="stamp">Published</p>
    <p class="t">Rigid boxes for cosmetics brands</p>
    <p class="h">What is a rigid box?</p>{para(96, 88, 61)}
    <p class="h">Minimum order and lead time</p>{para(92, 97, 45)}<p class="n amber">Check with production: is the minimum 300 or 500?</p><p class="n ok">Confirmed by production: 500 units</p>
    <p class="h">Materials and finishes</p>{para(90, 74)}
    <p class="n new">New section: buyers now ask about sample kits</p>
    <p class="f"><span>Sources: spec sheet, FSC certificate</span></p></div></div>"""
    flow = f'<div class="pf-flow"><fieldset><legend class="visually-hidden">Stage shown</legend>{opts}</fieldset>{sheet}</div>'
    split = [("Research", "Collects questions, entities and sources", "Decide which topics matter to the business"), ("Drafting", "Prepares the outline and first draft", "Set the voice and the final wording"),
             ("Fact checks", "Flags claims that need a source", "Confirm that each claim is true"), ("Regulated claims", "Routes them to the right reviewer", "Give clinical, legal or technical sign-off")]
    table = '<div class="pf-split"><table><thead><tr><th scope="col"><span class="visually-hidden">Task</span></th><th scope="col">AI assists</th><th scope="col">People decide</th></tr></thead><tbody>' + "".join(
        f'<tr class="wow"><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in split) + "</tbody></table></div>"
    kinds = '<ul class="pf-kinds">' + "".join(f"<li>{x}</li>" for x in SERVICES["content"]["deliverables"]) + "</ul>"
    body = (answer("What are AI-assisted content operations?",
                   "Content operations is the process that takes a page from idea to published and keeps it up to date. AI speeds up research, outlines and drafts. Editors and your own experts decide what is accurate and ready.", kinds) +
            block("One page, five stages", "Pick a stage to see what happens to the page.", flow, cls="pf-stages", sid="content-operations") +
            block("Who does what", "AI does the preparation. A person makes every decision your reputation depends on.", table, dark=True))
    return render("content", "AI Content Operations: Briefs, Drafts & Refreshes",
                  "Plan, draft, review, publish and refresh search content in one workflow. AI assists with research and drafts, and people check facts, voice and claims.",
                  "From brief to published page, <em>checked by people.</em>",
                  "One workflow for briefs, drafts, reviews and refreshes, so every page answers a real buyer question.", body,
                  ["Do you create content using AI?",
                   ("Who approves healthcare or gaming content?", "Your qualified experts do. Clinical, legal, licensing and technical claims are routed to the right reviewer, and the page does not go live without their approval."),
                   ("Will you publish large numbers of similar pages?", "No. Every page needs its own purpose and value. We avoid thin, duplicated or doorway-style pages because they do not help readers."),
                   ("What is a content refresh?", "A refresh updates a page you already have. We correct outdated facts, answer new buyer questions and improve links or structure, instead of publishing another page on the same topic.")],
                  ("Give your content a workflow that holds up.", "Tell us what you publish today and who approves it. We will show you how the process would run."),
                  (["visibility", "supervised", "agents"], [("Content Strategy", SERVICES["content"]["url"]), ("Programmatic SEO", SERVICES["programmatic"]["url"]), ("AEO Services", SERVICES["aeo"]["url"])]))


# ---------- 5. technical ----------
# issue, impact, effort, risk (1 low to 3 high), needs the client's approval. Listed in recommended order.
ISSUES = [("Product pages blocked from Google's index", 3, 1, 1, False), ("Canonical tags point to the wrong page", 3, 2, 2, True), ("Old category links pass through several redirects", 2, 1, 1, False),
          ("Guides with no internal links pointing to them", 2, 2, 1, False), ("Product pages load slowly on mobile", 3, 3, 2, True), ("Category structure needs regrouping", 3, 3, 3, True)]


def technical():
    checks = [("Crawlability", "Can search engines reach your pages?"), ("Indexation", "Are the right pages in the index?"), ("Site structure", "Can people and crawlers find their way?"),
              ("Redirects", "Do old links land in the right place?"), ("Canonical tags", "Is the main version of each page clear?"), ("Page speed", "Do pages load quickly?"),
              ("Mobile use", "Does the site work well on a phone?"), ("Titles and metadata", "Does each page describe itself?"), ("Structured data", "Does the markup match the page?")]
    cells = '<ul class="pf-checks">' + "".join(f'<li class="wow" style="--i:{i}"><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(checks)) + "</ul>"
    level = lambda n: f'<td><span class="lv l{n}"><i></i><i></i><i></i></span>{("Low", "Medium", "High")[n - 1]}</td>'
    rows = "".join(f'<tr data-rank="{i}" data-impact="{a}" data-effort="{b}" data-risk="{c}"><th scope="row">{t}</th>{level(a)}{level(b)}{level(c)}<td class="{"hold" if ok else "go"}">{"Your approval" if ok else "Approved workflow"}</td></tr>'
                   for i, (t, a, b, c, ok) in enumerate(ISSUES))
    sorts = "".join(f'<button type="button" data-sort="{k}" aria-pressed="{"true" if i == 0 else "false"}">{t}</button>' for i, (k, t) in enumerate(
        [("rank:1", "Recommended"), ("impact:-1", "Highest impact"), ("effort:1", "Least effort"), ("risk:1", "Lowest risk")]))
    queue = f"""<div class="pf-queue"><div class="sorts" role="group" aria-label="Sort issues by" hidden>{sorts}</div>{tag("Example issues")}
    <div class="table-wrap" tabindex="0" role="region" aria-label="Example issue list"><table><thead><tr><th scope="col">Issue</th><th scope="col">Impact</th><th scope="col">Effort</th><th scope="col">Risk</th><th scope="col">Route</th></tr></thead><tbody>{rows}</tbody></table></div></div>"""
    fix = '<ol class="pf-fix">' + "".join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in [
        ("Fix", "Routine fixes run through an approved workflow. Riskier ones wait for you."), ("Validate", "We check the page again to confirm that the fix worked."), ("Keep a way back", "Each change is logged with a rollback step, so it can be undone.")]) + "</ol>"
    body = (answer("What is technical SEO automation?",
                   "Technical SEO automation uses software to crawl your website, find problems that affect search visibility and rank them for action. It makes checking faster and more consistent. People still decide on risky fixes.", cells) +
            block("A long list becomes a clear order", "Every issue is scored for impact, effort and risk. Sort the list to see how priorities change.", queue + fix, dark=True, sid="technical-automation"))
    return render("technical", "Technical SEO Automation: Audits & Fix Queue",
                  "Automated technical SEO audits that find crawl, index, speed and schema issues, then rank each one by impact, effort and risk, with safe, approved fixes.",
                  "Find the faults <em>hiding your pages.</em>",
                  "We crawl your site, find what blocks search visibility and rank every fix by impact, effort and risk.", body,
                  [("Will the automation change our website without asking?", "Only low-risk, reversible fixes can run through a workflow you have already approved. Anything that affects site structure, security or customer data needs your explicit approval first."),
                   ("Is this the same as a technical SEO audit?", "An audit is a snapshot with a roadmap. Automation keeps checking after the audit, so new problems are found and ranked as your site changes. Most programmes start with an audit."),
                   ("What happens if a fix causes a problem?", "Each change is validated and logged, and rollback is part of the process. If something looks wrong, we restore the earlier version and review the cause."),
                   ("Can our own developers make the fixes?", "Yes. We can hand your team a prioritised list with the evidence and the recommended fix for each issue, then check the pages again after release.")],
                  ("Find out what is holding your site back.", "Share your website and we will discuss the right starting point, from a free review to a comprehensive audit."),
                  (["reporting", "supervised", "agents"], [("Technical SEO service", SERVICES["technical"]["url"]), ("Comprehensive Search Audit", "/comprehensive-search-audit/"), ("International SEO", SERVICES["international"]["url"])]))


# ---------- 6. reporting ----------
def reporting():
    weeks = [22, 24, 23, 28, 31, 30, 36, 41, 40, 47, 53, 58]
    pts = [(i * 600 / 11, 150 - v * 2.3) for i, v in enumerate(weeks)]
    line = "M" + "L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    bars = lambda rows: "".join(f'<p class="hb"><span>{t}</span><i style="--w:{w}%"></i><b>{v}</b></p>' for t, w, v in rows)
    todo = "".join(f"<li>{t}<b>{s}</b></li>" for t, s in [("Category structure change", "Waiting for you"), ("Treatment page wording", "Clinical review"), ("Homepage headline", "Waiting for you")])
    board = f"""<div class="pf-board" role="group" aria-label="Example client report with sample data"><div class="bar"><b>Monthly search report</b>{tag("Illustrative concept, sample data")}</div>
  <section class="wide"><h3>Search performance</h3><p class="big">+164%<span>clicks compared with the baseline, over 12 weeks</span></p>
    <svg viewBox="0 0 600 150" preserveAspectRatio="none" aria-hidden="true"><path class="base" d="M0,{pts[0][1]:.0f}H600"/><path class="area" d="{line}V150H0Z"/><path class="line" d="{line}" pathLength="1"/></svg></section>
  <section><h3>Pending approvals</h3><ul>{todo}</ul></section>
  <section><h3>AI visibility</h3>{bars([("Mentioned", 60, "18 of 30"), ("Cited", 37, "11 of 30")])}</section>
  <section><h3>Audit findings</h3>{bars([("Closed", 71, "22"), ("Open", 29, "9")])}</section>
  <section><h3>Technical health</h3>{bars([("Pages indexed", 94, "94%"), ("Fast on mobile", 78, "78%")])}</section>
  <section><h3>Tasks completed</h3><p class="big">24<span>of 27 planned this month</span></p></section>
  <section><h3>Content activity</h3><p class="big">6<span>pages published, 4 refreshed</span></p></section>
  <section class="win"><h3>Business outcomes</h3><p class="big">31<span>qualified enquiries, where tracking allows</span></p></section></div>"""
    measures = [("SEO", "Index coverage, technical health, impressions, clicks, page performance and organic conversions."), ("AEO and GEO", "Answers to a fixed set of prompts: brand mentions, cited URLs, accuracy and measurable referral traffic."),
                ("Local visibility", "Profile completeness, local searches, calls, directions and qualified local enquiries."), ("Business outcomes", "Qualified leads, consultations, quote requests, demos and pipeline, with attribution limits stated."),
                ("Quality of delivery", "Content reviews, approvals, change logs and rollbacks.")]
    table = '<dl class="pf-measures">' + "".join(f'<div class="wow"><dt>{t}</dt><dd>{d}</dd></div>' for t, d in measures) + "</dl>"
    body = (answer("What does a client report include?",
                   "Each report shows the work completed, the approvals waiting for you, technical health, content activity, search performance, AI visibility and agreed business outcomes. Results are compared with the baseline set at the start.", "") +
            block("The whole programme on one page", "Start with the result, then see the work behind it and the decisions that need you.", board, dark=True, sid="client-reporting") +
            block("What we measure", "We agree the indicators before work starts, so nobody moves the goalposts later.", table))
    return render("reporting", "SEO, AEO & GEO Client Reporting Dashboard",
                  "See completed work, pending approvals, technical health, search performance and AI visibility in one client report, measured against an agreed baseline.",
                  "See the work and <em>the results.</em>",
                  "One clear report shows what we did, what needs your decision and what changed since the start.", body,
                  ["How do you measure results?",
                   ("What is a measurement baseline?", "It is a record of where you stand before work begins: technical health, search performance and AI visibility. Every later report compares against it, so progress is measured from a known starting point."),
                   ("Can you report on several websites or locations together?", "Yes. Multi-site and multi-location programmes can have separate workspaces and plans, with one consolidated report."),
                   ("Do you report when results go down?", "Yes. Reports include exceptions as well as gains. We explain what we know about the cause, what we do not know and what we recommend next.")],
                  ("See what your report could look like.", "Tell us which outcomes matter to your business. We will discuss how to measure them and what the baseline should include."),
                  (["visibility", "technical", "supervised"], [("Dedicated Manager Programme", "/dedicated-search-growth-management/"), ("AI Search Visibility service", SERVICES["ai-search"]["url"]), ("Conversion and Lead Systems", SERVICES["conversion"]["url"])]))


# ---------- 7. human review ----------
def supervised():
    lane = lambda items: "".join(f"<li><strong>{t}</strong>{d}</li>" for t, d in items)
    lanes = f"""<div class="pf-lanes"><article class="go wow"><h3>Runs in an approved workflow</h3><p>Low-risk and easy to reverse. You agree these task types once, at the start.</p>
    <ul>{lane([("Scheduled crawls", "Check the site and update the baseline."), ("Structured data checks", "Compare the markup with the visible page."), ("Titles and descriptions", "Refresh wording within agreed rules."), ("Visibility checks", "Ask the tracked prompts and log the answers.")])}</ul></article>
  <article class="hold wow"><h3>Waits for explicit approval</h3><p>Harder to reverse, or important to your customers, regulators or brand.</p>
    <ul>{lane([("Site structure", "Moving, merging or removing pages."), ("Legal or clinical claims", "Any statement that needs an expert."), ("Regulated products", "Licensed or restricted offers."), ("Security", "Access, scripts and settings."), ("Customer data", "Forms, tracking and storage."), ("Key brand messages", "How you describe yourselves.")])}</ul></article></div>"""
    log = [("Proposed", "On-Page Optimisation Agent", "New wording for a treatment page, with the reason and the source."), ("Validated", "Automatic checks", "Links, structured data and page rules all pass."),
           ("Sent for review", "Approval queue", "Contains a clinical claim, so it goes to the clinical reviewer."), ("Approved", "Your clinical reviewer", "One sentence corrected, then approved."),
           ("Published", "Approved workflow", "The page goes live and the earlier version is saved."), ("Ready to undo", "Rollback", "The earlier version can be restored if needed.")]
    trail = '<ol class="pf-log">' + "".join(f'<li class="wow{" you" if s == "Approved" else ""}"><h3>{s}</h3><p class="who">{w}</p><p>{d}</p></li>' for s, w, d in log) + "</ol>"
    body = (answer('What is <span style="white-space:nowrap">human-in-the-loop</span> SEO?',
                   "Human-in-the-loop SEO means automation does the repeatable work and a named person approves the changes that carry risk. You keep the speed of AI without giving up control of your website, claims or brand.", "") +
            block("Two lanes for every change", "Before work starts, we agree which changes can run and which must wait.", lanes, sid="governance") +
            block("Every change leaves a record", "Example: one sentence on a clinic's treatment page, from proposal to publication.", trail, dark=True))
    return render("supervised", "Human-in-the-Loop SEO: Supervised AI Delivery",
                  "Automation with control built in. Low-risk SEO tasks run in approved workflows, while sensitive changes wait for human review, approval and a rollback plan.",
                  "Automation with <em>control built in.</em>",
                  "Routine tasks keep moving. Changes that carry risk stop until the right person says yes.", body,
                  [("Who approves the changes?", "You choose. Approvals can go to your marketing lead, a clinical or legal reviewer, a developer or your dedicated manager, depending on the type of change."),
                   ("Will approvals slow the work down?", "Routine work does not wait, because you approve those task types at the start. Only changes that carry real risk stop for a decision."),
                   ("Can a change be undone?", "Yes, where the change is reversible. Rollback steps are prepared before publication. Changes that would be hard to undo always need explicit approval first."),
                   "Can we have a dedicated manager?"],
                  ("Decide what automation can and cannot touch.", "Tell us about your approval process, regulations and brand rules. We will map them to a workflow."),
                  (["agents", "content", "reporting"], [("Dedicated Manager Programme", "/dedicated-search-growth-management/"), ("Healthcare and Medical Tourism", "/industries/healthcare-medical-tourism/"), ("Online Gaming", "/industries/online-gaming/")]))


def build():
    return dict(f() for f in (engine, agents, visibility, content, technical, reporting, supervised))
