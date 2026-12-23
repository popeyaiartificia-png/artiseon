# what-is-seo | What Is SEO and How Does It Work?
desc: SEO helps search engines find, understand and rank useful pages. See how crawling, indexing and ranking work, and where to start on your own site.
for: Business owners and marketing teams who are new to organic search
service: seo
related: technical-seo-checklist, search-intent, geo-vs-aeo-vs-seo
sources: howworks, starter, aiguide

SEO (search engine optimization) is the work of making a website easy for search engines to find, understand and recommend. You do not pay for the click. You earn the position by having a page that answers the search better than the alternatives.

## How a search engine finds your page

Google describes three stages. A page can fail at any one of them, so it helps to know which stage is the problem before you change anything.

| Stage | What happens | What goes wrong |
| Crawling | A program follows links and sitemaps and downloads your pages | Pages have no links to them, or robots.txt blocks them |
| Indexing | The search engine works out what the page is about and stores it | The page is a duplicate, is thin, or carries a noindex tag |
| Serving | A person searches and the engine picks the most relevant stored pages | The page is indexed but other pages answer the search better |

Google does not guarantee that it will crawl, index or show any page, even one that follows every guideline.

## The three kinds of SEO work

### Technical
The site loads quickly, works on a phone, and lets search engines reach every important page. This work removes obstacles. It rarely wins rankings on its own.

### Content
Each important search has one page that answers it properly. This is where most sites have the largest gap: they describe the company but never answer the question the buyer typed.

### Authority
Other credible websites mention you or link to you because you are worth referring to. Trade bodies, suppliers, press coverage and original research all count. Bought links do not, and they break Google's spam policies.

## What this looks like in practice

> **Example.** A dental clinic has one page called "Services" that lists 14 treatments in a line each. Someone searching for "dental implants cost and recovery" will not find it. The clinic writes a page for implants that covers who they suit, the steps, the recovery time, the price range and the dentist who does them. Now one page matches one real search.

## Does SEO still matter now that AI answers questions?

Yes. Google says its AI Overviews and AI Mode use the same core ranking systems, and that a page must be indexed before it can appear in them. The basics of SEO decide whether you are considered at all.

## Where to start

1. Set up Google Search Console and check which of your pages are indexed.
2. List the ten searches that would bring you your best customers.
3. For each one, name the single page on your site that should answer it. If there is no page, that is your first job.
4. Fix anything that stops those ten pages being crawled or loading quickly.
5. Look at the results after a few months, not a few days.

# technical-seo-checklist | Technical SEO Checklist for Growing Businesses
desc: A practical technical SEO checklist in priority order: access, indexing, duplicates, speed, structured data and the checks to repeat each month.
for: Marketing managers and developers responsible for a site of 50 to 5,000 pages
service: technical
related: website-structure-for-organic-growth, ai-agents-technical-seo, structured-data-validation-at-scale
sources: ess, sitemap, canonical, vitals, robotsmeta

Work through this list from top to bottom. The order matters: there is no point improving the speed of a page that search engines are told not to index.

## 1. Can search engines reach the page?

- Open robots.txt and confirm it does not block important folders, scripts or stylesheets.
- Check that important pages return a 200 status, not a redirect or an error.
- Make sure every important page has at least one normal link pointing to it. A page that is only in the sitemap is an orphan.
- Test one page of each template with the URL Inspection tool in Search Console and look at the rendered HTML. If your text is missing, the problem is usually JavaScript.

## 2. Should the page be in the index?

- Search the site for noindex tags left over from a staging version. This is one of the most common and most expensive mistakes after a redesign.
- Keep internal search results, filter combinations and thank-you pages out of the index.
- Compare the number of indexed pages with the number you expect. A big difference in either direction needs an explanation.

## 3. Is there one clear version of each page?

- Send http, www and trailing-slash variations to one address with a permanent redirect.
- Give each page a canonical tag that points to itself, unless it is a genuine duplicate.
- List only canonical addresses in the sitemap. One sitemap file can hold up to 50,000 URLs or 50 MB uncompressed.

## 4. Is it fast and stable for real visitors?

Google's Core Web Vitals use data from real visits. The "good" limits apply to at least 75% of page views.

| Measure | What it tells you | Good |
| Largest Contentful Paint | How quickly the main content appears | 2.5 seconds or less |
| Interaction to Next Paint | How quickly the page reacts to a tap or click | 200 milliseconds or less |
| Cumulative Layout Shift | How much the page jumps while loading | 0.1 or less |

Oversized images and too many third-party scripts cause most failures. Fix those before anything exotic.

## 5. Does the page describe itself clearly?

- One H1, a unique title and a unique description for each page.
- Structured data that matches what a visitor can see.
- Alt text on images that carry information.

## How to decide what to fix first

Score each issue from 1 to 3 on three questions: how many valuable pages does it affect, how much could it change, and how risky is the fix? A noindex tag on your main service pages scores high on the first two and is easy to correct. A missing alt text on a decorative image does not deserve a ticket.

> **Example.** An audit tool reports 1,900 "errors". Grouped by cause, 1,700 of them come from one template that links to redirected addresses. That is one developer task, not 1,700.

## What to repeat every month

1. Check the Pages report in Search Console for new exclusions.
2. Crawl the site and compare the result with last month.
3. Test the main templates after every release, before the next one.

# commercial-keyword-strategy | How to Build a Commercial Keyword Strategy
desc: Choose keywords by business value, not search volume. A step-by-step method for collecting, grouping, scoring and mapping keywords to pages.
for: Marketing leads planning which pages to build next
service: seo
related: search-intent, competitor-seo-audit, website-structure-for-organic-growth
sources: helpful, gscperf, spam

A commercial keyword strategy answers one question: which searches are worth owning because the people behind them could become customers? Search volume is only one part of the answer, and often the least useful part.

## Start with what you sell, not with a tool

Write down your products or services, then add three facts for each: the typical order value, the margin, and whether you want more of that work. A keyword tool cannot know that you are fully booked on one service and short of work on another.

## Collect the words buyers use

- **Sales calls and emails.** Copy the exact phrases people use when they enquire.
- **Search Console.** Look for queries where you already appear but on page two or three.
- **Site search.** What visitors type into your own search box is demand you already attract.
- **Competitor pages.** Note which topics they have a full page for and you do not.
- **Keyword tools.** Use them last, to expand the list and estimate demand.

## Group by intent, not by wording

"Label printer for cosmetics", "cosmetic label printing company" and "custom labels for skincare brands" are three phrases with one need. They belong to one page. Creating a page for each wording splits your effort, and publishing large numbers of near-identical pages can break Google's scaled content abuse policy.

A quick test: search for two phrases. If most of the same pages appear for both, one page can serve both.

## Score each group

| Question | 1 point | 3 points |
| Would this searcher buy? | Studying the topic | Comparing suppliers |
| What is the job worth to us? | Small, one-off | Large or repeat |
| Can we give the best answer? | We know little about it | We do this every week |
| How strong are the current results? | Major brands with deep pages | Thin or outdated pages |

Add the scores. Build the highest totals first.

> **Example.** "Packaging" has huge volume and scores 5: nobody knows what the searcher wants. "Short-run folding cartons for supplements" may show almost no volume in a tool, yet scores 12. Ten enquiries a year from that phrase could be worth more than thousands of visits from the first.

## Give each group one page

Make a simple table with four columns: keyword group, target page, page status (exists, needs work, missing) and owner. If two pages claim the same group, merge them. If a group has no page, it goes into the content plan.

## Review it every quarter

Compare the plan with enquiries, not just clicks. If a group brings traffic but no useful enquiries after a fair trial, look at the intent again. You may be ranking for people who were never going to buy.

# search-intent | Search Intent: Informational, Commercial and Transactional
desc: Search intent is the reason behind a search. Learn to read it from the results page and match each type with the right page, content and next step.
for: Content writers and marketers deciding what kind of page to create
service: content
related: commercial-keyword-strategy, structure-pages-around-questions, website-structure-for-organic-growth
sources: helpful, starter, sqrg

Search intent is what a person hopes to achieve with a search. Get it wrong and a well-written page will not perform, because it is the wrong kind of page.

## The main types

| Intent | The person wants to | Typical search | Page that fits |
| Informational | Learn or solve something | how long do dental implants last | Guide or explainer |
| Commercial | Compare before choosing | best clinics for dental implants in Dubai | Comparison, service page with proof |
| Transactional | Act now | book dental implant consultation | Booking, quote or product page |
| Navigational | Reach a known place | name of your clinic | Home page or location page |

## Read the intent from the results

You do not have to guess. Search for the phrase in the country you are targeting and look at the first page.

- **Mostly guides and videos?** People are learning.
- **Lists, reviews and comparison pages?** They are choosing.
- **Product pages, prices and a map?** They are ready to act.
- **A mix?** The phrase is ambiguous. Aim for a more specific one.

If every result is a comparison and you publish a product page, you are arguing with the evidence.

## The wording also gives clues

"What", "why" and "how" usually mean learning. "Best", "versus", "alternatives" and "reviews" mean comparing. "Price", "quote", "near me" and "supplier" mean acting. These are hints, not rules. "How much does packaging design cost" looks like a question but often comes from someone with a budget.

## Match the next step to the stage

A common mistake is asking for the sale too early. Someone reading about recovery times is not ready to book surgery. Offer the next sensible step.

1. **Learning:** link to a deeper guide or a checklist.
2. **Comparing:** show credentials, examples, prices or ranges, and an honest account of who you are not right for.
3. **Acting:** remove distractions, keep the form short, and say what happens after they send it.

> **Example.** A printer gets steady visits to "What is spot UV?" but no enquiries. Adding a large "Get a quote" button changes nothing. Adding a photo of three finishes, a note on minimum quantities and an offer of a free sample pack gives the reader something useful to do at the stage they are in.

## One page, one main intent

A page can answer several related questions, but it should have one main job. If you find yourself writing a beginner's guide and a price list on the same page, split them and link one to the other.

# website-structure-for-organic-growth | How to Structure a Website for Organic Growth
desc: Plan a site structure that helps people and search engines: page hierarchy, URLs, internal links and how to grow without pages competing.
for: Teams planning a new website or a redesign
service: technical
related: technical-seo-checklist, international-seo-architecture, commercial-keyword-strategy
sources: starter, links, moves, canonical

A good structure lets a visitor guess where something is, and lets a search engine see which pages matter most. Plan it before design starts. Moving pages later costs time and can cost traffic.

## Build it from demand

List the searches you want to be found for, group them, and turn each group into one page. Then arrange those pages into a small number of sections. The sections should reflect how customers think, not your departments.

> **Example.** A packaging manufacturer is organised internally by machine. Buyers think in products and uses. The better structure is Products (cartons, labels, pouches), Industries (food, cosmetics, pharma) and Capabilities (materials, finishes, certifications), each linked to the others.

## Keep important pages close to the home page

A visitor should reach any key page in about three clicks. The number is a rule of thumb, not a ranking rule. What matters is that your most valuable pages have the most links from the rest of the site. If a service brings half your income, it should not be four levels down.

## Use simple addresses

- Lowercase words separated by hyphens: /services/label-printing/
- No dates, codes or session numbers.
- One format for the trailing slash, used everywhere.
- Never change an address for tidiness alone. If you must, redirect the old one permanently and update your internal links.

## Link in both directions

Section pages link down to detail pages. Detail pages link up to the section and across to related pages. Guides link to the service they support. Use link text that says where the link goes: "short-run carton printing", not "click here". Google can only follow links that use a normal HTML anchor with an href.

## Stop pages competing with each other

When two pages target the same search, neither is clearly the best answer. This often happens as a blog grows. Before you publish, search your own site for the topic. If a page already exists, improve it.

## Plan for growth

1. **Decide what gets its own page.** Set a rule, such as: a location gets a page only if we have staff there and something specific to say.
2. **Keep templates flexible.** A product page should cope with two specifications or twenty.
3. **Record every page.** A shared sheet with address, purpose, target search and owner prevents most duplication.

## If you are redesigning

Export every current address with its traffic and links before anyone touches the site. Map each old address to its closest new one. Sending everything to the home page wastes the value those pages had earned.

# international-seo-architecture | International SEO: Country and Language Architecture
desc: Choose between country domains, subdomains and subfolders, use hreflang correctly, and avoid the mistakes that break international websites.
for: Businesses selling in more than one country or language
service: international
related: medical-tourism-seo, international-seo-print-exporters, website-structure-for-organic-growth
sources: hreflang, multireg, canonical

International SEO starts with a structural decision: how will you separate countries and languages? It is hard to reverse, so make it before you translate anything.

## Language or country?

These are different things. A company selling software worldwide may need only languages: English, German, Spanish. A company with different prices, laws or delivery in each country needs country versions, even where the language is the same. Start with the smallest set you can keep up to date.

## Three ways to organise it

| Option | Example | Good when | Cost |
| Country domain | example.de | You have a real, long-term business in the country | Each domain has to earn its own reputation |
| Subdomain | de.example.com | Teams need separate systems | More to set up and maintain |
| Subfolder | example.com/de/ | You want one site to manage | A weaker local signal than a country domain |

For most growing companies, subfolders on one strong domain are the practical choice. Avoid separating languages with a parameter such as ?lang=de, which Google recommends against.

## Using hreflang correctly

Hreflang tells search engines which page to show to which audience. It does not improve rankings. It swaps in the right version.

- Every version lists **all** versions, including itself.
- Links must be mutual. If the German page names the French page but not the reverse, Google may ignore the pair.
- Use valid codes: a language (de), or a language and a region (de-CH). The United Kingdom is **gb**, not uk. A country code alone is not valid.
- Add **x-default** for visitors who match none of your versions.
- Point to live, canonical pages, never to redirects.

## Translation is not enough

Search habits differ. British buyers look for "carton" suppliers where Americans may search for "folding box". Do keyword research again in each language with a native speaker. Then localise the things that decide a sale: currency, units, delivery times, certifications, legal notices and contact hours.

## Mistakes that cause the most damage

1. **Automatic redirects by location.** Google crawls mostly from the United States, so it may never see your other versions. Show a banner that suggests the right version and let people choose.
2. **Canonical tags pointing to English.** This tells search engines to drop the translated page.
3. **Copying one page for 20 countries** with only the country name changed. These pages add nothing and can be treated as doorway pages.
4. **Launching languages you cannot support.** If nobody can answer an enquiry in Italian, an Italian page creates disappointed customers.

> **A sensible first year.** Launch one new market with ten carefully localised pages. Track enquiries for six months. Use what you learn to decide whether the second market gets ten pages or a hundred.

# local-seo-multi-location | Local SEO for Multi-location Businesses
desc: How businesses with several branches can manage profiles, build useful location pages, handle reviews and measure each location fairly.
for: Clinics, retailers, service companies and franchises with more than one location
service: local
related: healthcare-seo-hospitals, entity-consistency, multi-website-seo-operations
sources: gbp, localbiz, spam

With one location, local SEO is mostly care and attention. With twenty, it is a data management job. The same address, hours and phone number live in dozens of places, and somebody has to own them.

## Create one source of truth

Before touching any profile, build one table with a row for each location: legal and trading name, address, local phone number, opening hours, holiday hours, services offered, manager, and page address. Every website page, map profile and directory entry is then filled from this table.

## Manage your Google Business Profiles properly

- Use your real-world name. Adding keywords or the city to the name breaks Google's guidelines unless they are truly part of it.
- Choose the most specific main category for each branch.
- Create a profile only where customers can visit you, or where you travel to them. Virtual offices with no staff do not qualify.
- Keep ownership in a company account, not a former employee's email address.
- Link each profile to that location's own page, not to the home page.

## Build location pages people can use

The test is simple: if you swap the city name, is the page still true? If so, it is not a location page. Useful pages include:

1. Services available at this branch, and those that are not.
2. The people who work there.
3. Directions, parking, public transport and access for disabled visitors.
4. Photos of the actual building and team.
5. Local reviews, prices or waiting times where they differ.

Do not publish pages for towns where you have no presence and nothing specific to offer. Google lists pages made only to catch similar searches as doorway abuse.

## Handle reviews at scale

Ask every customer, not only the happy ones, and never offer a reward for a review. Decide who replies, how quickly, and which replies need approval. In healthcare, a reply must not confirm that someone was a patient.

Read reviews for patterns too. If one branch has eight complaints about parking, a paragraph on parking will do more than any keyword.

## Measure each location fairly

| Look at | Why |
| Calls, direction requests and bookings | Closer to revenue than views |
| Searches without your brand name | Shows new demand, not existing customers |
| Change against the same month last year | Removes seasonal noise |
| Results compared with similar branches | A city-centre branch and a rural one are not comparable |

> **Example.** A group of clinics finds that one branch gets many profile views but few calls. The profile shows the call centre's hours, not the clinic's, so it says "closed" at 5 pm although the clinic is open until 8. One field in the source table fixes it.

# ecommerce-seo-foundations | Ecommerce SEO Foundations
desc: The ecommerce SEO basics that matter most: category pages, filters, product variants, out-of-stock items, product data and product feeds.
for: Online shop owners and ecommerce managers
service: technical
related: technical-seo-checklist, print-product-page-architecture, structured-data-validation-at-scale
sources: ecom, facets, product, canonical

Online shops have SEO problems that other sites do not: thousands of similar pages, filters that create endless addresses, and products that come and go. Solve these first. Blog posts can wait.

## Give category pages the most attention

People search for "waterproof hiking boots" far more often than for one model number. The category page is the natural answer. Give it:

- a clear name that matches how customers describe the products
- a short introduction that helps them choose, not a block of keywords at the bottom
- links to useful subcategories
- products that are in stock, sorted sensibly

## Control your filters

Ten filters with five options each can create millions of addresses. Search engines can waste their time on these and miss your real pages.

1. Choose the few combinations people search for, such as "women's waterproof boots", and make them proper pages with their own title and text.
2. Stop the rest from being crawled, for example with robots.txt rules on the filter parameters.
3. Return a 404 when a combination has no products, instead of an empty page.

## Write product pages that help someone decide

Text copied from the manufacturer appears on every competing shop. Add what they do not have: your own photos, exact measurements, who the product suits, what it does not do, delivery cost and returns.

**Variants:** keep sizes and minor colour options on one page. Create separate pages only when people search for the variant by name.

## Out-of-stock and discontinued products

| Situation | What to do |
| Back soon | Keep the page live, show the date, offer an alert |
| Replaced by a new model | Redirect to the replacement |
| Gone, with close alternatives | Keep the page if it still gets visits, and link to alternatives |
| Gone, no traffic, no links | Return 404 or 410 |

Redirecting every old product to the home page helps nobody.

## Use product data in two places

Product structured data on the page can make you eligible for price, availability and rating details in results. A Merchant Center feed gives Google the same facts directly and supports product listings in ordinary and AI-generated results. Page, markup and feed must agree. If the feed says 49 and the page says 59, you have a trust problem with both Google and the customer.

> **First month plan.** Fix filter crawling, rewrite the ten most valuable category pages, correct product data errors, then improve the twenty best-selling product pages. That order usually reaches more revenue than writing twenty articles.

# competitor-seo-audit | How to Conduct a Competitor SEO Audit
desc: A clear method for a competitor SEO audit: find your real search competitors, compare pages, spot gaps and turn findings into a short action list.
for: Marketing teams who want evidence before planning content
service: seo
related: commercial-keyword-strategy, measure-seo-beyond-rankings, measure-brand-visibility-ai-answers
sources: helpful, spam, gscperf

A competitor audit should end with decisions, not a 90-page report. The aim is to learn what search engines already reward in your market, where rivals are weak, and what you should do next.

## Find your real search competitors

The companies you meet in tenders are not always the ones you meet in search. Take your 20 most valuable searches and record who appears in the top five. The names that come up repeatedly are your search competitors. They may include directories, marketplaces and publishers.

Sort them into two groups:

- **Direct:** they sell what you sell. Learn from their service pages.
- **Indirect:** they own the attention, such as a directory. Ask whether you can be listed there instead of trying to outrank them.

## Compare five things

1. **Coverage.** Which topics have a proper page on their site and not on yours?
2. **Depth.** Do they answer prices, timescales, limits and risks, or only describe benefits?
3. **Proof.** Named experts, certifications, real photos, case studies.
4. **Access.** Does the page load quickly and work well on a phone?
5. **References.** Which credible sites mention them, and why?

## Look for the gap, not the average

Copying the top result gives you, at best, the same page later. Look for what every result leaves out.

> **Example.** Five suppliers rank for "custom mailer boxes". All show photos and a quote form. None states a minimum quantity, and the related questions show that people ask about it. A page that opens with "Minimum order: 250 boxes. Typical lead time: 12 working days" answers something nobody else does, as long as it is true.

## Check AI answers too

Ask the same questions in one or two AI search tools. Note which companies are named and which sources are cited. The cited pages tell you where these tools look for facts in your market. Repeat the check on another day, because answers change.

## Be careful with estimates

Third-party tools estimate traffic and links. They are useful for comparing sites with each other, and unreliable as exact numbers. Never put an estimated figure in a board report without saying it is an estimate.

## Finish with one page

| Finding | Action | Effort | Owner |
| Three rivals have a page for each industry served | Build pages for our two strongest industries | Medium | Content |
| No rival publishes lead times | Add lead times to all product pages | Low | Sales |
| We are missing from the main trade directory | Apply for a listing | Low | Marketing |

Limit it to ten actions. Repeat the audit every six months, or when a new name starts to appear in your main searches.

# measure-seo-beyond-rankings | How to Measure SEO Beyond Rankings
desc: Rankings are only one signal. Build an SEO report around visibility, useful visits, qualified enquiries and revenue, with a fair baseline.
for: Managers who approve SEO budgets and the teams who report to them
service: conversion
related: ai-seo-reporting, measuring-answer-engine-visibility, commercial-keyword-strategy
sources: gscperf, gscai, gsc

A ranking is a position for one phrase, in one place, at one moment. It is a useful diagnostic. It is a poor measure of success, because you can rank first for searches that never bring a customer.

## Measure the whole path

| Level | Question | Where to look |
| Visibility | Are we shown for the right searches? | Search Console impressions, by topic |
| Visits | Do people choose us? | Search Console clicks, analytics |
| Action | Do they contact us? | Forms, calls, bookings, sample requests |
| Quality | Are they the customers we want? | CRM: accepted, quoted, won |
| Value | Was it worth it? | Revenue or margin from won work |

Report at least one number from each level. If visibility grows and enquiries do not, you know where to look.

## Separate brand from non-brand

People who search your name already know you. Filter those searches out in Search Console and report them separately. Growth in non-brand clicks is the clearest sign that SEO is reaching new people.

## Set a baseline before work starts

Record at least three months of data, and note anything unusual: a campaign, a price change, a tracking fault. Then compare each month with the same month last year where you can. Comparing December with November tells a printer about Christmas, not about SEO.

## Expect fewer clicks from some searches

When an AI Overview answers a simple question on the results page, some people do not click. Search Console now has a generative AI report that shows clicks and impressions from AI Overviews and AI Mode. Use it to judge whether falling clicks on a guide mean lost visibility or a changed results page.

## Join search data to sales

1. Record the landing page and source with every form and call.
2. Pass them into the CRM with the lead.
3. Ask sales to mark each lead as suitable or not, with a reason.
4. Review the list together every month.

This takes effort once and answers the question every director asks.

> **Example.** Page A brings 3,000 visits and 4 suitable enquiries. Page B brings 180 visits and 9. A ranking report would celebrate page A. A useful report asks how to make three more pages like B.

## Say what you do not know

Some customers read your guide, then phone two months later. Attribution will miss them. Ask "How did you find us?" on the form, treat the answers as rough evidence, and be open about the limits. A report that admits uncertainty is easier to trust than one that claims every sale.
