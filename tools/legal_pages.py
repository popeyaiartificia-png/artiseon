"""Privacy Policy and Cookie Policy text.

It describes what the site really does: the forms in layout.py, inc/enquiries.php in the theme, and the browser
storage used by the scripts. Adding analytics, ad tags, a booking tool or a new form means updating this file too.
"""
from layout import EMAIL, PHONE

UPDATED = "24 December 2026"
MAIL = f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
TEL = f'<a href="tel:{PHONE.replace(" ", "")}">{PHONE}</a>'


def _p(*paras):
    return "".join(f'<p class="desc">{t}</p>' for t in paras)


def _ul(*items):
    return "<ul>" + "".join(f"<li>{t}</li>" for t in items) + "</ul>"


def _table(label, heads, rows):
    th = "".join(f'<th scope="col">{h}</th>' for h in heads)
    tr = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f'<td data-label="{h}">{c}</td>' for h, c in zip(heads[1:], r[1:])) + "</tr>" for r in rows)
    return (f'<div class="table-wrap" tabindex="0" role="region" aria-label="{label}"><table class="art-table">'
            f"<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>")


def _doc(intro, sections):
    return (f'<div class="art-legal"><p class="desc"><strong>Last updated: {UPDATED}</strong></p>{intro}'
            + "".join(f'<h2 class="h6 second-font mt--40">{h}</h2>{body}' for h, body in sections) + "</div>")


PRIVACY = _doc(
    _p("This policy explains what personal data Artiseon collects through this website, why we collect it, who sees it and what you can ask us to do with it.",
       "Artiseon (“we”, “us”) is an SEO, AEO and GEO agency based in Vadodara, Gujarat, India. We decide how and why the personal data described here is used."),
    [
        ("Personal data we collect", _p("You can read this website without giving us your details. We receive personal data when you send a form, contact us or book a meeting.") +
         _table("Personal data collected by each form", ["Where", "What we receive"], [
             ("Contact form", "Name, work email, company, website, country, industry, target markets, the services and way of working you are interested in, your message and, if you add it, your project scope."),
             ("Free audit request", "Name, business email, company, website, country or target market, industry, main service or product, preferred contact method and any message you add."),
             ("Short enquiry forms", "Name, email, website, the service or pricing option you chose and your message."),
             ("Half-price offer", "Name, email, website, current monthly spend, currency and the proof of spend you upload."),
             ("Email, phone and meetings", "Your contact details, what you tell us and any files you send."),
         ]) +
         _p("We also record which page a form was sent from and when.",
            "Before you upload a proof of spend, please cover anything we do not need, such as bank account or card numbers. Please do not send health information or other sensitive personal data through our forms.",
            "<strong>Technical data.</strong> To limit repeated form submissions, the website turns your IP address into a coded value and uses it for 10 minutes. Our hosting provider may also keep standard server logs, such as IP address, browser type, pages requested and time of visit.",
            "<strong>Analytics.</strong> This website does not currently use analytics or advertising trackers.")),
        ("Why we use it and our legal basis", _table("Purposes and legal basis", ["Purpose", "Legal basis"], [
            ("Reply to your enquiry, prepare an audit or arrange a meeting", "Your consent, given when you tick the box on the form, and steps you ask us to take before a contract."),
            ("Check a half-price offer request", "Your consent, and steps you ask us to take before a contract."),
            ("Provide our services and manage our relationship with you", "Our contract with you, or our legitimate interest in working with the company you represent."),
            ("Keep the website secure and prevent spam", "Our legitimate interest in protecting the website and the people who use it."),
            ("Keep business records and deal with legal claims", "Our legal obligations, and our legitimate interest in protecting our rights."),
        ]) + _p("The legal bases available depend on the law that applies to you. Where that law requires consent, we rely on your consent. You can withdraw it at any time by contacting us. This does not affect what we did before you withdrew it.",
                "If you leave out a required field, the form cannot be sent. You can email or call us instead.")),
        ("Who we share it with", _p("We do not sell your personal data. We share it only with:") + _ul(
            "our website hosting and email providers, which store and deliver enquiries for us",
            "the provider of our booking calendar, if you use it to choose a meeting time",
            "professional advisers, such as lawyers and accountants, when we need their advice",
            "authorities or other parties, when the law requires it or when it is needed to protect legal rights",
            "a buyer or successor, if our business is sold or reorganised") +
         _p("Services you reach through a link on this website, including a booking calendar, have their own privacy policies.")),
        ("How long we keep it", _p("We keep personal data only for as long as we need it for the purposes above. How long that is depends on:") + _ul(
            "whether we are still discussing your enquiry",
            "whether you become a client, in which case we keep it while we work together and for as long afterwards as our legal, tax and accounting duties require",
            "whether we need it to deal with a dispute or legal claim",
            "whether you ask us to delete it sooner") +
         _p("When we permanently delete a half-price request from the website, the uploaded proof of spend is deleted from the website with it.")),
        ("How we protect it", _p("Enquiries saved on the website can be opened only by its administrators. Uploaded proof files are stored under random names and can be downloaded only by a signed-in administrator. We check the type and size of every upload.",
                                 "No website or email system is completely secure. If a data breach affects you, we will notify you and the authorities where the law requires it.")),
        ("International transfers", _p("We are based in India, so personal data you send us will be handled in India. Our providers may also handle it in other countries. Data protection law in those countries may differ from the law where you live.",
                                       "Where the law requires safeguards for a transfer, such as standard contractual clauses, we will use them. You can contact us to ask about the safeguards that apply to your data.")),
        ("Your rights", _p("Depending on where you live, you may have the right to:") + _ul(
            "ask whether we hold personal data about you and get a copy",
            "have incorrect or incomplete data corrected",
            "have your data deleted",
            "object to or restrict how we use it",
            "receive the data you gave us in a format you can reuse",
            "withdraw your consent",
            "complain to us and to a data protection authority") +
         _p(f"To use any of these rights, email {MAIL} or call {TEL}. We may need to confirm who you are first. We will reply within the time the law sets. We do not use your personal data to make decisions about you by automated means alone.")),
        ("Complaints", _p(f"If you are unhappy with how we have handled your personal data, email {MAIL} with “Privacy complaint” in the subject line. We will confirm that we have received it within 30 days, look into it without undue delay and tell you the outcome.",
                          "You can also complain to the data protection authority where you live or work.")),
        ("Information for specific regions", _ul(
            "<strong>India.</strong> We handle personal data under Indian data protection law, including the Digital Personal Data Protection Act 2023 as its provisions take effect. You can raise a grievance with us using the contact details below. When the relevant provisions apply, you can also nominate someone to use your rights if you die or cannot use them yourself, and complain to the Data Protection Board of India.",
            "<strong>United Kingdom.</strong> Where UK data protection law applies, you have the rights listed above and can complain to the Information Commissioner’s Office (ICO).",
            "<strong>European Economic Area and Switzerland.</strong> Where the GDPR or Swiss data protection law applies, you have the rights it gives you and can complain to your national data protection authority.",
            "<strong>Other places.</strong> Privacy laws in other countries, and in some US states, may give you similar or additional rights. Contact us and we will handle your request under the law that applies to you.")),
        ("Children", _p("Our services are for businesses. This website is not meant for anyone under 18, and we do not knowingly collect their personal data. If you think a child has sent us personal data, please tell us and we will delete it.")),
        ("Cookies", _p('Our <a href="/cookie-policy/">Cookie Policy</a> lists what this website stores in your browser and how to remove it.')),
        ("Changes to this policy", _p("We will update this page when our practices change and change the date at the top. If a change is significant, we will make it clear on this website.")),
        ("Contact us", _p("For any question about this policy or your personal data, contact:") + _ul("Artiseon, Vadodara, Gujarat, India", f"Email: {MAIL}", f"Phone: {TEL}")),
    ])

COOKIES = _doc(
    _p("This policy explains what this website stores in your browser, why, and how you can remove it.",
       "<strong>In short:</strong> this website does not set cookies for visitors, and it does not use analytics or advertising trackers. It keeps a few small items in your browser’s own storage so that its features work."),
    [
        ("Cookies and browser storage", _p("Cookies are small text files that a website saves in your browser and that are sent back to the website on later visits. Local storage and session storage also save information in your browser, but it is not sent to the website automatically. Local storage stays until it is removed. Session storage is cleared when you close the tab.")),
        ("What this website stores", _table("Items this website stores in your browser", ["Name", "Type", "What it does", "How long it stays"], [
            ("art-offer", "Local storage", "Remembers when the half-price offer last opened, so that it opens by itself no more than once a day. After you send a half-price request, it stops the offer from opening by itself again.", "Until you clear it"),
            ("art-spend", "Session storage", "Carries the monthly spend and currency you enter in the offer window to the form on the next page.", "Until the form uses it or you close the tab"),
            ("SS_deltaBuffer", "Local storage", "Holds your last few mouse-wheel movements, so that the page can scroll smoothly.", "Until you clear it"),
        ]) + _p("We do not use these items to identify you or to follow you across other websites. The spend you enter reaches us only if you send the form.")),
        ("Cookies for website staff", _p("This website runs on WordPress. WordPress sets cookies for members of our team who sign in to manage it. Visitors do not need to sign in and do not receive these cookies.")),
        ("Third-party cookies", _p("The pages of this website do not load content from other companies that could set cookies. If you follow a link to another website, such as a booking calendar, that website’s own cookie policy applies.")),
        ("Your choices", _p("You can remove or block these items in your browser’s settings. Look for “cookies and site data” or “website data”. The website still works without them, but the half-price offer may open more often and the spend you enter may not carry over to the form.",
                            "This website has no cookie banner because it does not use analytics or advertising cookies. If we want to add any that need your permission, we will ask for it first and give you a way to change your mind.")),
        ("Changes to this policy", _p("If we change what this website stores, we will update the list above and the date at the top.")),
        ("Contact us", _p(f'If you have a question about this policy, email {MAIL} or call {TEL}. Our <a href="/privacy-policy/">Privacy Policy</a> explains how we handle personal data.')),
    ])
