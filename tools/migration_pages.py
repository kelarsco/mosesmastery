"""Platform specific migration pages (they replace the shared template in migrations.py for the platforms listed here).
Rules: every section must be true of this platform only, so no two pages read alike. No invented clients, results,
timelines or guarantees. Facts come from the platform's own help pages, Shopify's Help Center and Google, linked in the text.
Last checked against those pages: 28 December 2026."""

def _a(url, text): return f'<a href="{url}" target="_blank" rel="noopener noreferrer">{text}</a>'

def _stack(head, rows):
    """Table that turns into labelled cards on phones (see table.stack in css/blog.css)."""
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f'<td data-label="{l}">{c}</td>' for l, c in zip(head, r)) + "</tr>" for r in rows)
    return f'<table class="stack"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'

def _c(t): return f"<code>{t}</code>"

SH = "https://help.shopify.com/en/manual/"
SH_WIX = SH + "migrating-to-shopify/migrating-from-wix"
SH_REDIR = SH + "online-store/menus-and-links/url-redirect"
SH_VARIANTS = SH + "products/variants/add-variants"
SH_ACCOUNTS = SH + "customers/customer-accounts/new-customer-accounts"
SH_B2B = SH + "b2b/getting-started/plan-features"
SH_VAT = SH + "taxes/shopify-tax/vat-invoices"
SH_LANG = SH + "international/languages/manage-languages"
WIX = "https://support.wix.com/en/article/"
PS_SEO = "https://build.prestashop-project.org/prestashop-specs/1.7/broader-topics/seo-rules-and-behaviours.html"
PS_EOL = "https://build.prestashop-project.org/news/2023/178-in-extended-support-phase/"
PS_9 = "https://build.prestashop-project.org/news/2025/prestashop-9-0-available/"
PS_SQL = "https://docs.prestashop-project.org/1.7-documentation/user-guide/configuring-shop/advanced-parameters/database/sql-manager"
GOOGLE_MOVE = "https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes"

PAGES = {}

# ---------------------------------------------------------------- Wix
PAGES["wix"] = {
"lead": "Your Wix products can leave in a spreadsheet. Your blog, your page designs and your digital products cannot. This page shows what comes out of Wix, what has to be rebuilt by hand, and the steps that go wrong when a Wix plan is cancelled too early.",
"sections": [
("What Wix lets you take with you", "<p>Wix has an export button for some things and nothing for others. Knowing which is which decides how much work your move really is.</p>" + _stack(["In your Wix dashboard", "Can it be exported?", "How it reaches Shopify"], [
 ["Physical products", f"Yes, as a CSV file with {_a(WIX + 'wix-stores-exporting-products', 'up to 5,000 rows per file')}", "Shopify can read the Wix file. We correct it first, because options, weights and extra fields need attention."],
 ["Digital products", "No. Wix says this export is not supported", "Each one is created again in Shopify and the download file is attached with an app."],
 ["Store categories", "Only as a label on each product", "They arrive in Shopify as product tags. We build collections that fill themselves from those tags."],
 ["Contacts", "Yes, by the site owner, up to 50,000 at a time", "Columns are matched to Shopify's customer file, and marketing permission is kept exactly as each person gave it."],
 ["Orders", f"Yes, {_a(WIX + 'exporting-orders-3126323', 'as a CSV file')} with times in UTC", "Shopify has no built in order import, so an import app is needed, or you keep the file as your archive."],
 ["Blog posts", f"No. Wix says {_a(WIX + 'wix-blog-request-exporting-blog-posts-to-other-platforms', 'exporting posts to other platforms')} is not possible", "Posts are copied across one at a time, with their pictures, titles and descriptions."],
 ["Page designs", "No", "Pages are designed again in a Shopify theme."],
])),
("Four things that catch Wix store owners out", f"""<ol><li><strong>Closing Wix before the pictures are copied.</strong> The Wix file holds links to your photos, not the photos themselves. Shopify collects each picture from Wix while it imports, so {_a(SH_WIX, "Shopify tells you to import before you close the Wix store")}. Cancel first and you get products without photos.</li>
<li><strong>Products with four or more options.</strong> Wix allows {_a(WIX + "wix-stores-limits-recommended-guidelines", "six options on a product")}. Shopify allows {_a(SH_VARIANTS, "three")}. A candle sold by size, scent, wick and lid arrives as one single product with no choices at all. We decide with you which options stay as variants and which become a text box, a separate product or a bundle.</li>
<li><strong>Details that disappear quietly.</strong> Ribbons such as &ldquo;New&rdquo; turn into tags, custom text boxes are dropped, and extra info sections have to be moved by hand. Shipping weights must be in grams. We check these on a sample of products before importing the rest.</li>
<li><strong>The old shop page.</strong> Many Wix sites have a page at {_c("/shop")}. Shopify keeps that address for itself and {_a(SH_REDIR, "will not redirect from it")}. The same is true of {_c("/services")}. If yours gets visitors, we change the links that lead there, such as your social profiles, Google Business Profile and emails.</li></ol>"""),
("Wix features that are not part of the shop", "<p>Plenty of Wix sites do more than sell products. List what you use before you ask anyone for a price, because this is where quotes grow.</p>" + _stack(["If you use", "What happens on Shopify"], [
 ["Wix Bookings", "Shopify has no calendar of its own. You add a booking app, or keep bookings on a separate address and sell products on Shopify."],
 ["Members area or paid plans", "Customer accounts are built in, but locked content and paid memberships need an app."],
 ["Wix Restaurants", "Menus and table orders do not move. If food ordering is most of your income, Shopify may be the wrong home for it."],
 ["Wix Forms and automations", "Contact forms are rebuilt. Welcome and cart emails are written again in Shopify or your email tool."],
 ["Velo code", "Custom code written for Wix does not run on Shopify. Each feature is replaced by an app or dropped."],
])),
("Your Wix domain and email", f"""<p>If you bought your domain from Wix, you do not have to transfer it on launch day. The calmer route is to leave it at Wix and {_a(SH + "domains/add-a-domain/connecting-domains/connecting-to-wix", "change two DNS records")} so it opens your Shopify store.</p>
<p>A full transfer can follow later. Three rules from {_a(WIX + "transferring-your-wix-domain-away-from-wix-2477749", "Wix")} matter:</p>
<ul><li>A domain cannot be transferred within 60 days of buying it, or of changing its owner details.</li>
<li>The transfer itself usually takes up to 7 days.</li>
<li>Business email stops working after a transfer until its mail (MX) records are added at the new company. We copy those records first.</li></ul>
<p>Before you cancel a Wix plan, check whether your domain and mailboxes are paid for separately.</p>"""),
("Where each Wix address goes", "<p>Wix puts products, categories and posts under its own words. These are the default ones. Wix also lets owners change them, so we take the real list from your site, not from this table.</p>" + _stack(["Wix address", "Shopify address"], [
 [_c("/product-page/linen-shirt"), _c("/products/linen-shirt")],
 [_c("/category/shirts"), _c("/collections/shirts")],
 [_c("/post/how-to-wash-linen"), _c("/blogs/news/how-to-wash-linen")],
 [_c("/about-us"), _c("/pages/about-us")],
 [_c("/shop"), "Cannot be redirected. Update the links that point to it"],
]) + f"""<p>Because Wix blog posts are copied by hand, they are the pages most often forgotten. If a post brings you visitors from Google, it goes to the top of our list. Google says moving a small or medium site {_a(GOOGLE_MOVE, "can take a few weeks")}, and positions can go up and down while that happens. We cannot promise any ranking.</p>"""),
("How we run a Wix move", """<ol><li><strong>Look inside Wix.</strong> You add us as a collaborator. We count products, options, posts and the Wix features you rely on.</li>
<li><strong>Send a fixed quote.</strong> It names what is imported, what is copied by hand and what you would lose.</li>
<li><strong>Import ten products.</strong> You check them on your phone. We only import the rest when those ten are right.</li>
<li><strong>Design the store.</strong> Home, collection and product pages are built in a Shopify theme while your Wix site keeps selling.</li>
<li><strong>Copy the blog and pages.</strong> Best visited first.</li>
<li><strong>Point the domain.</strong> Redirects are loaded, a real test order is placed, then the DNS records change.</li>
<li><strong>Keep Wix open for a while.</strong> You cancel only after photos, orders and email have been checked.</li></ol>"""),
("Should you stay on Wix?", """<p>Sometimes, yes. If you sell a handful of products beside a service, take bookings all day, or like designing pages by dragging things around, Wix may suit you better and moving would cost you money for little gain.</p>
<p>Moving makes sense when the shop has become the main business: you want more sales channels, more control over product options and stock, or apps that Wix does not have.</p>
<p>A small catalog with simple options is also something you can move yourself with the Shopify guide linked above. Where help pays off is many options, a blog that brings traffic, or a store that cannot afford a bad week.</p>"""),
("What we can show you", """<p>We have not published a Wix case study yet, so we will not pretend to have one. The closest published work is <a href="../../case-studies/nutritiongo/">NutritionGo</a>, a UK supplement seller we moved from eBay to a Shopify store of its own, including products, variants and images.</p>
<p>The price depends on how many products have complicated options, how many posts are copied and how much design you want. See <a href="../../pricing/">how our pricing works</a>. Using a different builder? Read about <a href="../squarespace-to-shopify-migration/">Squarespace</a>, <a href="../webflow-to-shopify-migration/">Webflow</a> or <a href="../website-migration/">all platforms</a>.</p>"""),
],
"faqs": [
 ("Can I move from Wix to Shopify myself?", "Yes, if your catalog is small and products have three options or fewer. Export your products from Wix, import the file into Shopify, check the photos and set up redirects before you connect the domain. Copying a blog and fixing products with many options takes the most time."),
 ("Will my Wix design look the same on Shopify?", "Not exactly. Wix layouts cannot be exported. We rebuild the look with your logo, colors, fonts and photos in a Shopify theme, and use the chance to improve what did not work on phones."),
 ("Can my Wix blog be moved?", "Yes, but not with an export, because Wix does not offer one for posts. Each post is copied to the Shopify blog with its pictures, title and description, and the old /post/ address is redirected."),
 ("When can I cancel my Wix plan?", "After the products and photos are inside Shopify, your orders are saved, your email works and the domain opens the new store. Cancelling earlier can leave you with missing product photos."),
 ("Can I keep a domain I bought from Wix?", "Yes. It can stay registered with Wix and point to Shopify, or be transferred later. A domain bought or changed in the last 60 days has to wait before it can be transferred."),
 ("Will my customers need a new password?", "Shopify's current customer accounts do not use passwords. Customers enter their email address and receive a six digit code, so there is no old Wix password to move or reset."),
],
}

# ---------------------------------------------------------------- PrestaShop
PAGES["prestashop"] = {
"lead": "PrestaShop is free to download, but you pay for hosting, modules, upgrades and the person who fixes it at night. We move the catalog out of the database, turn combinations into Shopify variants, find a replacement for each module you still need and redirect the numbered addresses.",
"sections": [
("Upgrade PrestaShop or leave it?", f"""<p>Most owners ask this question when a host drops an old PHP version or an upgrade breaks a module. If you run 1.7, waiting is the weakest choice: PrestaShop said its {_a(PS_EOL, "maintenance of 1.7.8 would end when version 9 was released")}, and {_a(PS_9, "version 9 is out")}. It needs PHP 8.1 or newer, and PrestaShop itself warns that some modules and themes may need updates.</p>""" + _stack(["Your situation", "What we would do"], [
 ["You have a developer you trust and modules built for your business", "Upgrade to a supported version. Rebuilding custom work on Shopify could cost more than it saves."],
 ["You want full control of the server and the code", "Stay. Shopify is hosted for you, and that is the trade."],
 ["You pay for fixes more often than for improvements", "Move. Hosting, security and updates stop being your job."],
 ["An upgrade quote includes a new theme and new modules", "Compare both quotes. You are paying for a rebuild either way."],
])),
("Getting your data out of PrestaShop", f"""<p>A PrestaShop product is not one row in one table. Its texts, combinations, stock, prices and pictures are stored separately and tied together by ID numbers. A simple product list from the back office leaves most of that behind.</p>
<p>We work from a copy of your database, so the live shop is not touched. PrestaShop's own {_a(PS_SQL, "SQL Manager")} can also save queries as CSV files. It only reads data and hides passwords, which makes it a safe way to check our counts against yours.</p>
<p>Before the import we remove what should not travel: disabled products from years ago, empty categories, test orders and spam accounts. A shop that has run for years tends to collect all four.</p>"""),
("What PrestaShop calls it, and what Shopify calls it", "<p>The two systems describe a product differently. This is the part of the plan that needs the most thought.</p>" + _stack(["PrestaShop", "Shopify", "Watch out for"], [
 ["Attributes and combinations", "Options and variants", f"Shopify allows {_a(SH_VARIANTS, 'three options and 2,048 variants')} per product. Anything above that is split or simplified."],
 ["Features, such as material or skin type", "Metafields", "Set up well, these also become the filters on your collection pages."],
 ["Customization fields", "Extra fields on the product page", "Text boxes and file uploads need theme work or an app. They are not part of the import."],
 ["Trade prices by customer group", "B2B catalogs", f"{_a(SH_B2B, 'Up to three active catalogs')} on Basic, Grow and Advanced. Catalogs for a single company need Shopify Plus."],
 ["Packs", "Bundles", "Stock for each item in the pack has to be tested after the move."],
 ["Multistore", "Markets, or separate stores", "Different countries can often share one store. Different brands usually cannot."],
 ["CMS pages", "Pages", "Terms, delivery and returns also need to be added to Shopify's policy settings."],
])),
("A decision for every module", f"""<p>We ask for your full module list and mark each one: built into Shopify, replaced by an app, or no longer needed. Apps often cost money every month, so you see that total before you decide to move. Three deserve an early look:</p>
<ul><li><strong>Invoices.</strong> PrestaShop shops are used to a PDF invoice for each order. On Shopify, {_a(SH_VAT, "VAT invoices")} for EU and UK orders have to be switched on. Customers find them on the order page, they are not emailed for you, and Portugal is not covered. Some shops need an invoicing app instead. Ask your accountant what your country requires.</li>
<li><strong>Bank payments.</strong> If your bank gave you a PrestaShop payment module, there may be no Shopify version. We check which payment providers work in your country before anything is built.</li>
<li><strong>Carriers and pickup points.</strong> Relay points, delivery slots and weight tables come from modules, so we test each one with real addresses.</li></ul>"""),
("Numbered addresses and how they are redirected", f"""<p>PrestaShop puts ID numbers in its links. Its {_a(PS_SEO, "standard product address")} can also contain the category, the combination number and the barcode, so one product may be known to Google under several addresses.</p>""" + _stack(["PrestaShop address", "Shopify address"], [
 [_c("/shoes/27-canvas-trainer.html"), _c("/products/canvas-trainer")],
 [_c("/shoes/27-184-canvas-trainer.html"), _c("/products/canvas-trainer") + " (combination 184 of the same shoe)"],
 [_c("/9-shoes"), _c("/collections/shoes")],
 [_c("/brand/3-brand-name"), _c("/collections/brand-name")],
 [_c("/content/4-about-us"), _c("/pages/about-us")],
 [_c("/index.php?id_product=27"), "Not reliable. Shopify says links with a question mark may not work as expected"],
]) + f"""<p>We collect the addresses from your sitemap, Search Console and server logs, then join them to products by ID number. That is quicker and safer than matching names. Shopify accepts {_a(SH_REDIR, "up to 100,000 redirects")} on its standard plans, which is enough for most catalogs even with every combination listed.</p>"""),
("Shops in more than one language", f"""<p>PrestaShop often adds a language code to every address, including the main language, for example {_c("/en/27-canvas-trainer.html")} and {_c("/fr/27-chaussure-toile.html")}. Shopify leaves the main language without a code and adds folders for the others.</p>
<p>So both versions need their own redirect, and each must land on the right language. Translated product texts and {_a(SH_LANG, "translated addresses")} can be imported from a file, which means your existing translations are kept and not replaced by automatic ones. Shopify then adds the hreflang tags that tell Google which language is which.</p>"""),
("The order we work in", """<ol><li><strong>Copy and count.</strong> Database copy, module list, languages, and the number of products, combinations and customers.</li>
<li><strong>Map on paper.</strong> You approve how options, features, group prices and languages will look in Shopify, then you get a fixed quote.</li>
<li><strong>Trial import.</strong> One category, with the hardest products in it. Problems show up here, not on launch day.</li>
<li><strong>Theme, apps, payments and carriers.</strong> Built and tested while PrestaShop keeps taking orders.</li>
<li><strong>Final import.</strong> New customers, orders and stock changes since the trial are added just before the switch.</li>
<li><strong>Switch the domain.</strong> The old shop goes into maintenance mode, so nobody orders in the wrong place.</li>
<li><strong>Watch the missing page reports.</strong> Any old address we did not expect gets a redirect.</li></ol>"""),
("Before you cancel the hosting", """<p>With PrestaShop, one hosting company often holds the shop, the domain and the mailboxes. End that contract and all three can go together. Move or renew the domain and email first.</p>
<p>Then keep a full copy of the database and files somewhere safe. You may need old orders and invoices for tax or warranty questions long after the shop has closed.</p>"""),
("Proof and price", """<p>We have no published PrestaShop case study yet, and we would rather say so. You can read how we handled another platform move, from eBay to Shopify, in the <a href="../../case-studies/nutritiongo/">NutritionGo case study</a>.</p>
<p>What moves the price most is the number of languages, custom modules and group prices. A large but tidy catalog can be easier than a small one full of exceptions. Our <a href="../../pricing/">pricing page</a> explains how a quote is built. Comparing similar systems? See <a href="../magento-to-shopify-migration/">Magento</a>, <a href="../woocommerce-to-shopify-migration/">WooCommerce</a> or the <a href="../website-migration/">migration overview</a>.</p>"""),
],
"faqs": [
 ("Does the move change or delete anything in my PrestaShop shop?", "No. We work from a copy. Your shop keeps selling until the domain is switched, and the old database stays untouched until you decide to remove it."),
 ("Why do I need redirects if the old shop is being deleted?", "Because Google, other websites and your customers' bookmarks still use the old addresses. Without redirects those visitors reach an error page. Google advises keeping redirects for at least a year."),
 ("Can combinations with their own price, stock and reference be moved?", "Yes. Each combination becomes a Shopify variant with its own price, SKU, barcode and stock. Products with more than three attributes are restructured first."),
 ("Can I keep my WordPress blog?", "Yes. It can stay on WordPress at an address such as blog.yourstore.com and be linked from the Shopify menu, or the posts can be moved into Shopify's own blog."),
 ("Do customers have to create new accounts?", "No. Their names, addresses and emails are imported. PrestaShop passwords cannot be moved, but Shopify's current accounts sign people in with a code sent by email, so they do not need one."),
 ("How long should I keep the old hosting?", "Until the domain, email, orders and invoices are confirmed safe elsewhere. We suggest a few weeks of overlap, and a permanent backup of the database after that."),
],
}
