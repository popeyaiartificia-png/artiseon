# what-is-geo | What Is Generative Engine Optimization?
desc: Generative Engine Optimization (GEO) improves how AI search tools understand and represent your organisation. What it covers and what research shows.
for: Business leaders and marketers new to AI search visibility
service: geo
related: geo-vs-aeo-vs-seo, how-ai-search-references-sources, ai-visibility-guarantees
sources: geopaper, aiguide, openai

Generative Engine Optimization (GEO) is work on how your organisation is found, understood and described by AI systems that write answers, such as Google's AI Overviews and AI Mode, ChatGPT, Copilot, Gemini and Perplexity.

A search engine returns a list. A generative engine reads several sources and writes one response. Your business may be named, linked, summarised, misdescribed or left out. GEO is concerned with all five.

## Where the term comes from

It was introduced in a research paper by Pranjal Aggarwal and colleagues, first published in 2023. The authors tested ways of rewriting pages and measured how visible each page became in generated answers. Adding relevant statistics, quotations and cited sources helped most, with improvements of up to 40% on their measure. Stuffing in keywords did not help.

Read that result with care. It was a controlled experiment on systems of that time, and the effect varied by subject. The lesson that has lasted is simple: specific, supported information is easier to use than vague claims.

## The four parts of GEO

1. **Being accessible.** AI search tools need to reach your pages. Check that robots.txt and your firewall do not block the search crawlers you want.
2. **Being clear.** One name, one description and one set of facts, on your site and elsewhere. See [entity consistency](/insights/entity-consistency/).
3. **Being worth citing.** Original data, first-hand experience, exact specifications and named experts.
4. **Being confirmed by others.** Trade bodies, registers, press and customers say the same things about you that you say yourself.

> **Example.** Ask an AI tool: "Which companies in Europe print recyclable stand-up pouches in short runs?" To be a sensible answer, a company needs a page that says exactly that, with quantities and materials, and an outside source, such as a trade directory, that agrees. A home page that says "innovative packaging partner" gives the tool nothing to work with.

## Is it different from SEO?

Partly. Google says that optimising for its AI features is still SEO. Other tools use their own indexes and partners, but they also need pages they can reach and trust. In practice, GEO adds three jobs to a good SEO programme: checking what AI tools say about you, keeping facts consistent beyond your own site, and publishing evidence that can be quoted.

## What to expect

GEO is slower and less predictable than paid advertising. Answers change without notice. Nobody can promise a mention. What you can control is whether the right information exists, is correct, and is easy to find.

## Three checks to do this week

- Ask two AI tools what your company does. Write down every error.
- Search your site for your most important fact, such as a certification. Is it in text, on a page that can be indexed?
- Look at your three largest outside profiles. Do they agree with your website?

# geo-vs-aeo-vs-seo | GEO vs AEO vs SEO
desc: One worked example shows how SEO, AEO and GEO differ, where they overlap and how to plan them as one programme rather than three.
for: Marketing managers planning one search programme
service: seo
related: what-is-geo, aeo-vs-seo, what-is-seo
sources: aiguide, geopaper, howworks

The three terms describe three views of the same work. SEO asks "Can people find our page?" AEO asks "Does it answer the question?" GEO asks "Do AI systems understand and describe us correctly?"

## At a glance

| | SEO | AEO | GEO |
| Focus | Pages | Questions and answers | The organisation and its facts |
| Where it shows | Search results | Snippets and direct answers | Generated answers and comparisons |
| Typical task | Fix indexing, build a service page | Write a clear answer with conditions | Correct inconsistent facts across the web |
| Main evidence | Clicks and enquiries | Answers used or cited | Mentions, citations, accuracy |

## One example, three views

A fertility clinic wants to be found by patients from abroad.

**SEO.** The clinic builds an international patients page, makes sure it is indexed, gives each language its own address, and links to it from every treatment page.

**AEO.** It answers the questions patients ask: How many visits are needed? Which tests can be done at home? What is included in the price? Each answer is clear, reviewed and dated.

**GEO.** The team finds that an AI tool gives an old address and says the clinic does not treat single women, which is wrong. They correct the website, the health directory and the map profile, and publish a clear eligibility statement.

Remove any one of these and the others weaken. An excellent answer on a page that is not indexed helps nobody. A page that ranks first but is contradicted elsewhere creates doubt.

## Where they overlap

Most of the work is common to all three: accessible pages, a clear structure, accurate facts, named experts and a good reputation. Google's view is that work on AI visibility in its products is still SEO. A provider who charges three full prices for one set of foundations should explain what is separate.

## How to divide the effort

There is no fixed split, but the starting point usually decides it.

- **New or badly built site:** nearly everything goes into SEO foundations.
- **Solid site, thin content:** most effort goes into answers.
- **Well-known brand, wrong or missing in AI answers:** facts, outside sources and measurement.

## Plan it as one list

1. List the customers and markets that matter most.
2. For each one, write down the searches **and** the full questions.
3. Check what exists: page, answer, outside confirmation.
4. Fill the gaps in order of business value.
5. Report in one place, with separate lines for search, answers and AI mentions.

The labels will probably change again. A page that is easy to find, answers the question and is confirmed by others will be useful under any name.

# how-ai-search-references-sources | How AI Search Experiences Discover and Reference Sources
desc: How AI search tools find pages, choose which to cite and why answers vary, plus the crawler settings that decide whether you can appear.
for: Marketers and developers who want to understand the mechanics
service: ai-search
related: credible-sources-ai-discovery, structured-data-answer-discovery, measuring-answer-engine-visibility
sources: aiguide, openai, pplx, robotsmeta

An AI tool can answer from two places: what the model learned in training, and what it looks up at the moment you ask. Citations come from the second. Understanding that process shows you what you can influence.

## From question to cited answer

1. **The question is expanded.** Google calls this "query fan-out": the system creates several related searches. Its example is a question about a weedy lawn that leads to searches on herbicides, on removing weeds without chemicals and on prevention.
2. **Pages are retrieved** from a search index. Google uses its own. Other tools use their own index, a partner's, or both.
3. **Passages are read** and compared for relevance and quality.
4. **An answer is written** from the selected material. This is often called retrieval-augmented generation, or grounding.
5. **Links are attached** to pages that support parts of the answer.

You can lose your chance at each step: not retrieved, retrieved but unclear, or clear but less convincing than another source.

## What this means for your pages

- **Cover the related questions.** If someone asks about implants, the system may also look up cost, pain, recovery and alternatives. A page that handles the topic properly can support several parts of the answer.
- **Make facts easy to lift correctly.** A sentence with a subject, a number and a condition is safer to use than a clever headline.
- **Offer something others lack.** If ten pages say the same thing, any of them can be cited. If only you have the data, the choice is easier.

## Check that you can be reached

| Crawler | What it is for |
| Googlebot | Google Search, including its AI features |
| OAI-SearchBot | Showing sites in ChatGPT's search answers |
| GPTBot | Content that may be used to train OpenAI's models |
| PerplexityBot | Showing and linking sites in Perplexity |

Each is controlled separately in robots.txt. OpenAI and Perplexity also use agents that fetch a page when a user asks for it, and say these may not follow robots.txt. Remember your firewall as well: many security services block unknown bots by default, and the marketing team never hears about it.

To appear in Google's AI features, a page must be indexed and allowed to show a snippet. A **nosnippet** tag keeps your text out of them. Search Console also has a setting that includes or excludes a whole site.

## Why the answer changes

Ask twice and you may see different sources. The expanded searches differ, the index is updated, the location changes, and the model itself includes some randomness. This is normal. It is also why one test proves very little.

> **Practical check.** Choose your five most important pages. For each one, confirm that it is indexed, has no nosnippet tag, is not blocked by the firewall for the crawlers you want, and shows its key facts with JavaScript turned off. This takes an hour and finds problems surprisingly often.

# measure-brand-visibility-ai-answers | How to Measure Brand Visibility in AI Answers
desc: Track how AI tools describe your brand: mentions, citations, accuracy and share against competitors, with a scorecard you can run in a spreadsheet.
for: Brand and marketing managers reporting to leadership
service: ai-search
related: measuring-answer-engine-visibility, entity-consistency, competitor-seo-audit
sources: gscai, bingai, geopaper

Brand visibility in AI answers has four parts: are you mentioned, are you cited, is the description correct, and who appears beside you? A single "visibility score" hides the differences between them.

## Four things to track

| Measure | Definition | Why it matters |
| Mention rate | Answers that name you, divided by answers checked | Are you considered at all? |
| Citation rate | Answers that link to your site | Is your own content the source? |
| Accuracy | Correct statements about you, divided by all statements | Wrong facts lose customers |
| Share of mentions | Your mentions compared with named rivals | Shows position in the market |

You can be mentioned without being cited, when the tool learned about you from a directory. You can be cited without being mentioned, when your guide supports a general point. Both are useful to know, and they need different action.

## Ask the questions a buyer would ask

Write 15 to 30 questions in the words of a customer. Group them by stage:

- **Early:** "How do I choose a clinic for hair restoration abroad?"
- **Shortlist:** "Which clinics in Spain do FUE and speak English?"
- **Check:** "Is [your brand] accredited?"

Early questions rarely name brands. Do not be alarmed by a low mention rate there. The shortlist group matters most for sales.

## Run it the same way each month

1. Use the same platforms, country setting and language.
2. Start a new session each time, signed out where possible.
3. Ask each question three times.
4. Save the full answer and its links, not only the score.
5. Have one person judge accuracy, using a written list of correct facts.

> **Example scorecard.** 20 questions, 3 runs, 2 platforms: 120 answers. Mentioned in 26 (22%). Cited in 11 (9%). 58 statements about the brand, 51 correct (88%). The seven errors are two old addresses, one wrong price and four claims that a discontinued service still exists.

The last line is the most valuable one in the report. It tells you what to fix on Monday.

## Combine it with first-party data

Search Console shows clicks and impressions from Google's AI features. Bing Webmaster Tools shows citations in Copilot and related products. Your analytics may show visits from AI tools, although many arrive without a label. None of these gives a full picture. Together they show whether things are moving in one direction.

## Mistakes to avoid

- **Changing the questions every month.** You lose the comparison.
- **Reporting only wins.** Leadership will find the bad answers themselves.
- **Treating small changes as results.** With 120 answers, a rise from 26 to 29 means nothing.
- **Assuming cause.** A better score after a new page is a hint. Look at whether the new page is actually cited.

# entity-consistency | Entity Consistency and Brand Information
desc: When facts about your business disagree across the web, search and AI systems have to guess. How to audit, correct and maintain your brand information.
for: Companies that have moved, merged, rebranded or grown quickly
service: geo
related: local-seo-multi-location, measure-brand-visibility-ai-answers, doctor-profile-architecture
sources: org, gbp, sdpolicy

To a search system, your business is an "entity": a thing with a name, a type, a location and connections to other things. The system builds its picture from many sources. If they disagree, it has to choose, and it may choose wrongly.

## How inconsistency happens

Rarely through carelessness alone. A company moves and updates the website but not the trade directory. A merger leaves two names in use. A sales team creates its own profile. A distributor copies a description from 2017. Each is small. Together they describe three slightly different companies.

## Write your fact sheet

Agree one version of the following and store it where everyone can find it:

- legal name, trading name and any former names
- one-sentence description of what you do and for whom
- head office and locations
- year founded
- products or services, with the names you want used
- certifications, licences and registration numbers
- leadership names and titles
- official website and social profiles

The one-sentence description is the hardest. "We print folding cartons and labels for food and cosmetics brands in the UK and Ireland" works. "We are a leading provider of end-to-end solutions" could be anyone.

## Audit the places that matter

1. **Your own site.** Header, footer, contact page, about page, old press releases, PDFs.
2. **Profiles you control.** Map listings, LinkedIn, marketplaces, app stores.
3. **Official records.** Company register, licensing authority, certification body.
4. **Third parties.** Directories, partner sites, press, Wikipedia or Wikidata if you have an entry.

For each one, record what it says, whether it is right, and who can change it.

| Source | Says | Correct? | Action |
| Website footer | 12 Mill Road | Yes | None |
| Trade directory | 4 Station Street | No, moved in 2023 | Email the editor |
| Partner site | Former company name | No | Send new text and logo |

## Fix your own house first

Give your company one clear "about" page. State the facts in text. Add Organization structured data that matches, and use its sameAs property to point to your official profiles. If you changed your name, say so: "Known as Northfield Labels until 2022." Hiding the old name makes the connection harder to see.

Do not edit Wikipedia to promote yourself. If something there is wrong, suggest a correction with a source on the article's talk page.

## Keep it consistent

- Make one person responsible for the fact sheet.
- Add "update public profiles" to the checklist for moves, new hires and new services.
- Check the top ten sources twice a year.

Corrections take time to spread. An AI tool that searches the web may pick up a change quickly. One that answers from training data may repeat the old fact until the model is replaced.

# credible-sources-ai-discovery | Building Credible Sources for AI Discovery
desc: AI search tools lean on sources they can trust. How to become one with original data and named experts, and earn honest mentions elsewhere.
for: Marketing and PR teams planning authority work
service: pr
related: how-ai-search-references-sources, entity-consistency, medical-content-review
sources: geopaper, helpful, spam, aiguide

A source earns trust in two ways: what it publishes, and what others say about it. You need both. A brilliant study on an unknown website is easy to miss. A famous name with nothing specific to say gives an AI tool nothing to quote.

## Publish something only you can know

Google's guidance draws a useful line between commodity content, which anyone could write, and content based on real experience. Most companies already have the second kind and do not notice it.

- **Numbers from your work.** A printer can report the most common reasons why artwork is rejected.
- **Tests.** Which adhesive held after 30 days in a fridge?
- **Process.** How a clinic decides that a patient is not suitable.
- **Prices.** What changes the cost, with ranges.
- **Mistakes.** What went wrong and what you now do differently.

> **Example.** "Common artwork errors" is a topic with a thousand identical articles. "We checked 600 files last quarter. Missing bleed was the most common fault, followed by low-resolution images" is a source, provided the count is real and you explain how you did it.

## Show your working

State when the data was collected, how many cases there were, and what it does not cover. A small, honest sample is worth more than a large, vague claim. Link to the original when you use someone else's figure, not to a blog that quoted it.

## Put real people on it

Name the author. Say what they do and why they know this. Link to a profile with qualifications and other work. Do not invent authors or use stock photos as experts. It is dishonest, and in regulated fields it can be unlawful.

## Earn mentions in places that check facts

| Source | How to earn a place |
| Trade and professional bodies | Membership, committees, talks |
| Certification and licence registers | Hold the certificate and check the listing |
| Trade press | Offer data and comment, not a product announcement |
| Universities and standards groups | Take part in projects |
| Customers and suppliers | Joint case studies, with written permission |

These take months. That is also why they are difficult to copy.

## What to avoid

Paid mentions presented as editorial, bulk guest posts, and "as seen in" pages from sites that publish anyone for a fee. Google's spam policies cover link schemes, and its guidance on AI features warns against inauthentic mentions. Paid placements are acceptable when they are labelled as advertising.

## A realistic plan for one year

1. **Quarter 1:** correct your profiles and registers. Create expert profile pages.
2. **Quarter 2:** publish one small piece of original data.
3. **Quarter 3:** take it to two trade publications and one event.
4. **Quarter 4:** update the data. A second year of figures turns an article into a reference.

# ai-search-visibility-saas-b2b | AI Search Visibility for SaaS and B2B
desc: Software buyers use AI tools to build shortlists. Which pages, facts and outside sources help B2B and SaaS companies appear accurately.
for: SaaS and B2B marketing teams with a considered sales cycle
service: ai-search
related: b2b-seo-gaming-technology, credible-sources-ai-discovery, measure-brand-visibility-ai-answers
sources: aiguide, helpful, openai

A B2B buyer can now ask an AI tool for "five tools that sync stock between Shopify and our ERP, with EU hosting". The reply is a shortlist with reasons. If your product fits but your website never says so in plain words, you are unlikely to be on it.

## Buyers ask with conditions

The searches of the past were short: "inventory software". Questions to AI tools carry requirements: company size, systems already in use, budget, country, security rules. Your site has to state facts that match those conditions.

| The condition | The page that should answer it |
| Works with our system | One page per real integration: what syncs, in which direction, how often |
| Fits our size | Pricing page with limits and typical customer |
| Meets our security rules | Security page: hosting region, certifications, data handling |
| Replaces our current tool | Migration page and a fair comparison |
| Suits our industry | Industry page with real workflows |

## Put your prices in the open, or explain them

"Contact us" is a common reason for being described vaguely. If you cannot publish a price, publish how it works: per user or per order, the minimum contract, what costs extra, and an example.

## Write fair comparison pages

People will compare you whether you help or not. A credible comparison says where the other product is better. "Choose them if you need offline mode. Choose us if you need multi-warehouse stock." A table in which you win every row convinces nobody. Date it, and check it every quarter, because rivals change.

## Open your documentation

Help articles are often the most precise text a software company has. If they are behind a login, they cannot be cited. Make public whatever is not sensitive, and link product pages to it. Keep old versions clearly labelled, or an AI tool may explain a feature you removed two years ago.

## Look after outside sources

Shortlist answers often draw on review sites, marketplaces, analyst lists and forums. You cannot control these, but you can:

1. complete your profiles and keep the feature lists current
2. invite all customers to leave honest reviews, without rewards for positive ones
3. answer technical questions in communities under your own name
4. correct factual errors politely, with a link

> **Try this.** Take your last ten lost deals. For each, write the question that buyer might have asked an AI tool. Ask it. If the answer leaves you out, look for the missing fact on your site. In our experience of how these answers are built, a missing or vague statement is a more likely cause than a missing keyword.

## Measure what matters to sales

Add "AI assistant" to the "How did you hear about us?" question on your demo form. It is simple, imperfect and more useful than guessing from referral data.

# geo-for-healthcare | GEO for Healthcare
desc: How hospitals and clinics can help AI search tools describe their services, clinicians and credentials accurately, with patient safety first.
for: Healthcare marketing leads and digital teams
service: geo
industry: healthcare
related: aeo-healthcare-providers, entity-consistency, doctor-profile-architecture
sources: sqrg, aiguide, clinic, physician

For a healthcare provider, the first aim of GEO is not to be mentioned more. It is to be described correctly. A wrong phone number is annoying in most industries. A wrong statement about which emergencies you accept can be dangerous.

## Start by looking for errors

Ask several AI tools about your organisation and compare the answers with the facts. Check:

- services offered and, just as important, services **not** offered
- emergency and out-of-hours arrangements
- locations, entrances and phone numbers
- names of consultants who have left
- age limits, referral rules and insurance accepted
- accreditation status

Rank what you find by risk to patients, not by marketing value.

## Trace each error to its source

Look at the links in the answer first. The cause is often an old page on your own site: a PDF leaflet from 2018, or a doctor's profile that was never removed. Then check health directories, regulator listings and insurer websites.

| Error | Likely source | Fix |
| Lists a closed branch | Old location page still live | Redirect it and state where services moved |
| Names a retired surgeon | Directory profile | Ask the directory to update it |
| Says walk-ins are accepted | Vague text on the home page | State clearly: by appointment only |

## Make the essential facts easy to confirm

Each specialty needs a page that states what is treated, by whom, at which location, and how to be referred. Each clinician needs one profile with their registration number and a link to the official register. Schema.org has types for this, such as MedicalClinic and Physician. Use them only to repeat what the page shows.

## Do not chase treatment recommendations

It is tempting to want an AI tool to say that you are "the best hospital for knee replacement". You cannot control that, and pages written to provoke it tend to make claims you cannot support. Publish verifiable facts instead: number of procedures if audited, accreditation, team, and outcomes from a recognised registry with their context.

> **Safer wording.** Not "the leading knee centre in the region", but "Our orthopaedic team has five consultants. We submit our results to the national joint registry, where you can read them." Use it only if it is true.

## Privacy

Never paste patient details into a public AI tool to test an answer or write a page. Health data has special protection under laws such as the GDPR. Use invented cases for testing.

## Who should be involved

Marketing can run the checks. A clinician should judge clinical accuracy. Someone with authority over patient safety should see any serious error, in the same way as other incidents. Repeat the review every quarter, and after any change to services.

# geo-for-printing-manufacturers | GEO for Printing Manufacturers
desc: Help AI search tools understand what your presses can produce: capabilities, materials, quantities, certificates and proof from real jobs.
for: Printers, converters and packaging manufacturers
service: geo
industry: printing
related: aeo-b2b-manufacturers, how-print-buyers-search, print-product-page-architecture
sources: aiguide, geopaper, iso12647, fsc

A buyer asks an AI tool: "Find me a UK printer for 3,000 rigid boxes with foil and a magnetic closure." The tool looks for companies whose public information matches: product, quantity, finish, region. Many printers could do this job. Far fewer say so on a web page.

## Say what kind of company you are

The word "printer" covers very different businesses. AI tools mix them up, because their websites do too. State it in the first lines of your home page and about page:

- **Manufacturer or converter:** you own the presses.
- **Print broker or manager:** you arrange production with others.
- **Equipment or materials supplier:** you sell to printers.
- **Online print shop:** standard products, fixed prices.

There is nothing wrong with being a broker. Being mistaken for a manufacturer, though, wastes everyone's time.

## Turn your equipment list into capabilities

Buyers do not search for the name of a press. They search for what it can make. Translate it:

| What printers write | What a buyer and an AI tool can use |
| B1 six-colour with coater | Sheets up to 720 × 1020 mm, six colours and coating in one pass |
| Hybrid flexo line | Labels from 1,000 to 500,000, with variable barcodes |
| In-house die-cutting | Custom shapes, samples without tooling |

Keep the machine name as well, for technical buyers. Make sure every number is confirmed by production.

## State your limits

Minimum and maximum quantity, sheet or web size, thickness, number of colours, and typical lead time. Limits make a page credible, and they help a tool match you with the right question.

## Prove your certificates

Colour standards such as ISO 12647, chain-of-custody schemes such as FSC, and food or pharmaceutical packaging standards are strong signals, because an outsider has checked them. Show the certificate number, the scope, the site it covers and the expiry date. Say exactly what it covers. A chain-of-custody certificate is not a statement that every product you make is certified.

## Show real jobs

A short case with facts is more useful than a gallery without captions.

> **Example caption.** "Rigid box for a skincare brand. 2,500 units, 1,200-micron greyboard, soft-touch laminate, copper foil, magnetic closure. Delivered 24 working days after artwork approval." Ask the customer before you use their name or design.

Now the job answers half a dozen possible questions, and the photo has a description that search systems can read.

## Be present where buyers check

Trade associations, certification databases, supplier directories and materials manufacturers' partner lists often appear as sources. Make sure that your listing exists, uses your current name and lists the same capabilities as your website.

# ai-visibility-guarantees | What AI Search Visibility Can and Cannot Guarantee
desc: No provider controls AI answers. What can be promised, what cannot, how to read a proposal and which commitments are fair to ask for.
for: Buyers comparing AI visibility services
service: ai-search
related: aeo-myths, measuring-answer-engine-visibility, geo-vs-aeo-vs-seo
sources: aiguide, bingai, openai, spam

If a company promises that an AI assistant will recommend you, ask how. They do not own the model, the index or the ranking. This page sets out what can honestly be promised, including by us.

## Why nobody can guarantee an answer

- **The platform decides.** Google says that even a page that meets every requirement may not be crawled, indexed or shown.
- **Answers vary.** The same question can produce different sources minutes later.
- **Users differ.** Location, language, wording and history change the result.
- **Products change.** Models and features are updated without notice.

## What can and cannot be promised

| Can be promised | Cannot be promised |
| Work delivered: pages, fixes, reviews | A mention or citation |
| A fixed set of questions tested on set dates | A position within an answer |
| Reports with the method and raw answers | That a result will last |
| Correcting facts on sources you control | That an AI tool will drop an old fact by a certain date |
| Telling you when something does not work | A number of leads |

## Paid is different from organic

You can buy advertising in some AI products, where your category and country allow it. The advert is labelled, and it ends when the budget ends. It does not buy a place in the written answer. A provider who blurs the two is either confused or hoping that you are.

## Warning signs in a proposal

1. "Guaranteed citation in ChatGPT within 30 days."
2. A single secret score with no explanation of how it is calculated.
3. Screenshots with no date, question or location.
4. Hundreds of new pages as the main deliverable.
5. Paid mentions described as "authority building".

The last two can break Google's spam policies. You carry the risk, not the provider.

## Fair things to ask for

- Which questions, platforms and countries will be tested, and how many times each?
- May we see the full answers, not only the score?
- What did you find before starting? A baseline is essential.
- What will you do in month four if nothing has changed?
- Which part of this would we need for ordinary SEO anyway?

> **A fair commitment sounds like this.** "We will test 30 agreed questions on two platforms every month, publish or correct 12 pages in the first quarter, and show you every answer. We expect accuracy to improve first. We cannot promise citations. After six months we will review together whether to continue."

## What you usually gain, even without a citation

Clearer pages, correct facts, visible experts and better answers to buyers' questions help people who arrive from any source. That is a sensible test for the whole investment: would this work be worth doing if AI search disappeared tomorrow? Most of it should be.
