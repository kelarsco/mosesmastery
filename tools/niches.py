"""Industry landing pages (one per niche). Rules: no invented results, clients or guarantees.
Store examples are portfolio stores already shown on the home page."""

def _stores(items):
    li = "".join(f'<li><a href="{u}" target="_blank" rel="noopener noreferrer"><strong>{n}</strong></a> ({d})</li>' for n, u, d in items)
    return f'<p>Stores from our portfolio in this space (open any to see the live site):</p><ul>{li}</ul><p>See more on the <a href="../../projects.html">projects page</a>.</p>'

PRICE = "<p>Store Launch packages are one-time projects: Starter from $500, Growth from $950 and Premium from $1,500. Growth Marketing plans (ads, CRO and ongoing optimization) start from $2,000 per month, and ad spend is paid directly to Meta, Google and TikTok. After you send your store link and goals, you receive a fixed quote. See the <a href=\"../../index.html#price\">package details</a>.</p>"

NICHES = [
{
"slug": "shopify-designer-for-apparel-brands",
"nav": "Apparel &amp; streetwear",
"title": "Shopify Designer for Apparel & Streetwear Brands",
"stitle": "Shopify Designer for Apparel & Streetwear Brands | Moses Mastery",
"h1": "Shopify designer for apparel & streetwear brands",
"desc": "Shopify store design, conversion optimization and Meta ads for clothing, streetwear and fashion brands. See real apparel stores and get a fixed quote.",
"lead": "Fashion shoppers buy with their eyes and leave over doubts about fit, shipping and returns. We design and optimize Shopify apparel stores to answer those doubts before the shopper has to ask.",
"sections": [
("What apparel stores need", """<ul><li><strong>Fast, visual collection pages</strong> with filters for size, colour and price that work well on a phone.</li>
<li><strong>Product pages that answer fit questions</strong>: size guides, model measurements, fabric details and clear photos of every colour.</li>
<li><strong>Variant and stock handling</strong> that does not frustrate shoppers: sold-out sizes, back-in-stock alerts and drops or pre-orders.</li>
<li><strong>Clear shipping and returns</strong> shown on the product page and in the cart, since returns are the top worry in online fashion.</li>
<li><strong>Merchandising and bundles</strong> such as outfits, collections and sets that lift average order value.</li></ul>"""),
("How we help", """<p>For new stores we handle design and build. For stores already trading, we audit the product page, cart and checkout, fix what loses sales, then support growth with <a href="../meta-ads-for-shopify/">Meta, Google and TikTok ads</a> and <a href="../shopify-seo/">Shopify SEO</a>. If you are choosing between a rebuild and fixes, read <a href="../../blog/shopify-redesign-or-optimize/">redesign or optimize</a>. If you print to order or sell custom designs, see our page for <a href="../shopify-expert-for-print-on-demand-brands/">print-on-demand and made-to-order brands</a>.</p>"""),
("Apparel stores in our portfolio", _stores([("D42 Multiverse","https://d42multiverse-shop.com/","streetwear"),("WEARELUXE","https://weareluxe.shop/","unisex apparel"),("Aerosoul","https://aerosoul.co.uk/","apparel"),("Incarnie","https://incarnie.com/","apparel")])),
("Pricing", PRICE),
],
"faqs": [
("Can you design a Shopify store for a clothing brand?", "Yes. We design and build Shopify stores for apparel and streetwear brands, including collection pages, size guides, variants and returns information."),
("How do you reduce returns and size questions?", "By putting fit information where shoppers need it: size guides, model measurements, fabric details and clear photos on every product page."),
("Do you run ads for fashion brands too?", "Yes. We set up Meta, Google and TikTok campaigns with tracking, creative direction and retargeting. Ad spend is paid directly to the platforms."),
("How much does it cost?", "Store Launch packages start from $500. Ongoing growth plans start from $2,000 per month. You receive a fixed quote after sharing your store link and goals."),
],
"related": ["shopify-redesign-or-optimize", "shopify-conversion-rate-optimization-checklist"],
},
{
"slug": "shopify-designer-for-jewelry-stores",
"nav": "Jewelry stores",
"title": "Shopify Designer for Jewelry Stores",
"stitle": "Shopify Designer for Jewelry Stores | Moses Mastery",
"h1": "Shopify designer for jewelry stores",
"desc": "Shopify store design, conversion optimization and ads for jewelry brands. Build trust, show every detail and lift order value. See real jewelry stores.",
"lead": "Jewelry is a trust purchase. Shoppers need to see the detail, believe the quality and feel safe paying. We design Shopify jewelry stores that do exactly that.",
"sections": [
("What jewelry stores need", """<ul><li><strong>Detail-first product pages</strong>: close-up photos, on-model shots, scale and material information.</li>
<li><strong>Trust signals</strong>: reviews, certifications, warranty, secure checkout and clear return terms near the buy button.</li>
<li><strong>Higher order value</strong>: sets, pairs, gift options, engraving or sizing add-ons and "complete the look" suggestions.</li>
<li><strong>Gifting flow</strong>: gift wrap, messages and delivery dates, since many purchases are gifts.</li>
<li><strong>Speed with heavy images</strong>: sharp photos that still load fast on mobile.</li></ul>"""),
("How we help", """<p>We build or rebuild the store, then improve conversion with a page-by-page <a href="../shopify-conversion-rate-optimization/">CRO audit</a> and bring in buyers through <a href="../meta-ads-for-shopify/">Meta, Google and TikTok ads</a> and <a href="../shopify-seo/">Shopify SEO</a>, including Google Merchant Center so your products can appear in Shopping results.</p>"""),
("Jewelry stores in our portfolio", _stores([("Rosie Ray","https://rosieray.com/","jewelry"),("Si'bella Atelier","https://sibellaatelier.com/","jewelry"),("Diamond Land","https://diamond-land.be/","diamonds and jewelry"),("LushStonez","https://www.lushstonez.com/","gemstone jewelry")])),
("Pricing", PRICE),
],
"faqs": [
("Do you design Shopify stores for jewelry brands?", "Yes. We design and build Shopify jewelry stores with detail-rich product pages, trust signals and gifting options."),
("How do you build trust for a new jewelry brand?", "With reviews, clear materials and certification information, visible return and warranty terms, secure checkout and consistent, high-quality photography."),
("Can you help jewelry stores appear on Google Shopping?", "Yes. Google Merchant Center setup is part of our Shopify SEO and Google ads work."),
("What does it cost?", "Store Launch packages start from $500 and growth plans from $2,000 per month. You receive a fixed quote after reviewing your store."),
],
"related": ["shopify-conversion-rate-optimization-checklist", "shopify-seo-guide"],
},
{
"slug": "shopify-expert-for-wellness-and-skincare-brands",
"nav": "Wellness &amp; skincare",
"title": "Shopify Expert for Wellness & Skincare Brands",
"stitle": "Shopify Expert for Wellness & Skincare Brands | Moses Mastery",
"h1": "Shopify expert for wellness, supplement & skincare brands",
"desc": "Shopify store design, subscriptions, conversion optimization and ads for wellness, supplement and skincare brands. See real stores and get a fixed quote.",
"lead": "Wellness and skincare shoppers want proof, clear ingredients and a reason to come back. We build Shopify stores that explain the product simply and turn first orders into repeat customers.",
"sections": [
("What wellness and skincare stores need", """<ul><li><strong>Clear product education</strong>: ingredients, how to use, who it is for and what to expect, in plain language.</li>
<li><strong>Social proof</strong>: reviews, before and after photos where you are allowed to use them, and expert or lab information.</li>
<li><strong>Subscriptions and refills</strong>: subscribe-and-save so repeat orders happen without extra ads.</li>
<li><strong>Bundles and routines</strong> that raise average order value, such as starter kits and full regimens.</li>
<li><strong>Compliant claims</strong>: ad platforms and regulators are strict on health claims, so copy and creative need care. Check your own local rules.</li></ul>"""),
("How we help", """<p>We design the store, set up retention basics and run <a href="../meta-ads-for-shopify/">Meta, Google and TikTok ads</a> with tracking in place first. A <a href="../shopify-conversion-rate-optimization/">CRO audit</a> finds where shoppers drop off between the product page and checkout.</p>"""),
("Stores in our portfolio", _stores([("Ritual","https://ritual.com/","wellness and supplements"),("Levels","https://www.levels.com/","health and wellness"),("NOTOX Skin Lab","https://notoxskinlab.com/","skincare")])),
("Pricing", PRICE),
],
"faqs": [
("Do you work with supplement and skincare brands?", "Yes. We design, optimize and market Shopify stores for wellness, supplement and skincare brands."),
("Can you set up subscriptions on Shopify?", "Yes. Subscribe-and-save and refill flows can be set up with Shopify subscription apps, and we design the product page around them."),
("Can you promise sales results?", "No. Results depend on product, offer, budget and competition. We set up clear tracking and report real numbers."),
("What does it cost?", "Store Launch packages start from $500 and growth plans from $2,000 per month, quoted to your store and goals."),
],
"related": ["meta-ads-for-shopify-stores", "shopify-conversion-rate-optimization-checklist"],
},
{
"slug": "shopify-expert-for-food-and-pet-brands",
"nav": "Food, drink &amp; pet brands",
"title": "Shopify Expert for Food, Drink & Pet Brands",
"stitle": "Shopify Expert for Food, Drink & Pet Brands | Moses Mastery",
"h1": "Shopify expert for food, drink & pet brands",
"desc": "Shopify store design, subscriptions, conversion optimization and ads for food, drink and pet brands. See real stores and get a fixed quote.",
"lead": "Food, drink and pet products live on repeat orders, careful shipping and trust. We build Shopify stores that make reordering easy and the first purchase feel safe.",
"sections": [
("What food, drink and pet stores need", """<ul><li><strong>Repeat-order flow</strong>: subscriptions, reorder buttons and bundles for products people run out of.</li>
<li><strong>Clear shipping rules</strong>: delivery areas, dates, packaging and cut-off times, especially for fresh or perishable items.</li>
<li><strong>Appetising, honest product pages</strong>: ingredients, allergens, sizes and serving or feeding guidance.</li>
<li><strong>Gift and bundle options</strong> that lift order value around holidays and seasons.</li>
<li><strong>Local and regional intent</strong>: collection pages and SEO for the places you deliver to.</li></ul>"""),
("How we help", """<p>We design and build the store, fix the product page and checkout, and bring in customers with <a href="../meta-ads-for-shopify/">Meta, Google and TikTok ads</a> and <a href="../shopify-seo/">Shopify SEO</a>.</p>"""),
("Stores in our portfolio", _stores([("Farmyard Fine Dining","https://farmyardfinedining.com/","food and drink"),("Mewyoo","https://mewyoo.com/","pet products")])),
("Pricing", PRICE),
],
"faqs": [
("Do you work with food and pet brands?", "Yes. We design, optimize and market Shopify stores for food, drink and pet brands."),
("Can you set up subscriptions for repeat orders?", "Yes. Subscription and reorder flows can be added with Shopify apps, and the product pages are designed around them."),
("Can you help with shipping information for perishable products?", "Yes. We make delivery areas, dates and rules clear on product pages, the cart and checkout. Your carrier and regulations decide what is possible."),
("What does it cost?", "Store Launch packages start from $500 and growth plans from $2,000 per month, quoted after reviewing your store."),
],
"related": ["shopify-seo-guide", "shopify-store-audit-checklist"],
},
{
"slug": "shopify-expert-for-print-on-demand-brands",
"nav": "Print-on-demand &amp; made-to-order",
"title": "Shopify Expert for Print-on-Demand & Made-to-Order Brands",
"stitle": "Shopify Expert for Print-on-Demand & Made-to-Order Brands | Moses Mastery",
"h1": "Shopify expert for print-on-demand & made-to-order brands",
"desc": "Shopify store design and setup for print-on-demand, DTG and made-to-order clothing brands: lead-time messaging, size and color variants, custom design requests and a clear returns policy.",
"lead": "A made-to-order store works differently from a normal shop: nothing is printed until the order comes in. We set up Shopify stores that make that clear to shoppers, so you get fewer surprises, fewer disputes and an easier daily print queue.",
"sections": [
("What made-to-order brands need", """<ul><li><strong>Clear lead times.</strong> A visible \"made to order, ships in X days\" message on product pages, in the cart and at checkout, and in your shipping policy.</li>
<li><strong>No false stock counts.</strong> Product settings that let you keep selling without tracking shirts you have not printed yet.</li>
<li><strong>Clean size and color variants</strong> with a size guide, so shoppers pick correctly and returns stay low.</li>
<li><strong>A returns policy that fits custom items,</strong> written in plain words. You decide the rules; the store shows them where shoppers look.</li>
<li><strong>An order setup for your print queue,</strong> such as order tags and filters, so you can see what to print each day.</li>
<li><strong>Optional custom design requests.</strong> A simple page where customers send artwork and details, you review it for print quality and rights, send a quote, and they pay through a secure link.</li></ul>"""),
("How we help", """<p>For new brands we design and build the store around your products and your production process. For stores already trading, we audit the product page, cart and checkout, then fix what loses sales. If you are not sure whether to rebuild or improve, read <a href="../../blog/shopify-redesign-or-optimize/">redesign or optimize</a>, and see <a href="../../blog/shopify-seo-for-clothing-stores/">Shopify SEO for clothing stores</a> for getting found on Google. For the wider apparel picture, see our page for <a href="../shopify-designer-for-apparel-brands/">apparel and streetwear brands</a>.</p>"""),
("Pricing", PRICE),
],
"faqs": [
("Can you set up a Shopify store for made-to-order or DTG printing?", "Yes. We set up the store so shoppers see lead times clearly, products are not tied to stock counts, and your orders are easy to organize for production."),
("Do I need a print-on-demand app if I print our own shirts?", "Not necessarily. Apps connect to outside print partners. If you print in-house, you mainly need the right product, shipping and order settings, which we set up."),
("Can customers request their own designs?", "Yes. The simple way is a request page where customers upload artwork and details, you review it, send a quote and they pay through a secure link. A live design preview is possible but costs more and usually needs a paid app."),
("How do you handle copyright on customer designs?", "The request form can ask customers to confirm they own the rights and state that you may refuse a design. Have the exact wording checked for your business. This is not legal advice."),
("How much does it cost?", "Store Launch packages start from $500. Ongoing growth plans start from $2,000 per month. You receive a fixed quote after sharing your store link and goals."),
],
"related": ["shopify-redesign-or-optimize", "shopify-conversion-rate-optimization-checklist"],
},
{
"slug": "hire-a-shopify-expert",
"nav": "Hire a Shopify expert",
"title": "Hire a Shopify Expert: What to Look For and What It Costs",
"stitle": "Hire a Shopify Expert: What to Look For & Costs | Moses Mastery",
"h1": "Hire a Shopify expert for design, SEO, ads and conversion",
"desc": "Looking to hire a Shopify expert? What a good one does, what to ask before you hire, red flags to avoid, real package prices and how to get a fixed quote.",
"lead": "We are Moses Daniel, a Shopify expert who designs, builds and grows online stores. This page explains what to expect, what to ask any expert before you hire, and how we work, so you can decide with clear information.",
"sections": [
("What does a Shopify expert actually do?", """<ul><li><strong>Store design and build:</strong> new stores, theme customization and redesigns.</li>
<li><strong>Conversion optimization:</strong> finding what stops visitors from buying and fixing it.</li>
<li><strong>Shopify SEO:</strong> helping the right shoppers find your products on Google.</li>
<li><strong>Ads:</strong> Meta, Google and TikTok campaigns with proper tracking.</li>
<li><strong>Automation and setup:</strong> checkout, shipping, email flows and apps that save you time.</li></ul>
<p>Most stores need one or two of these, not all. A good expert tells you which ones, and in what order.</p>"""),
("What should you ask before you hire anyone?", """<ul><li><strong>Can I see stores you worked on?</strong> Open the live sites and judge them yourself.</li>
<li><strong>What exactly will I get, and by when?</strong> Ask for the scope, timeline and number of revisions in writing.</li>
<li><strong>Who owns the store and the accounts?</strong> They should be in your name, and the expert should work through collaborator access, never your password.</li>
<li><strong>How do you handle payment and changes?</strong> Look for a clear deposit and milestone structure.</li>
<li><strong>What happens after launch?</strong> Ask what support is included and what costs extra.</li></ul>"""),
("What are the red flags?", """<ul><li>Guaranteed sales, rankings or a fixed revenue increase. Nobody can honestly promise those.</li>
<li>No live examples, or examples they cannot explain.</li>
<li>A price with no written scope.</li>
<li>Asking for your Shopify password instead of collaborator access.</li>
<li>Pressure to decide today.</li></ul>
<p>For a deeper comparison, read <a href="../../blog/shopify-agency-or-freelancer/">Shopify agency or freelancer: how to choose</a> and try the <a href="../../shopify-cost-calculator.html">Shopify store cost calculator</a> to see typical price ranges.</p>"""),
("How we work", """<p>You send your store link and goals. We look at your store and send a fixed quote with a written scope, so you know what you are paying for. Work starts after a deposit, you get revisions, and we do not guarantee sales or rankings. Results depend on your product, traffic and market. You can start with the <a href="../../audit.html">free store audit</a> to see where your store stands, or <a href="../../contact.html">contact us</a> directly.</p>"""),
("Stores in our portfolio", _stores([("D42 Multiverse","https://d42multiverse-shop.com/","streetwear"),("WEARELUXE","https://weareluxe.shop/","unisex apparel"),("Aerosoul","https://aerosoul.co.uk/","apparel"),("Farmyard Fine Dining","https://farmyardfinedining.com/","food and drink"),("Mewyoo","https://mewyoo.com/","pet products")])),
("Pricing", PRICE),
],
"faqs": [
("How much does it cost to hire a Shopify expert?", "It depends on the work. Our Store Launch packages are one-time projects: Starter from $500, Growth from $950 and Premium from $1,500. Growth Marketing plans start from $2,000 per month. You receive a fixed quote after we see your store and goals."),
("Should I hire a Shopify expert or an agency?", "A solo expert often suits a clear, focused job and gives you direct contact. An agency suits large projects needing many skills. Compare the same scope, timeline and support from each."),
("How do I know a Shopify expert is good?", "Check live stores they worked on, ask for a written scope and timeline, and be wary of guaranteed results or requests for your password."),
("Do you need access to my store?", "For work on an existing store we use Shopify collaborator access, which you can remove at any time. You never need to share your password."),
("How fast can you start?", "After you accept the quote and pay the deposit. Timing depends on our current workload and the size of the project, and we give you the dates in the quote."),
],
"related": ["shopify-agency-or-freelancer", "shopify-store-design-cost"],
},
]
