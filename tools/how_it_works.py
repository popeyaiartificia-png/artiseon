"""Homepage "How it works": one object, rebuilt in front of the reader as they scroll through three steps.

assets/js/how-it-works.js draws it (WebGL2, no library) and adds .live to the track, which pins the frame.
Without JS or WebGL the three steps are a plain, readable row."""
from layout import title_area, corners, asset

# (title, line, count label, SEO work, AEO and GEO work). Keep each item under 22 characters: phones show two columns
STEPS = [
    ("Audit", "We read your pages the way AI search does, then list what it can't see and why it wouldn't trust you.", "things we check",
     ["Crawling, indexing", "Site architecture", "Redirects, canonicals", "Page speed, mobile", "Titles and metadata",
      "Keywords and intent", "Competitor gaps", "Internal links", "Backlink profile", "Local and hreflang"],
     ["AI crawler access", "AI answer baseline", "Buyer questions", "Answer and FAQ gaps", "Topic coverage",
      "Structured data", "Brand, entity facts", "Cited sources", "Competitors in AI", "Answer accuracy"]),
    ("Fix and create", "We ship the technical fixes, schema and content that give an answer engine something to cite.", "things we fix or build",
     ["Crawl, index fixes", "Site structure", "Redirects, canonicals", "Page speed fixes", "Titles and metadata",
      "Internal linking", "Service pages", "Local, country pages", "Programmatic pages", "Landing pages, forms"],
     ["Direct answer blocks", "FAQ pages", "Comparison pages", "Buying guides", "Expert-led articles",
      "Schema markup", "Expert profiles", "Brand fact fixes", "Digital PR", "LLM ad campaigns"]),
    ("Measure", "Every week you see which prompts, citations and visits moved, and which didn't.", "things we track",
     ["Index coverage", "Technical health", "Keyword rankings", "Impressions, clicks", "Page performance",
      "Local results", "New backlinks", "Organic visits", "Calls and forms", "Qualified leads"],
     ["Tracked AI prompts", "Brand mentions", "Cited URLs", "Answer accuracy", "Competitor mentions",
      "Share of AI answers", "Results by platform", "AI search visits", "Weekly changes", "LLM ad results"]),
]


def work(name, items):
    return f"<div><h4>{name}</h4><ul>{''.join(f'<li>{x}</li>' for x in items)}</ul></div>"


def how_it_works():
    steps = "".join(f'<li class="hw-step"><div class="hw-top"><span class="n">{i:02d}</span>{len(seo) + len(ai)} {label}</div><h3>{t}</h3><p>{d}</p>'
                    f'<div class="hw-work">{work("SEO", seo)}{work("AEO and GEO", ai)}</div></li>' for i, (t, d, label, seo, ai) in enumerate(STEPS, 1))
    rail = "".join(f"<span><i></i>{s[0]}</span>" for s in STEPS)
    return f"""<section id="how-it-works" class="art-how mb--16"><div class="container"><div class="section-inner border-1 bg-white">
  <div class="hw-head">{title_area("HOW IT WORKS", "From overlooked to cited")}</div>
  <div class="hw-track"><div class="hw-frame square-dot"><canvas aria-hidden="true"></canvas><ol>{steps}</ol><div class="hw-rail" aria-hidden="true">{rail}</div>{corners()}</div></div>
</div></div><script src="{asset("js/how-it-works.js")}" defer></script></section>"""
