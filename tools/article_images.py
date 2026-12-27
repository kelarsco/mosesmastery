"""Pictures inside blog articles.
IMAGES places each picture at the end of a section (by h2 id). build_blog.py calls insert() for every article.
Redraw the files in asset/blog/in/ with:  python3 tools/build_blog.py --pictures      (needs playwright + chromium)
Rules: every picture explains a point made in the text, text stays readable at 390 px, no invented results or figures.
The drawings are in tools/article_drawings.py. Photos live in tools/article-photos/. Sources: tools/article-photos/CREDITS.md."""
import html, os, re
from article_drawings import DRAW, STYLE
from article_drawings_questions import DRAW as _MORE
from covers import INK, in_brand
DRAW.update(_MORE)

# slug: [(h2 id, file name, width, height, alt text, caption)]
IMAGES = {
    "shopify-seo-guide": [
        ("keywords", "shopify-keyword-intent-example", 1200, 900,
         "Two example searches matched to page types: waterproof dog bed large goes to a collection or product page, how to wash a dog bed goes to a blog article",
         "Match each search to the page that answers it. Buyers need a page they can shop from, and learners need a guide."),
        ("structure", "shopify-store-structure-for-seo", 1200, 980,
         "Example Shopify store structure: homepage, then collections and blog, then dog bed products, with a guide linking to its collection",
         "A simple structure for an example pet store. Every product sits two clicks from the homepage, and the guide links to the collection it supports."),
        ("products", "shopify-product-page-seo-elements", 1200, 900,
         "Phone showing a dog bed product page with four numbered parts: photo with alt text, clear title, original description and an FAQ",
         "Four parts of a product page to get right before anything else."),
        ("meta", "shopify-title-tag-example", 1200, 890,
         "Two example search results compared: a vague title that says Home and Products, and a clear title that says Washable Dog Beds for Large Dogs",
         "The clear version tells the shopper what the page sells before they click."),
    ],
    "shopify-conversion-rate-optimization-checklist": [
        ("measure", "shopify-conversion-funnel-steps", 1200, 900,
         "Five steps in a Shopify store from visits to product views, add to cart, checkout and order, each step narrower than the last",
         "Compare each step with the one before it. The biggest drop is where to work first."),
        ("product-pages", "shopify-product-page-layout-mobile", 1200, 900,
         "Phone showing a canvas tote product page with the photo, name and price, color options and add to cart button numbered",
         "Everything a shopper needs to decide, close to the thumb."),
        ("photos", "product-photo-types-for-shopify", 1200, 1120,
         "Four product photos of a canvas tote bag: the whole bag, a close view of the handle, the bag carried by a person and a man holding it",
         "Four photos that answer different questions about the same kind of product."),
        ("policies", "shopify-cart-delivery-and-returns", 1200, 970,
         "Example cart with a canvas tote, delivery cost, arrival time, return period and total shown before the checkout button",
         "An example cart. The delivery cost, arrival time and return period are clear before checkout."),
    ],
    "ai-automation-for-shopify-stores": [
        ("first", "what-to-automate-in-a-shopify-store", 1200, 740,
         "Two lists: automate tasks that are frequent, repeatable, low risk and easy to check, and keep a person for special refunds, legal wording, upset customers and final approval",
         "A quick way to sort your task list before you set anything up."),
        ("support", "ai-customer-support-handover", 1200, 900,
         "Support person with a headset beside three steps: a customer asks, AI answers from the store policy pages, and a person takes over when it is not sure",
         "The AI takes the simple questions. A person takes the rest."),
        ("inventory", "shopify-low-stock-alert-workflow", 1200, 800,
         "Warehouse shelves with three steps: stock runs low, you get an alert, the product joins the reorder list",
         "One simple stock workflow, from low stock to reorder list."),
        ("orders", "shopify-automatic-order-tags", 1200, 900,
         "Boxed orders on a shelf with example tags: first order, preorder, high value and check address",
         "Tags tell your team how to handle each order before they open it."),
    ],
    "meta-ads-for-shopify-stores": [
        ("tracking", "meta-pixel-events-to-test", 1200, 950,
         "Person holding a phone and a card beside four events to test: product view, add to cart, checkout started and purchase",
         "Go through your own store as a shopper and check that each event is recorded once."),
        ("structure", "meta-ads-campaign-structure", 1200, 850,
         "Ad budget split into two campaigns: prospecting for new shoppers and retargeting for store visitors, carts and past customers",
         "Two campaigns with clear jobs are easier to read than ten small ones."),
        ("creative", "meta-ad-creative-angles", 1200, 1110,
         "Four ad ideas shown as photos: the problem, the demo, the unboxing and the product in real life",
         "Four different angles to test. Each one gives a shopper a different reason to stop."),
        ("landing", "ad-matches-landing-page", 1200, 810,
         "An ad for a canvas tote next to the product page it opens, with the same photo, name and price",
         "The same photo, name and price on both sides, so the shopper knows they are in the right place."),
    ],
    "shopify-store-audit-checklist": [
        ("speed", "shopify-pages-to-speed-test", 1200, 790,
         "Simple sketches of a homepage, a collection page and a product page, the three pages to test for speed on mobile",
         "Each page type loads differently, so one test is not enough."),
        ("cart-checkout", "shopify-test-order-checklist", 1200, 800,
         "Person holding a phone and a card beside a test order checklist: shipping cost, discount code, payment options and confirmation email",
         "Go all the way to the confirmation email, just like a customer would."),
        ("trust", "shopify-trust-signals", 1200, 660,
         "Four things shoppers look for: contact details, an about page, clear policies and real reviews",
         "If any of these takes more than a few seconds to find, move it."),
        ("prioritize", "shopify-audit-priority-matrix", 1200, 880,
         "Grid that ranks fixes by impact and effort, with fixing a broken checkout step marked to do first",
         "Place every fix from your audit in one of these four boxes."),
    ],
    "shopify-redesign-or-optimize": [
        ("difference", "shopify-optimize-versus-redesign", 1200, 970,
         "Page sketches: optimizing changes one part of the same layout, while a redesign replaces the whole layout",
         "Optimizing improves the page you have. A redesign replaces it."),
        ("risks", "shopify-url-redirect-example", 1200, 780,
         "Example of an old product address redirected to a new address",
         "An example redirect. Every address that changes needs one."),
        ("process", "shopify-redesign-process", 1200, 1080,
         "Small team at a table with seven redesign steps: audit, set goals, plan pages, design, build, test on phones, launch and watch",
         "Design is step four, not step one."),
        ("decide", "shopify-redesign-decision", 1200, 660,
         "Decision guide: optimize first if the audit finds a few clear problems, plan a redesign if the problems are deep in the theme or structure",
         "Let the audit choose the path, not taste."),
    ],
    "google-merchant-center-suspended": [
        ("causes", "merchant-center-price-mismatch", 1200, 1230,
         "Example wallet priced at 40 dollars in the Google feed and 45 dollars on the store page, then the same price in both places",
         "An example mismatch. Google compares your feed with the page a shopper sees."),
        ("fix", "merchant-center-website-requirements", 1200, 880,
         "Checklist of what a store website should show: contact details, return policy, shipping information and the same price everywhere",
         "Check these on your website before you touch the feed."),
        ("review", "merchant-center-review-steps", 1200, 790,
         "Four steps in order: read the exact reason, fix your website, fix the product feed, request one review",
         "The order matters. Ask for the review last."),
        ("prevent", "merchant-center-weekly-check", 1200, 1040,
         "Clipboard with a weekly Merchant Center check: diagnostics, sale prices, stock status, policy pages and checkout",
         "A short weekly routine that catches problems early."),
    ],
    "etsy-seo-titles-and-tags": [
        ("research", "etsy-search-suggestions-example", 1200, 1100,
         "Brown leather wallet under an example search box with suggestions such as leather wallet for men and leather wallet personalized",
         "An illustration of search suggestions. Type your own product into Etsy to see the real ones."),
        ("titles", "etsy-title-example", 1200, 1010,
         "Example Etsy title in three parts: Personalized Leather Wallet for Men, Engraved Gift for Him, Minimalist Card Holder",
         "The example title above, split into the three phrases it covers."),
        ("tags", "etsy-13-tags-example", 1200, 1200,
         "Thirteen example Etsy tags for a leather wallet, grouped by what it is, style, occasion and who it is for",
         "Example tags for one wallet. Each one is 20 characters or shorter."),
        ("photos", "etsy-first-photo-example", 1200, 830,
         "Two example listing photos: a dark, blurred leather item and a bright, clear brown leather wallet",
         "At thumbnail size, light and a simple background do most of the work."),
    ],
    "shopify-product-page-seo": [
        ("title", "product-page-title-and-description", 1200, 940,
         "Example search listing for a leather card holder with four tips for the page title and meta description",
         "An example listing. The first words already say what the product is."),
        ("images", "product-image-file-name-and-alt-text", 1200, 1000,
         "Hand holding a brown leather card holder, with a poor file name and empty alt text compared with a descriptive file name and alt text",
         "The same photo, named and described so search engines and screen readers can understand it."),
        ("variants", "shopify-canonical-url-example", 1200, 830,
         "Two collection addresses for the same card holder, both pointing to one main product address",
         "An example of one product with several addresses. The canonical tag names the main one."),
        ("stock", "out-of-stock-product-page-decision", 1200, 660,
         "Decision guide: keep the page if the product is coming back, redirect it to the closest match if it is gone for good",
         "Either way, do not leave shoppers on a dead page."),
    ],
    "shopify-store-design-cost": [
        ("parts", "shopify-store-one-time-and-ongoing-costs", 1200, 690,
         "Two lists of Shopify store costs: one time costs such as design and theme, and ongoing costs such as the Shopify plan and apps",
         "Keep the two lists apart when you compare quotes."),
        ("who", "diy-freelancer-or-agency-cost-and-time", 1200, 1030,
         "Three options compared by money and time: do it yourself, a freelancer or studio, and an agency",
         "A rough guide to the trade between money and your own time, not exact prices."),
        ("compare", "shopify-design-quote-checklist", 1200, 1040,
         "Clipboard with a quote checklist: pages and products, revisions, copy, mobile and speed, and help after launch",
         "Ask every provider the same questions, then compare the answers."),
    ],
    "seo-geo-aeo-explained": [
        ("aeo", "answer-first-page-layout", 1200, 900,
         "Example page about washing a canvas tote with the question as the heading, a short answer first and details after",
         "An example layout. The answer comes right after the question."),
        ("difference", "seo-geo-aeo-where-you-appear", 1200, 1030,
         "Three examples of being found: a store in search results for SEO, a store named in an AI answer for GEO and a direct answer to a question for AEO",
         "Illustrations of where each one shows up, not real results."),
        ("first", "seo-first-steps-for-shopify", 1200, 830,
         "Five steps from bottom to top: fix the basics, clear product pages, answer real questions, same details everywhere, collect real reviews",
         "Start at the bottom. Each step supports the one above it."),
    ],
    "shopify-speed-optimization": [
        ("images", "resize-shopify-product-images", 1200, 900,
         "Large canvas tote photo uploaded at 4000 pixels wide next to a phone that shows it at 400 pixels wide",
         "An example of a photo far larger than the space it fills."),
        ("apps", "remove-unused-shopify-apps", 1200, 860,
         "Example app list before and after a clean up, with popup, countdown and old review apps removed",
         "An example clean up. Keep the apps that earn their place."),
        ("theme", "heavy-and-simple-shopify-homepage", 1200, 820,
         "Heavy homepage with sliders, video and popups compared with a simple homepage that has one photo and one button",
         "One strong image and one clear button beat a page full of moving parts."),
        ("scripts", "shopify-page-loading-order", 1200, 890,
         "Loading order for a store page: main photo and headline, price and buy button, photos further down, then chat and popups",
         "Shoppers should never wait for a popup before they see the product."),
    ],
    "ai-chatbot-shopify-support": [
        ("cannot", "chatbot-or-person-for-support", 1200, 860,
         "Two lists: a chatbot answers delivery, returns and product questions, and a person handles refunds, upset customers, lost orders and safety questions",
         "Share the work this way and customers get speed and care."),
        ("setup", "shopify-ai-chatbot-handover-example", 1200, 900,
         "Phone showing an example store chat where an AI assistant answers a delivery question and passes a damaged parcel to a person",
         "An example conversation with the three habits of a safe setup."),
        ("worth", "is-a-shopify-chatbot-worth-it", 1200, 660,
         "Decision guide: a chatbot can help with the same questions every day, and a clear FAQ page suits a few messages a week",
         "Count your messages first, then decide."),
    ],
    "shopify-agency-or-freelancer": [
        ("difference", "freelancer-studio-or-agency", 1200, 1060,
         "Three options with photos: a freelancer for clear jobs, a small studio for design and some marketing, and an agency for large projects",
         "Three kinds of help for three kinds of project."),
        ("ask", "questions-before-hiring-a-shopify-expert", 1200, 1040,
         "Clipboard with five questions to ask before hiring: who does the work, live stores, what is included, when to pay and who owns the files",
         "Get the answers in writing before you pay anything."),
        ("warning", "shopify-collaborator-access", 1200, 740,
         "Sharing your main password compared with inviting a collaborator who only gets the permissions they need",
         "A good provider will ask for collaborator access, not your password."),
    ],
    "shopify-cro-audit-cost": [
        ("drivers", "shopify-cro-audit-price-factors", 1200, 960,
         "Four things that change the price of a CRO audit: store size, depth, your data and what comes after",
         "Tell every provider the same four things and their quotes become easier to compare."),
        ("included", "shopify-cro-audit-report-example", 1200, 1000,
         "Example audit report with a problem and a fix for the checkout, product page and homepage, in order of priority",
         "An example of a useful report: a page, a problem, a fix and an order."),
        ("not-yet", "do-you-need-a-cro-audit", 1200, 660,
         "Decision guide: fix obvious problems first with little traffic, or get an audit and test changes when you have enough traffic",
         "Your traffic decides what is worth paying for."),
    ],
    "shopify-abandoned-cart-emails": [
        ("flow", "abandoned-cart-three-email-flow", 1200, 910,
         "Timeline of three abandoned cart emails: a reminder after one hour, answers after one day and a last nudge after two to three days",
         "The full flow. Each email has one job."),
        ("writing", "abandoned-cart-email-layout", 1200, 900,
         "Phone showing an example cart email with a clear subject, product photo and price, one button and a reply line",
         "An example email that fits on one phone screen."),
        ("mistakes", "abandoned-cart-honest-subject-lines", 1200, 1020,
         "Email subject lines compared: fake pressure such as last chance, and plain lines such as you left something in your cart",
         "Honest subject lines protect the trust you need for the next order."),
    ],
    "shopify-seo-for-clothing-stores": [
        ("collections", "clothing-collection-name-example", 1200, 790,
         "Two example collection names: The Drift Edit is hard to find in search, Plain Cotton Tees says what is on the page",
         "Example names. Keep the creative name for the intro text."),
        ("products", "clothing-product-photos-and-alt-text", 1200, 1210,
         "Four clothing photos with example alt text: black tee on a hanger, close up of the collar, man wearing a black tee and folded tees in several colors",
         "Four useful photos with example alt text under each one."),
        ("variants", "clothing-color-variants-one-product", 1200, 990,
         "Four separate pages for four tee colors compared with one oversized tee page that has color and size options",
         "One page collects all the attention that four pages would split."),
        ("links", "clothing-store-internal-links", 1200, 960,
         "Links between a cotton tees collection, a black oversized tee product page and a guide to tee fit",
         "Each page links to the other two, so shoppers and Google can move between them."),
    ],
    "tiktok-ads-for-shopify": [
        ("setup", "tiktok-pixel-setup-steps", 1200, 880,
         "Phone filming a person, with five steps: connect TikTok to Shopify, turn on the Pixel, place a test order, see each event once, then start spending",
         "Spending comes last. The first four steps protect your budget."),
        ("objective", "tiktok-ad-group-budget", 1200, 780,
         "A budget spread over five ad groups compared with the same budget in two ad groups",
         "The same budget, split two ways. Fewer groups learn faster."),
        ("creative", "tiktok-video-hooks", 1200, 840,
         "Three example video ideas for a tote bag: what it fits, how it is carried to work and a close look at the fabric",
         "Three different openings for the same product, not one video cut three ways."),
        ("page", "tiktok-video-to-product-page", 1200, 900,
         "A video of a man holding a canvas tote next to the product page for a canvas tote with price, delivery and add to cart button",
         "Send the click to the product from the video, not to the homepage."),
    ],
    "shopify-mobile-optimization": [
        ("product-page", "mobile-product-page-first-screen", 1200, 900,
         "Phone showing a leather card holder with the photo, name, price, returns note and add to cart button on the first screen",
         "An example first screen. Nothing important is hidden below it."),
        ("navigation", "mobile-tap-target-size", 1200, 870,
         "Small crowded menu links compared with large menu buttons that are easy to tap",
         "Bigger buttons with space between them stop wrong taps."),
        ("checkout", "short-mobile-checkout-path", 1200, 900,
         "Shopper holding a phone and a card beside a short path: product page, cart with the full total, checkout in one tap",
         "Three screens from product to payment, with no detours."),
        ("test", "test-your-store-on-a-real-phone", 1200, 1040,
         "Clipboard with a phone test: open the store from an ad, find a product, choose an option, add it to the cart and start checkout",
         "Write down every moment that feels slow or awkward."),
    ],
    "shopify-traffic-but-no-sales": [
        ("enough", "chance-of-no-sales-by-visits", 1200, 850,
         "Bars showing the chance that an average store has no orders yet: about 49 percent at 50 visits, 24 percent at 100, 6 percent at 200 and 1.5 percent at 300",
         "Calculated from a 1.4% conversion rate. The more real visits you have, the less likely it is just bad luck."),
        ("step", "shopify-where-shoppers-leave", 1200, 940,
         "Three places shoppers leave and what to check: product page, cart and checkout",
         "Start at the first step where almost everyone disappears."),
        ("stop", "product-page-answers-before-checkout", 1200, 900,
         "Phone showing a canvas tote with price, delivery cost, arrival time and return period above the add to cart button",
         "An example product page that answers the cost, delivery and returns questions before the cart."),
    ],
    "shopify-fake-abandoned-checkouts": [
        ("signs", "bot-checkout-or-real-customer", 1200, 860,
         "Two lists. Bot: many in minutes, the same cheap item, repeated addresses. Real shopper: spread through the day, mixed products, one address",
         "Look for the pattern, not at a single checkout."),
        ("today", "bot-attack-first-steps", 1200, 1040,
         "Clipboard with five steps for the day of an attack: pause cart emails, capture payments by hand, find the target product, hold risky orders and contact Shopify",
         "Work from top to bottom. The first two take a few minutes."),
        ("block", "replace-the-product-bots-target", 1200, 800,
         "The old product link used by bots is archived and stops working, while a fresh copy of the product stays on sale for shoppers",
         "Bots that reuse one cart link are left with a link that no longer works."),
    ],
    "sell-on-chatgpt-with-shopify": [
        ("eligible", "chatgpt-shopify-requirements", 1200, 930,
         "Checklist: you sell to US customers, your policies are filled in, the store has no password, and products have a title, image, price and category",
         "The main requirements. Shopify shows the exact reason if a store is not eligible."),
        ("data", "product-description-for-ai-assistants", 1200, 990,
         "Two example descriptions of a backpack compared: The Voyager, made for dreamers, and Voyager 28L Carry On Backpack that fits a 16 inch laptop",
         "An example product. The second version can answer a shopper's question."),
        ("web", "how-chatgpt-finds-shopify-products", 1200, 850,
         "Three sources that can lead to a ChatGPT answer: Shopify Catalog, your website pages and customer reviews",
         "Your product data gets you in. Your pages and reviews add the detail."),
    ],
    "shopify-products-not-showing-on-google": [
        ("which", "why-product-is-not-on-google", 1200, 980,
         "Four possible problems with their fix: blocked, not visited yet, read but left out, and on Google but ranking low",
         "Four different problems. Only one of them applies to a page at a time."),
        ("discovered", "internal-links-to-a-shopify-product", 1200, 860,
         "The homepage, a small collection and a blog guide all link to one wallet product page",
         "Three links from pages Google already visits help it find the product."),
        ("crawled", "thin-product-page-versus-useful-page", 1200, 1010,
         "Two example product pages compared: one with a photo and a copied line of text, and one with size, material, care and customer questions",
         "The same wallet on two example pages. Only one gives Google a reason to keep it."),
    ],
    "shopify-orders-do-not-match-meta-ga4": [
        ("count", "one-order-three-reports", 1200, 960,
         "A shopper sees an ad on Monday and buys through search on Wednesday. Shopify records one order, Meta credits the ad and GA4 credits Google search",
         "One shopper and one order. Each tool tells a different part of the story."),
        ("high", "duplicate-purchase-events", 1200, 850,
         "An old theme pixel and an app both send the same purchase, so Meta counts two. One official connection sends one",
         "Two pixels for one order is the usual reason Meta looks too good."),
        ("test", "test-order-purchase-event-results", 1200, 800,
         "What a test order tells you: no purchase event means it is broken, two means a duplicate, and one means it is working",
         "One real order answers the question faster than a month of reports."),
    ],
}


def insert(body, slug, p):
    """Add this article's pictures to its body. p is the path back to the site root."""
    for anchor, name, w, h, alt, cap in IMAGES.get(slug, []):
        fig = (f'<figure class="ar-fig"><img src="{p}asset/blog/in/{name}.jpg" alt="{html.escape(alt, True)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
               f'<figcaption>{html.escape(cap)}</figcaption></figure>\n\n')
        start = re.search(rf'<h2 id="{anchor}"', body)
        assert start, f"{slug}: no section {anchor}"
        nxt = body.find("<h2 ", start.end())
        body = body[:nxt] + fig + body[nxt:] if nxt > 0 else body + fig
    return body


def page(name, w, h, root):
    img = lambda n: "file://" + os.path.join(root, "tools", "article-photos", n + ".jpg")
    if name in _MORE:  # brand look
        return in_brand(f'<!doctype html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;color:#000;font-family:Inter,Arial,sans-serif;letter-spacing:-.03em}}'
                        f'{STYLE}.card{{color:#000}}</style><body>{DRAW[name](img)}</body>')
    return (f'<!doctype html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;color:{INK};font-family:Inter,Arial,sans-serif;letter-spacing:-.03em}}'
            f'{STYLE}</style><body>{DRAW[name](img)}</body>')


def render(root):
    from playwright.sync_api import sync_playwright
    out = os.path.join(root, "asset", "blog", "in")
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for pics in IMAGES.values():
            for _, name, w, h, _, _ in pics:
                pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
                open("/tmp/_picture.html", "w", encoding="utf8").write(page(name, w, h, root))
                pg.goto("file:///tmp/_picture.html")
                pg.wait_for_timeout(300)
                pg.screenshot(path=os.path.join(out, name + ".jpg"), type="jpeg", quality=86)
                pg.close()
        b.close()
