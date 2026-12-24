// Artiseon: form validation + submit with the content-master success/error messages; footer year.
const ART_MAX_PROOF = 5 * 1024 ** 2; // enquiries.php has the same limit
const artMoney = (n, currency) => new Intl.NumberFormat("en", { ...(currency && { style: "currency", currency }), maximumFractionDigits: 2, trailingZeroDisplay: "stripIfInteger" }).format(n);
document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".js-year").forEach((el) => (el.textContent = new Date().getFullYear()));

  document.querySelectorAll("form.artiseon-form").forEach((form) => {
    const msg = form.querySelector(".form-messages");
    const show = (ok, text) => {
      msg.textContent = text || (ok ? msg.dataset.success : msg.dataset.error);
      msg.className = "form-messages " + (ok ? "ok" : "err");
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
        return show(false, first.validity.customError && first.validationMessage);
      }
      try {
        // The endpoint is a placeholder until a form backend / CRM is connected.
        const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!res.ok) return show(false, (await res.json().catch(() => ({}))).message);
        // Half-price offer on the pricing section: the price appears only once the spend and proof are in.
        const { spend, currency } = form.elements;
        const half = spend && artMoney(spend.value / 2, currency.value);
        form.reset();
        show(true, half && msg.dataset.success.replace("{half}", half));
        if (half) form.dispatchEvent(new CustomEvent("art:half", { detail: half, bubbles: true }));
      } catch {
        show(false);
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
    // Never over a form, a field or a page in the background: try again later.
    if (document.hidden || document.activeElement.matches("input, select, textarea") || [...document.querySelectorAll(".artiseon-form")].some(inView)) return;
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
