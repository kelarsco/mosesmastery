"""Long-form money page content (overrides for the matching entries in services.py).
Rules: no invented results, clients, testimonials or guarantees. Project roles are copied exactly from projects.html.
Sources are primary documentation (Shopify Help Center, Google Merchant Center Help, TikTok)."""

try:
    from offer import AUDIT_LINE, CREDIT, LAUNCH, PRICE
except ImportError:
    from tools.offer import AUDIT_LINE, CREDIT, LAUNCH, PRICE

def _tbl(rows, head):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"

def _stack(rows, head):
    """Table that turns into labelled cards on phones (see table.stack in css/blog.css)."""
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f'<td data-label="{l}">{c}</td>' for l, c in zip(head, r)) + "</tr>" for r in rows)
    return f'<table class="stack"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

def _proj(items):
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer"><strong>{n}</strong></a>: {r}</li>' for n, u, r in items)
    return f"<ul>{li}</ul>"

PROJ = {
 "kayali": ("Kayali", "https://kayali.com/", "Store design and conversion optimization."),
 "craft": ("Craft a Brew", "https://craftabrew.com/", "Store design and development."),
 "aunt": ("Aunt Mar&rsquo;s", "https://www.auntmars.com/", "Store design and growth optimization."),
 "fody": ("Fody Foods", "https://www.fodyfoods.com/", "Store design and development."),
 "brars": ("Brar&rsquo;s Indian Foods", "https://www.brars.com/", "Store design and development for an Indian food brand covering restaurants, sweets and premium catering."),
}
CASE = '<p>We also published a <a href="../../case-studies/australian-store-redesign/">case study of the SJK Country Clothing Co redesign</a>, an Australian Shopify store, with the problem and the changes we made. It does not include sales figures, because we do not publish numbers we cannot show. More stores are on the <a href="../../projects.html">projects page</a>.</p>'
NEEDS_NOTE = "<p>We reply to every quote request with a written scope, so you know exactly what is and is not included before you pay anything.</p>"

MONEY = {}

# ---------------------------------------------------------------- CRO
MONEY["shopify-conversion-rate-optimization"] = {
"lead": AUDIT_LINE + " Moses Mastery's Shopify CRO audit finds where your visitors drop off and ranks the fixes by impact: product page, cart, checkout, speed and trust. It is founder led by Moses Daniel and open to ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. Honest expectations, with no guaranteed sales increase.",
"sections": [
("What is a Shopify CRO audit?", """<p>A Shopify CRO audit is a review of your store that finds where shoppers leave before buying and ranks the fixes by likely impact. It looks at the places shoppers actually meet: homepage, navigation, collection and product pages, cart, checkout, mobile speed and trust signals such as reviews, policies and contact details.</p>
<p>The <a href="../../audit.html">free store scan</a> checks what can be measured from outside in seconds. A personal audit adds what a scan cannot judge: your offer, design, checkout choices and what your own analytics say about where people leave.</p>"""),
("Who this is for, and who it is not for", """<p><strong>This is for you if</strong> your store already gets steady traffic but too few orders, you are paying for ads that bring visitors who do not buy, or you have redesigned before and the numbers did not move. It is also for stores that are about to spend more on traffic and want the leaks fixed first.</p>
<p><strong>This is not for you if</strong> your store gets almost no visitors yet. With very little traffic there is nothing meaningful to analyse, and the better first step is getting the store, products and trust basics right (see <a href="../shopify-store-design/">Shopify store design</a>) and then finding traffic. It is also not for anyone looking for a guaranteed sales increase. Nobody can honestly promise one.</p>"""),
("What we check in a Shopify CRO audit", "<p>We follow the same path a shopper takes, on a phone first, and ask one main question at each step.</p>" + _stack([
 ["Homepage", "Can a new visitor tell what you sell, who it is for and where to go next?", "A slogan instead of an offer, or a slider that hides the best sellers."],
 ["Navigation and search", "Can shoppers find a product in a few taps, even with a typo?", "Menus built around your stock list, and searches that return nothing."],
 ["Collection pages", "Is it easy to compare and narrow down products?", "No useful filters, or product cards that hide price and options."],
 ["Product pages", "Does the page answer size, delivery, returns and quality before the shopper has to ask?", "The buy button sits below long copy, and delivery terms sit in the footer."],
 ["Cart", "Is the full cost clear, and is the next step obvious?", "Pop ups over the checkout button, or shipping costs that appear late."],
 ["Checkout", "Can someone pay quickly with the method they expect?", "Missing wallets, too many fields, or discount codes that fail on phones."],
 ["Mobile speed", "Do the homepage, a collection and a product page each load fast on a phone?", "Oversized images and scripts left behind by unused apps."],
 ["Trust", "Would a careful stranger feel safe ordering?", "No contact details, vague policies, or reviews that cannot be verified."],
 ["Tracking", "Is every order recorded once, with the right value?", "Duplicate or missing purchase events, so decisions rest on wrong numbers."],
], ["Area", "The question we ask", "A common problem"])),
("What you get", _tbl([
 ["Funnel analysis", "Sessions, product views, add to cart, checkout and purchase, so the biggest drop is visible."],
 ["Store audit", "Homepage, navigation, collection, product, cart and checkout, plus mobile speed and trust signals."],
 ["Ranked fix list", "Plain language findings, highest impact first, so you know what to do before buying more traffic."],
 ["Implementation (optional)", "We make the changes ourselves, or you hand the list to your own developer."],
 ["Measurement plan", "Each change is checked against your numbers, so you learn what worked."],
], ["Deliverable", "What it means"])),
("How it works", """<ol><li><strong>Free scan and brief.</strong> You send your store link and goals. We run the scan and read your store like a customer.</li>
<li><strong>Access.</strong> You invite us as a Shopify collaborator. We never ask for your password.</li>
<li><strong>Analysis.</strong> We review your funnel, your analytics setup and each step from landing page to checkout.</li>
<li><strong>Findings.</strong> You receive the ranked list with the reasoning behind each item.</li>
<li><strong>Fixes.</strong> If you want us to implement, they are quoted as a fixed price. We change one thing at a time where we can, so results can be traced.</li>
<li><strong>Review.</strong> We report real numbers from Shopify and your analytics, including changes that did nothing.</li></ol>"""),
("How to do a Shopify CRO audit yourself", """<p>You can run a useful first pass on your own store before paying anyone. Set aside a quiet afternoon.</p>
<ol><li><strong>Write down your starting numbers.</strong> Conversion rate, average order value and orders for the last full month, split by phone and desktop.</li>
<li><strong>Find the biggest drop.</strong> Shopify's <a href="https://help.shopify.com/en/manual/reports-and-analytics/shopify-reports/report-types/default-reports/behaviour-reports" target="_blank" rel="noopener noreferrer">behavior reports</a> show sessions, sessions with cart additions, sessions that reached checkout and sessions that completed checkout. The step that loses the most people is where you look first.</li>
<li><strong>Buy from yourself on a phone.</strong> Start from an ad or a search result, not from your admin. Note every moment you wait, hesitate or have to guess.</li>
<li><strong>Read your store search terms.</strong> Searches that return no results show you what shoppers wanted and could not find.</li>
<li><strong>Run the <a href="../../audit.html">free store scan</a>.</strong> It catches speed, mobile, trust and tracking gaps that are easy to miss by eye.</li>
<li><strong>Rank what you found.</strong> Put broken things first, then the problems most shoppers meet, then the rest.</li></ol>
<p>Our <a href="../../blog/shopify-store-audit-checklist/">store audit checklist</a> covers each area in more detail, and the <a href="../../blog/shopify-conversion-rate-optimization-checklist/">12 fixes guide</a> shows what to change. An outside CRO audit helps most when you have done this and still cannot see why people leave.</p>"""),
("What a finding looks like", """<p>A finding should be specific enough to act on the same day. This is an illustration, not a client result:</p>
<ul><li><strong>Where:</strong> product page, on phones.</li>
<li><strong>Problem:</strong> delivery cost and time appear only at checkout.</li>
<li><strong>Evidence:</strong> many carts are started, few reach checkout, and customers keep emailing to ask about delivery.</li>
<li><strong>Fix:</strong> show the delivery cost and an estimated date under the buy button and again in the cart.</li>
<li><strong>How we check it:</strong> compare the share of carts that reach checkout before and after the change.</li></ul>"""),
("Timeline", "<p>The timeline is written into your scope and depends on the size of the store and how soon we get access. As a guide, an audit takes less time than a rebuild, and implementation depends on how many fixes you approve. We confirm dates in writing before work starts, and we do not promise a result date for sales, because sales depend on traffic, product and price as well as the store.</p>"),
("What we need from you", "<ul><li>Your store link and a clear goal, such as checkout rate, average order value or paid traffic that converts.</li><li>Shopify collaborator access, and read access to your analytics if you have it.</li><li>The offers, shipping rules and returns policy you actually run, so we do not recommend something you cannot honour.</li><li>A decision maker who can approve changes.</li></ul>"),
("What is not included", "<ul><li>Ad spend, apps, theme licences and your Shopify plan, which you pay directly.</li><li>New photography, product copy or brand design, unless added to the scope.</li><li>Guaranteed sales, conversion rates or rankings.</li><li>Legal or tax advice for your markets.</li></ul>"),
("Price and what affects it", "<p><strong>" + AUDIT_LINE + "</strong> You get a fixed quote in writing before you pay. The size of your store, the number of templates and the apps involved change the quote.</p><p>" + CREDIT + "</p><p>Fixes are optional and quoted separately. Ongoing conversion work is part of our monthly growth plans from $2,000 per month, with ad spend paid directly to the platforms. See <a href=\"../../pricing/\">pricing</a> for how packages work, or <a href=\"../../audit.html\">start with the free scan</a>.</p>"),
("Free scan, CRO audit or monthly CRO: which one do you need?", _stack([
 ["Free store scan", "You want a quick look today, or your store is new.", "Completely free, with no signup. A score and a ranked list, based only on your public pages. <a href=\"../../audit.html\">Run the scan</a>."],
 ["One off CRO audit", "You have steady traffic but too few orders, and want to know why before you spend more.", "A personal review that uses your analytics, with a ranked fix list. " + PRICE[0].upper() + PRICE[1:] + "." + LAUNCH],
 ["Monthly CRO", "You have enough traffic to test changes and want someone to keep improving the store.", "Ongoing conversion work inside a growth plan from $2,000 per month."],
], ["Option", "Best when", "What you get"]) + "<p>Comparing quotes? Our guide to <a href=\"../../blog/shopify-cro-audit-cost/\">what a Shopify CRO audit costs</a> lists prices that other agencies publish and the questions to ask before you pay.</p>"),
("How we decide what to fix first", """<p>Every audit produces more ideas than a store can act on at once, so we rank them. Three questions decide the order. How many shoppers does this step affect? How much evidence is there that it is a problem, from your analytics, session behaviour or plain usability? And how hard is it to fix and to undo?</p>
<p>A confusing mobile product page that every paid visitor sees comes before a rarely visited page. A missing delivery estimate that causes questions in your inbox comes before a colour change. Where the evidence is thin, we test one change at a time, so the result can be read. Where something is simply broken, such as a checkout error, we fix it first and do not wait for a test.</p>"""),
("Common mistakes we look for", """<ul><li><strong>Changing many things at once.</strong> If the theme, the offer and the checkout all change in one week, nobody can tell which change helped or hurt.</li>
<li><strong>Buying traffic before fixing the page.</strong> Ads send people to the same product page. A confusing page wastes every click.</li>
<li><strong>Slow mobile pages.</strong> Heavy images, too many apps and autoplay media slow phones, where most shoppers arrive. Our <a href="../../blog/shopify-mobile-optimization/">mobile optimization guide</a> covers the usual causes.</li>
<li><strong>Hidden costs at checkout.</strong> If shipping or taxes only appear in the last step, people leave. State delivery costs and times earlier.</li>
<li><strong>Weak trust signals.</strong> Missing returns information, no contact details or unverifiable reviews make careful shoppers hesitate.</li>
<li><strong>Reading averages only.</strong> A healthy overall rate can hide a very weak mobile or paid traffic segment.</li></ul>"""),
("Who does your CRO audit?", """<p>Moses Daniel, the founder of Moses Mastery, leads strategy and stays hands on in every project, so you deal directly with the Shopify CRO expert responsible for your store. Because the agency also designs and builds Shopify stores, a finding can go straight into a fix without a second supplier. Read more <a href="../../about.html">about Moses</a> and <a href="../../approach.html">how we work</a>.</p>"""),
("Relevant project examples", "<p>Exact roles, nothing added:</p>" + _proj([PROJ["kayali"], PROJ["aunt"]]) + CASE),
],
"faqs": [
("What is a Shopify CRO audit?", "A Shopify CRO audit is a review that finds where visitors leave your store before buying and ranks the fixes by likely impact. It covers product pages, cart, checkout, mobile speed and trust signals."),
("How much does a CRO audit cost?", AUDIT_LINE + " You get a fixed quote before you pay, because store size changes the work. Fixes are quoted separately. " + CREDIT),
("Will a CRO audit increase my sales?", "It shows where the problems are and what to fix first. We cannot guarantee a sales increase, because results also depend on traffic, product, price and competition. We report real numbers, including changes that did nothing."),
("How is this different from the free scan?", "The free scan checks what can be measured from outside in seconds. A personal audit adds judgment on your offer, design and checkout, and uses your own analytics to see where people actually leave."),
("Do I need a lot of traffic first?", "You need enough visitors for the patterns to mean something. With very little traffic, the better first step is the store basics and finding traffic, then optimizing."),
("Do you implement the fixes or just send a report?", "Either. We can implement the fixes as a fixed quote, or you can give the ranked list to your own developer."),
("What access do you need to my store?", "A Shopify collaborator request, and read access to your analytics if you have it. We never need your password."),
("Can I do a CRO audit myself?", "Yes. Start with your Shopify funnel report, place a test order on your phone, read your store search terms and run a free scan. An outside audit helps when you still cannot see why people leave, or want a second opinion before spending more on traffic."),
("How often should a store be audited?", "A full audit once or twice a year is enough for most stores, with a lighter check after a new theme, a new app or a tracking change."),
("How long does it take?", "It depends on store size and how fast we get access. We confirm the timeline in writing before work starts."),
],
"related": ["shopify-conversion-rate-optimization-checklist", "shopify-cro-audit-cost", "shopify-store-audit-checklist"],
}

# ---------------------------------------------------------------- Merchant Center
MONEY["google-merchant-center-optimization"] = {
"lead": "Moses Mastery sets up and fixes Google Merchant Center for Shopify stores: product data, policies, shipping and disapproval or suspension reviews. It is founder led by Moses Daniel, quoted as a fixed price, scoped in a few days to a few weeks depending on the problem, and open to ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. We cannot control Google's decisions, so there is no guaranteed approval.",
"sections": [
("Who this is for, and who it is not for", """<p><strong>This is for you if</strong> you want your products to appear in Google Shopping and free listings, your Merchant Center account is new and you want it set up correctly, or your products are disapproved or your account is suspended and you need the cause found and fixed.</p>
<p><strong>This is not for you if</strong> your store does not yet show basic business information such as contact details, shipping and returns policies, or if the store sells products that Google does not allow. Fixing the feed will not fix a store that breaks Google's rules. It is also not for anyone who wants us to open extra accounts to get around a suspension. Google treats that as circumvention, and we will not do it.</p>"""),
("What is Google Merchant Center?", """<p>Google Merchant Center is where you upload your product data so Google can show your products on Google Shopping and other Google surfaces. On Shopify, the usual route is the Google &amp; YouTube sales channel, which syncs your catalogue. The data and the store behind it are both checked against Google's rules.</p>"""),
("What you get", _tbl([
 ["Account and feed setup", "Merchant Center connected to Shopify, products syncing, attributes checked."],
 ["Product data review", "Titles, descriptions, images, identifiers, availability and price checked against your product pages."],
 ["Policy and trust review", "Contact information, shipping and return policies and business details checked against Google's requirements."],
 ["Issue fixes", "Disapprovals and warnings explained and fixed one by one."],
 ["Review request support", "If the account is suspended, we prepare the fixes and then request the review."],
], ["Deliverable", "What it means"])),
("How it works", """<ol><li><strong>Diagnosis.</strong> We read the issue messages in Merchant Center and compare them with your live store.</li>
<li><strong>Access.</strong> You add us to the account and invite us as a Shopify collaborator. No passwords are shared.</li>
<li><strong>Fix list.</strong> Each problem is written down with the reason and the change.</li>
<li><strong>Changes.</strong> We fix the feed settings and the store content, for example policies, contact details and product data.</li>
<li><strong>Review.</strong> Where a review is available, we request it after the fixes are in place.</li>
<li><strong>Monitoring.</strong> We check the diagnostics again so new issues are caught early.</li></ol>"""),
("Timeline", "<p>Setup for a store that is already in order is usually quick. A suspension is slower, because the fixes must be complete before a review is requested and Google decides when to respond. Google's own pages note that after some suspensions a review can only be requested after a waiting period, so we do not promise a date. The timeline is confirmed in your written scope.</p>"),
("What we need from you", "<ul><li>Merchant Center access and Shopify collaborator access.</li><li>Your real business details: legal or trading name, address, phone number and email.</li><li>Your actual shipping and returns terms, so the store and the feed say the same thing.</li><li>Any emails Google sent about the issue.</li></ul>"),
("What is not included", "<ul><li>Guaranteed approval, reinstatement or ranking. Google decides.</li><li>Ad spend and Google Ads management, unless added to the scope.</li><li>Opening new accounts to bypass a suspension.</li><li>Legal advice on product regulations in your market.</li></ul>"),
("Price and what affects it", "<p>Merchant Center work is quoted as a fixed price. The size of the catalogue, the number of issues and whether the account is suspended affect the quote. Ongoing feed and shopping ad work can sit inside a monthly <a href=\"../../pricing/\">growth plan</a>. You can also <a href=\"../../audit.html\">start with the free scan</a>, which checks some of the basic trust signals Google looks for.</p>"),
("What clean product data looks like", """<p>Google's product data rules are long, but the habits behind a healthy feed are simple. Titles say what the product is, with the brand, type and key attribute such as size or colour. Images are clear, show the actual product and avoid promotional text and watermarks. Prices, currency and availability match what a shopper sees on the page. Identifiers such as GTIN and brand are filled in where they exist. Shipping and tax settings reflect what you really charge.</p>
<p>On Shopify, most of this comes from your product pages, so improving the store improves the feed. We fix the source, not only the symptom, so the next sync does not bring the same problem back.</p>"""),
("Common mistakes that cause problems", """<ul><li><strong>Missing or unclear policies.</strong> Google's help pages list a missing or unclear return and refund policy and missing shipping information among the reasons for disapprovals. If you do not accept returns, the store has to say so clearly.</li>
<li><strong>Thin contact information.</strong> Google's documentation lists missing contact details, such as a verified phone number, physical address or email address, as a typical cause of "Misrepresentation" and "Website needs improvement" problems.</li>
<li><strong>Feed and page disagree.</strong> Price, availability and shipping in the feed must match the product page. Google's help describes wrong shipping information as a reason for suspension.</li>
<li><strong>Trying to bypass a suspension.</strong> Opening a second account after a suspension can be treated as circumventing the policy, which makes things worse.</li>
<li><strong>Requesting a review too early.</strong> A review request before the issues are fixed usually just repeats the same decision.</li></ul>
<p>Read the sources yourself: <a href="https://support.google.com/merchants/answer/6150127" target="_blank" rel="noopener noreferrer">Google's Merchant Center misrepresentation policy</a> and <a href="https://support.google.com/merchants/answer/13693195" target="_blank" rel="noopener noreferrer">how to fix policy warnings and issues</a>.</p>"""),
("Relevant project examples", "<p>We have not published a Merchant Center case study yet, and we would rather say so than invent one. Our published store work, with exact roles, is here:</p>" + _proj([PROJ["fody"], PROJ["craft"]]) + '<p>See the full <a href="../../projects.html">projects page</a>.</p>'),
],
"faqs": [
("Why was my Google Merchant Center account suspended?", "Google usually names a policy area in its emails, often Misrepresentation or Website needs improvement. Its help pages list missing contact information, unclear shipping and return policies and mismatched product data among the causes. We read the exact messages and compare them with your live store."),
("Can you guarantee my account will be reinstated?", "No. Google makes the decision. We fix every issue we can find and request the review properly, but nobody can guarantee the outcome."),
("How long does a suspension review take?", "It depends on Google. Some suspensions have a waiting period before a review can be requested, so we do not promise a date."),
("Should I open a new account if mine is suspended?", "No. Opening another account to get around a suspension can be treated as circumvention and can make the situation worse."),
("Do I need Google Ads to use Merchant Center?", "No. Merchant Center lets your products appear in free listings as well as in paid shopping ads. Paid ads are a separate decision and budget."),
("What do you need from me?", "Merchant Center and Shopify collaborator access, your real business details, your true shipping and returns terms, and any emails from Google. We never need your password."),
("Do you set up new accounts as well as fix broken ones?", "Yes. A correct setup is cheaper than fixing a suspension later."),
],
"related": ["google-merchant-center-suspended", "meta-ads-for-shopify-stores", "shopify-seo-guide"],
}

# ---------------------------------------------------------------- TikTok Shop
MONEY["tiktok-shop-setup-and-management"] = {
"lead": "Moses Mastery sets up and manages TikTok Shop for Shopify brands: seller account, Shopify connection, product listings, creative direction and TikTok ads. It is founder led by Moses Daniel, quoted as a fixed price, and available to ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. TikTok Shop is not open in every country, so we check eligibility first, and we do not guarantee sales.",
"sections": [
("Who this is for, and who it is not for", """<p><strong>This is for you if</strong> you sell physical products through Shopify, your country and category are supported by TikTok Shop, and you can produce or commission short product videos. It also suits brands that already run TikTok ads and want a native checkout channel.</p>
<p><strong>This is not for you if</strong> TikTok Shop is not available where your business is based, or if your category is restricted by TikTok. It is also not a good fit if you cannot ship reliably or cannot handle customer messages, because TikTok judges sellers on service. And it is not for anyone who wants a promise of sales.</p>"""),
("What is TikTok Shop?", """<p>TikTok Shop is TikTok's built-in shopping feature. Sellers list products that people can buy inside the app through videos, live streams and the shop tab. Shopify's own help pages describe how the TikTok sales channel connects your store: <a href="https://help.shopify.com/en/manual/online-sales-channels/social-commerce/tiktok/setup" target="_blank" rel="noopener noreferrer">Shopify's TikTok Shop setup guide</a> explains that you install the sales channel from the Shopify App Store, connect TikTok Shop and sync your catalogue, inventory, fulfillment and orders. Shopify also states that TikTok Shop is operated and supported directly by TikTok.</p>"""),
("What you get", _tbl([
 ["Eligibility check", "Your country, product categories and TikTok's current seller requirements, before any work starts."],
 ["Seller account and Shopify connection", "Seller Center registration support and the TikTok sales channel connected to your store."],
 ["Product listings", "Titles, images, categories, variants and attributes prepared for TikTok's approval process."],
 ["Creative direction", "Briefs for short product videos and live shopping, plus advice on affiliate and creator offers."],
 ["TikTok ads", "Campaigns that send people to your Shop or your store, with tracking checked before spend."],
 ["Ongoing management", "Listing updates, promotions, issue checks and reporting on real numbers."],
], ["Deliverable", "What it means"])),
("How it works", """<ol><li><strong>Eligibility.</strong> We confirm your market, category and the documents TikTok asks for.</li>
<li><strong>Account and connection.</strong> We help you register in Seller Center, verify the business, install the TikTok sales channel and select your regions.</li>
<li><strong>Catalogue.</strong> We prepare products and fix any that TikTok disapproves. Shopify notes that TikTok manages the sync process, and disapproved products need to be corrected and re-checked.</li>
<li><strong>Content plan.</strong> We agree what videos to make, who makes them and how products are shown.</li>
<li><strong>Launch and ads.</strong> We open the shop, then add paid campaigns once tracking and listings are working.</li>
<li><strong>Review.</strong> We report real figures from TikTok and Shopify and adjust.</li></ol>"""),
("Timeline", "<p>Registration and verification depend on TikTok, so we cannot fix those dates. Our own part, the connection, listings and creative plan, is scoped in writing before you pay. A small catalogue is quicker than a large one, and ready photos and product facts speed everything up.</p>"),
("What we need from you", "<ul><li>Business documents TikTok requests for your country.</li><li>Shopify collaborator access. We never ask for passwords.</li><li>Product facts, clear photos and your shipping and returns terms.</li><li>A way to produce video, whether your own, a creator or a studio.</li><li>Stock and fulfilment that can handle orders on time.</li></ul>"),
("What is not included", "<ul><li>Guaranteed sales, views, followers or approval by TikTok.</li><li>Ad spend, creator fees, samples and shipping costs, which you pay directly.</li><li>Video production, unless it is added to the scope.</li><li>TikTok's fees and commissions, which TikTok sets and can change.</li></ul>"),
("Price and what affects it", "<p>TikTok Shop work is quoted to your store, catalogue size and goals, and ongoing management and ads can sit inside a monthly <a href=\"../../pricing/\">growth plan</a> from $2,000 per month, with ad spend paid directly to TikTok. Send your link through the <a href=\"../../contact.html\">contact page</a> or <a href=\"../../audit.html\">run the free scan</a> first, since a clear, fast store also helps visitors who land on your site from TikTok.</p>"),
("Is your product a good fit for TikTok Shop?", """<p>Not every product suits the channel. The ones that tend to fit can be shown in a few seconds of video, have a clear reason to buy and leave enough margin to cover TikTok's commission, creator samples and free shipping offers if you use them. Products that need long explanations, are hard to ship or fall under restricted categories are harder.</p>
<p>Before you commit, we look at your margins, your delivery times and who will make the content. If the numbers do not work, we will say so. It is better to learn that before paying for set up than after.</p>"""),
("Common mistakes", """<ul><li><strong>Starting without checking availability.</strong> TikTok decides which countries and sellers can use TikTok Shop, and the rules change. Check first.</li>
<li><strong>Syncing the catalogue and waiting.</strong> Synced products can still be disapproved or fail to map. Someone has to look at the product status in TikTok and fix the cause. Shopify's help pages say that if products remain disapproved after changes, you contact TikTok support.</li>
<li><strong>Treating it like a store page.</strong> On TikTok, products are discovered in videos. A listing without content rarely gets seen.</li>
<li><strong>Ignoring fulfilment.</strong> Late shipping and slow replies hurt a seller's standing. Do not scale ads before delivery is reliable.</li>
<li><strong>Weak tracking.</strong> Without purchase tracking set up first, ad spend cannot be judged.</li></ul>"""),
("Relevant project examples", "<p>We have not published a TikTok Shop case study yet, and we will not invent one. We run Meta, Google and TikTok ads as part of our <a href=\"../meta-ads-for-shopify/\">advertising service</a>. Our published Shopify store work, with exact roles:</p>" + _proj([PROJ["craft"], PROJ["brars"]]) + '<p>See the <a href="../../projects.html">projects page</a>, or the niche page for <a href="../shopify-expert-for-food-and-pet-brands/">food and pet brands</a>.</p>'),
],
"faqs": [
("What is TikTok Shop?", "TikTok Shop is TikTok's built-in shopping feature, where sellers list products that people can buy inside the app through videos, live streams and a shop tab."),
("Is TikTok Shop available in my country?", "Not everywhere. TikTok decides which countries and sellers can use it, and the rules change. We check the current requirements for your market before any work starts."),
("Can you guarantee sales on TikTok Shop?", "No. Sales depend on your product, price, content, reviews and competition. We set up the channel properly and report real numbers."),
("How does TikTok Shop connect to Shopify?", "You install the TikTok sales channel from the Shopify App Store, connect your TikTok Shop and sync your catalogue. Shopify describes the channel as syncing catalogue, inventory, fulfillment and orders."),
("Who supports TikTok Shop issues?", "Shopify's help pages say TikTok Shop is operated and supported directly by TikTok. We help diagnose and fix store and product issues, but TikTok decides approvals."),
("Do you manage TikTok ads too?", "Yes. TikTok ads are part of our Meta, Google and TikTok advertising service, and can send traffic to your Shop or your store."),
("What does it cost?", "It is quoted to your store and catalogue as a fixed price, and ongoing management can sit in a monthly plan from $2,000. Ad spend, creator fees and TikTok's own fees are separate."),
("What access do you need?", "A Shopify collaborator request, the business documents TikTok asks for, and your product details. We never need your password."),
],
"related": ["tiktok-ads-for-shopify", "meta-ads-for-shopify-stores", "shopify-conversion-rate-optimization-checklist"],
}

# ---------------------------------------------------------------- Store design
MONEY["shopify-store-design"] = {
"lead": "Moses Mastery designs and builds Shopify stores for brands that want to look premium and convert better. Store packages are one time projects from $500, $950 and $1,500, quoted as a fixed price before work starts, and most builds are scoped in a few weeks. It is founder led by Moses Daniel and open to ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. No guaranteed sales or rankings.",
"sections": [
("Who this is for, and who it is not for", """<p><strong>This is for you if</strong> you are launching a new Shopify store, moving from another platform, or your current store looks unfinished or untrustworthy, and you want a clean, mobile first build with a clear path to checkout.</p>
<p><strong>This is not for you if</strong> you only want a cheap template swap with no thought about products, or if you want a promise that a new design will raise sales. A design makes it easier to buy. It cannot replace a good product, a fair price and traffic. If your store is fine and the problem is where people drop off, a <a href="../shopify-conversion-rate-optimization/">CRO audit</a> is the better start.</p>"""),
("What you get", _tbl([
 ["Conversion focused design", "A layout built around how shoppers browse: homepage, collections, product pages, cart."],
 ["Mobile first build", "Designed and checked on phones first, because most visits start there."],
 ["Product and niche research", "A look at your category and competitors so the store speaks to your buyers."],
 ["Technical setup", "Payment gateway, SSL, policy pages, navigation, tracking and basic on page SEO."],
 ["Migration (if needed)", "Products, customers and orders moved from another platform, with redirects for old URLs."],
 ["Handover", "A walkthrough and notes so your team can run the store."],
], ["Deliverable", "What it means"])),
("How it works", """<ol><li><strong>Brief and scan.</strong> You send your store link or plan and your goals. We run the free scan and ask about products, audience and markets.</li>
<li><strong>Written scope.</strong> You receive a fixed quote and a list of what is and is not included.</li>
<li><strong>Design.</strong> We build the layout and the key pages, and show you progress as it develops.</li>
<li><strong>Build.</strong> Products, collections, navigation, policies, payments and shipping are set up.</li>
<li><strong>Test.</strong> We test orders, mobile layouts, speed and tracking before launch.</li>
<li><strong>Launch and handover.</strong> We publish, check redirects and tracking, and walk you through the store.</li></ol>"""),
("Packages and timeline", "<p>Store packages start at <strong>$500 (Starter)</strong>, <strong>$950 (Growth)</strong> and <strong>$1,500 (Premium)</strong>. Prices are starting points. The fixed quote depends on the number of products, pages and features. Most builds are scoped in a few weeks, and the date is confirmed in writing, since it depends on how ready your products, photos and copy are. Full details are on the <a href=\"../../pricing/\">pricing page</a>. To see what others charge, read <a href=\"../../blog/shopify-store-design-cost/\">how much Shopify website design costs</a>.</p>"),
("What we need from you", "<ul><li>Your products, prices and variants, or a spreadsheet export from your current platform.</li><li>Photos, a logo and any brand colours you want to keep.</li><li>Your shipping, returns and contact details, which are needed for policy pages.</li><li>Shopify collaborator access. We never ask for your password.</li><li>One person who can approve decisions quickly.</li></ul>"),
("What is not included", "<ul><li>Your Shopify plan, domain, paid apps and any paid theme licence.</li><li>Product photography and long copywriting, unless added to the scope.</li><li>Ad spend and ongoing marketing, which sit in separate <a href=\"../../pricing/\">growth plans</a>.</li><li>Guaranteed sales or search rankings.</li></ul>"),
("What a strong product page needs", """<p>The product page is where most stores win or lose, so it gets the most attention in a build.</p>
<ul><li><strong>A clear title, price and variant choice</strong>, so nobody wonders what they are buying or which option to pick.</li>
<li><strong>Images that show size, use and detail</strong>, not only a clean packshot.</li>
<li><strong>Delivery and returns in plain view</strong> near the add to cart button, not buried in the footer.</li>
<li><strong>Real reviews only</strong>, shown if you have them. We do not add invented reviews.</li>
<li><strong>A thumb friendly add to cart</strong> on phones, with enough space to tap without error.</li>
<li><strong>Answers to the usual questions</strong>: sizing, ingredients, materials, care or compatibility.</li></ul>
<p>We apply the same thinking to collection pages and the cart. If you want to compare approaches before deciding, read <a href="../../blog/shopify-redesign-or-optimize/">redesign or optimize first</a>.</p>"""),
("Common mistakes in store design", """<ul><li><strong>Design before structure.</strong> A beautiful homepage cannot fix confusing navigation or weak product pages. Start with how people shop.</li>
<li><strong>Too many apps.</strong> Each app can add code and slow pages. Use as few as the job needs. See our guide to <a href="../../blog/shopify-speed-optimization/">Shopify speed</a>.</li>
<li><strong>Desktop only checks.</strong> A layout that works on a laptop can break on a phone.</li>
<li><strong>Hiding trust basics.</strong> Returns, shipping and contact details belong where shoppers can find them.</li>
<li><strong>Forgetting redirects on a migration.</strong> Old URLs that lead nowhere lose visitors and search visibility.</li>
<li><strong>Skipping tracking.</strong> If purchases are not tracked at launch, you cannot learn from the first weeks.</li></ul>"""),
("Relevant project examples", "<p>Exact roles, nothing added:</p>" + _proj([PROJ["brars"], PROJ["craft"], PROJ["fody"], PROJ["kayali"]]) + CASE),
],
"faqs": [
("How much does a Shopify store design cost?", "Our store packages are one time projects from $500 (Starter), $950 (Growth) and $1,500 (Premium). The fixed quote depends on the number of products, pages and features, and you get it in writing before work starts."),
("How long does a build take?", "Most builds are scoped in a few weeks. The exact date is confirmed in writing and depends on how ready your products, photos and copy are."),
("Do you migrate my store from another platform?", "Yes. We can move products, customers and orders and set up redirects for old URLs, depending on what the old platform allows. Passwords usually cannot move, so customers set a new one."),
("Will a new design increase my sales?", "A clearer, faster store makes buying easier, but nobody can promise a sales increase. Sales also depend on traffic, product and price. We report real numbers."),
("What is not included in the price?", "Your Shopify plan, domain, paid apps or theme licence, product photography and ad spend. Anything outside the written scope is quoted before we do it."),
("Do I need to give you my password?", "No. You invite us as a Shopify collaborator, and you stay in control of your login."),
("Can you work with my brand colours and logo?", "Yes. Send your logo and colours and we design around them."),
("Do you work with stores outside the US?", "Yes. We work with ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc."),
],
"related": ["shopify-store-design-cost", "shopify-redesign-or-optimize", "shopify-store-audit-checklist"],
}

# ---------------------------------------------------------------- SEO
MONEY["shopify-seo"] = {
"lead": "Moses Mastery is a Shopify SEO agency that fixes what stops Google from reading your store, then improves the collection and product pages shoppers search for. It is founder led by Moses Daniel, quoted as a fixed price or included in monthly growth plans from $2,000, and open to ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. SEO takes months, and nobody can guarantee rankings.",
"sections": [
("Who this is for, and who it is not for", """<p><strong>This is for you if</strong> your products sell but Google sends you few visitors, your collection pages are only a grid of products, you moved to Shopify and lost search traffic, or you depend on ads and want a second source of customers.</p>
<p><strong>This is not for you if</strong> you need sales this month. SEO is too slow for that, and <a href="../meta-ads-for-shopify/">paid ads</a> are the better tool. It is also a poor first step if visitors already arrive but do not buy. Start with a <a href="../shopify-conversion-rate-optimization/">CRO audit</a> instead, because more traffic to a weak page only gives you more people leaving. And it is not for anyone who wants a promised position on Google.</p>"""),
("What does a Shopify SEO service do?", """<p>A Shopify SEO service helps the right pages of your store appear when people search for what you sell. That means three jobs: making sure Google can reach and understand your pages, matching each important page to a real search, and publishing useful content that supports those pages.</p>
<p>Shopify already covers some basics. Its <a href="https://help.shopify.com/en/manual/promoting-marketing/seo/seo-overview" target="_blank" rel="noopener noreferrer">help pages</a> say that canonical tags, the sitemap and the robots file are generated automatically, and that SSL is on by default. You should not pay anyone to "set up" those. You pay for the part Shopify cannot do: deciding what each page should rank for, and making it good enough to deserve it.</p>"""),
("What you get", _tbl([
 ["Technical review", "Indexing, canonical tags, duplicate URLs, redirects, broken links and mobile speed checked, then fixed in order of importance."],
 ["Keyword map", "The phrases your shoppers use, each matched to one page, so your own pages do not compete with each other."],
 ["Collection pages", "Titles, headings, buying advice and internal links for the categories that matter most to you."],
 ["Product pages", "Clear titles, original descriptions, image alt text and answers to the questions buyers ask."],
 ["Structured data check", "Product and breadcrumb markup tested, so price and availability are read correctly."],
 ["Content plan", "Guides that answer real shopper questions and lead readers to the right collection."],
 ["Search Console reporting", "Real clicks, impressions and queries, including pages that did not improve."],
], ["Deliverable", "What it means"])),
("How it works", """<ol><li><strong>Free scan and brief.</strong> You send your store link, your best products and the countries you sell to.</li>
<li><strong>Access.</strong> You invite us as a Shopify collaborator and add us to Search Console. We never ask for your password.</li>
<li><strong>Audit.</strong> We check how Google sees your store today, and save your current numbers so later changes can be compared.</li>
<li><strong>Plan.</strong> You get a ranked list: technical fixes first, then collections, products and content.</li>
<li><strong>Implementation.</strong> We make the approved changes in your store and add redirects whenever a URL changes.</li>
<li><strong>Review.</strong> We read the Search Console data with you and decide what to improve next.</li></ol>"""),
("How long does Shopify SEO take?", "<p>The work and the results run on different clocks. We confirm the dates for our own work in your written scope. Results usually need several months, because Google has to visit the changed pages again and compare them with everyone else's. A new store in a crowded category waits longer than an established one with a few clear problems. We do not promise a date or a position.</p>"),
("What we need from you", "<ul><li>Shopify collaborator access, and access to Google Search Console. If you do not have Search Console yet, we help you set it up.</li><li>Your priority products and collections, with the ones that earn you the best margin.</li><li>Real product facts such as materials, sizes, ingredients and care, so descriptions are accurate.</li><li>Details of any past SEO work, domain change or migration.</li><li>One person who can approve page changes.</li></ul>"),
("What is not included", "<ul class=\"no-list\"><li>Guaranteed rankings, traffic or sales.</li><li>Bought links or link packages. They can put your store at risk.</li><li>Paid SEO apps, theme licences and your Shopify plan, which you pay directly.</li><li>New photography or a full redesign, unless added to the scope.</li><li>Ad spend, which is a separate budget paid to the platforms.</li></ul>"),
("Price and what affects it", "<p>One time SEO work is quoted to your store as a fixed price. Ongoing SEO is part of our monthly growth plans, which start from $2,000 per month and also cover conversion work, content strategy, email flows and ad campaigns, with ad spend paid directly to the platforms. The number of collections and products, the languages and countries you sell in, the state of the store and the amount of new content change the quote. See <a href=\"../../pricing/\">pricing</a>, or <a href=\"../../audit.html\">start with the free scan</a>, which includes basic SEO checks.</p>"),
("Which pages we work on first", """<p>Few stores need every page optimized at once. We usually start with collections, because broad searches such as &ldquo;linen shirts for men&rdquo; suit a page with a choice of products. Next come the product pages that already get impressions in Search Console but few clicks, since Google is showing them and shoppers are passing by. Guides come last, once there is a good page for them to lead to.</p>
<p>You can see the detail behind this in our <a href="../../blog/shopify-seo-guide/">Shopify SEO guide</a> and <a href="../../blog/shopify-product-page-seo/">product page SEO checklist</a>. Selling fashion? Read <a href="../../blog/shopify-seo-for-clothing-stores/">SEO for clothing stores</a>.</p>"""),
("Does SEO help you appear in AI answers?", """<p>It is the right place to start. Google's own <a href="https://developers.google.com/search/docs/fundamentals/ai-optimization-guide" target="_blank" rel="noopener noreferrer">guide to its AI search features</a> says normal SEO practice still applies, and that no special files or markup are needed to appear in Google Search. It also says Merchant Center feeds can help products show up in AI responses.</p>
<p>So we do not sell a secret AI trick. We make your pages clear, factual and easy to quote, and keep product data accurate. Nobody controls whether Google or ChatGPT mentions your store. Our article on <a href="../../blog/seo-geo-aeo-explained/">SEO, GEO and AEO</a> explains the terms, and our <a href="../google-merchant-center-optimization/">Merchant Center service</a> covers the feed.</p>"""),
("Common mistakes we fix", """<ul><li><strong>Empty collection pages.</strong> A grid with no words gives shoppers and Google little to go on.</li>
<li><strong>Supplier descriptions.</strong> If fifty stores use the same text, yours has no reason to be the one shown.</li>
<li><strong>Two pages chasing one search.</strong> Near identical collections split attention. One strong page is usually better.</li>
<li><strong>Changing URLs without redirects.</strong> This often happens in a redesign or <a href="../website-migration/">migration</a>, and old links then lead nowhere.</li>
<li><strong>Deleting sold out products.</strong> A page with visitors or links should stay up or redirect to the closest match.</li>
<li><strong>Publishing blog posts nobody searches for.</strong> Ten thin articles do less than one that answers a buyer's question.</li></ul>"""),
("How to choose a Shopify SEO agency", """<p>Google's advice on <a href="https://developers.google.com/search/docs/fundamentals/do-i-need-seo" target="_blank" rel="noopener noreferrer">hiring an SEO</a> is direct: no one can guarantee a number one ranking, and you should walk away from anyone who does. Before you hire us or anyone else, ask what they will change, how they will measure it, whether they buy links and who owns the accounts. With us, your store, Search Console and content stay yours.</p>"""),
("Relevant project examples", "<p>We have not published an SEO case study yet, and we will not invent one. Here is some of our Shopify store work, with exact roles:</p>" + _proj([PROJ["aunt"], PROJ["fody"], PROJ["craft"]]) + '<p>See the full <a href="../../projects.html">projects page</a>.</p>'),
],
"faqs": [
("Is Shopify good for SEO?", "Yes, with some work. Shopify creates the sitemap, canonical tags and robots file for you. Thin collection pages, copied descriptions, slow apps and unclear titles still need attention."),
("How much do Shopify SEO services cost?", "One time SEO work is quoted to your store as a fixed price. Ongoing SEO is part of our growth plans from $2,000 per month, with ad spend separate. Store size, languages and the amount of content change the quote."),
("How long does Shopify SEO take?", "Expect several months before meaningful organic growth. Technical fixes can help sooner, but results depend on competition and content quality, so we do not promise a date."),
("Do you guarantee first page rankings?", "No. Google itself says no one can guarantee a number one ranking. We do the work that improves your chances and report real Search Console data."),
("Do I need an SEO app?", "Often not. Shopify lets you edit titles, descriptions, URLs and image alt text without one. We only suggest an app when it does a job your store needs, because extra apps can slow pages."),
("What is Google Merchant Center and do I need it?", "Merchant Center is where you upload your product data so products can appear in Google Shopping and free listings. Most stores that sell physical products benefit from it. We offer it as its own service."),
("Will I lose rankings if I redesign or move to Shopify?", "You can, if URLs change without redirects or useful content is removed. We list your important pages before the change and redirect old URLs. Some movement is still normal for a while."),
("What access do you need?", "A Shopify collaborator request and access to Google Search Console. We never need your password."),
],
"related": ["shopify-product-page-seo", "shopify-seo-guide", "shopify-store-audit-checklist"],
}
