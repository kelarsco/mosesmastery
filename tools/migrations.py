"""Website Migration hub + platform-to-Shopify pages. Rules: no invented results, clients, timelines or guarantees.
Each platform entry holds facts specific to that platform, so the pages are not copies of each other."""

# key, display name, short name used in nav, URL map rows (old pattern, new Shopify pattern), owner reasons, specific care points, extra faq
PLATFORMS = [
 dict(k="wix", n="Wix", hosted=True,
  why="Owners usually move from Wix when the store grows past what a website builder is meant to do: more products, more marketing tools, more sales channels, or a checkout they want more control over.",
  care=[("Design does not transfer", "Wix layouts cannot be exported. The store is rebuilt on a Shopify theme, so this is also the moment to improve the design."),
        ("Products come from a CSV", "Wix Stores lets you export products as a CSV file. We clean it up, map options to Shopify variants and re-upload images."),
        ("Wix apps and extras", "Wix Bookings, Members and similar features have no one to one match. We replace them with Shopify apps or a simpler setup."),
        ("Blog and pages", "Blog posts and pages are moved separately from products, so we keep their titles, descriptions and URLs in a redirect list.")],
  urls=[("/product-page/product-name", "/products/product-name"), ("/category/category-name", "/collections/category-name"), ("/post/post-title", "/blogs/news/post-title"), ("/about-us", "/pages/about-us")],
  faq=("Can I keep my domain if it is registered with Wix?", "Yes. You can keep the domain at Wix and point it to Shopify, or transfer the domain to another registrar. We plan the switch so the old store stays live until the new one is ready.")),
 dict(k="squarespace", n="Squarespace", hosted=True,
  why="Owners usually move from Squarespace when they want a larger app ecosystem, more product and variant control, or sales channels such as TikTok Shop and Google Merchant Center managed in one place.",
  care=[("Products from CSV", "Squarespace lets you export products as a CSV file. Variants and options are remapped to the Shopify structure."),
        ("Blog posts", "Squarespace exports blog content as an XML file. We convert posts into the Shopify blog and keep the original publish dates where possible."),
        ("Memberships and digital products", "Member areas and some digital product setups work differently on Shopify and are rebuilt with apps, so we scope them early."),
        ("Design", "Squarespace templates do not move. The store is rebuilt on a Shopify theme using your branding.")],
  urls=[("/shop/p/product-name", "/products/product-name"), ("/shop/c/category-name", "/collections/category-name"), ("/blog/post-title", "/blogs/news/post-title"), ("/about", "/pages/about")],
  faq=("Can you move products, a blog and email flows from Squarespace together?", "Yes, they are moved in separate steps. Products and blog posts are imported, and welcome and order emails are rebuilt in Shopify or your email tool because email automations do not export.")),
 dict(k="webflow", n="Webflow", hosted=True,
  why="Owners usually move from Webflow when ecommerce becomes the main business and they want a store platform built around products, checkout, inventory and apps, while keeping a strong brand design.",
  care=[("Design is rebuilt", "Webflow layouts and interactions cannot be exported to Shopify. We rebuild the look in a Shopify theme and keep what matters: brand, spacing and key page layouts."),
        ("CMS content", "Webflow CMS collections can be exported as CSV. Products go to Shopify products, and blog items go to the Shopify blog."),
        ("Marketing pages", "You can move the whole site to Shopify, or keep a Webflow marketing site on a separate address. We help you decide based on how often you edit it."),
        ("Animations", "Custom Webflow animations do not carry over. We recreate the useful ones with theme features and keep the page fast.")],
  urls=[("/product/product-name", "/products/product-name"), ("/category/category-name", "/collections/category-name"), ("/blog/post-title", "/blogs/news/post-title"), ("/about", "/pages/about")],
  faq=("Can I keep my Webflow marketing site and only move the store?", "Yes. Many brands keep the marketing site where it is and move only the shop. We set up the domain so shoppers move between both without confusion.")),
 dict(k="woocommerce", n="WooCommerce", hosted=False,
  why="Owners usually move from WooCommerce to stop managing hosting, plugin updates, security and speed themselves, and to get checkout, payments and apps in one hosted platform.",
  care=[("Variable products", "WooCommerce attributes become Shopify variants. Shopify allows up to three options per product, so products with more attributes need a plan."),
        ("Plugins become apps", "Subscriptions, bookings, memberships and custom fields rely on plugins. We list each plugin, then replace it with a Shopify feature or app."),
        ("Customers and orders", "Customers and past orders can be imported as records. Customer passwords cannot be moved, so customers set a new password after launch."),
        ("Custom fields", "Fields created with plugins such as ACF map to Shopify metafields when they are still needed.")],
  urls=[("/product/product-name/", "/products/product-name"), ("/product-category/category-name/", "/collections/category-name"), ("/post-title/", "/blogs/news/post-title"), ("/cart/ and /checkout/", "Shopify cart and checkout (no redirect needed)")],
  faq=("Will my WordPress blog be moved with my WooCommerce store?", "It can be. Posts can be moved into the Shopify blog, or the blog can stay on WordPress at a separate address. We recommend the option that keeps your search traffic safest.")),
 dict(k="wordpress", n="WordPress", hosted=False,
  why="Owners usually move from a WordPress site to Shopify when selling online has become the main goal and they want fewer plugins to maintain, with checkout, product pages and marketing tools built in.",
  care=[("Posts and pages", "Blog posts, pages and their titles and descriptions are moved to Shopify. Categories become tags, because the Shopify blog is simpler."),
        ("SEO plugin data", "Titles and descriptions from plugins such as Yoast or Rank Math are exported and added to Shopify so your search snippets stay consistent."),
        ("Plugin features", "Forms, popups and other plugin features are replaced with Shopify features or apps. We make a list before the build starts."),
        ("Keeping WordPress", "If your blog is large, it can stay on WordPress on a subdomain while the store moves. We weigh this against the SEO effect.")],
  urls=[("/post-title/", "/blogs/news/post-title"), ("/category/category-name/", "/blogs/news/tagged/category-name"), ("/about/", "/pages/about"), ("/shop/", "/collections/all")],
  faq=("Is Shopify a good place for a content heavy WordPress site?", "Shopify's blog handles regular articles well, but it is lighter than WordPress. If content is your main product, we may suggest keeping WordPress for the blog and moving only the store.")),
 dict(k="magento", n="Magento", hosted=False,
  why="Owners usually move from Magento to cut development and hosting overhead, and to stop depending on a developer for routine changes and updates.",
  care=[("Large catalogs", "Magento catalogs can be big and complex. We import in stages and check counts for products, variants and images after each stage."),
        ("Custom attributes", "Magento attributes map to Shopify product fields or metafields. We decide which ones are needed for filtering and which can be dropped."),
        ("Store views and languages", "Multiple store views, currencies and languages are planned with Shopify Markets and translation apps."),
        ("Customer groups and pricing rules", "Customer group pricing and complex rules do not move one to one. We scope how Shopify will handle them before the quote.")],
  urls=[("/product-name.html", "/products/product-name"), ("/category-name.html", "/collections/category-name"), ("/blog/post-title", "/blogs/news/post-title"), ("/customer/account", "/account")],
  faq=("Can a large Magento catalog move to Shopify?", "Yes. Large catalogs are moved in batches and checked after each batch. The main work is in cleaning attributes and choosing which data you still need.")),
 dict(k="prestashop", n="PrestaShop", hosted=False,
  why="Owners usually move from PrestaShop to avoid module conflicts, version upgrades and hosting upkeep, and to get a store that is simpler to run day to day.",
  care=[("Combinations become variants", "PrestaShop combinations map to Shopify variants. As Shopify allows up to three options per product, we restructure products that use more."),
        ("Modules become apps", "Each module is listed, then replaced by a Shopify feature or app, or removed if it is no longer needed."),
        ("Languages and shops", "Multi language and multi shop setups are rebuilt with Shopify Markets and translations, with a clear plan for each language."),
        ("Product features", "Product features and filters become tags, metafields or collection filters, based on how shoppers actually search.")],
  urls=[("/12-product-name.html", "/products/product-name"), ("/5-category-name", "/collections/category-name"), ("/content/3-page-name", "/pages/page-name"), ("/blog/post-title", "/blogs/news/post-title")],
  faq=("PrestaShop uses numbers in URLs. Can those be redirected?", "Yes. We build a redirect list that matches each old numbered address to its new Shopify address, and load it into Shopify so old links and search results keep working.")),
 dict(k="shopware", n="Shopware", hosted=False,
  why="Owners usually move from Shopware to reduce the cost of custom development and maintenance, and to run their store on a hosted platform that their own team can manage.",
  care=[("Shopping Experiences", "Shopware layouts built with Shopping Experiences are rebuilt as Shopify theme sections. We keep the structure that works and simplify the rest."),
        ("Properties and variants", "Properties, options and cross selling data are mapped to Shopify variants, tags, metafields and related product setups."),
        ("Languages and legal pages", "Stores selling in German speaking markets need legal pages, price display and language setup checked. We review these with you before launch."),
        ("Shopware versions", "Shopware 5 and Shopware 6 export data differently. We check your version first and plan the import from there.")],
  urls=[("/category-name/product-name", "/products/product-name"), ("/category-name/", "/collections/category-name"), ("/blog/post-title", "/blogs/news/post-title"), ("/page-name", "/pages/page-name")],
  faq=("Shopware URLs depend on settings. How do you handle that?", "We crawl your live store to get the real list of addresses, not a guess based on defaults, and build the redirect list from that crawl.")),
 dict(k="opencart", n="OpenCart", hosted=False,
  why="Owners usually move from OpenCart when extensions, hosting and upgrades take more time than selling does, or when the theme no longer matches the brand.",
  care=[("Extensions become apps", "Each OpenCart extension is listed and replaced with a Shopify feature or app, or removed."),
        ("Old style URLs", "Many OpenCart stores use addresses such as index.php?route=product/product&product_id=12. These are mapped to new Shopify addresses in the redirect list."),
        ("Product options", "OpenCart options are converted to Shopify variants, with a plan for products that use more than three options."),
        ("Theme", "OpenCart themes do not carry over. The design is rebuilt on a Shopify theme.")],
  urls=[("/index.php?route=product/product&product_id=12", "/products/product-name"), ("/index.php?route=product/category&path=20", "/collections/category-name"), ("/product-name (if SEO URLs are on)", "/products/product-name"), ("/index.php?route=information/information&information_id=4", "/pages/page-name")],
  faq=("My OpenCart store has no clean URLs. Is redirecting still possible?", "Yes. Shopify's redirect tool works with full old addresses including the part after the question mark, and we map the important ones by crawling your store.")),
 dict(k="bigcommerce", n="BigCommerce", hosted=True,
  why="Owners usually move from BigCommerce when they want a larger app ecosystem, simpler day to day editing, or tighter links with sales channels such as TikTok Shop and Google.",
  care=[("Products and options", "BigCommerce products export to CSV. Options and modifiers are remapped to Shopify variants, with a plan for products that have more than three options."),
        ("Short URLs", "BigCommerce product addresses often sit at the top level of the domain. Shopify uses /products/ in front, so a full redirect list is needed."),
        ("Customers and orders", "Customers and past orders can be imported as records. Customer passwords cannot be moved."),
        ("Apps and channels", "We list your BigCommerce apps and channels and set up the Shopify equivalents before launch.")],
  urls=[("/product-name/", "/products/product-name"), ("/category-name/", "/collections/category-name"), ("/blog/post-title/", "/blogs/news/post-title"), ("/page-name/", "/pages/page-name")],
  faq=("Can I move from BigCommerce without taking my store offline?", "Yes. The new store is built and tested while the old one keeps selling. Only the final domain switch needs a short, planned window.")),
 dict(k="square", n="Square", hosted=True,
  why="Owners usually move from Square Online when they want more design control, stronger marketing and SEO tools, and an online store that can grow beyond a basic setup.",
  care=[("Square item library", "Products live in your Square catalog, which can also power your in person sales. We decide with you whether Square stays for in person payments or Shopify handles both."),
        ("Payments", "Online payments change when you move. We set up the payment options available in your country and test checkout before launch."),
        ("Catalog export", "Items are exported from Square as a spreadsheet, cleaned up, and imported to Shopify with their images and options."),
        ("Design", "Square Online pages are rebuilt on a Shopify theme, since the design cannot be exported.")],
  urls=[("/product/product-name/ID", "/products/product-name"), ("/shop/category-name/ID", "/collections/category-name"), ("/about", "/pages/about"), ("/s/order", "Shopify cart and checkout (no redirect needed)")],
  faq=("Can I keep using Square in my physical shop?", "Often yes, but it depends on your setup. We review whether you keep Square for in person sales or move to Shopify POS, and plan the stock sync around that choice.")),
 dict(k="ebay", n="eBay", mkt=True,
  why="Sellers usually move from eBay to Shopify when they want a store of their own: their own brand and customer relationships, their own prices and policies, and no marketplace fees or rules deciding how the shop looks.",
  care=[("Listings from a report", "eBay lets sellers download listings as a spreadsheet from Seller Hub. We clean titles, rebuild descriptions, map variations to Shopify variants and re-upload images in the quality Shopify needs."),
        ("Buyers stay on eBay", "eBay does not hand over your buyers' contact details for marketing, so a Shopify store starts with an empty customer list. We set up the email and pop-up capture to start building your own list from day one."),
        ("Feedback does not move", "Your eBay feedback score and reviews stay on eBay. The new store starts fresh, so we plan how to collect reviews from your first Shopify customers."),
        ("Selling on both", "Many sellers keep eBay open while the new store grows. We can set up a marketplace connector so stock stays in step across both, or move fully. We agree this with you before building."),
        ("eBay rules about links", "eBay restricts pointing buyers away from eBay inside listings and messages. We plan how you promote the new store, such as packaging inserts, email and social, so you stay within eBay's rules.")],
  urls=[("ebay.com/itm/ITEM-ID", "Stays on eBay. It cannot be redirected, because eBay owns that address"), ("Your eBay Store address", "Stays on eBay. Point new traffic to your own domain instead"), ("Your own domain (if you have one)", "Connected to Shopify, so there is nothing old to redirect"), ("Product titles and descriptions", "Rewritten on Shopify so the new pages can be found in Google")],
  faq=("Can I keep selling on eBay while I open a Shopify store?", "Often yes. It depends on eBay's rules for your account and category. We review your setup with you, then either connect both so stock stays in sync or plan a full move.")),
 dict(k="shopify", n="Shopify", hosted=True, s2s=True,
  why="Owners move from one Shopify store to another for several reasons: a new brand or company, merging two stores, moving to another region or currency setup, upgrading to Shopify Plus, or taking over a store from another agency.",
  care=[("Products and collections", "Products, variants, images, collections and metafields are exported and imported with their handles kept the same, so product addresses stay identical."),
        ("Theme and settings", "The theme and its settings are copied. Apps are reinstalled and configured again, since app data does not travel between stores by itself."),
        ("Customers and orders", "Customers and past orders can be imported as records. Customer passwords cannot be moved, so customers set a new password."),
        ("Gift cards, subscriptions and reviews", "Gift card balances, active subscriptions and reviews each need their own plan, so we scope them before the quote.")],
  urls=[("/products/product-name", "/products/product-name (same address if the handle is kept)"), ("/collections/collection-name", "/collections/collection-name"), ("/blogs/news/post-title", "/blogs/news/post-title"), ("oldstore.com (domain)", "newstore.com (301 at domain level, or move the domain)")],
  faq=("Can I move my domain from one Shopify store to another?", "Yes. A domain can be moved between Shopify stores. We time it so checkout, payments and tracking on the new store are tested first.")),
]

BASE_STEPS = [
 ("Audit", "We review your current store: products, URLs, apps, integrations, traffic sources and what actually earns revenue."),
 ("Plan and quote", "You get a written, fixed quote that lists what moves, what is rebuilt and what is left out."),
 ("Build on Shopify", "We set up the theme, products, collections, pages, payments, shipping and tax, and check the design on phones."),
 ("Move the data", "Products, customers, orders and content are imported in stages, with counts and samples checked after each stage."),
 ("Redirects and SEO", "We map old addresses to new ones, carry over titles and descriptions, and load the redirects into Shopify."),
 ("Test and launch", "Checkout, emails, tracking and speed are tested on the new store. Then the domain is switched at a planned time."),
 ("After launch", "We watch errors and search data for the first weeks and fix what comes up."),
]

def _t(rows, old_hdr):
    tr = "".join(f'<tr><td data-label="{old_hdr}"><code>{a}</code></td><td data-label="New Shopify address"><code>{b}</code></td></tr>' for a, b in rows)
    return f'<table class="stack"><thead><tr><th>{old_hdr}</th><th>New Shopify address</th></tr></thead><tbody>{tr}</tbody></table>'

def slug(pl): return f'{pl["k"]}-to-shopify-migration' if not pl.get("s2s") else "shopify-to-shopify-migration"
def title(pl): return f'{pl["n"]} to Shopify Migration'
HUB = "website-migration"

def link_list(rel="../"):
    li = f'<li><a href="{rel}{HUB}/">Migrate to Shopify overview</a></li>' + "".join(f'<li><a href="{rel}{slug(p)}/">{title(p)}</a></li>' for p in PLATFORMS)
    return f'<ul class="mig-list">{li}</ul>'

def _platform_page(pl):
    n = pl["n"]; s2s = pl.get("s2s"); A = "an" if n[0] in "AEIOU" or n == "eBay" else "a"
    what = ["Products, variants, images and prices", "Collections or categories", "Customers (as records; passwords cannot be moved)", "Past orders, where your platform can export them", "Blog posts and pages, with titles and descriptions", "A full list of redirects from old addresses to new ones"]
    secs = [
     (f"Why stores move from {n} to Shopify" if not s2s else "Why stores move from one Shopify store to another", f'<p>{pl["why"]}</p><p>A migration is a good time to fix what was holding the store back. We plan it so your products, content and search visibility move with you, and we tell you early what cannot move.</p>'),
     (f"What we move in {A} {n} to Shopify migration", "<ul>" + "".join(f"<li>{w}</li>" for w in what) + "</ul>"),
     (f"What needs extra care on {n}" if not s2s else "What needs extra care when moving between Shopify stores", "<ul>" + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in pl["care"]) + "</ul>"),
     ("Old addresses and redirects", f'<p>Shopify uses fixed address patterns such as /products/, /collections/, /pages/ and /blogs/. Your old addresses are mapped to them with permanent (301) redirects, so old links and search results still land on the right page. Typical patterns for {n} look like this, and we confirm the real ones by crawling your live store:</p>' + _t(pl["urls"], f"{n} address (typical)") + '<p>Rankings can still move for a few weeks after any migration, so we check search data after launch. We do not promise any ranking.</p>'),
     ("How the migration runs", "<ol>" + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in BASE_STEPS) + "</ol>"),
     ("Timeline and price", '<p>The timeline and price depend on the number of products, how much of the design is rebuilt, the number of languages and the apps you rely on. You receive both in a written fixed quote before work starts, and you can see how our pricing works on the <a href="../../pricing/">pricing page</a>.</p>'),
     ("What a migration cannot do", "<ul><li>Customer passwords cannot be moved to Shopify. Customers set a new password after launch.</li><li>Your old design is not copied. The new store is built on a Shopify theme.</li><li>Nobody can guarantee rankings or sales after a move.</li></ul>"),
     ("Other migrations to Shopify", link_list()),
    ]
    if pl.get("mkt"):
        what = ["Product listings, variations, images and prices", "Collections built from your eBay categories", "A fresh customer list setup (eBay does not share buyer contact details)", "Policies, shipping and returns set up on Shopify", "Product titles and descriptions rewritten for Google search", "Store pages such as About, contact and policies"]
        secs[1] = (f"What we move in {A} {n} to Shopify migration", "<ul>" + "".join(f"<li>{w}</li>" for w in what) + "</ul>")
        secs[6] = ("What a migration cannot do", "<ul><li>eBay feedback, reviews and buyer contact details cannot be moved.</li><li>eBay listing addresses cannot be redirected to your new store.</li><li>Nobody can guarantee rankings or sales after a move.</li></ul>")
    if pl.get("mkt"):
        secs[3] = ("Your old eBay addresses", f'<p>Your eBay listings live on eBay, so they cannot be redirected to Shopify. What we can do is make the new store findable on its own: clear product titles, descriptions and page titles, a sitemap sent to Google, and your brand pages set up from day one.</p>' + _t(pl["urls"], "eBay address (typical)") + '<p>A new store has no search history, so traffic builds over time. We do not promise any ranking or sales.</p>')
    faqs = [
     (f"How long does {A} {n} to Shopify migration take?" if not s2s else "How long does a Shopify to Shopify migration take?", "It depends on catalog size, how much of the design is rebuilt and which apps you use. We confirm the timeline in your written quote after reviewing your store."),
     ((f"Will I lose my Google rankings when I leave {n}?" if not s2s else "Will I lose my Google rankings when I change Shopify stores?") if not pl.get("mkt") else "Will my eBay listings rank on my new store?", "Rankings do not carry over from eBay, because eBay listings are not on your own domain. The new store starts fresh and we set up the titles, descriptions and technical basics so it can be found. We do not guarantee rankings.") if pl.get("mkt") else
     (f"Will I lose my Google rankings when I leave {n}?" if not s2s else "Will I lose my Google rankings when I change Shopify stores?", "Rankings can move for a few weeks after any migration. We reduce the risk by keeping page titles, descriptions and content, and by redirecting every important old address. We do not guarantee rankings."),
     (("Can customers and past orders be moved?", "Customers and past orders can usually be imported as records. Customer passwords cannot be moved, so customers set a new password the first time they sign in.") if not pl.get("mkt") else ("Can I bring my eBay buyers and feedback with me?", "No. eBay keeps buyer contact details and feedback on eBay. Your Shopify store starts with its own customer list, and we set up email capture and review collection so you can build both from your first sale.")),
     pl["faq"],
     ("How much does it cost?", "You receive a fixed quote after we review your store. The price depends on catalog size, design work, languages and apps. See the pricing page for how quotes work."),
    ]
    h1 = f"{n} to Shopify migration" + (" services" if not s2s else " services")
    return {
     "slug": slug(pl), "nav": title(pl), "title": title(pl) + " Services",
     "stitle": f"{title(pl)} Services | Moses Mastery",
     "h1": h1,
     "desc": (f"Move your store from {n} to Shopify with products, customers, content and redirects handled. Fixed quote before work starts. Moses Mastery." if not s2s else "Move products, customers, content and your theme from one Shopify store to another, with redirects and a fixed quote. Moses Mastery."),
     "lead": ("Moving from eBay to Shopify gives you a store of your own. We move your product listings, rebuild the brand on a Shopify theme, set up payments, shipping and policies, and test checkout before you launch." if pl.get("mkt") else f"Moving from {n} to Shopify should not mean losing products, customers or search traffic. We move your catalog and content, rebuild the design on Shopify, redirect your old addresses and test checkout before the domain switches." if not s2s else "Moving to a new Shopify store should not mean starting from zero. We move your catalog, content and theme, set up redirects and test checkout before the domain switches."),
     "sections": secs, "faqs": faqs,
     "related": ["shopify-agency-or-freelancer", "shopify-store-design-cost"],
    }

try:
    from migration_pages import PAGES as _OWN
except ImportError:
    from tools.migration_pages import PAGES as _OWN

def _page(pl):
    """The shared template, unless the platform has its own text in migration_pages.py."""
    page = _platform_page(pl)
    if pl["k"] in _OWN: page.update(_OWN[pl["k"]], more=False)
    if pl["k"] == "bigcommerce":  # platform specific guides, linked from the service page
        page["related"] = ["bigcommerce-open-payment-provider-fee", "bigcommerce-to-shopify-seo-redirects", "bigcommerce-to-shopify-what-transfers"]
    return page

def build_all():
    hub = {
     "slug": HUB, "nav": "Website Migration", "title": "Website Migration to Shopify",
     "stitle": "Website Migration to Shopify: All Platforms | Moses Mastery",
     "h1": "Website migration to Shopify",
     "desc": "Website migration to Shopify from Wix, Squarespace, WooCommerce, Magento, BigCommerce and more. Products, content and redirects moved with a fixed quote. Moses Mastery.",
     "lead": "We migrate online stores and websites to Shopify. That means your products, customers, content and old addresses move to the new store, the design is rebuilt on Shopify and checkout is tested before you go live.",
     "sections": [
      ("Choose your platform", "<p>Pick the platform you are moving from. Each page lists what moves, what needs extra care and how your old addresses are redirected.</p>" + link_list()),
      ("What every migration includes", "<ul><li><strong>Store audit.</strong> What you sell, what earns, which apps and integrations you use.</li><li><strong>Data move.</strong> Products, variants, images, collections, customers, past orders where possible, pages and blog posts.</li><li><strong>Design on Shopify.</strong> A theme built for your brand and checked on phones.</li><li><strong>Redirects and SEO.</strong> Old addresses mapped to new ones with 301 redirects, with page titles and descriptions carried over.</li><li><strong>Payments, shipping and tax</strong> set up and tested.</li><li><strong>Launch and aftercare.</strong> A planned domain switch and fixes in the first weeks.</li></ul>"),
      ("How a migration runs", "<ol>" + "".join(f"<li><strong>{a}.</strong> {b}</li>" for a, b in BASE_STEPS) + "</ol>"),
      ("What cannot be moved", "<ul><li>Customer passwords. Customers set a new password after launch.</li><li>Your old design. It is rebuilt on a Shopify theme.</li><li>Plugin or app features that Shopify does not offer in the same way. These are replaced with apps or a simpler setup, and we list them before the quote.</li></ul><p>Rankings can move for a few weeks after any migration. We protect them with redirects and carried over metadata, and we do not guarantee rankings or sales.</p>"),
      ("Price and timeline", '<p>Each migration is quoted after we review your store. The price depends on the number of products, how much of the design is rebuilt, languages and apps. You get a fixed written quote before work starts. See <a href="../../pricing/">how our pricing works</a>.</p>'),
     ],
     "faqs": [
      ("Which platforms do you migrate to Shopify?", "Wix, Squarespace, Webflow, WooCommerce, WordPress, Magento, PrestaShop, Shopware, OpenCart, BigCommerce, Square, eBay and other Shopify stores. If your platform is not listed, send us the link and we will tell you what is possible."),
      ("Will my store go offline during migration?", "No. The new store is built and tested while the old one keeps selling. Only the final domain switch needs a short planned window."),
      ("Will I lose my SEO?", "Rankings can move for a few weeks after any migration. We keep titles, descriptions and content, redirect every important old address and check search data after launch. No one can guarantee rankings."),
      ("Can customers log in with their old passwords?", "No. Shopify cannot import passwords. Customers are invited to set a new one."),
      ("What does a migration cost?", "You receive a fixed quote after we review your store. See the pricing page for what affects the price."),
      ("Can you also improve the design while migrating?", "Yes. The design is rebuilt on Shopify anyway, so it is the best moment to improve product pages, navigation and mobile layout."),
     ],
     "related": ["shopify-agency-or-freelancer", "shopify-store-design-cost"],
     "drop": True,
    }
    return hub, [_page(p) for p in PLATFORMS]

HUB_PAGE, MIGRATIONS = build_all()
