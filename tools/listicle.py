"""Best Shopify Agencies for Stores Under $2M. Facts re-checked against public sources on CHECKED. Self reported figures are labelled as claims."""
import html
CHECKED = "26 December 2026"
SLUG = "best-shopify-agencies-under-2m"
E = lambda t: html.escape(t, quote=False)
def L(u, t): return f'<a href="{u}" rel="noopener nofollow" target="_blank">{t}</a>'

SRC = dict(
 bb_dir=L("https://www.shopify.com/partners/directory/partner/shopifyninjas", "Shopify Partner Directory"),
 bb_pk=L("https://www.blackbeltcommerce.com/shopify-web-design-packages-ultimate-guide/", "design packages"),
 bb_mig=L("https://blackbeltcommerce.com/migrate-to-shopify/", "migration packages"),
 bb_th=L("https://www.blackbeltcommerce.com/shopify-theme-development/", "theme pricing"),
 solo=L("https://clutch.co/profile/solo-media-group", "Clutch profile"),
 craft=L("https://craftberry.co/services/shopify-cro", "craftberry CRO page"),
 craft3=L("https://evolveamz.com/best-shopify-cro-agencies-2026/", "third party comparison"),
 blend=L("https://blendcommerce.com/blogs/our-work", "Blend case studies"),
 blend3=L("https://evolveamz.com/shopify-cro-agency-pricing-2026/", "third party comparison"),
 ee=L("https://www.shopify.com/partners/directory/partner/electriceye", "Shopify Partner Directory"),
 coal=L("https://clutch.co/go-to-review/coalition-technologies/136544", "Clutch profile"),
 coal_dir=L("https://www.shopify.com/plus/partners/coalition-technologies", "Shopify partner page"),
 ob=L("https://clutch.co/profile/outerbox?page=7", "Clutch profile"),
 ob_site=L("https://outerboxdesign.com/digital-marketing-services/seo/packages/", "SEO packages page"),
 charle=L("https://clutch.co/profile/charle-agency", "Clutch profile"),
 charle_site=L("https://www.charle.co.uk/guides/seo-guide/", "Charle site"),
 swanky=L("https://swankyagency.com/cro-program-case-study-us-stationery-brand/", "Swanky case study"),
 swanky2=L("https://swankyagency.com/services/conversion-rate-optimisation-services", "Swanky CRO page"),
 shop_tiers=L("https://help.shopify.com/en/partners/about/partner-program", "Shopify"),
 clutch=L("https://clutch.co/developers/shopify", "Clutch Shopify directory"),
)

# agency, best for, pricing/minimum, proof, watch out
ROWS = [
 ("Moses Mastery", "Founder led build, redesign, CRO, SEO and TikTok Shop for smaller stores worldwide",
  'Store builds $500 / $950 / $1,500. Growth plans $2,000 / $6,000 / $10,500 per month, ad spend extra. Free store scan. <a href="../pricing/">Pricing page</a>',
  "Founded March 2024. 24 Shopify brands listed on our Projects page. No Clutch reviews yet and one anonymous case study. Library still being built",
  "Newest agency in this list. Ask for relevant examples and exact scope"),
 ("Blackbelt Commerce", "Fixed price builds and migrations with a long track record",
  f'Published on its site: store packages from $5,000, theme customization from $3,000, custom theme from $8,000, essential migration from $7,500, Plus migration from $28,000 ({SRC["bb_pk"]}, {SRC["bb_th"]}, {SRC["bb_mig"]})',
  f'Partner since April 2012. {SRC["bb_dir"]} shows 5.0 from 177 reviews. Its own site claims 1,000+ stores built and 178 reviews at 4.99/5',
  "Highest floor of the list for small builds. Best if budget allows"),
 ("Solo Media Group", "Shopify and Shopify Plus development, UX and optimization",
  f'{SRC["solo"]}: $1,000+ minimum project, $100 to $149 per hour. Clutch reviewers describe typical projects of $5,000 to $20,000',
  "Clutch lists 48 reviews at 4.9, founded 2017, Miami",
  "Typical project size can stretch a store under $2M"),
 ("craftberry", "Ongoing CRO testing programme",
  f'About $3,500 per month for research and 3 to 5 A/B tests, development billed separately (reported by a {SRC["craft3"]}; check the {SRC["craft"]}, which we could not open directly)',
  "Publishes A/B test write ups and case studies. We did not independently check its review counts",
  "Reported typical client is $2M+ revenue with enough orders to test, so often too large for this stage"),
 ("Blend Commerce", "UK CRO programmes with detailed case studies",
  f'Quote only. A {SRC["blend3"]} reports minimums around $1M revenue and 50,000 sessions per month',
  f'{SRC["blend"]} include a 6 month programme for Jackson\u2019s: +108% revenue and +88% conversion rate (self reported by Blend)',
  "Unpublished pricing and traffic minimums can exclude smaller stores"),
 ("Electric Eye", "Design led Shopify work and optimization",
  f'{SRC["ee"]} lists services starting from $5,000',
  "Partner since February 2017 (Plus tier). 5.0 from 58 directory reviews",
  "Confirm retainer terms and minimums direct. Likely a stretch under $2M"),
 ("Coalition Technologies", "Shopify SEO at scale",
  f'{SRC["coal"]}: $1,000+ minimum project, $50 to $99 per hour. Quote led',
  f'Its own profile text claims 700+ case studies. {SRC["coal_dir"]} lists a Premier Partner with a team of 300+',
  "Large agency process. Ask who works on a smaller account"),
 ("OuterBox", "SEO and PPC packages for larger catalogues",
  f'{SRC["ob"]}: $1,000+ minimum project, $150 to $199 per hour. Reviewers report spending from $2,250 per month. Packages are listed on its {SRC["ob_site"]}',
  "Clutch shows 85 verified reviews at 5.0 (updated September 2026). Incorporated 2004",
  "SEO and PPC specialist, not a founder led all in one. Some Clutch reviewers mention staff changes"),
 ("Charle", "Search first and GEO work for Shopify Plus brands, London",
  "Pricing not published when checked",
  f'Founded 2018. {SRC["charle"]} shows 3 reviews at 4.8. Its site claims 150+ Shopify sites launched and \u00a3300m+ through its stores',
  "Small Clutch review count and unpublished pricing"),
 ("Swanky", "Shopify Plus, subscriptions and CRO",
  "Pricing not published when checked",
  f'{SRC["swanky"]}: 17 winning tests and 213% ROI in year one for a US B2B stationery brand (self reported)',
  "Plus focused, may be more agency than a smaller store needs"),
]

def table():
    heads = ["Agency", "Best for", "Published pricing / minimum", "Proof published when checked", "Watch out"]
    tr = "".join("<tr>" + "".join(f'<td data-label="{h}">{("<strong>%s</strong>" % c) if i == 0 else c}</td>' for i, (h, c) in enumerate(zip(heads, r))) + "</tr>" for r in ROWS)
    return '<div class="lst-table"><table class="stack"><thead><tr>' + "".join(f"<th>{h}</th>" for h in heads) + f"</tr></thead><tbody>{tr}</tbody></table></div>"

FAQS = [
 ("What is the best Shopify agency for a store under $2M?", "There is no single best agency for every store under $2M. Moses Mastery fits founder led fixed quote builds, CRO, SEO and TikTok Shop at smaller budgets. Blackbelt Commerce publishes fixed prices and a long record, from higher price points. CRO testing programmes such as craftberry and Blend Commerce usually need more traffic. Coalition Technologies and OuterBox fit SEO at scale. Match minimums and proof to your stage."),
 ("How much does a Shopify agency cost for a small store?", f"When checked on {CHECKED}, published figures in this guide ranged from Moses Mastery builds at $500 to $1,500 and growth plans from $2,000 per month, to Blackbelt Commerce store packages from $5,000, Solo Media Group at $100 to $149 per hour on Clutch, craftberry CRO at about $3,500 per month as reported by a third party, and OuterBox clients reporting $2,250 per month and up. Confirm current pricing directly."),
 ("Should a small Shopify store hire an agency or a freelancer?", "Hire an agency or founder led studio when you need design, CRO, SEO and ads decisions joined up, with a clear process and accountability. Hire a freelancer for one narrow task with a tight brief. Either way ask for named proof, fixed scope and a stop point."),
 ("Can a Shopify agency guarantee sales or rankings?", "No honest agency can guarantee sales or Google rankings. An agency can commit to scope, deliverables, communication and a testing process. Be careful with any agency that promises a number one ranking or a fixed revenue lift before seeing your store, traffic and margins."),
 ("When is a CRO retainer worth it under $2M?", "When traffic and order volume are high enough to learn from changes, margin can fund the fee, and obvious problems are already fixed. If traffic is low, start with an audit and high confidence fixes first."),
 ("Why is Moses Mastery included if it is newer?", "Because this guide is published by Moses Mastery and we serve stores under $2M with published pricing. We disclosed that at the top, did not rank ourselves number one overall, and stated where competitors publish stronger proof. Judge us on scope, portfolio fit and the free scan, not a self awarded badge."),
]

def body(p="../"):
    s = lambda path, t: f'<a href="{p}{path}">{t}</a>'
    toc = '<nav class="lst-toc" aria-label="On this page"><p>On this page</p><ul><li><a href="#short-answer">Short answer</a></li><li><a href="#how-we-checked">How we checked</a></li><li><a href="#comparison">Comparison table</a></li><li><a href="#agencies">The agencies</a></li><li><a href="#how-to-choose">How to choose</a></li><li><a href="#faq">FAQ</a></li></ul></nav>'
    disc = f'<p class="lst-disc"><strong>Disclosure:</strong> Moses Mastery is included in this list. I wrote this guide, so read my entry with that in mind. I have not ranked myself number one overall, and I have included stronger proof where competitors have it. Pricing and proof below are as published by each agency or directory (or reported by a named third party) on the checked date, not audited by us. Checked {CHECKED}.</p>'
    h = disc + toc
    h += f'<h2 id="short-answer">Which Shopify agency is best for a store under $2M?</h2><p><strong>Short answer:</strong> if your Shopify store is doing under $2M a year, the best agency is usually not the biggest one. It is the one whose minimums, process and proof match your stage. For a founder led build, redesign, CRO fix or TikTok Shop setup at a fixed quote, Moses Mastery is built for this stage, with store builds listed at $500 to $1,500 and growth support from $2,000 per month. For deeper proof and larger budgets, Blackbelt Commerce and Solo Media Group publish stronger review records, and their pricing reflects that. For CRO testing at scale, Blend Commerce and craftberry are strong. For SEO at scale, Coalition Technologies and OuterBox publish far larger libraries. Use the table first, then the notes. An agency that is excellent for a $10M store can be the wrong buy for a $400k store if the retainer eats your margin. If you want a quick view of your own store first, {s("audit.html", "run the free Moses Mastery store scan")}.</p>'
    h += f'<h2 id="how-we-checked">How we checked</h2><p>We compared each agency on five things: (1) published pricing and minimums, (2) inspectable proof such as named case studies and review counts, (3) fit for smaller stores, meaning traffic minimums, project floors and retainer size, (4) services in one place or a clear specialist focus, and (5) transparency about method and limits.</p><p>This list is not a guarantee of sales, rankings or ROAS from any agency, including us. Competitor figures are self reported or taken from directories, and we have not audited them. We could not open every agency\u2019s own pages directly, so where a figure comes from a third party we say so. Shopify changes its partner tiers on 1 January 2027 to Silver, Gold, Platinum and Diamond ({SRC["shop_tiers"]}), so tier labels here reflect what was published when we checked. We did not assess enterprise Shopify Plus specialists, because their typical projects sit above this guide\u2019s budget range. That is about fit, not quality.</p><p>Our bias, plainly: Moses Mastery is our agency. We included it because it serves this stage and publishes pricing. We did not give it the strongest proof score, because competitors publish more reviews and named case studies with metrics today.</p>'
    h += f'<h2 id="comparison">Comparison table: agencies for stores under $2M</h2><p>Scroll sideways on a wide screen, or read each agency as a card on a phone.</p>' + table() + '<p class="lst-note">Pricing changes. Confirm current pricing, scope, timeline and who does the work directly with each agency before you sign.</p>'
    h += '<h2 id="agencies">The agencies, fairly</h2>'
    h += f'<h3>1. Moses Mastery</h3><p>Best founder led option for smaller stores that need a fixed quote. This is us, so weigh it accordingly. Moses Mastery is a Shopify growth studio founded by Moses Daniel in March 2024, serving brands worldwide, including the USA, UK, Canada, Germany, Australia and beyond. Services: {s("services/shopify-store-design/", "Shopify store design")} and development, {s("services/shopify-conversion-rate-optimization/", "Shopify CRO audit")} work, {s("services/shopify-seo/", "Shopify SEO services")} with Google Merchant Center, Meta, Google and TikTok Ads, {s("services/tiktok-shop-setup-and-management/", "TikTok Shop setup")}, brand design, Etsy SEO and AI automation.</p><p>Fits under $2M: published builds at $500, $950 and $1,500 and growth plans from $2,000 per month, all with a fixed written quote ({s("pricing/", "Shopify agency pricing")}). Niches we work in include {s("services/shopify-designer-for-apparel-brands/", "apparel")}, {s("services/shopify-designer-for-jewelry-stores/", "jewelry")}, {s("services/shopify-expert-for-wellness-and-skincare-brands/", "supplements, wellness and skincare")} and {s("services/shopify-expert-for-food-and-pet-brands/", "food and pet brands")}.</p><p><strong>Honest limit:</strong> we are newer than every other agency here, and our named case study and review library is still being built. We will not invent results. If you need hundreds of reviews or a decade of partner history, Blackbelt Commerce or Swanky publish stronger records today. <strong>Best for:</strong> a build, redesign, product page CRO fix, Merchant Center cleanup, or Shopify plus TikTok Shop setup with the founder on the work. <strong>Not best for:</strong> enterprise Plus migrations or procurement rules that require long partner tier history. Start with the {s("audit.html", "Free Shopify store scan")} or see {s("services/", "Moses Mastery services")}.</p>'
    h += f'<h3>2. Blackbelt Commerce</h3><p>Best fixed price track record. Partner since 2012, with a fixed price approach and published package prices on its site (store packages from $5,000, migration from $7,500). The {SRC["bb_dir"]} lists 5.0 from 177 reviews. Trade off: the build floor is higher than ours, so it suits stores with a larger project budget.</p>'
    h += f'<h3>3. Solo Media Group</h3><p>Best for Shopify and Plus development with a visible rate card on Clutch. {SRC["solo"]} shows a $1,000 minimum, $100 to $149 per hour and 48 reviews at 4.9. Reviewers describe typical projects of $5,000 to $20,000. Trade off: that project size can be heavy for a store still under $1M.</p>'
    h += f'<h3>4. craftberry</h3><p>Best known for a structured CRO testing programme. Reported pricing is about $3,500 per month for research and three to five A/B tests, with development extra. The reported typical client is larger than $2M, and testing needs enough orders to learn from, so very small stores should fix obvious leaks first.</p>'
    h += f'<h3>5. Blend Commerce</h3><p>Best for CRO case study depth in the UK. Blend publishes many detailed case studies, including a six month programme for Jackson\u2019s that reports +108% revenue and +88% conversion rate (self reported). Pricing is quote only, and a third party reports high traffic minimums, which may exclude smaller stores.</p>'
    h += f'<h3>6. Electric Eye</h3><p>Best for design led optimization. Its {SRC["ee"]} profile shows a Plus tier partner since 2017 with 5.0 from 58 reviews and services starting from $5,000. Confirm retainer terms directly before assuming it fits a smaller budget.</p>'
    h += f'<h3>7. Coalition Technologies</h3><p>Best for Shopify SEO at scale. It claims a very large case study library and lists a $1,000 minimum project and $50 to $99 per hour on Clutch. Ask who runs a smaller account and what is realistic in 90 days. No agency can guarantee rankings.</p>'
    h += f'<h3>8. OuterBox</h3><p>Best for published SEO packages for larger catalogues. Clutch shows 85 verified reviews at 5.0, with reviewers reporting spend from $2,250 per month. It is an SEO and PPC specialist, less of a founder led all in one.</p>'
    h += f'<h3>9. Charle</h3><p>Best search and GEO specialist to watch, based in London. Founded in 2018, with 3 Clutch reviews at 4.8 and no published pricing when checked. Ask for pricing, minimums and examples at your revenue.</p>'
    h += f'<h3>10. Swanky</h3><p>Best for Shopify Plus and subscription experience. Its {SRC["swanky"]} reports 17 winning tests and 213% ROI in year one for a US B2B stationery brand, self reported. Pricing is not published, and it may be more agency than a smaller non Plus store needs.</p>'
    h += '<h2 id="how-to-choose">How to choose under $2M</h2><ul>'
    h += f'<li><strong>Build or redesign:</strong> compare a fixed quote from Moses Mastery ($500 to $1,500) with Blackbelt Commerce (from $5,000). Pay more when proof, complexity or timeline risk justifies it. See {s("blog/shopify-store-design-cost/", "what Shopify store design costs")}.</li>'
    h += f'<li><strong>Traffic but no sales:</strong> start with a CRO audit before a retainer. Fix product page clarity, shipping surprises, review placement, guarantees, bundles and checkout trust. Then consider craftberry or Blend when traffic supports testing. See the {s("blog/shopify-conversion-rate-optimization-checklist/", "CRO checklist")} and {s("audit.html", "free Shopify store scan")}.</li>'
    h += f'<li><strong>Google visibility:</strong> compare Coalition Technologies or OuterBox for SEO at scale with Shopify SEO plus Merchant Center in one place. Ask which pages come first, how qualified traffic and sales are measured, and what they will not promise. See {s("blog/google-merchant-center-suspended/", "Merchant Center disapprovals")}.</li>'
    h += f'<li><strong>TikTok Shop:</strong> few agencies in this list lead with Shopify plus TikTok Shop for smaller brands. It is a Moses Mastery focus alongside {s("blog/tiktok-ads-for-shopify/", "TikTok Ads")}. Ask any agency for setup, product feed, affiliate and content workflow examples at your stage.</li></ul>'
    h += '<p><strong>Questions to ask every agency:</strong> What is the fixed price or minimum, and what is excluded? Who does the work, by name? Is there a named case study near my revenue and niche? What is realistic in 30, 60 and 90 days, without guarantees? What do you need from me each week? How do we stop, pause or hand over? Which reviews can I verify on Clutch, Google or Shopify?</p>'
    h += '<h2 id="faq">FAQ</h2>' + "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in FAQS)
    h += f'<h2>Final word from Moses Daniel</h2><p>I started Moses Mastery in March 2024 to help smaller Shopify brands get agency level thinking without enterprise minimums. We are still building the review and case study library older agencies already have, and I would rather say that plainly than fake it. If you want a second opinion before you hire anyone, {s("audit.html", "run the free Moses Mastery store scan")} and bring the result to whichever agency you shortlist, including us. See {s("services/", "Moses Mastery services")} or the {s("pricing/", "Shopify agency pricing")}.</p>'
    return h
