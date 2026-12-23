"""Industry pages: CM s9-11 copy + TX niche/sub-niche taxonomy, priority markets, structure and compliance."""
import re
from layout import *
from data import faqs, PILLARS, SERVICES

T = lambda s: [x.strip() for x in s.split(",")]

HEALTH_NICHES = [
    ("Cosmetic and plastic surgery centres", "Rhinoplasty, facelift and neck lift, blepharoplasty, body contouring, liposuction, tummy tuck, breast surgery, male cosmetic surgery, revision surgery, non-surgical aesthetic procedures"),
    ("Dental implant and full-mouth rehabilitation centres", "Single dental implants, All-on-4 and All-on-6, full-mouth rehabilitation, zygoma implants, full-arch fixed teeth, bone grafting, sinus lifts, complex restorative dentistry, digital implant dentistry, international dental packages"),
    ("Hair restoration clinics", "FUE transplantation, DHI transplantation, FUT procedures, Afro-textured hair restoration, female hair restoration, eyebrow transplantation, beard transplantation, hair loss diagnosis, PRP hair programmes, corrective transplant procedures"),
    ("IVF and fertility centres", "IVF treatment, ICSI, egg freezing, embryo freezing, fertility preservation, male infertility, reproductive genetics, donor programmes where lawful, surrogacy coordination where lawful, fertility second opinions"),
    ("Bariatric and metabolic treatment centres", "Gastric sleeve, gastric bypass, revision bariatric surgery, endoscopic weight-loss procedures, metabolic surgery, obesity medicine, post-surgery care, nutrition programmes, sleep-apnoea-linked care, multidisciplinary weight management"),
    ("Orthopaedic and musculoskeletal hospitals", "Hip replacement, knee replacement, robotic joint replacement, spine surgery, sports injury surgery, shoulder and elbow surgery, hand surgery, foot and ankle surgery, cartilage restoration, rehabilitation programmes"),
    ("Oncology and specialist cancer centres", "Medical oncology, radiation oncology, surgical oncology, proton therapy, precision oncology, haematological cancers, breast cancer centres, urological oncology, second-opinion services, supportive and survivorship care"),
    ("Cardiac and cardiovascular hospitals", "Coronary bypass surgery, angioplasty and stenting, valve repair and replacement, structural heart procedures, electrophysiology, arrhythmia treatment, paediatric cardiac care, vascular surgery, cardiac rehabilitation, cardiac second opinions"),
    ("Ophthalmology and advanced eye-care centres", "LASIK, SMILE and refractive surgery, cataract surgery, retina and vitreous treatment, corneal surgery, glaucoma care, oculoplastic surgery, paediatric ophthalmology, keratoconus treatment, premium intraocular lenses"),
    ("Longevity, preventive and executive health clinics", "Executive health screening, preventive cardiometabolic assessment, menopause and healthy ageing services, sleep medicine, precision health assessment, evidence-based lifestyle medicine, sports performance medicine, medical wellness programmes, preventive diagnostics, corporate health programmes"),
    ("Medical tourism facilitators and patient coordinators", "International patient concierge, hospital referral and coordination, medical travel planning, second-opinion coordination, treatment package coordination, visa and travel support, post-treatment accommodation coordination, cross-border records coordination, multilingual patient support, aftercare coordination"),
    ("Specialist diagnostics and imaging providers", "MRI and CT centres, PET-CT providers, molecular diagnostics, genetic testing laboratories, pathology laboratories, cardiac diagnostics, fertility diagnostics, oncology diagnostics, preventive screening centres, mobile diagnostic services"),
    ("Rehabilitation and recovery providers", "Post-operative rehabilitation, cardiac rehabilitation, neurological rehabilitation, orthopaedic physiotherapy, sports rehabilitation, occupational therapy, speech and language therapy, spinal rehabilitation, home rehabilitation, inpatient rehabilitation facilities"),
    ("Specialist clinics and centres of excellence", "ENT surgery centres, bariatric endoscopy, urology centres, gastroenterology centres, liver transplant programmes, kidney transplant programmes, paediatric speciality hospitals, neurology centres, neurosurgery centres, pain management centres"),
    ("Healthcare groups and hospital networks", "Multi-location hospital groups, specialty hospital chains, day surgery networks, international hospital groups, private hospital operators, specialist outpatient networks, diagnostic chains, clinic franchise groups, hospital management companies, international patient departments"),
    ("Aesthetic medicine and dermatology clinics", "Medical dermatology, laser dermatology, acne and scar treatment, skin cancer screening, injectable aesthetics, body and skin treatments, hair and scalp dermatology, pigmentation treatment, vascular laser treatment, medical-grade skincare programmes"),
    ("Dental specialist practices beyond implants", "Orthodontics and aligners, cosmetic dentistry, periodontics, endodontics, paediatric dentistry, prosthodontics, oral surgery, TMJ and jaw treatment, dental sleep medicine, complex restorative dentistry"),
    ("Medical device and treatment technology providers", "Surgical robotics, diagnostic equipment, implant manufacturers, prosthetics and orthotics, laser medical equipment, rehabilitation technology, clinical software, remote patient monitoring, medical imaging systems, hospital equipment suppliers"),
]

GAMING_NICHES = [
    ("Licensed online casino operators", "Online slots, live dealer casino, table games, poker rooms, bingo platforms, jackpot products, mobile casino brands, multi-brand casino groups, regional licensed casino brands, responsible-gaming programmes"),
    ("Licensed sportsbook and betting operators", "Sports betting, football betting, tennis betting, basketball betting, horse racing betting, in-play betting, esports betting where licensed, retail-to-online sportsbook groups, mobile sportsbook brands, regulated betting exchanges"),
    ("iGaming platform and turnkey providers", "Casino platform providers, sportsbook platform providers, turnkey gaming platforms, white-label platform providers, multi-jurisdiction platforms, player account management systems, wallet and cashier platforms, bonus and promotion engines, operator back-office systems, platform migration services"),
    ("Game studios and content developers", "Slot game studios, live casino game studios, table game developers, crash game developers, poker game developers, bingo game developers, mobile gaming studios, branded game development, game aggregation studios, HTML5 game developers"),
    ("Game aggregators and distribution networks", "Casino game aggregation, live casino aggregation, sports data aggregation, content distribution platforms, game launchers, cross-provider integrations, regional content distribution, jackpot aggregation, operator content libraries, game certification support"),
    ("Affiliate publishers and comparison websites", "Casino comparison publishers, sportsbook comparison publishers, bonus comparison sites, country-specific review publishers, payment-method comparison sites, game review publishers, odds comparison publishers, responsible-gambling information publishers, licensed operator directories, B2B gaming comparison portals"),
    ("Esports and competitive gaming businesses", "Esports tournament organisers, professional esports teams, esports leagues, tournament platforms, esports broadcast producers, gaming event organisers, competitive gaming venues, esports sponsorship agencies, esports analytics providers, amateur competition platforms"),
    ("Gaming technology and infrastructure providers", "Game servers and hosting, cloud gaming infrastructure, anti-cheat technology, game testing and QA, multiplayer backend services, player analytics, game localisation, cross-platform integration, gaming cybersecurity, performance optimisation"),
    ("Player identity, verification and compliance technology", "Age verification, KYC identity verification, AML screening, fraud detection, geolocation verification, sanctions screening, source-of-funds workflows, player risk scoring, self-exclusion integrations, regulatory reporting software"),
    ("Payments and financial technology for gaming", "Gaming payment gateways, open banking payments, payment orchestration, fraud and chargeback prevention, payout automation, cross-border payment processing, merchant account services, digital wallet infrastructure, payment reconciliation, payment risk analytics"),
    ("Responsible gaming and player protection providers", "Player monitoring tools, harm detection systems, deposit limit tools, self-exclusion platforms, reality-check technology, safer-gambling analytics, operator staff training, player protection consultancy, compliance audits, intervention workflow software"),
    ("Gaming data, odds and trading providers", "Sports data feeds, live score feeds, odds feeds, trading platforms, risk management systems, bet settlement technology, sports integrity monitoring, official data distribution, pricing and modelling services, trading consultancy"),
    ("Gaming CRM and retention technology", "Player CRM platforms, marketing automation, bonus management, loyalty platforms, segmentation tools, personalisation technology, customer support platforms, churn analytics, consent management, operator engagement software"),
    ("B2B gaming consultancies and professional services", "Licensing advisory, market-entry consultancy, compliance consulting, gaming M&A advisory, platform selection advisory, technical due diligence, responsible-gaming consultancy, operational audits, localisation consultancy, regulatory change advisory"),
    ("Gaming events, media and production companies", "Gaming conferences, industry exhibitions, live tournament production, gaming streaming production, B2B gaming publications, gaming podcasts, event sponsorship sales, broadcast graphics, gaming content studios, industry research publishers"),
    ("Social and casual gaming publishers", "Mobile puzzle games, social casino games without real-money wagering, casual multiplayer games, free-to-play publishers, game subscription services, gaming communities, mobile game publishers, in-game advertising technology, player community platforms, indie game publishing"),
    ("Gaming legal, audit and certification specialists", "Gaming licensing law, regulatory representation, technical game certification, RNG testing laboratories, platform security audits, financial audits for operators, advertising compliance reviews, data protection advisory, IP and game rights law, market-specific compliance services"),
]

PRINT_NICHES = [
    ("Commercial printing companies", "Offset printing, digital commercial printing, short-run printing, bulk corporate printing, brochure printing, catalogue printing, flyer and leaflet printing, annual report printing, corporate stationery, direct-mail printing"),
    ("Packaging printing companies", "Carton printing, corrugated box printing, folding carton printing, flexible packaging printing, food packaging printing, pharmaceutical packaging printing, cosmetic packaging printing, luxury box printing, retail packaging printing, mono-carton printing"),
    ("Label printing companies", "Product labels, barcode labels, pharmaceutical labels, food and beverage labels, cosmetic labels, industrial labels, RFID labels, self-adhesive labels, waterproof labels, security labels"),
    ("Large-format and display printing companies", "Hoarding and billboard printing, building wraps, vehicle wraps, exhibition graphics, retail display graphics, backlit graphics, wall graphics, outdoor banners, event branding, floor graphics"),
    ("Screen and specialty printing companies", "Textile screen printing, industrial screen printing, promotional product printing, glass screen printing, plastic screen printing, ceramic printing, signage screen printing, garment screen printing, special-effect printing, custom merchandise printing"),
    ("Industrial and commercial 3D printing companies", "Metal additive manufacturing, polymer 3D printing, industrial prototyping, rapid tooling, medical 3D printing, dental 3D printing, architectural models, automotive prototypes, aerospace components, low-volume production parts"),
    ("Textile and fabric printing companies", "Digital textile printing, sublimation printing, garment printing, fabric roll printing, home textile printing, sportswear printing, fashion printing, upholstery printing, custom fabric printing, industrial textile printing"),
    ("Promotional merchandise and branded product printers", "Corporate gifts, branded apparel, promotional products, custom notebooks, branded drinkware, printed bags, employee merchandise, event merchandise, customised gifts, bulk branded merchandise"),
    ("Security and anti-counterfeit printing companies", "Secure certificates, holographic printing, tamper-evident labels, anti-counterfeit packaging, track-and-trace labels, variable data printing, serialised labels, secure commercial documents, brand protection labels, authentication solutions"),
    ("Book and publishing printers", "Academic book printing, textbook printing, children's book printing, coffee-table books, art book printing, hardcover printing, paperback printing, self-publishing services, religious book printing, short-run book printing"),
    ("Prepress and print production service providers", "Artwork preparation, prepress services, colour separation, colour management, proofing services, CTP plate making, print file checking, imposition services, packaging artwork adaptation, print production management"),
    ("Print finishing and post-press specialists", "Die cutting, foiling and embossing, lamination, UV coating, binding services, folding and gluing, saddle stitching, case making, window patching, specialty finishing"),
    ("Direct mail and fulfilment printers", "Personalised direct mail, transactional mail, variable data printing, mail-house services, campaign fulfilment, address cleansing, inserting and enclosing, postal optimisation, catalogue fulfilment, print-and-ship services"),
    ("Wide-format textile and garment decorators", "DTG garment printing, DTF transfer printing, embroidery and print combinations, sublimated sportswear, teamwear printing, workwear branding, fashion sampling, uniform printing, custom merchandise, on-demand apparel production"),
    ("Digital print-on-demand businesses", "On-demand books, custom wall art, personalised stationery, custom photo products, on-demand packaging, personalised gifts, print-on-demand apparel, marketplace fulfilment printing, small-batch product printing, web-to-print services"),
    ("Print technology, machinery and consumables suppliers", "Offset printing presses, digital production presses, wide-format printers, label presses, flexographic presses, 3D printers, printing inks, printing plates and blankets, substrates and paper, print workflow software"),
    ("Packaging converters and manufacturers with in-house print", "Corrugated packaging converters, flexible packaging converters, rigid box manufacturers, paper bag manufacturers, sachet manufacturers, shrink sleeve manufacturers, carton converters, protective packaging producers, sustainable packaging manufacturers, custom retail packaging producers"),
    ("Signage and visual communication manufacturers", "LED signage, 3D letter signage, illuminated signage, digital signage, retail signage, architectural signage, wayfinding systems, corporate signage, safety and regulatory signage, vehicle graphics"),
    ("Exhibition, event and retail display fabricators", "Exhibition stands, trade show booths, modular booths, custom display systems, event backdrops, experiential installations, POS displays, POP displays, retail fixtures, product display stands"),
    ("Specialist print buyers and print management firms", "Print procurement agencies, managed print services, multi-site print management, corporate print sourcing, global print procurement, print cost optimisation, supplier consolidation, print quality assurance, print logistics coordination, print workflow consultancy"),
]


def niche_table(rows, start=1, sid="", title=None):
    acc = "".join(f"""<details class="niche" id="{re.sub("[^a-z0-9]+", "-", n.lower()).strip("-")}"{' open' if i == 0 else ''}><summary><span class="n">{start+i:02d}</span><span class="t">{n}</span><span class="c">{len(T(s))} sub-niches</span></summary>
  {chips(T(s), "niche-chips")}</details>""" for i, (n, s) in enumerate(rows))
    id_attr = f' id="{sid}"' if sid else ""
    h = f'<h3 class="h6 second-font niche-group"{id_attr}>{title}</h3>' if title else ""
    return h + f'<div class="niche-list">{acc}</div>'


INDUSTRIES = {
    "healthcare": dict(
        url="/industries/healthcare-medical-tourism/", short="Healthcare and Medical Tourism", banner="banner-healthcare",
        seo_title="Healthcare SEO, AEO & GEO | Medical Tourism Search Growth",
        meta="Search visibility programmes for hospitals, specialist clinics, medical tourism groups, diagnostic providers and healthcare technology companies.",
        h1="Help patients and healthcare partners find the expertise they are looking for.",
        body="Patients and international healthcare buyers research treatments, specialists, facilities, credentials, locations and care pathways before contacting a provider. We build healthcare search programmes that make verified information easier to discover, understand and navigate across search engines and AI-powered discovery experiences.",
        why="Healthcare buyers and patients commonly compare expertise, treatment options, credentials, facilities, location, care pathways and reputation. Specialist providers may serve local, national or international patient populations. High-value treatment journeys can justify sophisticated acquisition programmes, but trust and compliance standards are unusually high.",
        objective=("Build trust and visibility for treatments, specialists, hospitals and international patient services.", "Patient enquiries, consultations, second opinions and treatment bookings."),
        who=T("Hospitals and hospital groups, cosmetic and plastic surgery centres, dental implant and full-mouth rehabilitation centres, hair restoration clinics, IVF and fertility centres, bariatric and metabolic treatment centres, orthopaedic hospitals, oncology and cancer centres, cardiac hospitals, ophthalmology and advanced eye-care centres, longevity and preventive health clinics, diagnostic and imaging providers, rehabilitation and recovery providers, specialist clinics and centres of excellence, healthcare networks, aesthetic medicine and dermatology clinics, dental specialist practices, medical device and treatment technology providers, medical tourism facilitators and international patient departments"),
        services=T("Technical and international SEO, treatment and specialty-page architecture, doctor and facility profiles, medically reviewed AEO content, entity and GEO consistency, multilingual discovery, local visibility, accreditation and credential presentation, international patient journeys, secure enquiry and referral pathways, CRM and lead attribution"),
        clusters=T("Treatment and procedure explainers, suitability and candidacy, preparation and recovery, risks, alternatives and limitations, questions to ask a specialist, doctor credentials and specialist profiles, facility and technology information, international patient pathways, second-opinion processes, aftercare and rehabilitation, diagnostic service explainers"),
        structure=[("Core pages", "Hospital or clinic overview, specialty pages, treatment pages, doctor profiles, facilities, accreditation, international patient services, locations and contact pathways."),
                   ("Supporting content", "Patient questions, treatment pathways, candidacy and suitability information, recovery guidance, risks and alternatives, preparation information, second opinions and aftercare."),
                   ("Authority signals", "Verifiable clinician credentials, institutional affiliations, transparent editorial review, credible references and accurate facility information.")],
        conversions=T("Request a consultation, request a second opinion, speak to an international patient coordinator, enquire about a treatment, request an appointment, submit information through an approved secure channel"),
        markets="United Kingdom, Germany, Switzerland, United Arab Emirates, Saudi Arabia, Singapore, Thailand, Spain and Turkey. Each engagement is subject to patient-flow fit, language capability, clinical credentials, accreditation, local medical advertising rules and cross-border referral requirements.",
        statement="Healthcare trust is built on accurate information, qualified professionals and transparent credentials. Clinical content and treatment claims are subject to review by appropriately qualified client-side professionals before publication.",
        compliance="Medical content must be clinically reviewed and sourced. We do not invent outcomes, success rates, credentials, testimonials or comparative superiority. Local rules for medical advertising, professional titles, before/after imagery, patient privacy, cross-border referrals and treatment claims are checked. We avoid guaranteeing clinical results.",
        cta="Request a Healthcare Visibility Audit",
        faq=[("Can you support international patient acquisition?", "Yes, where the provider can lawfully serve the target market and support the relevant patient journey."),
             ("Do you write medical content?", "We coordinate research and content production, with clinical review and approval required from qualified professionals."),
             ("Can you guarantee patient enquiries?", "No. We build and measure acquisition programmes, but enquiry volume and treatment decisions depend on many factors beyond search activity.")],
        tables=[(HEALTH_NICHES, 1, "", None)], pillar="healthcare"),
    "gaming": dict(
        url="/industries/online-gaming/", short="Online Gaming and Gaming Technology", banner="banner-gaming",
        seo_title="Compliant SEO, AEO & GEO for Licensed Gaming Businesses",
        meta="Search visibility and B2B growth programmes for eligible licensed gaming operators, game studios and gaming technology suppliers.",
        h1="Build discoverability in a complex, regulated gaming market.",
        body="Gaming businesses operate across different licensing regimes, product categories and advertising rules. Our search programmes are designed around the exact business model, jurisdiction, licence status and intended audience. We support eligible organisations with technical SEO, content architecture, B2B discovery, product information and measured visibility programmes.",
        why="The sector includes both consumer acquisition and a large B2B ecosystem. Operators compete for qualified users in permitted markets, while suppliers need to reach operators, platform buyers, studios and distribution partners. B2B suppliers can be a more accessible and less consumer-advertising-dependent segment.",
        objective=("Build compliant visibility for licensed brands, B2B suppliers, game content and specialist technology.", "Qualified operator partnerships, platform demos, affiliate conversions or player acquisition where lawful."),
        who=T("Appropriately licensed online casino operators, sports betting and sportsbook businesses where lawful, poker and bingo platforms, game studios and game developers, casino game aggregators, gaming platform and white-label technology providers, sportsbook software suppliers, payment and identity technology providers, compliance and responsible-gaming technology businesses, gaming data and odds providers, affiliate publishers where lawful, gaming CRM and retention technology, gaming consultancies, gaming legal, audit and certification specialists, gaming events, media and production companies, social and casual gaming publishers subject to product and platform rules"),
        services=T("Technical SEO, market and language architecture, B2B solution pages, game and platform discovery pages, AEO for technical and product questions, entity and GEO credibility, affiliate and partner discovery where permitted, demo and partnership funnels, conversion measurement, compliant content governance"),
        clusters=T("Platform capability explainers, game portfolio and mechanics, integration documentation, payment and identity technology, responsible-gaming systems, licensing and market eligibility information, compliance technology, operator comparison criteria, game development and distribution, B2B buyer guides, technical FAQs"),
        structure=[("For operators", "Licensed-market information, permitted product pages, transparent terms, responsible-gambling resources, payment information and support."),
                   ("For B2B suppliers", "Platform capabilities, integrations, game portfolio, technical documentation, compliance support, case studies with permission and demo requests."),
                   ("For affiliates and publishers", "Transparent comparison methodology, market eligibility, clear commercial disclosures, accurate operator status and responsible-gambling information.")],
        conversions=T("B2B demo, partnership enquiry, integration consultation, legally permitted customer registration"),
        markets="The United Kingdom, Malta, Gibraltar, Isle of Man, selected European jurisdictions and regulated Asia-Pacific markets where the exact product and licence are permitted. Singapore and other restrictive markets require particularly careful legal screening. Every campaign requires legal and platform eligibility checks.",
        statement="We only consider work for businesses that are appropriately licensed and legally eligible in the relevant jurisdiction. Scope is subject to legal, regulatory, advertising-platform, age-control, geolocation, AML/KYC, responsible-gaming and data-protection requirements. We do not target minors, prohibited markets, self-excluded users or vulnerable people. Consumer acquisition campaigns proceed only where expressly permitted.",
        compliance="Gambling advertising, affiliate marketing, bonus claims, age controls, responsible-gambling messaging, geolocation, AML/KYC and data protection rules vary materially. We verify whether each advertising platform permits the proposed activity. Social casino products without real-money wagering must still be assessed under applicable platform and local rules.",
        cta="Discuss a Gaming Search Programme",
        faq=[("Do you work with gaming companies internationally?", "We assess each company, product and jurisdiction individually."),
             ("Can you market an unlicensed operator?", "No. Appropriate licensing and legal eligibility are prerequisites."),
             ("Can you guarantee player acquisition or AI visibility?", "No. We report defined activity and performance measures without guaranteeing search or AI placements.")],
        tables=[(GAMING_NICHES[:2], 1, "operators", "Licensed consumer-facing operators"),
                (GAMING_NICHES[2:], 3, "b2b-suppliers", "Gaming technology and B2B suppliers")], pillar="gaming"),
    "printing": dict(
        url="/industries/printing-commercial-print/", short="Printing and Commercial Print", banner="banner-printing",
        seo_title="SEO, AEO & GEO for Printing, Packaging and Label Manufacturers",
        meta="Generate qualified print enquiries with technical SEO, product pages, B2B content and international search visibility.",
        h1="Put your print capabilities in front of the buyers searching for them.",
        body="Print buyers search by product, material, format, finish, application, quantity, turnaround, location and production capability. We structure your website around the way procurement teams, brands, publishers, retailers and manufacturers evaluate suppliers, helping qualified buyers find the right capabilities and request a quote.",
        why="Print buyers search by product, substrate, format, finish, application, certification, quantity, turnaround, geography and supplier capability. A well-structured website can capture high-intent quote requests and support repeat procurement. International manufacturers can also use search to reach distributors, importers and OEM buyers.",
        objective=("Make products, capabilities, materials, formats and locations discoverable to procurement teams and brands.", "RFQs, sample requests, quote enquiries, distributor enquiries and repeat contracts."),
        who=T("Commercial printing companies, packaging printing companies, carton and corrugated box manufacturers, flexible packaging printers, label printing companies, large-format and display printers, screen and specialty printers, industrial and commercial 3D printing companies, textile and fabric printers, promotional merchandise and branded product printers, security and anti-counterfeit printers, book and publishing printers, prepress and print production providers, print finishing and bindery companies, print equipment and consumables suppliers, specialist material and substrate providers"),
        services=T("Technical and product SEO, product-category architecture, process, material and finish pages, application and industry landing pages, equipment and capability pages, local and international SEO, AEO for print process and material questions, GEO and entity consistency, downloadable specifications, RFQ and sample-request journeys, CRM and quotation follow-up automation"),
        clusters=T("Offset versus digital printing, flexographic and gravure printing, substrate selection, paper and board grades, flexible packaging materials, label adhesives and finishes, coatings and lamination, print durability, colour management, artwork and file preparation, print-ready specifications, minimum order quantities, production and quality-control processes, packaging applications, industry-specific print requirements"),
        structure=[("Core pages", "Product category, process, substrate/material, finish, application, industry served, machine/capability, quality control, certifications, locations and RFQ."),
                   ("Supporting content", "Print process comparisons, material selection guides, artwork specifications, file preparation, finish options, durability and application guides."),
                   ("Authority signals", "Real equipment and facility details, verified capacity, quality certifications, material data, production examples and documented case studies.")],
        conversions=T("Request a quote, upload artwork, request samples, download specifications, ask about minimum order quantities, request a production consultation, enquire about export or distributor supply"),
        markets="International B2B programmes may target North America, the United Kingdom and Ireland, Europe, the Gulf region, Australia, New Zealand, Singapore, Malaysia and South Africa. Priority markets to evaluate include the UK, Germany, Switzerland, Netherlands, Italy, France, UAE, Saudi Arabia, Singapore, Hong Kong, Thailand and Australia, chosen on production capability, shipping economics, language, certifications, lead times and export readiness.",
        statement="All equipment, capacity, material, certification and turnaround claims must be verified by the client.",
        compliance="We differentiate printers, converters, print brokers, equipment suppliers and print management firms. We do not imply certifications, food-contact suitability, pharmaceutical compliance, security-print authorisation or sustainability credentials without evidence. Quote and delivery claims must be operationally supportable.",
        cta="Request a Printing Industry Visibility Audit",
        faq=[("Can you help attract international buyers?", "Yes, through country and language targeting aligned to the client's export capability and shipping economics."),
             ("Can you create product and capability pages?", "Yes, using verified technical information and client-approved specifications."),
             ("Can you guarantee RFQs?", "No. We build and measure the search and conversion system; enquiry volume depends on demand, competitiveness, offer and execution.")],
        tables=[([PRINT_NICHES[i] for i in (0, 9, 10, 11, 12, 14, 15, 19)], 1, "commercial", "Commercial, publishing and print services"),
                ([PRINT_NICHES[i] for i in (1, 2, 16, 8)], 9, "packaging-label", "Packaging and label printing"),
                ([PRINT_NICHES[i] for i in (3, 4, 17, 18, 5, 6, 13, 7)], 13, "large-format", "Large-format and specialist printing")], pillar="printing"),
}


# /services/: anchor used in layout.SERVICE_SECTORS -> its niche rows above (KeyError here = the two lists disagree)
SUB_NICHES = {
    "dental-implant-centres": HEALTH_NICHES[1:2], "ivf-groups": HEALTH_NICHES[3:4],
    "cosmetic-surgery-groups": HEALTH_NICHES[:1], "medical-tourism-facilitators": HEALTH_NICHES[10:11],
    "packaging-printers": PRINT_NICHES[1:2], "label-manufacturers": PRINT_NICHES[2:3],
    "commercial-printers": PRINT_NICHES[:1], "large-format-printers": PRINT_NICHES[3:4],
    "b2b-platform-providers": GAMING_NICHES[2:3], "game-studios": GAMING_NICHES[3:4],
    "identity-compliance-technology": GAMING_NICHES[8:9], "payment-data-suppliers": [GAMING_NICHES[9], GAMING_NICHES[11]],
}


def sectors():
    """/services/: one section per sector in SERVICE_SECTORS, one row per subcategory."""
    out = ""
    for title, links, url in SERVICE_SECTORS:
        key = url.split("#")[1]
        d = INDUSTRIES[key]
        total = sum(len(r[0]) for r in d["tables"])
        rows = "".join(f'''<article class="svc-row" id="{(a := h.split("#")[1])}"><h3>{label}</h3><ul>{"".join(f"<li>{x}</li>" for _, s in SUB_NICHES[a] for x in T(s))}</ul></article>''' for label, h in links)
        out += f"""<section class="art-svc mb--16" id="{key}"><div class="container"><div class="section-inner bg-white border-1">
  <div class="ind-head"><h2 class="section-title second-font font-semi-bold">{title}</h2><p>{d["meta"]}</p></div>
  <div class="svc-body"><div class="svc-side"><div class="ind-img">{img(f"home-industry-{key}", "")}</div>
    <p class="svc-goal"><strong>What it brings you</strong>{d["objective"][1]}</p>
    {btn(d["cta"], "/free-visibility-audit/", icon=False)}<a class="card-link" href="{d["url"]}#niches">See all {total} {key} niches <span aria-hidden="true">→</span></a></div>
  <div class="svc-rows">{rows}</div></div>{bottom_shape()}
</div></div></section>"""
    return out
