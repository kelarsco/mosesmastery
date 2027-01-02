"""Fifth set of articles (researched 2 January 2027): the BigCommerce to Shopify cluster.
Same rules as the earlier sets: every figure links to its source, example numbers are labelled, no client results,
no promised outcomes. Vendor pages are called vendor pages."""


def _table(heads, rows):
    head = "".join(f"<th>{h}</th>" for h in heads)
    body = "".join("<tr>" + "".join(f'<td data-label="{h}">{"<strong>" + c + "</strong>" if i == 0 else c}</td>' for i, (h, c) in enumerate(zip(heads, r))) + "</tr>\n" for r in rows)
    return f'<table class="stack"><thead><tr>{head}</tr></thead><tbody>\n{body}</tbody></table>'


_BC_PRICE = "https://www.bigcommerce.com/dm/plan-pricing-updates-2026/"
_BC_EMB = "https://www.bigcommerce.com/payments/embedded-payment-providers/"
_BC_SEO = "https://support.bigcommerce.com/articles/en_US/Knowledge/SEO-Fields"
_SH_PRICE = "https://www.shopify.com/pricing"
_SH_PAY = "https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries"
_SH_GUIDE = "https://www.shopify.com/enterprise/blog/migrate-bigcommerce-to-shopify"
_SH_REDIR = "https://help.shopify.com/en/manual/online-store/menus-and-links/url-redirect"
_SH_VAR = "https://help.shopify.com/en/manual/products/variants/add-variants"
_G_MOVE = "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes"
_MTX = "https://matrixify.app/tutorials/migrate-products-from-bigcommerce-to-shopify/"
_SVC = "../../services/bigcommerce-to-shopify-migration/"

QUESTIONS_5 = [
{
"slug": "bigcommerce-open-payment-provider-fee",
"ctitle": "BigCommerce's new payment fee and whether to move to Shopify",
"chi": ["payment fee"],
"title": "BigCommerce's New Payment Fee: What Changed and Should You Move to Shopify?",
"cover": "BC", "hi": ["BigCommerce", "Fee"], "tag": "Migration",
"desc": "BigCommerce added an Open Payment Provider Fee on 1 June 2026. See who pays it, how it is calculated, how it compares with Shopify's fees, and when moving is worth it.",
"mins": 8, "date": "2027-01-02",
"body": f"""
<p>Since 1 June 2026 BigCommerce charges a monthly Open Payment Provider Fee of 2.0%, 1.0% or 0.6% on orders paid through a gateway that is not on its Embedded list, depending on your plan. That is the change behind most of the questions we now get about leaving BigCommerce, and the honest answer is more mixed than most migration blogs say.</p>
<p>We are a Shopify agency, so weigh our view accordingly. Everything below comes from BigCommerce's and Shopify's own pages, read on 2 January 2027. Check your own invoice before you decide anything, because your gateway and your plan decide the bill.</p>

<h2 id="what-changed">1. What did BigCommerce change on 1 June 2026?</h2>
<p><strong>Short answer:</strong> Plans were renamed, revenue limits were lowered and the new fee was added.</p>
<p>BigCommerce's <a href="{_BC_PRICE}" rel="noopener">2026 plan and pricing update</a> renamed Standard, Plus, Pro and Enterprise to Core, Growth, Scale and Performance. It says the changes took effect on 1 June 2026 with 60 days' notice, that monthly plans moved on the next billing cycle on or after that date, and that annual plans move when the current annual period ends. So some stores have not been charged yet.</p>
{_table(["Plan", "Price (annual / monthly billing)", "Revenue limit", "Open Payment Provider Fee"], [
 ("Core", "$29 / $39 a month", "$30K trailing 12 month GMV, then auto upgrade", "2.0%"),
 ("Growth", "$79 / $105 a month", "$100K trailing 12 month GMV, then auto upgrade", "1.0%"),
 ("Scale", "$299 / $399 a month", "$33,333 a month, then 0.9% on the excess", "0.6%"),
 ("Performance", "Custom, as low as $1,499 a month", "$250K a month, then 0.6% on the excess", "Custom, contracted terms exempt"),
])}
<p>All figures are from BigCommerce's page linked above. GMV means gross merchandise value, the total value of orders.</p>

<h2 id="fee">2. How is the Open Payment Provider Fee calculated?</h2>
<p><strong>Short answer:</strong> It is a percentage of the order value paid through providers that are not on BigCommerce's Embedded list, billed monthly.</p>
<p>BigCommerce says the fee is <a href="{_BC_PRICE}" rel="noopener">calculated on the prior calendar month and billed monthly</a>, per order, based on which provider actually processed the payment, and that it is not to be passed on to shoppers. Orders paid through Embedded providers do not count. BigCommerce's page also says its revenue figure is reduced by 10% before the fee is worked out.</p>
<p>The Embedded list on BigCommerce's pages includes Stripe, PayPal Braintree, PayPal Complete Payments, PayPal Wallet, Adyen, Klarna, Affirm, Afterpay, Amazon Pay, Checkout.com, Worldpay and BigCommerce Payments, among <a href="{_BC_EMB}" rel="noopener">21 providers in total</a>. Any provider not on the list is an Open Payment Provider.</p>
<p><strong>Example (made up for illustration, not a real store):</strong> a Core store that takes $10,000 in a month through a gateway that is not on the list would see 2% of $10,000, which is $200, before BigCommerce's 10% reduction. The real figure will be a little lower. Your invoice shows the exact line.</p>

<h2 id="compare">3. Does Shopify charge less?</h2>
<p><strong>Short answer:</strong> Not if you use an outside gateway. Shopify's third party fees match BigCommerce's new rates.</p>
<p>Shopify's <a href="{_SH_PRICE}" rel="noopener">pricing page</a> lists the same plan prices as BigCommerce's new ones ($29, $79 and $299 a month on yearly billing, $39, $105 and $399 on monthly billing). It shows third party transaction fees of 2% on Basic, 1% on Grow, 0.6% on Advanced and 0.2% on Plus, and says the fee may apply when you use a third party payment provider instead of Shopify Payments.</p>
{_table(["Situation", "BigCommerce", "Shopify"], [
 ("You use an outside gateway", "2.0%, 1.0% or 0.6% if it is not on the Embedded list, by plan", "2%, 1%, 0.6% or 0.2% by plan, on top of your gateway's own rates"),
 ("You use the platform's own payments", "No fee on BigCommerce Payments, which is on the Embedded list", "Third party fee does not apply, but Shopify Payments has its own card rates"),
 ("Your gateway is on BigCommerce's Embedded list", "No Open Payment Provider Fee", "Third party fee applies unless you use Shopify Payments"),
])}
<p>That last row matters. If you already use Stripe or PayPal on BigCommerce, the new fee does not touch you. Moving to Shopify and keeping the same gateway would start a fee you do not pay today. Shopify Payments would avoid that fee, but the <a href="{_SH_PAY}" rel="noopener">supported countries list</a> has 41 countries and says the business must be located in one of them. Outside that list Shopify says you need a third party provider.</p>

<h2 id="decide">4. When is moving worth it?</h2>
<p>These are our views from store audits, not rules from either platform.</p>
<ul>
<li><strong>Stay and switch gateway</strong> if you are paying the fee only because of one provider and an Embedded one works in your country.</li>
<li><strong>Consider moving</strong> if you are also held back by the app ecosystem, theme flexibility or developer costs, and the fee was the final straw. The fee alone is a weak reason, because the rates are the same on both sides.</li>
<li><strong>Move with your eyes open</strong> if you are in a country Shopify Payments supports and want its built in checkout, since that removes the third party fee.</li>
<li><strong>Do the sum first.</strong> Add your monthly platform fee, payment fees and the apps you would need, for both platforms, then compare.</li>
</ul>
<p>If you decide to move, read our guides on <a href="../bigcommerce-to-shopify-seo-redirects/">keeping your Google rankings with a redirect plan</a> and <a href="../bigcommerce-to-shopify-what-transfers/">what moves and what does not</a>. Our <a href="{_SVC}">BigCommerce to Shopify migration</a> page explains how we run it, and our guide to <a href="../shopify-fees-and-profit-per-order/">Shopify fees and profit per order</a> helps with the sum.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Does the fee apply to every BigCommerce store?</h3>
<p>BigCommerce says it applies to self serve plans. Contracted Performance customers are exempt, and it says they are not affected beyond the rename.</p>
<h3>Can I avoid the fee without leaving BigCommerce?</h3>
<p>Yes, by processing orders through a provider on the Embedded list. Check that the provider supports your country and your business type first.</p>
<h3>Will Shopify be cheaper for me?</h3>
<p>It depends on your gateway, your plan and your country. With an outside gateway the fee rates are the same. Compare your actual invoices, not the headline rates.</p>
<h3>Is this financial advice?</h3>
<p>No. It is general information from public pages. Ask your accountant to check the numbers for your store.</p>
""",
},
{
"slug": "bigcommerce-to-shopify-seo-redirects",
"ctitle": "BigCommerce to Shopify SEO and redirect plan",
"chi": ["keep your rankings"],
"title": "BigCommerce to Shopify: How to Keep Your Google Rankings With a Redirect Plan",
"cover": "BC", "hi": ["Shopify", "SEO"], "tag": "Migration",
"desc": "Moving from BigCommerce to Shopify changes your URLs. Build a redirect map, import it, avoid chains, check Search Console and know how long rankings can wobble.",
"mins": 9, "date": "2027-01-02",
"body": f"""
<p>Moving from BigCommerce to Shopify changes most of your URLs, so the job that protects your Google traffic is a redirect map: a list of every old address paired with its new one, imported before you go live. Google says a site move with URL changes can take <a href="{_G_MOVE}" rel="noopener">a few weeks or more</a> to settle for a medium sized site, so the aim is to shorten the dip, not to promise there will not be one.</p>
<p>This guide uses Google's site move documentation, Shopify's help and migration pages, and BigCommerce's support pages, read on 2 January 2027. We cannot promise any ranking outcome, and a site with few pages has much less to lose than one with thousands.</p>

<h2 id="why">1. Why do your URLs change?</h2>
<p><strong>Short answer:</strong> Shopify uses fixed paths such as /products/ and /collections/, and BigCommerce lets you choose your own.</p>
<p>BigCommerce offers <a href="{_BC_SEO}" rel="noopener">several product URL styles</a>: the product name alone, the word products before the name, the category before the name, or a custom pattern. Categories and pages have their own settings. Shopify's <a href="{_SH_REDIR}" rel="noopener">help page</a> lists /products and /collections as fixed paths. Shopify's own migration guide gives example mappings of <a href="{_SH_GUIDE}" rel="noopener">/categories/name/ to /collections/name and /blog/post/ to /blogs/blog-name/post</a>. Your store may use a different pattern, so read your settings instead of copying an example.</p>
{_table(["Page type", "Old BigCommerce address (example)", "New Shopify address (example)"], [
 ("Product", "/blue-mug/", "/products/blue-mug"),
 ("Category", "/kitchen/", "/collections/kitchen"),
 ("Blog post", "/blog/how-to-clean-a-mug/", "/blogs/news/how-to-clean-a-mug"),
 ("Page", "/shipping-and-returns/", "/pages/shipping-and-returns"),
])}
<p>The addresses in that table are made up to show the idea. Export your real list.</p>

<h2 id="map">2. How do you build the redirect map?</h2>
<p><strong>Short answer:</strong> List every old URL that matters, then decide its single final destination.</p>
<p>Google says to build the list from <a href="{_G_MOVE}" rel="noopener">sitemaps, analytics, server logs and your CMS</a>. In practice that means:</p>
<ol>
<li>Export your BigCommerce sitemap URLs.</li>
<li>Export your top landing pages from analytics and your pages with search clicks from Search Console, so the pages that earn traffic are never missed.</li>
<li>Add old blog posts, brand pages and any URLs other sites link to.</li>
<li>Pair each old URL with the closest new page. A discontinued product goes to its category, not to the home page.</li>
<li>Mark pages you are deliberately removing, and decide where each one should point.</li>
</ol>
<p>The migration tool can do part of this. <a href="{_MTX}" rel="noopener">Matrixify's BigCommerce tutorial</a> says it creates redirects from the old product and collection addresses to the Shopify ones as they are migrated. Treat that as a starting list and check it against your own export, because blog posts, brand pages and custom pages often need adding by hand.</p>

<h2 id="import">3. How do you import redirects into Shopify?</h2>
<p><strong>Short answer:</strong> Upload a CSV under URL redirects in the Shopify admin.</p>
<p>Shopify's help page says to go to <a href="{_SH_REDIR}" rel="noopener">Content, Menus, URL redirects, then Import</a>, upload a CSV using its sample template, review it and import. The summary reports new, updated and incorrect redirects, and an email includes a log of failed rows. A store can hold 100,000 redirects, with a much higher limit on Shopify Plus. Shopify's migration guide says to <a href="{_SH_GUIDE}" rel="noopener">use 301 redirects, not 302</a>, and Google's site move page says to use permanent server side redirects.</p>
<p>Check these rules from the same help page before you import:</p>
<ul>
<li>Only broken addresses can be redirected. If the old URL still loads a page on Shopify, the redirect will not work.</li>
<li>You cannot redirect some paths, including /cart, /orders, /apps, /products and /collections themselves.</li>
<li>Collection tag URLs cannot be redirected.</li>
<li>Addresses ending in .html cannot redirect to the same address without .html.</li>
<li>Query strings may not behave as expected.</li>
</ul>

<h2 id="chains">4. What is a redirect chain and why avoid it?</h2>
<p><strong>Short answer:</strong> It is when A goes to B, then B goes to C. Point every old address straight at the final page.</p>
<p>Google says its crawler can follow up to 10 hops but advises keeping chains short, <a href="{_G_MOVE}" rel="noopener">ideally no more than 3 and fewer than 5</a>. Chains appear when you redirect an old URL to an address that you later change again. Write the map once against your final Shopify addresses and test it.</p>

<h2 id="images">5. What about images and other files?</h2>
<p>Shopify's guide says images hosted on a CDN <a href="{_SH_GUIDE}" rel="noopener">usually cannot be redirected because you do not own that domain</a>, and advises re-hosting them on Shopify and updating internal references. Image search traffic and links to old image files are the part people forget. Our guide to <a href="../shopify-product-images-size-and-format/">Shopify product image size and format</a> covers what to upload.</p>

<h2 id="launch">6. What should you check at launch and after?</h2>
{_table(["When", "Check", "Source of the advice"], [
 ("Before launch", "Test a sample of redirects, including your ten best landing pages", "Our recommendation"),
 ("Launch day", "Submit the new sitemap, check canonical tags and that robots.txt is not blocking pages", "Google and Shopify's guide"),
 ("First days", "Watch 404 errors, crawl issues and traffic against your pre move baseline", "Shopify's guide"),
 ("First weeks", "Watch the Sitemaps report as old URLs fall and new ones rise", "Google"),
 ("Later", "Keep the redirects for at least a year, and consider keeping them indefinitely", "Google"),
])}
<p>Shopify's guide says recovery can take <a href="{_SH_GUIDE}" rel="noopener">a few weeks for smaller sites and one to three months for sites with tens of thousands of pages</a>, and that is a vendor estimate. Google adds that changing only one thing at a time, and moving in a quieter trading period if you can, makes problems easier to trace. If your domain is also changing, Google says to use the Change of Address tool in Search Console.</p>
<p>Set up tracking before launch too, so you can see the effect. Our <a href="../shopify-google-analytics-4-setup/">GA4 setup guide</a> and the <a href="../shopify-store-audit-checklist/">store audit checklist</a> help. If you would rather hand the move over, see our <a href="{_SVC}">BigCommerce to Shopify migration service</a>. For the cost side of the decision, read <a href="../bigcommerce-open-payment-provider-fee/">BigCommerce's new payment fee</a>.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Will I lose my Google rankings?</h3>
<p>Nobody can promise you will not. Google says rankings may shift for a while after a move. A full redirect map, a clean sitemap and close monitoring reduce the risk.</p>
<h3>Do I need to redirect every old URL?</h3>
<p>Redirect every URL that has traffic, rankings or links, and as many of the rest as you can. Start with your top landing pages.</p>
<h3>Can I keep my domain?</h3>
<p>Yes, and most stores do. Keeping the domain means you do not need Google's Change of Address step, but the page URLs still change, so the redirect map is still needed.</p>
<h3>How long do I keep the redirects?</h3>
<p>Google says generally at least a year, and suggests considering keeping them indefinitely.</p>
""",
},
{
"slug": "bigcommerce-to-shopify-what-transfers",
"ctitle": "What moves when you migrate from BigCommerce to Shopify",
"chi": ["what moves"],
"title": "BigCommerce to Shopify Migration: What Moves, What Does Not and a Launch Week Plan",
"cover": "BC", "hi": ["Migration", "Checklist"], "tag": "Migration",
"desc": "What transfers from BigCommerce to Shopify and what does not: products, customers, orders, passwords, reviews and options, plus a launch week timeline and test checklist.",
"mins": 9, "date": "2027-01-02",
"body": f"""
<p>In a BigCommerce to Shopify migration, products, collections, customers and redirects can be moved by tools, while customer passwords cannot, and reviews, wishlists and loyalty points depend on the apps that hold them. Order history is where the advice you read will disagree, so test it on your own data.</p>
<p>This guide uses Shopify's migration guide (a vendor page, so its claims about Shopify are promotional), Shopify's help pages, and the Matrixify tutorial, read on 2 January 2027. Our <a href="{_SVC}">BigCommerce to Shopify migration</a> page explains how we run the work.</p>

<h2 id="table">1. What moves and what does not?</h2>
{_table(["Data", "Does it move?", "What to do"], [
 ("Products and variants", "Yes, with mapping", "Check options and variants after import, section 2"),
 ("Collections", "Yes", "Matrixify creates custom collections, per its tutorial"),
 ("Pages and blog posts", "Yes, in their own step", "Import after products and collections, and check what your tool covers"),
 ("Customers", "Yes, names, emails and addresses", "Import after pages, before orders"),
 ("Customer passwords", "No", "Customers reset them at first login, so email them"),
 ("Orders", "Sources disagree", "Test with a dry run, see section 3"),
 ("Discounts", "Coupons and promotions, per Matrixify", "Test every code at checkout"),
 ("Reviews, wishlists, loyalty points", "Depends on the app", "Export from the app or use an intermediary tool"),
 ("URLs", "No, they change", "Import redirects, see our redirect guide"),
 ("Theme", "No", "Choose or build a Shopify theme"),
])}
<p>Shopify's guide says customer passwords <a href="{_SH_GUIDE}" rel="noopener">cannot be migrated for security reasons</a>, that reviews, wishlists and loyalty points usually live in third party apps, and that the recommended import order is products, collections, pages and blog content, customers, then orders. Matrixify's tutorial says its BigCommerce import covers <a href="{_MTX}" rel="noopener">products, collections, customers, redirects, orders and discounts</a>.</p>

<h2 id="options">2. What happens to product options and variants?</h2>
<p><strong>Short answer:</strong> Shopify allows up to 3 options and 2,048 variants per product, so complex products need planning.</p>
<p>Shopify's help page says each product can have <a href="{_SH_VAR}" rel="noopener">up to 3 options and up to 2,048 variants</a>. It warns that some third party themes, apps and sales channels may not support more than 100 variants. For products that need more, it suggests an app or line item properties.</p>
<p>Agency guides such as <a href="https://cartcoders.com/blog/bigcommerce/bigcommerce-to-shopify-migration/" rel="noopener">this one from CartCoders</a> note that BigCommerce options and modifiers do not always map one to one onto Shopify variants. Before you import, count your products, variants, options and custom fields, and flag every product that needs a fourth option or would pass the variant limit. That list decides which method you can use. Our <a href="../shopify-product-structured-data/">product structured data guide</a> helps once the catalogue is in.</p>

<h2 id="orders">3. What about order history?</h2>
<p>The two sources we read disagree. Shopify's guide says order history <a href="{_SH_GUIDE}" rel="noopener">is not automated</a> and must be exported as a CSV and converted to the Matrixify template. Matrixify's own tutorial lists orders among what its BigCommerce import can migrate. The tool and its version may explain the difference, so do not assume either. Run a dry run, check a sample of orders, and decide whether you need full history in Shopify or only an archive export for your records.</p>

<h2 id="timeline">4. What does a launch week look like?</h2>
<p>Shopify's guide gives a timeline relative to launch day, called T Day. It is a vendor suggestion, and a small store can compress it.</p>
{_table(["When", "What happens"], [
 ("T minus 7", "Content freeze on BigCommerce"),
 ("T minus 6 to 5", "Final data export"),
 ("T minus 4 to 3", "Import and validation, with redirects uploaded"),
 ("T minus 2", "Test checkout, payments, shipping, tax, discounts and emails"),
 ("T minus 1", "Final redirect check, tracking check and an end to end test order"),
 ("T Day", "Point the domain to Shopify, make payments live, remove the storefront password, submit the sitemap"),
 ("T plus 1 to 3", "Watch 404 errors, crawl issues and conversion"),
 ("T plus 7", "First week review"),
])}
<p>The guide also says to hold A/B tests for the first 30 days, and to run at least two test transactions because tag preview modes do not always catch checkout specific issues. It lists GA4 events (view item, add to cart and purchase), Google Ads conversions, the Meta Pixel purchase event and Klaviyo flows as the tracking to confirm. Our <a href="../shopify-google-analytics-4-setup/">GA4 setup guide</a> covers the first of those.</p>

<h2 id="payments">5. What should you check on payments?</h2>
<p>Make Shopify Payments or your chosen gateway live on launch day, and place a real test order. Shopify Payments is <a href="{_SH_PAY}" rel="noopener">available if your business is located in one of 41 supported countries</a>. Read our <a href="../bigcommerce-open-payment-provider-fee/">payment fee guide</a> for how the fees compare, and our <a href="../bigcommerce-to-shopify-seo-redirects/">redirect guide</a> for protecting your rankings.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Do customers have to create new accounts?</h3>
<p>Their records can move, but their passwords cannot, so they reset the password when they first log in. Send an email that explains it on launch day.</p>
<h3>Should I migrate all my old orders?</h3>
<p>Only if you need them in Shopify for support and reporting. Otherwise keep an export. Test a sample either way.</p>
<h3>Can I do a test migration first?</h3>
<p>Yes. Matrixify offers a dry run that produces an Excel file so you can check the mapping before anything imports, and it is worth using.</p>
<h3>How long does a migration take?</h3>
<p>It depends on catalogue size, options and integrations. We give a timeline after a short audit, and we do not quote a number before we have seen the store.</p>
""",
},
]
