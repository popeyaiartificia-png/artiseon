// Artiseon: form validation + submit with the content-master success/error messages; footer year.
const ART_MAX_PROOF = 5 * 1024 ** 2; // enquiries.php has the same limit
const artMoney = (n, currency) => new Intl.NumberFormat("en", { ...(currency && { style: "currency", currency }), maximumFractionDigits: 2, trailingZeroDisplay: "stripIfInteger" }).format(n);
// Sent: the thank-you takes the form's place. The form keeps its values, so a mistyped address can be corrected without filling it all in again.
const artThanks = (form, text) => {
  const done = document.createElement("div");
  done.className = "form-done";
  done.innerHTML = `<svg viewBox="0 -.5 11 11" aria-hidden="true">${[4, 5, 6, 5, 4, 3, 2].map((y, i) => `<rect x="${i + 2}" y="${y}" width="1.02" height="2" style="--i:${i}"/>`).join("")}</svg>
    <h2 tabindex="-1">Thanks for responding.</h2><p class="fd-text"></p>
    <p class="fd-to"><span>/WE WILL REPLY TO</span><b></b></p><button type="button">Wrong address? Edit and send again</button>`;
  done.querySelector(".fd-text").textContent = text.replace(/^Thank you\.\s*/, "");
  done.querySelector("b").textContent = form.elements.email.value;
  const swap = (sent) => {
    form.hidden = sent;
    sent ? form.after(done) : done.remove();
    window.ScrollTrigger?.refresh(); // the page changed height
  };
  done.querySelector("button").addEventListener("click", () => { swap(false); form.elements.email.focus(); });
  swap(true);
  done.querySelector("h2").focus({ preventScroll: true }); // screen readers read the result
  done.scrollIntoView({ block: "center" });
};
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".js-year").forEach((el) => (el.textContent = new Date().getFullYear()));

  document.querySelectorAll("form.artiseon-form").forEach((form) => {
    const msg = form.querySelector(".form-messages"), send = form.querySelector('[type="submit"]');
    const fail = (text) => {
      msg.textContent = text || msg.dataset.error;
      msg.className = "form-messages err";
    };
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      let valid = true;
      form.querySelectorAll("input, select, textarea").forEach((f) => {
        if (f.type === "file") f.setCustomValidity(f.files[0]?.size > ART_MAX_PROOF ? "That file is over 5 MB. Please attach a smaller one." : "");
        const bad = !f.checkValidity();
        f.setAttribute("aria-invalid", bad ? "true" : "false");
        if (bad) valid = false;
      });
      if (!valid) {
        const first = form.querySelector(":invalid");
        first.focus();
        return fail(first.validity.customError && first.validationMessage);
      }
      msg.textContent = "";
      send.disabled = true; // one click, one enquiry
      try {
        // The endpoint is a placeholder until a form backend / CRM is connected.
        const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!res.ok) return fail((await res.json().catch(() => ({}))).message);
        // Half-price offer on the pricing section: the price appears only once the spend and proof are in.
        const { spend, currency } = form.elements;
        const half = spend && artMoney(spend.value / 2, currency.value);
        artThanks(form, msg.dataset.success.replace("{half}", half));
        if (half) form.dispatchEvent(new CustomEvent("art:half", { detail: half, bubbles: true }));
      } catch {
        fail();
      } finally {
        send.disabled = false;
      }
    });
  });
});

// Half-price offer: the invoice follows the form. The section pops up as it scrolls into view. The scissors cut the invoice each time it is seen or hovered, and when the price is revealed.
const artWrite = (el, text) => { el.textContent = text; el.style.setProperty("--n", text.length); }; // --n: long amounts shrink to fit
document.addEventListener("DOMContentLoaded", () => {
  const offer = document.querySelector(".hp-offer");
  if (!offer) return;
  const form = offer.querySelector("form"), bill = offer.querySelector(".hp-bill"), drop = offer.querySelector(".hp-drop");
  const [full, half] = bill.querySelectorAll("strong"), steps = offer.querySelectorAll(".hp-steps li"), file = drop.querySelector("b");
  const { spend, currency, proof } = form.elements;
  const setFile = () => {
    const name = proof.files[0]?.name;
    file.textContent = name || file.dataset.empty;
    const ok = !!name && proof.files[0].size <= ART_MAX_PROOF;
    drop.classList.toggle("has", ok);
    return ok;
  };
  form.addEventListener("input", (e) => {
    e.target.removeAttribute("aria-invalid"); // being corrected: drop the old error
    form.querySelector(".form-messages").textContent = "";
    const amount = spend.value && spend.checkValidity(), attached = setFile();
    artWrite(full, amount ? artMoney(spend.value, currency.value) : "100%");
    artWrite(half, "50% less");
    bill.classList.toggle("proof", attached);
    [amount && currency.value, attached, false].forEach((on, i) => steps[i].classList.toggle("on", !!on));
  });
  form.addEventListener("art:half", (e) => {
    setFile();
    cut(() => { artWrite(half, e.detail); steps[2].classList.add("on"); });
  });
  const cut = (then) => { bill.classList.add("cue"); setTimeout(() => { then?.(); bill.classList.remove("cue"); }, 500); };
  bill.addEventListener("pointerenter", () => cut());
  new IntersectionObserver(([e]) => bill.classList.toggle("cue", !e.isIntersecting), { threshold: 0.6 }).observe(bill);
  offer.classList.add("cue");
  const seen = new IntersectionObserver(([e]) => { if (e.isIntersecting) { seen.disconnect(); offer.classList.remove("cue"); } }, { threshold: 0.15 });
  seen.observe(offer);
  const carried = sessionStorage.getItem("art-spend"); // typed in the popup on another page
  if (carried) {
    sessionStorage.removeItem("art-spend");
    [spend.value, currency.value] = carried.split("|");
    form.dispatchEvent(new Event("input"));
  }
});

// Half-price popup (markup: offer_popup() in tools/layout.py). It opens by itself once a day; the "Cut costs by 50%" tab opens it any time.
const ART_POP_AFTER = 6000, ART_POP_EVERY = 864e5; // ms: wait on the page, then rest between two automatic openings
document.addEventListener("DOMContentLoaded", () => {
  const pop = document.querySelector(".hp-pop"), tab = document.querySelector(".hp-tab"), offer = document.querySelector(".hp-offer");
  if (!pop) return;
  const bill = pop.querySelector(".hp-bill"), go = pop.querySelector(".hp-go"), [spend, currency] = pop.querySelectorAll("input, select");
  let offerSeen = false;
  const setTab = () => (tab.hidden = pop.open || offerSeen);
  const open = () => {
    if (pop.open) return;
    localStorage.setItem("art-offer", Date.now());
    bill.classList.add("cue");
    // Phones get a sheet that leaves the page usable: search engines mark down mobile popups that block it.
    matchMedia("(max-width: 767px)").matches ? pop.show() : pop.showModal();
    setTab();
    setTimeout(() => bill.classList.remove("cue"), 300);
  };
  tab.addEventListener("click", open);
  pop.addEventListener("close", setTab);
  pop.addEventListener("wheel", (e) => e.stopPropagation(), { passive: true }); // smoothscroll.js would scroll the page behind
  pop.addEventListener("click", (e) => { if (e.target === pop || e.target.closest(".hp-close")) pop.close(); }); // the dialog itself is only hit on its backdrop
  pop.addEventListener("input", () => artWrite(bill.querySelector("strong"), spend.value && spend.checkValidity() ? artMoney(spend.value, currency.value) : "100%"));
  spend.addEventListener("keydown", (e) => { if (e.key === "Enter") go.click(); });
  go.addEventListener("click", (e) => {
    if (!offer) return sessionStorage.setItem("art-spend", `${spend.value}|${currency.value}`);
    e.preventDefault();
    pop.close();
    const form = offer.querySelector("form");
    if (spend.value) form.elements.spend.value = spend.value;
    if (currency.value) form.elements.currency.value = currency.value;
    form.dispatchEvent(new Event("input"));
    offer.parentElement.scrollIntoView(); // not the offer: it is still shifted by its entrance
    form.elements.name.focus({ preventScroll: true });
  });
  if (offer) {
    new IntersectionObserver(([e]) => { offerSeen = e.isIntersecting; setTab(); }).observe(offer);
    offer.addEventListener("art:half", () => localStorage.setItem("art-offer", Infinity)); // sent: never open by itself again
  }
  setTab();

  // The pricing page opens with this offer already.
  if (document.getElementById("half-price") || Date.now() - localStorage.getItem("art-offer") < ART_POP_EVERY) return;
  const inView = (el) => { const r = el.getBoundingClientRect(); return r.top < innerHeight && r.bottom > 0; };
  const timer = setInterval(() => {
    if (pop.open || Date.now() - localStorage.getItem("art-offer") < ART_POP_EVERY) return clearInterval(timer);
    // Never over a form, a field, the open chat or a page in the background: try again later.
    if (document.hidden || document.querySelector(".ac-panel[open]") || document.activeElement.matches("input, select, textarea") || [...document.querySelectorAll(".artiseon-form")].some(inView)) return;
    open();
  }, ART_POP_AFTER);
});

// Every audit, plan and meeting button opens the common enquiry form on /contact/, with that option already picked in it.
// Menus, "See the full scope" and links inside articles still open the pages themselves. Values: ROUTE_OPTS in tools/layout.py.
const ART_ROUTES = {
  "free-visibility-audit": "Free Visibility Audit",
  "comprehensive-search-audit": "Comprehensive Paid Audit",
  "managed-ai-search-growth": "Managed AI Search Programme",
  "dedicated-search-growth-management": "Dedicated Manager Programme",
  "book-a-strategy-meeting": "",
  "technology-and-automation": "",
};
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("a[href]:not(nav a, .pf-links a, .wy-more, .art-post a)").forEach((a) => {
    // The pricing cards' own button is "#enquiry": the full scope link beside it says which option it is for.
    const to = a.matches('.wy-panel [href="#enquiry"]') ? a.previousElementSibling : a;
    const page = to.pathname.split("/").at(-2);
    if (!(page in ART_ROUTES) || (to.hash && to.hash !== "#contact")) return;
    const route = /automation project/i.test(a.textContent) ? "" : ART_ROUTES[page];
    a.href = to.pathname.replace(/[^/]+\/[^/]*$/, "contact/") + (route && "?route=" + encodeURIComponent(route)) + "#f-name"; // the first field: on phones the form sits below the contact details
  });
  const route = new URLSearchParams(location.search).get("route");
  const select = document.querySelector('#contact [name="route"]');
  if (route && select) select.value = route; // not one of the options: stays on "Select…"
});

// AI visibility showcase: one tooltip for every chart mark. The same values are in each card's table.
document.addEventListener("DOMContentLoaded", () => {
  const root = document.querySelector(".art-showcase");
  if (!root) return;
  const tip = document.createElement("div");
  tip.className = "vs-tip";
  tip.hidden = true;
  document.body.append(tip);
  root.addEventListener("pointermove", (e) => {
    const mark = e.target.closest("[data-tip]");
    tip.hidden = !mark;
    if (!mark) return;
    const [head, ...rows] = mark.dataset.tip.split("|");
    tip.replaceChildren(Object.assign(document.createElement("b"), { textContent: head }), ...rows.map((t) => Object.assign(document.createElement("div"), { textContent: t })));
    tip.style.left = Math.min(Math.max(e.clientX, 90), innerWidth - 90) + "px";
    tip.style.top = e.clientY + "px";
  });
  root.addEventListener("pointerleave", () => (tip.hidden = true));
});

// Links such as /#pricing: the pinned and slider sections add height after the browser has jumped, so jump again once loaded.
// Fresh visits only: reload and back/forward keep the reader's own scroll position.
// A link to a collapsed entry (the sub-industries in the Industries menu) also opens it.
const hashTarget = () => {
  const target = location.hash && document.getElementById(location.hash.slice(1));
  if (target && target.matches("details")) target.open = true;
  const tabs = [...document.querySelectorAll(".in-tabs a")]; // Services page: mark the picked group's tab
  if (tabs.some((t) => t.hash)) {
    const on = tabs.find((t) => t.hash && t.hash === location.hash) || tabs[0];
    tabs.forEach((t) => (t === on ? t.setAttribute("aria-current", t.hash ? "true" : "page") : t.removeAttribute("aria-current")));
  }
  return target;
};
window.addEventListener("hashchange", () => { hashTarget(); window.ScrollTrigger?.refresh(); }); // the page may have changed height
window.addEventListener("load", () => {
  const target = hashTarget();
  if (target && performance.getEntriesByType("navigation")[0]?.type === "navigate") target.scrollIntoView();
});

// AI visibility showcase: drag (or replay) eight months of growth. Without JS the last month is shown.
document.addEventListener("DOMContentLoaded", () => {
  const box = document.querySelector(".vs-journey");
  if (!box) return;
  const months = JSON.parse(box.dataset.months);
  const $ = (s) => box.querySelector(s);
  const chart = $(".vj-chart"), range = $(".vj-range"), you = $(".vj-ladder .you");
  const rivals = box.querySelectorAll(".vj-ladder li:not(.you)"), squares = box.querySelectorAll(".vj-squares i");
  let timer;
  const show = (n) => {
    const m = months[n - 1], place = m.rank || 5;
    range.value = n;
    range.setAttribute("aria-valuetext", `Month ${n}: ${m.note}`);
    chart.style.setProperty("--x", ((n - 1) / (months.length - 1)) * 100 + "%");
    chart.style.setProperty("--y", m.y + "%");
    Object.entries({ ...m, month: `Month ${n}` }).forEach(([k, v]) => { const el = $(`[data-f="${k}"]`); if (el) el.textContent = v; });
    you.classList.toggle("out", !m.rank);
    you.style.setProperty("--p", place - 1);
    you.children[0].textContent = m.rank || "–";
    you.children[1].textContent = m.rank ? "Your brand" : "Your brand is not named";
    rivals.forEach((li, i) => { const p = i + 1 < place ? i : i + 1; li.style.setProperty("--p", p); li.children[0].textContent = p + 1; });
    squares.forEach((sq, i) => (sq.className = i < m.enq - m.ai ? "g" : i < m.enq ? "ai" : ""));
  };
  const stop = () => clearInterval(timer);
  const play = () => {
    stop();
    let n = 1;
    show(n);
    timer = setInterval(() => (n < months.length ? show(++n) : stop()), 1100);
  };
  range.addEventListener("input", () => { stop(); show(+range.value); });
  $(".vj-play").addEventListener("click", play);
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const seen = new IntersectionObserver(([e]) => { if (e.isIntersecting) { seen.disconnect(); play(); } }, { threshold: 0.6 });
  seen.observe(chart);
});

// Home hero: the loop is CSS; this button only pauses it.
document.querySelector(".art-hero-pause")?.addEventListener("click", ({ currentTarget: b }) => {
  const paused = b.getAttribute("aria-pressed") !== "true";
  b.setAttribute("aria-pressed", paused);
});

// The centre tile in the original imported WordPress banner leans towards the pointer.
document.addEventListener("DOMContentLoaded", () => {
  const hero = document.querySelector(".home-hero");
  if (!hero || !matchMedia("(hover: hover) and (prefers-reduced-motion: no-preference)").matches) return;
  const tile = hero.querySelector(".mid-icon .inner");
  const lean = (x, y) => { tile.style.setProperty("--mx", x); tile.style.setProperty("--my", y); };
  hero.addEventListener("pointermove", (e) => {
    const r = hero.getBoundingClientRect();
    lean(((e.clientX - r.left) / r.width) * 2 - 1, ((e.clientY - r.top) / r.height) * 2 - 1);
  });
  hero.addEventListener("pointerleave", () => lean(0, 0));
});

// The shift: each scene plays when it is half in view; hovering a finished one plays it again.
document.addEventListener("DOMContentLoaded", () => {
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (e.isIntersecting) { seen.unobserve(e.target); e.target.classList.add("play"); }
  }), { threshold: 0.5 });
  document.querySelectorAll(".sh-col svg").forEach((svg) => {
    svg.classList.add("cue");
    seen.observe(svg);
    svg.addEventListener("animationend", (e) => e.stopPropagation()); // wow.js on a parent throws on SVG targets
    svg.addEventListener("pointerenter", () => {
      const scene = svg.getAnimations({ subtree: true });
      if (scene.every((a) => a.playState === "finished")) scene.forEach((a) => a.play());
    });
  });
});

// FAQ: closing the answer above can push the question just opened off the top of the screen, so bring it back.
document.addEventListener("shown.bs.collapse", (e) => {
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  e.target.closest(".wpr-faq-area .accordion-item")?.querySelector(".accordion-header").scrollIntoView({ block: "nearest", behavior: calm ? "auto" : "smooth" });
});

// Chat assistant, on every page. No AI service and no API key: every answer is written here, and nothing typed leaves the browser.
// a: ways to give the same answer; it starts on a random one and moves to the next each time. when: typed questions it also answers. link: [label, address].
const ART_CHAT = [
  {
    q: "What is the difference between SEO, AEO and GEO?",
    when: /^(?!.*audit)(?=.*\b(seo|aeo|geo)\b).*(differen|\bvs\b|versus|compare|what is|what'?s|what are|mean|explain)/,
    a: [
      "They overlap, but each has its own job. SEO helps people find your website in search engines such as Google. AEO shapes your pages so they answer questions directly. GEO is about how AI tools such as ChatGPT understand and describe your business. They work best together.",
      "Think of three places a customer can meet you. SEO: the search results. AEO: the direct answer to their question. GEO: the reply an AI assistant writes for them. We plan all three together, because the work overlaps.",
      "Here is an example. Someone searches for a service and finds your page: that is SEO. They ask a question and your page gives the clear answer: that is AEO. They ask an AI assistant for options, and it understands who you are and what you do: that is GEO.",
      "The short version: SEO is about being found, AEO is about being the answer, and GEO is about being understood by AI. Good, well-organised information on your website helps with all three.",
    ],
  },
  {
    q: "Do you guarantee first-page rankings?",
    when: /guarantee|promise|first.?page|page (one|1)\b|top of google|rank (me|us|first|number|no\b|#)/,
    a: [
      "No, and no responsible provider can. Search engines control their own rankings, and results change with competition, location, query and time. What we do is agree on measurable work, report progress and adjust based on evidence.",
      "Honestly, no. Nobody outside the search engine decides the results. We start by measuring where you are today, agree which numbers matter to you, and report against them.",
      "We can't promise a position. The same search can show different results in another place or on another day. You will know what work is agreed, how it is measured and what has changed.",
      "No. That goes for Google rankings and for being mentioned by ChatGPT or other AI tools. We improve the quality and clarity of your information, track what happens, and adjust the plan from there.",
    ],
  },
  {
    q: "What is included in the free audit?",
    when: /^(?!.*\bpaid\b).*audit/,
    link: ["Request a free audit", "/contact/?route=Free%20Visibility%20Audit#f-name"],
    a: [
      "We look at selected visible parts of your website and search presence, across SEO, AEO and GEO, and point out what deserves a closer look. It is a first assessment, not a full technical audit.",
      "You get an initial review: what we noticed, which opportunities are visible, and a conversation about next steps. We confirm the exact scope after you send your request.",
      "Think of it as a first check-up for your search visibility. It covers selected parts you can see from the outside. A full technical crawl and a complete competitor analysis belong to the paid audit.",
      "It is a quick way to see where you stand. We review selected parts of your website and how you show up in search, then share our observations. If something needs deeper work, we will discuss it with you.",
    ],
  },
  {
    q: "What is the difference between a free audit and a paid audit?",
    when: /\bpaid\b.*audit|audit.*\bpaid\b/,
    link: ["Ask about a paid audit", "/contact/?route=Comprehensive%20Paid%20Audit#f-name"],
    a: [
      "The free audit gives you first observations. The paid audit is a full diagnosis of your technical SEO, content, competitors, AEO and GEO signals and conversion paths, with prioritised recommendations and a roadmap.",
      "It comes down to depth. Free: an initial look at selected visible areas. Paid: a structured study that ends with a list of issues by priority, a 90-day action roadmap and a review meeting with your team.",
      "The free audit helps you see whether there is something worth fixing. The paid audit tells you what is limiting your visibility and what to do about it, in order of priority.",
      "Start with the free one if you want a first picture. Choose the paid one if you need the detail: keyword and page opportunities, content gaps, competitor findings and a 90-day action roadmap.",
    ],
  },
  {
    q: "Can you manage everything for us?",
    when: /(manage|handle|run|do|take care of) (everything|it all|all|it|this)\b|dedicated manager|full.?service|done.for.you/,
    link: ["Discuss a programme", "/contact/#f-name"],
    a: [
      "Yes, within the scope we agree together. You can choose an AI-enabled managed programme with specialist oversight, or a dedicated manager who coordinates the team for you.",
      "Yes. There are two ways to do it. In one, AI workflows do the recurring work and our specialists supervise it. In the other, a named manager is your point of contact and runs the programme with our team.",
      "We can. Research, content planning, technical work, monitoring and reporting can all sit with us. How much we handle, and what needs your approval, is agreed at the start.",
      "Yes, and you stay in control. We agree the scope, the approvals and the reporting first. Then either our AI-enabled programme or a dedicated manager keeps the work moving.",
    ],
  },
];
const ART_CHAT_HELLO = {
  when: /^(hi+|hello|hey|namaste|good (morning|afternoon|evening))( there)?\W*$/,
  a: [
    "Hi! I'm Artiseon's automated assistant. What would you like to know?",
    "Hello, and welcome to Artiseon. I'm an automated assistant. Pick a question below or type your own.",
    "Hi there! I'm the Artiseon assistant, a bot with answers to the questions we hear most. Where shall we start?",
  ],
};
const ART_CHAT_THANKS = { when: /^(ok(ay)? )?(thanks|thank you|thx)\b.{0,20}$/, a: ["You're welcome! Is there anything else you would like to know?", "Happy to help. Ask me another one any time."] };
const ART_CHAT_OTHER = {
  a: [
    "I don't have a ready answer for that one, but our team can help. Send it to them here:",
    "That is a question for our team. You can pass it on with the button below:",
    "I'd rather not guess at that. Our team can give you a proper answer:",
  ],
};
// Prices depend on the agreed scope, so a question about cost always goes to the team.
const artChatFind = (text) => {
  const t = text.toLowerCase().replace(/’/g, "'").trim();
  return (!/\b(pric|costs?\b|how much|fees?\b|charges?\b|quote)/.test(t) && [ART_CHAT_HELLO, ART_CHAT_THANKS, ...ART_CHAT].find((item) => item.when.test(t))) || ART_CHAT_OTHER;
};
const artChatNext = (item) => item.a[(item.n = ((item.n ?? Math.floor(Math.random() * item.a.length)) + 1) % item.a.length)];

document.addEventListener("DOMContentLoaded", () => {
  const icon = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
  document.body.insertAdjacentHTML("beforeend", `<button type="button" class="ac-launch" aria-haspopup="dialog" aria-label="Chat with us"><i class="ac-face"></i><span class="ac-say"></span></button>
<dialog class="ac-panel" aria-labelledby="ac-title">
  <div class="ac-head"><i class="ac-face"></i><div><strong id="ac-title" tabindex="-1" autofocus>Artiseon Assistant</strong><span>Automated answers, any time</span></div>
    <button type="button" class="ac-close" aria-label="Close chat">${icon("M5 5l14 14M19 5 5 19")}</button></div>
  <div class="ac-log" role="log" tabindex="0" aria-label="Conversation"></div>
  <form class="ac-form"><input type="text" aria-label="Your question" placeholder="Type your question…" maxlength="500" autocomplete="off" enterkeyhint="send"><button aria-label="Send">${icon("M4 12h15M13 6l6 6-6 6")}</button></form>
</dialog>`);
  const panel = document.querySelector(".ac-panel"), log = panel.querySelector(".ac-log"), form = panel.querySelector(".ac-form"), input = form.querySelector("input");
  const add = (tag, cls, text, to = log) => { const el = Object.assign(document.createElement(tag), { className: cls, textContent: text }); to.append(el); return el; };
  const link = ([label, href], to) => { add("a", "ac-link", label, to).href = href; };
  const chips = add("div", "ac-chips", "");
  let typing = false;

  const reply = (item, asked) => {
    typing = true;
    chips.remove(); // back under the answer once it is there
    const text = artChatNext(item), bubble = add("div", "ac-msg bot typing", "");
    bubble.innerHTML = "<i></i><i></i><i></i>";
    log.scrollTop = log.scrollHeight;
    setTimeout(() => {
      bubble.classList.remove("typing");
      bubble.textContent = text;
      if (item === ART_CHAT_OTHER) link(["Send this question to the team", "/contact/#ask=" + encodeURIComponent(asked.textContent)], bubble);
      else if (item.link) link(item.link, bubble);
      ART_CHAT.forEach((i) => (i.chip.hidden = i === item));
      log.append(chips);
      log.scrollTop = asked ? asked.offsetTop - 16 : 0; // question and answer stay in view, the next questions follow below
      typing = false;
    }, Math.min(600 + text.length * 6, 1900));
  };
  const ask = (item, text) => { if (!typing) reply(item, add("div", "ac-msg me", text)); };

  ART_CHAT.forEach((item) => {
    item.chip = add("button", "", item.q, chips);
    item.chip.type = "button";
    item.chip.addEventListener("click", () => { ask(item, item.q); log.focus({ preventScroll: true }); }); // the chip itself is about to go
  });
  add("a", "", "Ask something else", chips).href = "/contact/#f-name";

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (!text || typing) return;
    input.value = "";
    ask(artChatFind(text), text);
  });
  document.querySelector(".ac-launch").addEventListener("click", () => {
    panel.show();
    if (!log.querySelector(".ac-msg")) reply(ART_CHAT_HELLO);
  });
  panel.addEventListener("click", (e) => { if (e.target.closest(".ac-close, a")) panel.close(); });
  panel.addEventListener("keydown", (e) => { if (e.key === "Escape") panel.close(); });
  panel.addEventListener("wheel", (e) => e.stopPropagation(), { passive: true }); // smoothscroll.js would scroll the page behind
});

// A question the chat could not answer arrives at the contact form already written. It travels after the "#", which browsers do not send to the server.
const artAsked = () => {
  const asked = new URLSearchParams(location.hash.slice(1)).get("ask"), box = document.querySelector('#contact [name="message"]');
  if (!asked || !box) return;
  box.value = asked;
  box.form.elements.name.focus();
};
window.addEventListener("load", artAsked);
window.addEventListener("hashchange", artAsked);
