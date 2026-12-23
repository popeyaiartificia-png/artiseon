"""All copy, taken from the two source documents:
  CM = International_Search_Visibility_Website_Content_Master.pdf
  TX = Artificia_AEO_SEO_GEO_Three_Sector_Niche_Taxonomy.pdf
Bracketed values are placeholders the content master says must be replaced before publishing."""

MARKETS_CORE = ["United States", "Canada", "United Kingdom", "Ireland", "Germany", "Switzerland", "France", "Netherlands", "Spain",
                "Italy", "Portugal", "United Arab Emirates", "Saudi Arabia", "Qatar", "Kuwait", "Australia", "New Zealand",
                "Singapore", "Malaysia", "Thailand", "South Africa"]  # CM s3 (21)

# CM s6 agent modules: (name, description, anchor)
AGENTS = [
    ("Strategy and Opportunity Agent", "Identifies business priorities, search opportunities and campaign themes.", "strategy-agent"),
    ("Keyword and Intent Research Agent", "Maps commercial keywords, questions, entities and search intent.", "keyword-agent"),
    ("Technical Audit Agent", "Analyses crawlability, indexation, site structure, metadata, performance signals and technical issues.", "technical-automation"),
    ("Content Brief Agent", "Develops evidence-led briefs, page outlines, question coverage and source requirements.", "brief-agent"),
    ("Content Operations Agent", "Assists with drafts, updates, content refreshes and editorial workflows.", "content-operations"),
    ("On-Page Optimisation Agent", "Recommends titles, descriptions, headings, image text, links and page improvements.", "onpage-agent"),
    ("Schema and Entity Agent", "Prepares structured data and checks consistency against visible page content.", "schema-agent"),
    ("Internal Linking Agent", "Identifies relevant internal-link opportunities.", "linking-agent"),
    ("Visibility Intelligence Agent", "Tracks a defined set of search and AI visibility observations.", "visibility-intelligence"),
    ("Reporting Agent", "Consolidates activity, performance indicators, exceptions and next actions.", "reporting-agent"),
]

# CM s6 workflow
STEPS = [
    ("Discover", "Connect the website, analytics and approved data sources."),
    ("Diagnose", "Crawl the site and establish technical, content and visibility baselines."),
    ("Prioritise", "Rank opportunities by business relevance, impact, effort and risk."),
    ("Plan", "Create the search roadmap, content plan and implementation queue."),
    ("Execute", "Run approved workflows across technical SEO, content, structured data and authority activity."),
    ("Review", "Route sensitive, factual, legal, clinical, regulated or brand-sensitive changes for human approval."),
    ("Measure", "Report search performance, AI visibility observations, qualified enquiries and operational quality."),
    ("Improve", "Use measured findings to refine the next cycle."),
]

# CM s5 'delivery team' / s14 team section: roles, not invented people
TEAM = [
    ("strategist", "SEO Strategists", "Search strategy and roadmap"),
    ("technical", "Technical SEO Specialists", "Crawl, index and site architecture"),
    ("aeo-geo", "AEO/GEO Practitioners", "Answer readiness and entity signals"),
    ("content", "Content Researchers & Writers", "Expert-led, evidence-based content"),
    ("developer", "Developers", "Implementation and technical foundations"),
    ("automation", "Automation Engineers", "AI-enabled workflows and approvals"),
    ("analyst", "Analysts", "Measurement, baselines and reporting"),
    ("manager", "Dedicated Account Managers", "One accountable point of contact"),
]

# CM s16 (order kept); first 7 on the homepage
FAQ_GENERAL = [
    ("What is the difference between SEO, AEO and GEO?", "SEO improves a website's ability to be discovered through traditional search engines. AEO structures useful information around questions and direct answers. GEO focuses on how an organisation and its information are understood and represented in generative AI search experiences. The disciplines overlap and are most effective when coordinated."),
    ("Do you guarantee first-page rankings?", "No responsible provider can guarantee a specific ranking. Search engines control ranking systems and results change with competition, location, query and time. We agree on measurable work and performance indicators, report progress and adjust the programme based on evidence."),
    ("Can you guarantee that ChatGPT or another AI platform will cite our website?", "No. AI answers and citations vary by platform, query, user context and time. We improve the quality, clarity and discoverability of your information and monitor a defined set of visibility observations, but cannot guarantee a citation or placement."),
    ("What is included in the free audit?", "The free review is an initial assessment of selected visible aspects of your website and search presence. It is not a full technical crawl, complete competitor analysis or comprehensive AEO/GEO study. A deeper paid audit is available when more detailed diagnosis is required."),
    ("What is the difference between a free audit and a paid audit?", "The free review identifies initial observations and discussion points. The paid audit provides a structured diagnostic across technical SEO, search intent, content, competitors, AEO/GEO signals and conversion paths, followed by prioritised recommendations and a roadmap."),
    ("Can you manage everything for us?", "Yes, subject to the agreed scope. We offer an AI-enabled managed programme and a dedicated-manager programme. Both coordinate the relevant specialists and workflows; the level of human management, approvals and reporting is defined in the engagement."),
    ("Do you work internationally?", "Yes. We are based in Vadodara, India, and structure engagements around the client's target countries, languages, service availability and regulatory requirements."),
    ("Can we have a dedicated manager?", "Yes. A dedicated manager can coordinate your search programme, specialists, content schedule, technical work, reporting and agreed implementation priorities."),
    ("Can you support multiple websites or locations?", "Yes. Multi-site and multi-location programmes can be scoped with shared governance, separate workspaces, location or brand-specific plans and consolidated reporting."),
    ("Can you run paid advertising on AI platforms?", "Advertising options depend on the platform, market, product category, account eligibility and current policies. We assess available channels and confirm what is permitted for the specific campaign. We do not claim that ads can be placed inside every AI-generated answer."),
    ("What is the difference between LLM ads and GEO?", "LLM ads are paid: you fund a labelled placement and it stops when the budget stops. GEO is organic work on how AI systems understand and represent your organisation. Buying ads does not buy a mention or citation in the answer itself, so we plan and report the two separately."),
    ("Do you create content using AI?", "AI may support research, outlines, drafting and workflow efficiency. Content is reviewed against the agreed editorial standard, source requirements, brand voice and sector-specific approval needs. Healthcare, regulated gaming and technical claims require appropriate subject-matter review."),
    ("Do you also build websites, CRM and ERP systems?", "Yes. These are complementary technology services that can connect search acquisition with enquiry management and business operations. They are scoped separately according to requirements."),
    ("How do you measure results?", "We report agreed indicators such as technical health, index coverage, impressions, clicks, query and page performance, content delivery, AI visibility observations, qualified enquiries and conversion outcomes where tracking permits. Attribution limitations are disclosed."),
    ("How long does SEO or GEO take?", "Timing depends on the website's starting condition, competition, authority, content depth, technical constraints, target market and implementation speed. We establish a baseline and roadmap rather than promise a universal timeline."),
]
FAQ = dict(FAQ_GENERAL)


def faqs(*qs):
    return [(q, FAQ[q]) for q in qs]


# CM s5 'ways to work' + s8 engagement routes, paired by what they are for (no prices exist in the documents, so none are invented)
WAYS = [
    dict(title="Search audit", line="Know what is limiting your visibility, and what to do next.", choose="Choose an audit", routes=[
        dict(name="Free Visibility Audit", lead="An initial review of your website and search presence.", price="Free", url="/free-visibility-audit/", cta="Request My Free Audit",
             items=["Selected visible elements reviewed", "SEO, AEO and GEO observations", "Visible opportunities identified", "Discussion of next steps", "Scope confirmed after submission"]),
        dict(name="Comprehensive Search Audit", lead="A deeper, structured diagnostic engagement.", price="Bespoke", url="/comprehensive-search-audit/", cta="Discuss a Paid Audit",
             items=["Executive findings summary", "Issue register with priority and impact", "Keyword and page opportunity map", "AEO/GEO findings",
                    "Competitor observations", "Conversion recommendations", "90-day action roadmap", "Review meeting with your team"])]),
    dict(title="Managed programme", line="Recurring SEO, AEO and GEO work, coordinated for you.", choose="Choose who leads the programme", dark=True, routes=[
        dict(name="Agentic AI Search Operations", lead="Coordinated AI workflows with defined human approvals.", price="Bespoke", url="/managed-ai-search-growth/", cta="Explore AI-Led Growth",
             items=["Research and audits", "Content briefs and operations", "Schema validation", "Internal-link recommendations",
                    "Monitoring and reporting", "Human approvals and specialist escalation"]),
        dict(name="Dedicated Search Growth Manager", lead="A named manager and a coordinated specialist team.", price="Bespoke", url="/dedicated-search-growth-management/", cta="Discuss Dedicated Management",
             items=["Named point of contact", "On-page and off-page SEO", "Content and technical work", "Visibility monitoring",
                    "Reporting against the roadmap", "Approved campaigns coordinated"])]),
]

# TX 'recommended offer structure'
PROGRAMMES = [
    ("Specialist Search Foundation", "Single-location clinic, specialist printer, smaller B2B supplier or specialist studio.",
     ["Technical audit", "Search architecture", "Core service/product pages", "Local or national SEO", "Measurement baseline"]),
    ("AEO + GEO Authority Programme", "Established provider with expert content, strong service depth and a competitive market.",
     ["SEO foundation", "Answer-led content", "Entity consistency", "Expert sourcing", "AI visibility query set and citation observation"]),
    ("International Search Acquisition", "Multi-country hospital, export-oriented printer, gaming supplier or international B2B provider.",
     ["Country/language architecture", "International keyword mapping", "Localised landing pages", "Technical SEO and AEO/GEO", "Lead routing"]),
    ("Enterprise Multi-Location Programme", "Hospital groups, operator groups, multi-site printers or larger technology vendors.",
     ["Multi-site governance", "Scalable templates", "Technical monitoring and reporting", "Content operations", "Conversion and CRM integrations"]),
]

# CM s13 pillars and clusters
PILLARS = {
    "seo": ("SEO", "blog-seo", ["What Is SEO and How Does It Work?", "Technical SEO Checklist for Growing Businesses", "How to Build a Commercial Keyword Strategy", "Search Intent: Informational, Commercial and Transactional", "How to Structure a Website for Organic Growth", "International SEO: Country and Language Architecture", "Local SEO for Multi-location Businesses", "Ecommerce SEO Foundations", "How to Conduct a Competitor SEO Audit", "How to Measure SEO Beyond Rankings"]),
    "aeo": ("AEO", "blog-aeo", ["What Is Answer Engine Optimization?", "AEO vs SEO: What Businesses Need to Know", "How to Structure Pages Around Customer Questions", "Building Effective FAQ and Answer Pages", "How to Make Expert Content Easier to Interpret", "AEO for Healthcare Providers", "AEO for B2B Manufacturers", "Measuring Answer Engine Visibility", "Structured Data and Answer Discovery", "Common AEO Myths and Limitations"]),
    "geo": ("GEO and AI Search", "blog-geo", ["What Is Generative Engine Optimization?", "GEO vs AEO vs SEO", "How AI Search Experiences Discover and Reference Sources", "How to Measure Brand Visibility in AI Answers", "Entity Consistency and Brand Information", "Building Credible Sources for AI Discovery", "AI Search Visibility for SaaS and B2B", "GEO for Healthcare", "GEO for Printing Manufacturers", "What AI Search Visibility Can and Cannot Guarantee"]),
    "agentic": ("Agentic AI SEO", "blog-agentic", ["What Is Agentic SEO?", "AI Agents in Technical SEO Workflows", "Human-in-the-Loop SEO Automation", "Automating SEO Audits Responsibly", "AI Content Workflows and Editorial Review", "Structured Data Validation at Scale", "Multi-website SEO Operations", "AI SEO Reporting and Exception Management", "Local LLMs for Search Operations", "Designing an AI Search Visibility Operating System"]),
    "healthcare": ("Healthcare Search", "blog-healthcare", ["Healthcare SEO: A Practical Guide for Hospitals", "SEO for Dental Implant Centres", "SEO for IVF and Fertility Clinics", "SEO for Cosmetic Surgery Providers", "SEO for Hair Restoration Clinics", "Medical Tourism SEO: Reaching International Patients", "Doctor Profile and Specialty Page Architecture", "Medical Content Review and Trust Signals", "International Patient Enquiry Journeys", "Healthcare AEO: Answering Patient Questions Responsibly"]),
    "gaming": ("Gaming Search and Compliance", "blog-gaming", ["SEO for Licensed Online Gaming Businesses: A Compliance-First Framework", "B2B SEO for Gaming Technology Providers", "SEO for Game Studios and Developers", "Building Search Architecture for Gaming Platforms", "AEO for Gaming Technology Documentation", "International SEO for Licensed Gaming Markets", "Gaming Affiliate Content Governance", "Responsible-Gaming Information Architecture", "Search Visibility for Gaming Compliance Technology", "Measuring B2B Gaming Search Enquiries"]),
    "printing": ("Printing and B2B Manufacturing Search", "blog-printing", ["SEO for Commercial Printing Companies", "SEO for Packaging Manufacturers", "SEO for Label Printing Companies", "International SEO for Print Exporters", "Product Page Architecture for Print Manufacturers", "How to Build a Print RFQ Landing Page", "Content Strategy for Flexible Packaging Suppliers", "SEO for Large-Format Printing Businesses", "AEO for Printing Processes and Materials", "How Print Buyers Search for Manufacturing Suppliers"]),
}
BLOG_CATEGORIES = ["SEO Strategy", "Technical SEO", "Answer Engine Optimization", "Generative Engine Optimization", "AI Search Visibility",
                   "Agentic AI and Automation", "International SEO", "Healthcare Search", "Gaming Search and Compliance",
                   "Printing and B2B Manufacturing Search", "Conversion and Lead Systems"]

IND_LINKS = [("Healthcare and Medical Tourism", "/industries/healthcare-medical-tourism/"), ("Online Gaming", "/industries/online-gaming/"),
             ("Printing and Commercial Print", "/industries/printing-commercial-print/")]

# CM s7 services. agents = indices into AGENTS (related platform workflows, CM s6/s7 internal-linking rules)
SERVICES = {
    "seo": dict(url="/services/seo/", name="SEO Services", tag="SEARCH ENGINE OPTIMIZATION", banner="banner-seo",
        h1="SEO that connects technical performance, search intent and business growth.",
        body=["We build and improve the organic search foundations that help search engines discover, interpret and rank useful pages. Our SEO programmes combine technical audits, keyword and intent research, site architecture, on-page optimisation, content strategy, internal linking, authority development and ongoing measurement. Work is prioritised around the products, services, locations and audiences that matter commercially."],
        deliverables=["Technical audit and issue prioritisation", "Crawl and indexation review", "Keyword and search-intent mapping", "Competitor analysis", "Site architecture recommendations", "Page-level optimisation", "Content planning", "Internal-link strategy", "Local or international SEO", "Performance reporting"],
        home_desc="Build a strong organic foundation through technical health, search intent research, site architecture, content, internal linking, authority development and performance optimisation.",
        home_list=["Technical health", "Search intent research", "Site architecture", "Internal linking"],
        agents=[1, 2, 5, 7], pillar="seo", faqs=["Do you guarantee first-page rankings?", "How long does SEO or GEO take?", "How do you measure results?", "What is the difference between SEO, AEO and GEO?"]),
    "aeo": dict(url="/services/answer-engine-optimization/", name="AEO Services", tag="ANSWER ENGINE OPTIMIZATION", banner="banner-aeo",
        h1="Make your expertise easier to find, understand and use in answers.",
        body=["Answer Engine Optimization structures your website and expertise around the questions people ask when evaluating a provider, treatment, product or solution. We identify important questions, build clear answer-led resources, improve information structure and strengthen the signals that help systems interpret your organisation and its expertise. AEO supports discoverability; it does not guarantee inclusion in a particular answer."],
        deliverables=["Question and intent research", "FAQ and answer-page architecture", "Concise answer modules", "Comparison and explainer content", "Expert-led content briefs", "Structured information", "Relevant schema", "Source and factual review", "Answer visibility testing"],
        home_desc="Make your expertise easier to understand and use in answer-led discovery through question-focused content, concise explanations, structured information, FAQs and expert-led resources.",
        home_list=["Question-focused content", "Concise explanations", "Structured information", "Expert-led FAQs"],
        agents=[1, 3, 6, 8], pillar="aeo", faqs=["What is the difference between SEO, AEO and GEO?", "Do you create content using AI?", "How do you measure results?"]),
    "geo": dict(url="/services/generative-engine-optimization/", name="GEO Services", tag="GENERATIVE ENGINE OPTIMIZATION", banner="banner-geo",
        h1="Build a stronger, more consistent presence across generative search.",
        body=["Generative Engine Optimization focuses on how your organisation, products, services and expertise are represented in AI-generated discovery experiences. We work on entity clarity, source quality, factual consistency, expert information, useful content, relevant third-party references and visibility measurement across a defined set of platforms and prompts."],
        deliverables=["Entity and brand audit", "Source and citation landscape review", "Expert and organisation information", "Content and topic coverage", "Third-party reference assessment", "Knowledge consistency checks", "AI visibility query set", "Citation and mention observations", "Periodic reporting"],
        home_desc="Improve how your organisation is represented across generative search experiences through entity consistency, source quality, expert information, relevant third-party references and visibility measurement.",
        home_list=["Entity consistency", "Source quality", "Third-party references", "Visibility measurement"],
        agents=[6, 8, 3, 9], pillar="geo", faqs=["Can you guarantee that ChatGPT or another AI platform will cite our website?", "What is the difference between SEO, AEO and GEO?", "How long does SEO or GEO take?"]),
    "ai-search": dict(url="/services/ai-search-visibility/", name="AI Search Visibility", tag="AI SEARCH VISIBILITY", banner="banner-ai-search",
        h1="Understand where your brand appears in AI-powered discovery.",
        body=["We establish a repeatable measurement process for how selected AI search experiences respond to relevant questions about your category, products, services and competitors. We log prompts, platforms, dates, brand mentions, cited URLs and answer observations. Results are interpreted as directional evidence because AI outputs can vary."],
        deliverables=["Defined query set", "Selected AI search platforms", "Prompt, platform and date logging", "Brand mention observations", "Cited URL records", "Answer accuracy notes", "Competitor mentions", "Directional reporting"],
        agents=[8, 9, 0], pillar="geo", dash="dash-visibility", faqs=["Can you guarantee that ChatGPT or another AI platform will cite our website?", "How do you measure results?", "Can you run paid advertising on AI platforms?"]),
    # added on request (22 Dec 2026), not in the source documents; platform and policy facts checked that day. No banner of its own yet
    "llm-ads": dict(url="/services/llm-ads/", name="LLM Ads", tag="LLM ADVERTISING", banner="banner-ai-search",
        h1="Reach buyers with paid placements in AI assistants and AI search.",
        body=["We plan, launch and manage paid campaigns in AI assistants and AI search experiences, such as ChatGPT, Google AI Overviews and AI Mode, and Microsoft Copilot. We match your offer to the questions buyers ask, write the ads, build the landing pages and measure the enquiries that follow.",
              "Availability depends on the platform, country, product category and account eligibility, so we confirm what is permitted before you commit any budget. Healthcare and real-money gaming face tight restrictions: some platforms limit these ads to approved advertisers or do not accept them at all."],
        deliverables=["Platform and market eligibility check", "Advertising policy review", "Conversation and intent mapping", "Campaign structure and budget plan", "Ad copy and creative", "Landing pages", "Conversion tracking", "Bid and budget optimisation", "Performance reporting"],
        agents=[0, 1, 9], pillar="geo", faqs=["Can you run paid advertising on AI platforms?", "What is the difference between LLM ads and GEO?", "How do you measure results?"]),
    "technical": dict(url="/services/technical-seo/", name="Technical SEO", tag="TECHNICAL SEO", banner="banner-technical",
        h1="Remove technical barriers between your website and search discovery.",
        body=["We examine crawlability, indexation, site architecture, redirects, canonical signals, page performance, mobile usability, metadata, structured data and other technical factors that influence how search systems access and interpret your website. Findings are prioritised by impact, implementation effort and risk."],
        deliverables=["Crawlability", "Indexation", "Site architecture", "Redirects", "Canonical signals", "Page performance", "Mobile usability", "Metadata", "Structured data"],
        agents=[2, 6, 7], pillar="seo", dash="dash-technical", faqs=["How long does SEO or GEO take?", "How do you measure results?"]),
    "local": dict(url="/services/local-seo/", name="Local SEO", tag="LOCAL SEO", banner="banner-local",
        h1="Be easier to find in the locations your customers serve.",
        body=["We improve location relevance and consistency through location-page architecture, business information, local content, profile optimisation where applicable, review-response processes and local performance measurement. Local search strategy is aligned to the actual service area and operational footprint."],
        deliverables=["Location-page architecture", "Business information consistency", "Local content", "Profile optimisation where applicable", "Review-response processes", "Local performance measurement"],
        agents=[1, 5, 9], pillar="seo", faqs=["Can you support multiple websites or locations?", "How do you measure results?"]),
    "international": dict(url="/services/international-seo/", name="International SEO", tag="INTERNATIONAL SEO", banner="banner-international",
        h1="Build search visibility across countries and languages.",
        body=["We plan country and language architecture, international keyword research, localisation requirements, hreflang implementation where appropriate, regional landing pages and market-specific content. International growth requires more than translation: pages must reflect local search behaviour, service availability, regulations and conversion expectations."],
        deliverables=["Country and language architecture", "International keyword research", "Localisation requirements", "Hreflang implementation where appropriate", "Regional landing pages", "Market-specific content"],
        agents=[0, 1, 2, 6], pillar="seo", markets=True, faqs=["Do you work internationally?", "Can you support multiple websites or locations?"]),
    "content": dict(url="/services/content-strategy/", name="Content Strategy", tag="CONTENT STRATEGY", banner="banner-content",
        h1="Build content that answers real questions and supports buying decisions.",
        body=["We plan expert-led content around search intent, commercial priorities and audience questions. The programme can include service pages, treatment or product pages, comparison resources, technical explainers, buying guides, FAQs, case studies and content refreshes. Regulated or specialist claims are reviewed by the client's qualified subject-matter experts."],
        deliverables=["Service pages", "Treatment or product pages", "Comparison resources", "Technical explainers", "Buying guides", "FAQs", "Case studies", "Content refreshes"],
        agents=[3, 4, 1], pillar="aeo", faqs=["Do you create content using AI?", "What is the difference between SEO, AEO and GEO?"]),
    "pr": dict(url="/services/digital-pr-authority/", name="Digital PR and Authority", tag="DIGITAL PR AND AUTHORITY", banner="banner-pr",
        h1="Strengthen the credibility and references around your brand.",
        body=["We develop a responsible authority programme based on relevant publications, industry relationships, expert contributions, digital PR opportunities and credible references. We do not sell guaranteed links, fabricated editorial placements or manipulative link schemes."],
        deliverables=["Relevant publications", "Industry relationships", "Expert contributions", "Digital PR opportunities", "Credible references"],
        agents=[0, 6, 8], pillar="geo", faqs=["Do you guarantee first-page rankings?", "How do you measure results?"]),
    "programmatic": dict(url="/services/programmatic-seo/", name="Programmatic SEO", tag="PROGRAMMATIC SEO", banner="banner-programmatic",
        h1="Create scalable search experiences from structured, useful data.",
        body=["Programmatic SEO uses structured datasets, repeatable page templates and quality controls to create useful pages for distinct search needs. We assess whether the available data supports genuinely differentiated pages, then plan the information architecture, templates, validation rules and measurement. We avoid thin, duplicated or doorway-style page production."],
        deliverables=["Data suitability assessment", "Information architecture", "Page templates", "Validation rules", "Measurement"],
        agents=[1, 6, 7, 2], pillar="seo", faqs=["Can you support multiple websites or locations?", "How do you measure results?"]),
    "conversion": dict(url="/services/search-conversion-systems/", name="Conversion and Lead Systems", tag="CONVERSION AND LEAD SYSTEMS", banner="banner-conversion",
        h1="Turn search demand into enquiries your team can act on.",
        body=["We improve the path from discovery to enquiry through landing pages, forms, calls to action, call and form tracking, CRM integration, lead routing, email and messaging workflows and conversion reporting. The objective is to connect search activity with qualified business opportunities."],
        deliverables=["Landing pages", "Forms and calls to action", "Call and form tracking", "CRM integration", "Lead routing", "Email and messaging workflows", "Conversion reporting"],
        agents=[5, 9], pillar="agentic", faqs=["Do you also build websites, CRM and ERP systems?", "How do you measure results?"]),
    # homepage-only card (CM s5 managed AI card)
    "agentic": dict(url="/managed-ai-search-growth/", name="Agentic AI Search Operations", tag="AGENTIC AI SEARCH OPERATIONS",
        home_desc="A technology-led programme using coordinated AI workflows for research, audits, briefs, content operations, schema validation, internal-link recommendations, monitoring and reporting, with defined human approvals.",
        home_list=["Coordinated AI workflows", "Schema validation", "Monitoring and reporting", "Human approvals"]),
}
SERVICE_ORDER = ["seo", "aeo", "geo", "ai-search", "llm-ads", "technical", "local", "international", "content", "pr", "programmatic", "conversion"]
