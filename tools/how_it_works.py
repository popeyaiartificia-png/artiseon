"""Homepage "How it works": one object, rebuilt in front of the reader as they scroll through three steps.

assets/js/how-it-works.js draws it (WebGL2, no library) and adds .live to the track, which pins the frame.
Without JS or WebGL the three steps are a plain, readable row."""
from layout import title_area, corners, asset

STEPS = [
    ("Audit", "We read your pages the way AI search does, then list what it can't see and why it wouldn't trust you."),
    ("Fix and create", "We ship the technical fixes, schema and content that give an answer engine something to cite."),
    ("Measure", "Every week you see which prompts, citations and visits moved, and which didn't."),
]


def how_it_works():
    steps = "".join(f'<li class="hw-step"><span class="n">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS, 1))
    rail = "".join(f"<span><i></i>{t}</span>" for t, _ in STEPS)
    return f"""<section id="how-it-works" class="art-how mb--16"><div class="container"><div class="section-inner border-1 bg-white">
  <div class="hw-head">{title_area("HOW IT WORKS", "From overlooked to cited")}</div>
  <div class="hw-track"><div class="hw-frame square-dot"><canvas aria-hidden="true"></canvas><ol>{steps}</ol><div class="hw-rail" aria-hidden="true">{rail}</div>{corners()}</div></div>
</div></div><script src="{asset("js/how-it-works.js")}" defer></script></section>"""
