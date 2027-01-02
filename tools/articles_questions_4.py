"""Fourth set of articles (researched 1 January 2027). Same rules as the earlier sets:
every figure links to its source, example numbers are labelled, no client results, no promised outcomes, no legal advice."""


def _table(heads, rows):
    head = "".join(f"<th>{h}</th>" for h in heads)
    body = "".join("<tr>" + "".join(f'<td data-label="{h}">{"<strong>" + c + "</strong>" if i == 0 else c}</td>' for i, (h, c) in enumerate(zip(heads, r))) + "</tr>\n" for r in rows)
    return f'<table class="stack"><thead><tr>{head}</tr></thead><tbody>\n{body}</tbody></table>'


_EU_VAT = "https://europa.eu/youreurope/business/taxation/vat/one-stop-shop/index_en.htm"
_EU_DUTY = "https://taxation-customs.ec.europa.eu/news/guidance-and-legal-text-temporary-flat-fee-low-value-imports-which-will-apply-until-1-july-2028-2026-06-08_en"
_EU_COUNCIL = "https://www.consilium.europa.eu/en/press/press-releases/2025/12/12/customs-council-agrees-to-levy-customs-duty-on-small-parcels-as-of-1-july-2026/"
_SH_WD = "https://help.shopify.com/en/manual/compliance/legal/eu-right-of-withdrawal"
_SH_DE = "https://help.shopify.com/en/manual/intro-to-shopify/initial-setup/sell-in-germany"
_IHK_UL = "https://www.ihk.de/ulm/hauptnavigation/mitgliedsunternehmen/beraten-informieren/recht-steuern/rechtsauskuenfte/e-commerce/e-commerce-recht-produkt-und-preisangaben-6712648"
_IHK_BE = "https://www.ihk.de/berlin/service-und-beratung/e-commerce/ecommercetutorial-main-6584720"
_FF = "https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/pitfalls-for-e-commerce-how-the-new-eu-withdrawal-button-widerrufsbutton-wi-102ms91"
_CROWELL = "https://www.crowell.com/en/insights/client-alerts/from-checkout-to-opt-out-the-eu-withdrawal-button-is-here-what-e-commerce-businesses-need-to-know"

QUESTIONS_4 = [
{
"slug": "sell-to-germany-and-eu-from-shopify",
"ctitle": "Selling to Germany and the EU from a Shopify store",
"chi": ["Germany and the EU"],
"title": "Selling to Germany and the EU From a Shopify Store: What to Set Up First",
"cover": "EU", "hi": ["Germany", "EU"], "tag": "EU",
"desc": "Selling to Germany and the EU from a Shopify store? See how VAT and the new EU customs duty work, the withdrawal button rule, German price and legal page basics, and a setup checklist.",
"mins": 9, "date": "2027-01-01",
"body": f"""
<p>Selling to customers in Germany and the rest of the EU from a Shopify store means dealing with four things before you scale: how VAT is collected, the new EU customs duty on small parcels, the 14 day right of withdrawal with its new withdrawal button, and the price and legal information German shoppers expect. None of it blocks a small store, but each piece is easier to set up before the first order than after a complaint.</p>
<p>This guide was researched on 1 January 2027 from EU and Shopify pages and German chamber of commerce guidance, and every rule links to its source. It is general information, not legal or tax advice. Rules change and differ by country and product, so confirm the details with an accountant or lawyer who knows EU e-commerce.</p>

<h2 id="vat">1. How is VAT handled on orders shipped into the EU?</h2>
<p><strong>Short answer:</strong> For parcels worth up to EUR 150 sent from outside the EU, the Import One Stop Shop (IOSS) lets you collect VAT at checkout and file one monthly return.</p>
<p>The EU describes the IOSS import scheme as covering <a href="{_EU_VAT}" rel="noopener">distance sales of imported low value goods, up to EUR 150 per order, with VAT collected at the time of payment and monthly returns</a>. It is open to sellers established outside the EU and to EU sellers. Stripe's guide says the scheme is voluntary, but <a href="https://stripe.com/gb/resources/more/ioss-and-eu-vat" rel="noopener">skipping it often leads to more customs delays and abandoned packages</a>, because the customer otherwise meets the VAT bill at delivery. For orders above EUR 150 the normal import rules apply.</p>
<p>The scheme is a VAT registration, so it needs an accountant or a tax tool you trust. Ask them whether IOSS, another scheme or a local registration fits your sales, and whether your Shopify tax settings should show prices with VAT included for EU customers.</p>

<h2 id="duty">2. What is the new EU customs duty on small parcels?</h2>
<p><strong>Short answer:</strong> Since 1 July 2026 the EU charges a flat EUR 3 customs duty per item on consignments worth up to EUR 150, until 1 July 2028.</p>
<p>The European Commission says the duty is <a href="{_EU_DUTY}" rel="noopener">EUR 3 per item, not per parcel, based on tariff classification</a>. Its example is that five T-shirts pay EUR 3 as one item, while one T-shirt and one watch pay EUR 6 as two items. The Commission says it applies to low value e-commerce consignments <a href="{_EU_DUTY}" rel="noopener">regardless of VAT scheme</a>, and that the declarant, meaning the seller or importer, pays it. The Council describes it as <a href="{_EU_COUNCIL}" rel="noopener">a fixed EUR 3 duty applied to each different item according to its tariff heading</a>, a temporary measure from 1 July 2026. After 1 July 2028 normal duties apply by type of goods.</p>
<p>The Commission page we read also mentions a separate EU handling fee, but it said the amount and start date were still to be set. Do not build a price around a handling fee figure you read in a blog post. Ask your carrier or fulfilment partner what they charge today.</p>
<p>In practice, work out how the duty changes your margin on low priced items. Selling several different products in one order costs more duty than several units of one product, so shipping policy and bundle design both matter. Our guide to <a href="../shopify-fees-and-profit-per-order/">Shopify fees and profit per order</a> shows how to recalculate your break even.</p>

<h2 id="withdrawal">3. What is the 14 day right of withdrawal and the new withdrawal button?</h2>
<p><strong>Short answer:</strong> EU consumers can cancel most online purchases within 14 days of receiving the goods, and since 19 June 2026 the store must offer an easy electronic way to do it.</p>
<p>Shopify explains that <a href="{_SH_WD}" rel="noopener">customers who buy goods online can cancel within 14 days of receiving them, without giving a reason</a>. It describes the new requirement as a clearly visible electronic withdrawal function, such as a button or link, that is easy to find, for example from the customer's account or order status page. The customer confirms in two steps, and the store sends an automatic confirmation on a durable medium such as email. Shopify says you can use its return and cancellation rules to help meet this, and that compliant policies are applied automatically if you sell to EU customers through Managed Markets.</p>
<p>The rule is not limited to EU companies. A Crowell & Moring alert says it <a href="{_CROWELL}" rel="noopener">applies to all distance contracts concluded online with EU consumers, including cross-border sales by non-EU traders targeting the EU market</a>. Freshfields, writing about Germany, notes that the function is needed where <a href="{_FF}" rel="noopener">a consumer contract carries a statutory withdrawal right and is concluded online, and that a shop with mixed products still needs it if some are withdrawable</a>.</p>
<p>Some goods are exempt, such as custom made items, perishables and sealed audio, video or software once opened. Shopify calls its list <a href="{_SH_WD}" rel="noopener">non-exhaustive</a> and points to the official cooling-off page. It also warns that after 19 June 2026 the consequences can include legal warnings, fines of up to 4% of annual turnover in some member states, and a withdrawal period extended to 12 months and 14 days. Check your own exposure with a lawyer, because enforcement differs by country.</p>

<h2 id="germany">4. What do German shoppers and German law expect on the store?</h2>
<p><strong>Short answer:</strong> A complete imprint (Impressum), clear total prices including VAT, a unit price where it applies, visible delivery information and policies in German.</p>
<p>Shopify's Germany guide lists what to show: on <a href="{_SH_DE}" rel="noopener">product pages VAT, stock availability and delivery times</a>; on the cart tax and shipping information; at checkout links to your policies and a confirmation step; and in order confirmation emails PDF copies of your terms and refund policy. It also says to add store policies and custom pages with legal information such as an Impressum, and that when you announce a price reduction the EU Price Indication Directive requires showing <a href="{_SH_DE}" rel="noopener">the lowest price charged in the previous 30 days</a>.</p>
<p>The regional chamber of commerce in Berlin tells online shops that an <a href="{_IHK_BE}" rel="noopener">Impressum is legally required</a> and that total price and unit price must be clear at a glance, not hidden behind a link or mouse hover. The chamber in Ulm adds that goods sold by quantity need <a href="{_IHK_UL}" rel="noopener">the unit price clearly shown, per kilogram, litre, metre, square metre or cubic metre</a>, for example a 500 ml drink at 3.50 euros shown with 7.00 euros per litre. If an item is sold only in the standard unit, such as one litre, price and unit price are the same and no separate unit price is needed.</p>
<p>Because the rules are specific, many German stores use a legal text service for the Impressum, terms and withdrawal notice. Write or buy the texts in German, because a legal guide from Lengow says <a href="https://blog.lengow.com/guest-article-legal-basics-for-e-commerce-in-germany/" rel="noopener">necessary information should be provided in German in a way that is easy to understand</a>.</p>

<h2 id="checklist">5. What should you set up before you start advertising to the EU?</h2>
{_table(["Area", "What to check", "Where"], [
 ("VAT", "Which VAT scheme covers your EU sales, and whether prices show VAT included", "Your accountant, then Shopify tax and markets settings"),
 ("Customs duty", "How the EUR 3 per item duty affects low priced items and who pays it", "Your carrier or fulfilment partner"),
 ("Withdrawal", "A visible electronic withdrawal function and an automatic confirmation", "Shopify returns and cancellation rules, or Managed Markets"),
 ("Legal pages", "Impressum, privacy, terms, shipping and returns, in German", "Store policies and custom pages"),
 ("Prices", "Total price with VAT, unit price where needed, 30 day lowest price for discounts", "Product pages and cart"),
 ("Delivery", "Clear delivery times and shipping costs before checkout", "Shipping settings and product page"),
 ("Language and payments", "German text and payment methods your buyers expect", "Markets settings and payment settings"),
])}

<h2 id="german-site">6. Where can German shoppers read about us?</h2>
<p>We run a German version of this site for store owners who prefer to read in German, including our <a href="../../de/shopify-agentur/">Shopify Agentur</a> page and a <a href="../../de/blog/">German blog</a>. Projects, quotes and support stay in English. If you want help setting up your store for the EU, <a href="../../contact.html">send us your store link</a>.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Do I need to charge German VAT?</h3>
<p>It depends on where you are established, where the goods ship from and their value. Ask an accountant before your first EU sale, because the answer decides how you price and register.</p>
<h3>Does the withdrawal button apply to a small non-EU store?</h3>
<p>The law firm guidance we read says the requirement covers distance contracts with EU consumers, including sales by non-EU sellers targeting the EU. The guidance we read does not exempt small stores, so plan for it.</p>
<h3>Is the EUR 3 duty paid by the customer?</h3>
<p>The Commission says the declarant, meaning the seller or importer, pays it, and that the consumer pays only in rare cases where a member state offers a web declaration system. Check with your carrier how it is charged in practice.</p>
<h3>Do I need a German language store?</h3>
<p>German shoppers expect German policies, and the legal guide we cited above says the required information should be provided in German. Ask a lawyer what applies to your case, and start with the legal pages and checkout.</p>
""",
},
{
"slug": "shopify-product-images-size-and-format",
"ctitle": "Shopify product image size, format and alt text",
"chi": ["image size"],
"title": "Shopify Product Images: Size, Format, Alt Text and What to Shoot",
"cover": "IMG", "hi": ["Product", "Images"], "tag": "Images",
"desc": "Shopify product image size, formats and limits from Shopify's own help page, how to write alt text, what Google wants from product images and a simple shot list for every product.",
"mins": 7, "date": "2027-01-01",
"body": f"""
<p>For Shopify product images, Shopify recommends 2048 x 2048 px for square photos, accepts files up to 5000 x 5000 px or 25 megapixels and under 20 MB, and recommends alt text of 125 characters or fewer. Images are the closest a shopper gets to holding the product, so the aim is sharp, consistent photos that still load fast on a phone.</p>
<p>The numbers below come from Shopify and Google help pages checked on 1 January 2027. Many older guides still quote a 4472 x 4472 px limit, so trust the current help page over a blog post when they disagree.</p>

<h2 id="limits">1. What are Shopify's image limits?</h2>
<p><strong>Short answer:</strong> Up to 5000 x 5000 px or 25 megapixels, smaller than 20 MB, with 2048 x 2048 px recommended for square images.</p>
{_table(["Media type", "Limit", "Notes"], [
 ("Image size", "Up to 5000 x 5000 px, or 25 megapixels", "Recommended square size 2048 x 2048 px"),
 ("Image file size", "Smaller than 20 MB", "Big files load slowly, so export smaller"),
 ("Image formats", "PNG is best, then JPEG", "TIFF, BMP, GIF, SVG, HEIC and WebP are also accepted, with animated GIF and WebP supported"),
 ("Video", "Up to 10 minutes, 1 GB, 4K (4096 x 2160 px)", ".mp4, .mov and .webm files, or a YouTube or Vimeo link"),
 ("3D model", "Up to 500 MB", "GLB and USDZ files, with files over 15 MB optimized automatically"),
])}
<p>All of these figures are from <a href="https://help.shopify.com/en/manual/products/product-media/product-media-types" rel="noopener">Shopify's product media page</a>. Shopify also says high resolution photos look more polished and that 2048 x 2048 px usually looks best for square images, which leaves room for zoom on a phone.</p>

<h2 id="size">2. What size should you actually upload?</h2>
<p>Use the recommended 2048 x 2048 px for square product photos and keep one aspect ratio across your whole catalogue, so collection grids line up. Do not upload the largest file you can. A camera original of several megabytes slows every page that shows it. Export at the recommended size with sensible compression, then check the result on a real phone. If your store is slow, our guide to <a href="../shopify-speed-optimization/">Shopify speed optimization</a> covers images, apps and scripts together, and <a href="../shopify-mobile-optimization/">mobile optimization</a> covers how photos look on small screens.</p>

<h2 id="alt">3. How do you write good alt text?</h2>
<p><strong>Short answer:</strong> Describe what is in the image in plain words, in 125 characters or fewer.</p>
<p>Shopify says alt text <a href="https://help.shopify.com/en/manual/products/product-media/add-alt-text" rel="noopener">describes the media as part of the product description, appears if the image fails to load and is read by assistive technology for visually impaired customers</a>. It also says it can help SEO. The page recommends keeping it brief and descriptive, with a maximum of 512 characters and 125 or fewer recommended. You can add it in the media editor in the product page or by CSV upload.</p>
<ul>
<li><strong>Good:</strong> "Green ceramic mug with a wooden handle on a kitchen counter".</li>
<li><strong>Weak:</strong> "mug" or "best cheap mug buy mug online".</li>
<li>Describe each angle differently so the alt text for the back view is not a copy of the front view.</li>
<li>Skip alt text on purely decorative images in your theme, not on product photos.</li>
</ul>

<h2 id="google">4. What does Google want from product images?</h2>
<p>Google's merchant listing guide says product markup needs at least one crawlable image of the marked up product, and that it <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing" rel="noopener">prefers multiple high resolution images at 16x9, 4x3 and 1x1</a>. For feeds, Google Merchant Center flags images that are too big and says to use <a href="https://support.google.com/merchants/answer/6183479" rel="noopener">an image with a resolution of less than 64 megapixels and a file size smaller than 16 MB</a>, but Shopify allows files up to 20 MB, so a very large upload could break Google's limit. That is another reason to export smaller. See our guide to <a href="../shopify-product-structured-data/">Shopify product structured data</a> for the rest of the markup.</p>

<h2 id="shots">5. What should every product have?</h2>
<p>These are our recommendations from store audits, not a rule from Shopify or Google.</p>
<ol>
<li><strong>A clean main image.</strong> The product alone, well lit, filling the frame, on a plain background.</li>
<li><strong>Several angles.</strong> Front, back, side and any detail a buyer would pick up and check.</li>
<li><strong>Scale.</strong> The product in a hand or next to a familiar object, so size is obvious.</li>
<li><strong>In use.</strong> A lifestyle shot that shows the product in its setting.</li>
<li><strong>Variants.</strong> One image per colour or style, linked to the variant so the photo changes when it is chosen.</li>
<li><strong>Close ups.</strong> Material, stitching, texture or label, where buyers look for quality.</li>
<li><strong>Short video.</strong> A few seconds showing movement, which photos cannot.</li>
</ol>
<p>Check the first image on your phone in a collection grid. If the product is hard to recognise at thumbnail size, reshoot it before adding more angles. Want a second opinion on your product pages? Run the <a href="../../audit.html">free store audit</a> or <a href="../../contact.html">send us your store link</a>.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Should I upload PNG or JPEG?</h3>
<p>Shopify says PNG is best and then JPEG. A photo saved as PNG can be much larger than a JPEG of the same image, so compare file sizes and check the store speed after changing format.</p>
<h3>What is the maximum Shopify image size?</h3>
<p>Up to 5000 x 5000 px or 25 megapixels and smaller than 20 MB, according to Shopify's current help page. You rarely need more than the recommended 2048 x 2048 px.</p>
<h3>Does alt text help SEO?</h3>
<p>Shopify says it can. Its main job is accessibility, so write it for people first.</p>
<h3>How many images should a product have?</h3>
<p>The Shopify page we read does not give a number, so use what buyers need to decide. Our shot list above is a practical start.</p>
""",
},
{
"slug": "shopify-product-structured-data",
"ctitle": "Shopify product structured data for Google",
"chi": ["structured data"],
"title": "Shopify Product Structured Data: What Google Needs to Show Price and Availability",
"cover": "SCHEMA", "hi": ["Structured", "Data"], "tag": "SEO",
"desc": "What product structured data does a Shopify store need? See the fields Google requires, what Shopify's themes output, how to test it, common mistakes and what markup cannot do.",
"mins": 8, "date": "2027-01-01",
"body": f"""
<p>Product structured data is code on a product page that tells Google the name, image, price, currency and availability of an item in a format it can read. A Shopify product page needs a product name, an image and an offer with a price above zero and a three letter currency code to be eligible for Google's merchant listing results. Most Shopify themes already output this markup, so the job is usually to check it, not to write it.</p>
<p>Everything below comes from Google Search Central and Shopify developer documentation, checked on 1 January 2027. Markup makes a page eligible for richer results. It does not guarantee them, and it does not change how you rank.</p>

<h2 id="types">1. Which product markup does Google use?</h2>
<p>Google describes <a href="https://developers.google.com/search/docs/appearance/structured-data/product" rel="noopener">two main classes</a>. Product snippets are for pages where people cannot buy the product directly, such as reviews. Merchant listings are for pages where customers can buy from you, and have more options for detail such as shipping and return policy. Google says that adding the required merchant listing properties can also make a page eligible for product snippets. A Shopify store should follow the merchant listing rules.</p>

<h2 id="fields">2. Which fields are required, and which help?</h2>
{_table(["Field", "Status", "What it is"], [
 ("name", "Required", "The product name"),
 ("image", "Required", "One or more crawlable image URLs that show the product"),
 ("offers", "Required", "An Offer, not an AggregateOffer, for merchant listings"),
 ("price", "Required", "Must be greater than zero"),
 ("priceCurrency", "Required", "A three letter ISO 4217 code, such as USD or EUR"),
 ("availability", "Recommended", "A value such as InStock"),
 ("shippingDetails and hasMerchantReturnPolicy", "Recommended", "Google suggests a site wide policy on the organization, with overrides only per product"),
 ("aggregateRating and review", "Recommended", "Only from real reviews shown on the page"),
 ("brand, sku, gtin", "Recommended", "Use the most specific identifier you have"),
])}
<p>The requirements and the list of recommended properties are in Google's <a href="https://developers.google.com/search/docs/appearance/structured-data/merchant-listing" rel="noopener">merchant listing guide</a>. It also says <code>priceValidUntil</code>, if you use it, must not be a past date, because a past date can stop the listing from displaying.</p>

<h2 id="shopify">3. What does Shopify output for you?</h2>
<p>Shopify's Liquid has a <a href="https://shopify.dev/docs/api/liquid/filters/structured_data" rel="noopener">structured_data filter</a> that converts a product into schema.org JSON-LD. Its documentation says a product with no variants outputs as a Product, and a product with variants outputs as a ProductGroup. The output includes the name, image, url and an offers block with price, currency and availability. The filter takes no parameters, so you change what it prints by editing the product in the Shopify admin, and the documentation says to write your own JSON-LD in the theme if you need a different structure. Its example output shows empty category and description fields, so fill those in on the product where you can.</p>
<p>Shopify's documentation shows the filter in use in its Horizon theme, but apps and older themes can add their own markup as well. Two competing blocks can disagree on price or availability, so test what your live page actually outputs.</p>

<h2 id="rules">4. What are Google's rules for markup?</h2>
<ul>
<li><strong>Markup must match the page.</strong> Google's policy says <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies" rel="noopener">not to mark up content that is not visible to readers</a> and not to use structured data to mislead, including fake reviews.</li>
<li><strong>One product per page.</strong> The merchant listing guide says to use one product per page or variants of the same product, and that category or listing pages do not qualify.</li>
<li><strong>Markup in the initial HTML.</strong> Google says markup generated by JavaScript can make crawling less frequent, so putting it in the initial HTML is recommended.</li>
<li><strong>JSON-LD is the recommended format.</strong></li>
<li><strong>No guarantee.</strong> Google says it does not guarantee that structured data will show up in results. A manual action for spammy markup means a page loses eligibility for rich results, not ranking.</li>
</ul>

<h2 id="test">5. How do you test it?</h2>
<ol>
<li>Paste a live product URL into Google's <a href="https://search.google.com/test/rich-results" rel="noopener">Rich Results Test</a> and fix errors first. Warnings about optional fields are lower priority.</li>
<li>Compare the price, currency and availability in the test result with what the page shows. Any mismatch is a bug to fix.</li>
<li>Use the URL Inspection tool in Search Console on a few product pages, and check that robots.txt, a noindex tag or a login is not blocking them.</li>
<li>Request a recrawl if the pages look right, and allow several days, as Google says to.</li>
<li>Submit your sitemap. Shopify creates one automatically.</li>
</ol>
<p>Google also says some experiences combine structured data with Merchant Center feeds, for example <a href="https://developers.google.com/search/docs/appearance/structured-data/product" rel="noopener">using feed pricing when the page markup has none</a>. Keep both consistent. If you are fixing a feed problem, our guides on <a href="../shopify-products-not-showing-on-google/">products not showing on Google</a> and <a href="../google-merchant-center-suspended/">a suspended Merchant Center account</a> go deeper.</p>

<h2 id="mistakes">6. What mistakes cause trouble?</h2>
<ul>
<li>Two apps or themes printing different prices for the same product.</li>
<li>Markup for reviews that do not appear on the page.</li>
<li>A sale price in the page but the old price in the markup, or the reverse.</li>
<li>Out of stock items still marked InStock.</li>
<li>Assuming markup will lift rankings. It helps Google understand the page, and the result may look richer, but a page with thin content still ranks like one.</li>
</ul>
<p>Not sure what your pages output? <a href="../../contact.html">Send us a product link</a> and we will check it, or start with the <a href="../../audit.html">free store audit</a>. See also our <a href="../shopify-product-page-seo/">product page SEO guide</a>.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Do I need an app for structured data?</h3>
<p>Usually not, because Shopify's filter already outputs product data in current themes. Add an app only for something your theme lacks, and test for duplicate markup afterwards.</p>
<h3>Will structured data get me price stars or rich results?</h3>
<p>It makes the page eligible. Google decides what to show, and says it does not guarantee any display.</p>
<h3>Where do reviews come from?</h3>
<p>From a review app that outputs real review markup, and only if those reviews show on the page. Never add review markup by hand for reviews that do not exist.</p>
<h3>How long until Google shows changes?</h3>
<p>Google says to allow several days after requesting a recrawl.</p>
""",
},
{
"slug": "shopify-google-analytics-4-setup",
"ctitle": "Google Analytics 4 for Shopify: setup and checks",
"chi": ["Analytics 4"],
"title": "Google Analytics 4 for Shopify: Setup, Key Events and a Check You Can Trust",
"cover": "GA4", "hi": ["Analytics", "GA4"], "tag": "Analytics",
"desc": "How to set up Google Analytics 4 on Shopify with the Google and YouTube app, which ecommerce events it sends, how to mark key events, how to check the data and what the retention setting means.",
"mins": 8, "date": "2027-01-01",
"body": f"""
<p>To set up Google Analytics 4 on Shopify, create a GA4 property and web data stream, install Shopify's Google and YouTube sales channel and follow the steps to add your GA4 tag. Shopify's help page says certain ecommerce events are then tracked automatically, and you do not have to connect Google Merchant Center to finish the tag setup. The harder part is trusting the numbers, so this guide ends with a short check you can run yourself.</p>
<p>Steps and figures below come from Shopify and Google help pages checked on 1 January 2027. Menus change, so follow the current wording in your admin.</p>

<h2 id="setup">1. How do you connect GA4 to Shopify?</h2>
<ol>
<li><strong>Create the property.</strong> In Google Analytics create a GA4 property and a web data stream for your store domain. Shopify's guide says to <a href="https://help.shopify.com/en/manual/reports-and-analytics/google-analytics/google-analytics-setup" rel="noopener">either create a new GA4 property or move an existing one</a> and to note the tag ID.</li>
<li><strong>Install the channel.</strong> Add the Google and YouTube app in Shopify. The same Shopify guide says you are prompted to install it during tag setup if it is missing.</li>
<li><strong>Follow Google's steps.</strong> Google's page <a href="https://support.google.com/google-ads/answer/12183125" rel="noopener">Shopify: Set up your Google tag</a> walks through connecting your Google account, choosing your events and confirming the Google tags.</li>
<li><strong>Link Google Ads if you run ads.</strong> Shopify lists linking your Analytics account to Google Ads as a later step. Google says that once Ads is linked, purchase, add to cart and checkout started are the suggested default conversion actions.</li>
</ol>
<p>Use one route to install the tag. A second copy added by hand or through a tag manager can double count events, which is a common reason orders look wrong. Our article on <a href="../shopify-orders-do-not-match-meta-ga4/">why Shopify orders do not match Meta or GA4</a> explains why the systems never agree exactly.</p>

<h2 id="events">2. Which events does it send?</h2>
<p>Shopify says certain ecommerce events are tracked automatically after setup, and that you can add other recommended or custom events manually. Google's page names four newer events the app sends: <code>view_item_list</code> when a collection is viewed, <code>remove_from_cart</code>, <code>view_cart</code> and <code>add_shipping_info</code> when shipping or address details are given at checkout. Together with the standard shopping events, these show where shoppers drop out.</p>

<h2 id="key">3. What is a key event?</h2>
<p>Google defines a key event as <a href="https://support.google.com/analytics/answer/9267568" rel="noopener">an event that measures an action that is particularly important to the success of your business</a>. Any collected event can be marked as one, and the key events then show in reports such as user acquisition and landing pages. For a store, the purchase is the obvious key event. Add begin checkout only if you want it in those reports, and keep the list short so it stays meaningful.</p>

<h2 id="check">4. How do you check it is working?</h2>
<ol>
<li><strong>Use a normal browser.</strong> Ad blockers, private modes and privacy settings can hide your visit from tracking.</li>
<li><strong>Walk the funnel.</strong> Open a collection, a product, add it to the cart and start checkout. Watch GA4 Realtime to see the events arrive.</li>
<li><strong>Place one small real order</strong> or a test order if your payment provider supports it, and confirm one purchase event with the right value and currency.</li>
<li><strong>Compare with Shopify.</strong> After a week, compare GA4 purchases with Shopify orders. They should be close, not identical, and a large gap means a setup problem.</li>
<li><strong>Look for duplicates.</strong> If GA4 shows more purchases than Shopify, suspect two tags.</li>
</ol>

<h2 id="retention">5. What does the data retention setting do?</h2>
<p>Google's retention page says standard properties can keep user level and event data for <a href="https://support.google.com/analytics/answer/7667196" rel="noopener">2 or 14 months</a>. It says the setting does not affect standard aggregated reports and only affects explorations and funnel reports. If you plan to compare year on year in explorations, check your setting and choose the longer period, since data older than the period is not available there.</p>

<h2 id="privacy">6. What about consent and privacy?</h2>
<p>If you sell to the EU or UK, you will usually need a consent banner before analytics cookies are set. Rules differ by country, so get advice for your markets. Our guide on <a href="../sell-to-germany-and-eu-from-shopify/">selling to Germany and the EU</a> lists the other EU setup items, and our own <a href="../../privacy.html">privacy page</a> explains what we collect.</p>
<p>Need a second pair of eyes on your tracking? <a href="../../contact.html">Send us your store link</a> or try the <a href="../../audit.html">free store audit</a>.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Do I still need a GA4 tag if Shopify has its own analytics?</h3>
<p>Shopify's reports show your store data. GA4 adds traffic source and behaviour analysis, and is what Google Ads uses. Many stores use both and treat Shopify as the source of truth for orders.</p>
<h3>Why does GA4 show fewer orders than Shopify?</h3>
<p>Blocked scripts, declined consent and browser privacy settings hide some visits. A small gap is normal. A large one needs a tag check.</p>
<h3>Do I need Google Tag Manager?</h3>
<p>Not to start. The Google and YouTube app covers the standard events. Use a tag manager only for something custom, and keep one route for each event.</p>
<h3>Should I connect Merchant Center at the same time?</h3>
<p>Shopify says you do not have to connect Merchant Center to complete the GA4 tag setup.</p>
""",
},
{
"slug": "how-to-choose-a-shopify-theme",
"ctitle": "How to choose a Shopify theme: free vs paid",
"chi": ["Shopify theme"],
"title": "How to Choose a Shopify Theme: Free vs Paid and What to Test First",
"cover": "THEME", "hi": ["Shopify", "Theme"], "tag": "Design",
"desc": "How to choose a Shopify theme: free versus paid themes, the price range, what Shopify says to check before buying, speed and Core Web Vitals figures, and a test plan with your own products.",
"mins": 8, "date": "2027-01-01",
"body": f"""
<p>To choose a Shopify theme, start with a free Shopify theme and test it with your own products, and pay for a theme only if its built in tools save more customization work or app costs than it costs. Shopify's theme guide says paid themes ranged from $100 to $500 as of November 2026, are a one time payment and are final sale, so test before you buy. A theme sets your layout, speed baseline and the features you can use without code, so the choice matters more than the colour palette.</p>
<p>Facts below come from <a href="https://www.shopify.com/au/blog/shopify-themes" rel="noopener">Shopify's theme guide</a>, dated 3 December 2026, and other Shopify help pages checked on 1 January 2027. Prices and theme counts change, so confirm them in the Theme Store.</p>

<h2 id="free-paid">1. Should you choose a free or a paid theme?</h2>
<p><strong>Short answer:</strong> Try free first. Pay only when a paid theme clearly removes work you would otherwise pay for.</p>
{_table(["", "Free themes", "Paid themes"], [
 ("Made by", "Shopify", "Independent developers, reviewed by Shopify before listing"),
 ("Cost", "Included with your plan", "From $100 to $500 as of November 2026, one time"),
 ("Licence", "Your store", "A lifetime licence for one store, and extra storefronts need separate licences"),
 ("Refunds", "Not applicable", "Final sale and non-refundable"),
 ("Support", "Shopify Support", "The developer, and standard support does not include custom development"),
 ("Count", "24 free themes", "The Theme Store had 1,395 themes in total in November 2026"),
])}
<p>Shopify says to choose paid <a href="https://www.shopify.com/au/blog/shopify-themes" rel="noopener">if its built in tools or design options would save enough customization work or app costs to justify the price</a>. It also notes that on the Starter plan only the Spotlight theme is available, and other themes need Basic or higher. Basic and higher plans include up to 60 minutes of complimentary design support for eligible changes.</p>

<h2 id="test">2. What should you test before you commit?</h2>
<p>Shopify's checklist is practical. Use it in this order:</p>
<ol>
<li><strong>Add the theme to your store and use your own products.</strong> Shopify says to test with your own photos, descriptions and variants, including a long product title, several options, search, filtering and editing the cart on mobile.</li>
<li><strong>Use the demo on desktop and mobile.</strong> The demo button has both views, but demos use perfect photos, so the test with your own products matters more.</li>
<li><strong>Read recent reviews.</strong> Look for repeated complaints about mobile layout, product options or support, and whether the developer replies.</li>
<li><strong>Check the update history.</strong> Open the version list and compare older complaints with later release notes.</li>
<li><strong>Ask the developer one question</strong> before you buy, and read the support policy.</li>
</ol>

<h2 id="speed">3. How much does a theme affect speed?</h2>
<p>Shopify says a Theme Store theme must have an average Lighthouse performance score of at least 60, and quotes Google's targets as largest contentful paint within 2.5 seconds, interaction to next paint within 200 milliseconds and layout shift below 0.1. In its November 2026 update, Shopify listed the share of stores passing all three Core Web Vitals as 96% for Local, 95% for Craft, 93.9% for Impact, 92.6% for Dawn and 90.1% for Horizon.</p>
<p>Shopify adds that those results are not from theme code alone, because apps and customizations also affect them. That matches what we see: the same theme can be quick on one store and slow on another. Read our guide on <a href="../shopify-speed-optimization/">Shopify speed optimization</a> and test the theme with your apps installed.</p>

<h2 id="apps">4. How do apps and theme features fit in?</h2>
<p>Shopify says Theme Store themes must support app blocks in their main and featured product sections, so you can place an app where you want it. It explains that app blocks can be <a href="https://help.shopify.com/en/manual/online-store/themes/theme-structure/extend/apps" rel="noopener">added, removed, repositioned and customized in the theme editor</a>, and that apps do not carry over automatically when you switch themes, so you must reactivate them. Features such as countdown timers, image hotspots and before and after sliders vary by theme, so check each listing against what you need.</p>
<p>Before you pay for a theme, list the apps you use today. A theme that already includes a feature can let you remove an app, and that saves a monthly fee and some page weight.</p>

<h2 id="switch">5. What should you plan when you switch themes?</h2>
<ul>
<li>Duplicate your live theme first, so you can roll back.</li>
<li>Expect to set up sections, menus and apps again on the new theme.</li>
<li>Re-check your tracking, structured data and checkout after the switch. See our guides on <a href="../shopify-google-analytics-4-setup/">GA4 for Shopify</a> and <a href="../shopify-product-structured-data/">product structured data</a>.</li>
<li>Run a test order on a phone before you publish.</li>
</ul>
<p>Unsure whether your problem is the theme or the offer? Our <a href="../shopify-redesign-or-optimize/">redesign or optimize guide</a> helps decide, and you can <a href="../../contact.html">send us your store link</a> for a view on your current theme.</p>

<h2 id="faq">Questions store owners ask</h2>
<h3>Is a paid theme faster than a free one?</h3>
<p>Not necessarily. Shopify's figures show free themes passing Core Web Vitals for most stores, and Shopify says results also depend on apps and customization. Test the theme on your own store.</p>
<h3>Do I pay monthly for a theme?</h3>
<p>No for Theme Store themes, which Shopify describes as a one time payment for a lifetime licence for one store. Apps you add may have monthly fees.</p>
<h3>Can I get a refund on a theme I do not like?</h3>
<p>Shopify says Theme Store purchases are final sale and non-refundable, so use the preview on your own products first.</p>
<h3>Which free theme should I start with?</h3>
<p>Shopify's guide lists Horizon, for stores that want to rearrange layouts often, among its free options. Preview two or three against your catalogue and compare speed and mobile checkout.</p>
""",
},
]
