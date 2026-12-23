"""Homepage AI visibility showcase: interactive growth journey, four report charts.

Every number is SAMPLE DATA and is labelled so on the page (content master: no unverified performance numbers).
The figures agree with each other: 5 platforms x 200 tracked prompts = 1,000 answers checked a month.
To publish a real client result, replace the data block and the SAMPLE label together, with written approval."""
import json
from layout import title_area, btn, corners, img, PRIMARY_CTA

SAMPLE = "Sample data"
MENTIONS = [84, 96, 131, 178, 236, 301, 362, 418]          # answers naming the brand, of 1,000 a month
PLATFORMS = [("ChatGPT", 7, 44), ("Gemini", 9, 38), ("Perplexity", 12, 52), ("AI Overviews", 8, 41), ("Copilot", 6, 34)]
VOICE = [("Your brand", "you", [9, 10, 13, 17, 22, 27, 31, 34]),
         ("Competitor A", "a", [38, 38, 36, 34, 32, 30, 28, 27]),
         ("Competitor B", "b", [29, 28, 28, 26, 25, 24, 23, 22])]
VISITS = [120, 140, 190, 310, 480, 720, 1040, 1390]
QUESTIONS = [  # one per focus sector, each from the niche lists in industries.py; gaming stays B2B
    ("Healthcare", "Which clinics abroad specialise in All-on-4 dental implants?"),
    ("Gaming", "Which companies offer white-label platforms for licensed casino operators?"),
    ("Printing", "Who prints custom rigid boxes for cosmetics brands in Europe?")]
BUYERS = [  # one per sector in QUESTIONS; generated photos of buyers, never presented as clients or staff
    ("people-patient", "A patient comparing clinics abroad", "Woman relaxing in an armchair at home, reading her phone"),
    ("people-print-buyer", "A brand owner choosing a box printer", "Man leaning back at his desk, looking at a laptop"),
    ("people-gamer", "A gamer choosing what to play next", "Man wearing a headset, smiling as he plays a video game")]
GOOGLE = [2100, 2250, 2700, 3400, 4500, 5800, 7200, 8600]    # visits a month from Google search
GOOGLE_RANK = [24, 21, 16, 11, 8, 5, 3, 2]
AI_RANK = [0, 0, 4, 4, 3, 2, 1, 1]                          # place in the AI answer, 0 = not named
AI_ENQUIRIES = [2, 2, 3, 5, 7, 11, 15, 19]
ENQUIRIES = [14, 15, 19, 26, 35, 46, 58, 71]                # all search enquiries, AI ones included
NOTES = ["Starting point measured. AI answers leave you out.", "Technical fixes go live on your website.",
         "New answer pages earn your first AI mention.", "Comparison guides move you up on Google.",
         "Trade press coverage lifts you to third in the answer.", "You pass another competitor in the AI answer.",
         "You are the first name buyers see.", "Five times the enquiries you started with."]
N = len(MENTIONS)
assert sum(b for _, b, _ in PLATFORMS) * 2 == MENTIONS[0] and sum(a for *_, a in PLATFORMS) * 2 == MENTIONS[-1]
assert ENQUIRIES[-1] <= 72 and ENQUIRIES[-1] / ENQUIRIES[0] >= 5


def _growth(s):
    return f"+{round((s[-1] / s[0] - 1) * 100)}%"


def _table(heads, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    tr = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<details class="vs-data"><summary>View as table</summary><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></details>'


def _card(title, sub, plot, stats, source, table, legend=""):
    st = "".join(f'<div><dd>{v}</dd><dt>{l}</dt></div>' for v, l in stats)
    return f"""<article class="vs-card wow fadeInUp"><header><div><h3>{title}</h3><p>{sub}</p></div><span class="vs-tag">{SAMPLE}</span></header>
  {legend}{plot}<dl class="vs-stats">{st}</dl><footer><span>Source in a live report: {source}</span>{table}</footer></article>"""


def _months():
    return '<div class="vs-x" aria-hidden="true">' + "".join(f"<span>M{i}</span>" for i in range(1, N + 1)) + "</div>"


def _grid(ticks, top, unit):
    return "".join(f'<span class="vs-tick" style="bottom:{t / top * 100:g}%"><b>{t:,}{unit}</b></span>' for t in ticks)


def _columns():
    cols = "".join(f'<div class="vs-col" data-tip="Month {i}|{v} of 1,000 answers"><i style="height:{v / 450 * 100:.1f}%">{f"<b>{v}</b>" if i in (1, N) else ""}</i></div>'
                   for i, v in enumerate(MENTIONS, 1))
    return f'<div class="vs-plot no-axis" role="img" aria-label="Brand mentions rise from {MENTIONS[0]} in month 1 to {MENTIONS[-1]} in month {N}"><div class="vs-area vs-cols">{cols}</div>{_months()}</div>'


def _dumbbell():
    rows = "".join(f"""<div class="vs-db" data-tip="{n}|Before {b}%, after {a}%"><span class="n">{n}</span><span class="t"><i class="l" style="left:{b / 60 * 100:.1f}%;width:{(a - b) / 60 * 100:.1f}%"></i>
      <i class="d b" style="left:{b / 60 * 100:.1f}%"></i><i class="d a" style="left:{a / 60 * 100:.1f}%"></i></span><span class="v">{b}% <span aria-hidden="true">→</span> <b>{a}%</b></span></div>""" for n, b, a in PLATFORMS)
    return f'<div class="vs-plot vs-dbs">{rows}</div>'


def _lines(series, ticks, top, unit, label, area=False):
    """Stretching SVG for the strokes, HTML for the text, so labels stay readable on phones."""
    x = lambda i: (i + .5) / N * 100
    y = lambda v: 100 - v / top * 100
    svg = dots = ends = ""
    for name, cls, vals in reversed(series):   # own brand last, on top
        pts = " ".join(f"{x(i):.2f},{y(v):.2f}" for i, v in enumerate(vals))
        if area:
            svg += f'<polygon class="{cls}" points="{x(0):.2f},100 {pts} {x(N - 1):.2f},100"/>'
        svg += f'<polyline class="{cls}" points="{pts}"/>'
        dots += f'<i class="vs-dot {cls}" style="left:{x(N - 1):.2f}%;top:{y(vals[-1]):.2f}%"></i>'
        ends += f'<span class="vs-end {cls}" style="right:{100 - x(N - 1):.2f}%;top:{y(vals[-1]):.2f}%">{vals[-1]:,}{unit}</span>' if len(series) == 1 else \
            f'<span class="vs-end side {cls}" style="top:{y(vals[-1]):.2f}%"><b>{vals[-1]}{unit}</b> <span>{name}</span></span>'
    hits = "".join('<div class="vs-hit" data-tip="Month {}|{}"></div>'.format(
        i + 1, "|".join((f"{n}: " if len(series) > 1 else "") + f"{v[i]:,}{unit}" + ("" if len(series) > 1 else " visits") for n, _, v in series)) for i in range(N))
    return f"""<div class="vs-plot{' has-side' if len(series) > 1 else ''}" role="img" aria-label="{label}"><div class="vs-area">{_grid(ticks, top, unit)}
    <svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{svg}</svg>{dots}{ends}<div class="vs-hits">{hits}</div></div>{_months()}</div>"""


def _journey():
    """Interactive growth visual. Rendered at the last month; artiseon.js moves it when the slider moves."""
    top = 11000
    x = lambda i: i / (N - 1) * 100
    y = lambda v: 100 - v / top * 100
    total = [g + v for g, v in zip(GOOGLE, VISITS)]
    line = lambda vals: " ".join(f"{x(i):.2f},{y(v):.2f}" for i, v in enumerate(vals))
    back = " ".join(f"{x(i):.2f},{y(GOOGLE[i]):.2f}" for i in reversed(range(N)))
    svg = f"""<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polygon class="g" points="0,100 {line(GOOGLE)} 100,100"/>
      <polygon class="ai" points="{line(total)} {back}"/><polyline class="g" points="{line(GOOGLE)}"/><polyline class="ai" points="{line(total)}"/></svg>"""
    data = [{"y": round(y(total[i]), 2), "visits": f"{total[i]:,}", "google": f"#{GOOGLE_RANK[i]}", "rank": AI_RANK[i], "enq": ENQUIRIES[i], "ai": AI_ENQUIRIES[i], "note": NOTES[i]} for i in range(N)]
    last = data[-1]
    rivals = "".join(f'<li style="--p:{i}"><i>{i + 1}</i><span>Competitor {n}</span></li>' for i, n in enumerate("ABCD", 1))
    squares = "".join(f'<i class="{"g" if i < last["enq"] - last["ai"] else "ai" if i < last["enq"] else ""}"></i>' for i in range(72))
    # radios + CSS :has() swap the question, no script needed
    sectors = '<fieldset class="vj-sectors"><legend class="visually-hidden">Example buyer question by sector</legend>' + "".join(
        f'<label><input type="radio" name="vj-sector"{"" if i else " checked"}><span>{n}</span></label>' for i, (n, _) in enumerate(QUESTIONS)) + "</fieldset>"
    questions = "".join(f'<p class="q">“{q}”</p>' for _, q in QUESTIONS)
    ticks = "".join(f'<span style="left:{x(i):.2f}%">M{i + 1}</span>' for i in range(N))
    table = _table(["Month", "Google visits", "AI visits", "Google position", "Place in AI answer", "Enquiries"],
                   [(f"Month {i + 1}", f"{GOOGLE[i]:,}", f"{VISITS[i]:,}", GOOGLE_RANK[i], AI_RANK[i] or "Not named", ENQUIRIES[i]) for i in range(N)])
    return f"""<div class="vs-journey wow fadeInUp" data-months='{json.dumps(data)}'>
  <div class="vj-main">
    <div class="vj-top"><div><p>Visits from search a month</p><strong data-f="visits">{last["visits"]}</strong></div><div><p>Google position</p><strong data-f="google">{last["google"]}</strong></div><span class="vs-tag">{SAMPLE}</span></div>
    <p class="vs-legend"><span><i class="goog"></i>Google search</span><span><i class="you"></i>AI assistants</span></p>
    <div class="vj-chart" style="--x:100%;--y:{last["y"]}%">{_grid([5000, 10000], top, "")}<div class="vj-ghost">{svg}</div><div class="vj-live">{svg}</div><span class="vj-head"></span><i class="vj-dot"></i></div>
    <input class="vj-range" type="range" min="1" max="{N}" value="{N}" step="1" aria-label="Month of the programme" aria-valuetext="Month {N}: {last["note"]}">
    <div class="vj-ticks" aria-hidden="true">{ticks}</div>
    <div class="vj-note"><p><b data-f="month">Month {N}</b><span data-f="note">{last["note"]}</span></p><button type="button" class="vj-play">Replay</button></div>
  </div>
  <div class="vj-rail">
    <div class="vj-answer">{sectors}<div class="qs">{questions}</div><p class="l">Who the AI answer recommends</p>
      <ol class="vj-ladder"><li class="you" style="--p:0"><i>1</i><span>Your brand</span></li>{rivals}</ol></div>
    <div class="vj-enq"><div><strong data-f="enq">{last["enq"]}</strong><p>qualified enquiries a month<br>Each square is one enquiry</p></div><div class="vj-squares" aria-hidden="true">{squares}</div></div>
  </div>
  <div class="vj-cta"><p>Your month 1 starts with knowing where you stand today.</p>{table}{btn(*PRIMARY_CTA)}</div>
</div>"""


def _buyers():
    figs = "".join(f'<figure>{img(k, alt)}<figcaption>{cap}</figcaption></figure>' for k, cap, alt in BUYERS)
    return f'<div class="vs-buyers wow fadeInUp"><h3>Behind every prompt is a person deciding who to trust</h3>{figs}</div>'


def showcase():
    ms = [f"Month {i}" for i in range(1, N + 1)]
    cards = [
        _card("Answers that name your brand", "Mentions per 1,000 AI answers checked each month", _columns(),
              [(_growth(MENTIONS), "Brand mentions"), ("8% to 42%", "Mention rate")], "prompt log", _table(["Month", "Mentions"], zip(ms, MENTIONS))),
        _card("Before and after, by platform", "Share of 200 tracked prompts where the brand appears", _dumbbell(),
              [("5 of 5", "Platforms improved"), ("+40 pts", "Largest gain, on Perplexity")], "prompt log by platform", _table(["Platform", "Before", "After"], [(n, f"{b}%", f"{a}%") for n, b, a in PLATFORMS]),
              '<p class="vs-legend"><span><i class="before"></i>Before, month 1</span><span><i class="you"></i>After, month 8</span></p>'),
        _card("Share of voice", "Your share of all brand mentions in the tracked answers", _lines(VOICE, [0, 20, 40], 45, "%", "Your brand rises from 9% to 34% and passes both competitors"),
              [("3rd to 1st", "Position among tracked brands"), ("+25 pts", "Share of voice")], "prompt log and competitor set",
              _table(["Month"] + [n for n, *_ in VOICE], [(m, *(f"{v[i]}%" for *_, v in VOICE)) for i, m in enumerate(ms)]),
              '<p class="vs-legend narrow">' + "".join(f'<span><i class="{c}"></i>{n}</span>' for n, c, _ in VOICE) + "</p>"),
        _card("Visits from AI assistants", "Monthly website sessions referred by AI platforms", _lines([("Visits", "you", VISITS)], [0, 500, 1000, 1500], 1600, "", f"Monthly visits rise from {VISITS[0]} to {VISITS[-1]:,}", area=True),
              [("120 to 1,390", "Visits a month"), ("2 to 19", "Qualified enquiries a month")], "web analytics and CRM", _table(["Month", "Visits"], [(m, f"{v:,}") for m, v in zip(ms, VISITS)]))]
    return f"""<section id="ai-visibility-showcase" class="art-showcase mb--16"><div class="container"><div class="section-inner square-dot">
  <div class="vs-head">{title_area("AI VISIBILITY SHOWCASE", "From missing in the answer <br>to named in it")}
    <p>We ask the same buyer questions on the same AI platforms every month and compare the answers with where you started. This is what that report looks like, shown with sample data rather than client results.</p></div>
  {_journey()}<div class="vs-grid">{"".join(cards[:2])}{_buyers()}{"".join(cards[2:])}</div>
  <div class="vs-foot"><p>AI answers vary by platform, query, user, location and time, so no provider can guarantee a mention or citation.</p>{btn(*PRIMARY_CTA)}</div>{corners()}
</div></div></section>"""
