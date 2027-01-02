import html, sys
#!/usr/bin/env python3
"""Builds the blog (blog/index.html + blog/<slug>/index.html), refreshes the shared header/menu/footer on every page,
and rewrites sitemap.xml.   Run from the project root:   python3 tools/build_blog.py [--covers] [--pictures]
--covers also renders asset/blog/<slug>.jpg (needs: pip install playwright && playwright install chromium)."""
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(__file__))
from chrome import header, footer, header_de, footer_de, SOCIALS
from de import DE_PAGES
from de_home import translate as de_translate
from articles import ARTICLES
from services import SERVICES, MIGRATIONS
from niches import NICHES
import cases
import listicle
from offer import AUDIT_LINE, CREDIT

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SITE = "https://www.mosesmastery.com"
OG = SITE + "/asset/og-image-v2.jpg"
esc = html.escape
def W(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf8", newline="\n").write(text)

def hreflang(en_url, de_url):
    return (f'  <link rel="alternate" hreflang="en" href="{en_url}">\n  <link rel="alternate" hreflang="de" href="{de_url}">\n'
            f'  <link rel="alternate" hreflang="x-default" href="{en_url}">\n')

# ---------- 1. shared header / footer on the root pages ----------
PAGES = {"index.html": "home", "projects.html": "projects", "contact.html": "contact", "thankyou.html": "", "account.html": ""}
for fn, active in PAGES.items():
    p = os.path.join(ROOT, fn); t = open(p, encoding="utf8").read()
    h = header("", active)
    if "<!-- mm-header -->" in t:
        t = re.sub(r"<!-- mm-header -->.*?<!-- /mm-header -->", lambda m: h, t, flags=re.S)
    else:
        t, n = re.subn(r'(<!-- header start -->\s*)?<header class="header">.*?</header>', lambda m: h, t, count=1, flags=re.S); assert n, fn
    f = footer("")
    if "<!-- mm-footer -->" in t:
        t = re.sub(r"<!-- mm-footer -->.*?<!-- /mm-footer -->", lambda m: f, t, flags=re.S)
    else:
        t, n = re.subn(r'<!-- footer -->.*?<div class="all-right">.*?</div>', lambda m: f, t, count=1, flags=re.S); assert n, fn
    _de_twin = {"index.html": "/de/", "contact.html": "/de/kontakt/"}
    if fn in _de_twin and 'rel="alternate" hreflang="de"' not in t:
        _m = re.search(r'<link rel="canonical" href="([^"]+)">', t)
        t = t.replace(_m.group(0), _m.group(0) + "\n" + hreflang(_m.group(1), SITE + _de_twin[fn]).rstrip("\n"), 1)
    t = cases.refresh(t)
    if fn != "account.html" and "js/track.js" not in t:
        t = t.replace('<script src="js/index.js"></script>', '<script src="js/config.js"></script>\n<script src="js/track.js"></script>\n<script src="js/index.js"></script>')
    open(p, "w", encoding="utf8", newline="").write(t)

# ---------- 2. blog pages ----------
def long_date(iso):
    y, m, d = iso.split("-"); mon = ["January","February","March","April","May","June","July","August","September","October","November","December"][int(m) - 1]
    return f"{mon} {int(d)}, {y}"

def head(title, desc, canon, p, og_img, og_type="website", extra="", lang="en", locale="en_US"):
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc, True)}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="author" content="Moses Daniel">
  <meta name="theme-color" content="#0d0d0d">
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:site_name" content="Moses Mastery">
  <meta property="og:locale" content="{locale}">
  <meta property="og:title" content="{esc(title, True)}">
  <meta property="og:description" content="{esc(desc, True)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{og_img}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title, True)}">
  <meta name="twitter:description" content="{esc(desc, True)}">
  <meta name="twitter:image" content="{og_img}">
  <link rel="icon" href="/favicon.ico" sizes="48x48">
  <link rel="icon" type="image/png" sizes="32x32" href="{p}asset/favicon-32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="{p}asset/favicon-16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="{p}asset/apple-touch-icon.png">
  <link rel="manifest" href="{p}site.webmanifest">
  <link rel="preconnect" href="https://cdnjs.cloudflare.com" crossorigin>
  <link rel="preload" href="/asset/fonts/inter-latin-opsz-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{p}css/style.css">
  <link rel="stylesheet" href="{p}css/blog.css">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css"></noscript>
  <link rel="stylesheet" href="https://assets.calendly.com/assets/external/widget.css" media="print" onload="this.media='all'">
{extra}</head>
'''

def ld(obj): return '  <script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"
ORG = {"@type": ["Organization", "ProfessionalService"], "@id": SITE + "/#org", "name": "Moses Mastery", "url": SITE + "/", "logo": SITE + "/asset/icon-512.png", "areaServed": "Worldwide", "email": "mosesdanielmanagement@gmail.com", "telephone": "+15818095630", "founder": {"@id": SITE + "/#person"}, "sameAs": ["https://www.linkedin.com/in/mosesmastery/", "https://x.com/moses_mastery", "https://www.instagram.com/moses__mastery", "https://www.producthunt.com/@mosesmastery", "https://maps.google.com/?cid=4546486134499120893"] + [u for _l, _s, _i, u in SOCIALS if "linkedin" not in u and "wa.me" not in u], "knowsAbout": ["Shopify store design", "Shopify conversion rate optimization", "Shopify SEO", "Meta ads for Shopify", "Google ads for Shopify", "AI automation for eCommerce"]}
PERSON = {"@type": "Person", "@id": SITE + "/#person", "name": "Moses Daniel", "url": SITE + "/about.html", "image": SITE + "/asset/founder.webp", "jobTitle": "Founder", "worksFor": {"@id": SITE + "/#org"}, "sameAs": ["https://www.linkedin.com/in/mosesmastery/", "https://x.com/moses_mastery", "https://www.instagram.com/moses__mastery"], "knowsAbout": ["Shopify store design", "Shopify conversion rate optimization", "Shopify SEO", "Meta ads for Shopify", "AI automation for eCommerce"]}
TAIL = '''<script src="%sjs/config.js"></script>
<script src="%sjs/track.js"></script>
<script src="%sjs/index.js"></script>
<script src="%sjs/sections.js"></script>
<script src="https://assets.calendly.com/assets/external/widget.js" async></script>
</body>
</html>
'''
def cover_img(a, p, cls="", eager=False):
    return (f'<img class="{cls}" src="{p}asset/blog/{a["slug"]}.jpg" alt="{esc(a["title"], True)}" width="1200" height="630" '
            + ('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"') + '>')
def excerpt(a): return a["desc"]


def search_bar(lang, tags):
    de = lang == "de"
    ph = "Artikel suchen, z. B. Checkout, SEO, Kosten" if de else "Search articles, e.g. checkout, SEO, fees"
    lab = "Artikel durchsuchen" if de else "Search the blog"
    one, many, allc = ("1 Artikel", "{n} Artikel", "{n} Artikel") if de else ("1 article", "{n} articles", "{n} articles")
    _seen = {}
    for t in tags:
        _seen.setdefault(t.lower(), t.capitalize() if t.isupper() and (len(t) > 3 or t == "ADS") else t)
    chips = "".join(f'<button type="button" class="bl-chip" data-t="{esc(k, True)}" aria-pressed="false">{esc(v)}</button>' for k, v in sorted(_seen.items()))
    clr = "Suche löschen" if de else "Clear search"
    return (f'<section class="bl-search" aria-label="{lab}"><form role="search" autocomplete="off">'
            f'<svg class="bl-s-ico" viewBox="0 0 24 24" fill="none" stroke="#111" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
            f'<input id="bl-q" type="search" name="q" placeholder="{ph}" aria-label="{lab}" enterkeyhint="search" data-one="{one}" data-many="{many}" data-all="{allc}">'
            f'<button type="button" id="bl-clear" class="bl-s-clear" aria-label="{clr}" hidden>&times;</button></form>'
            f'<div class="bl-chips" role="group" aria-label="{"Themen" if de else "Topics"}">{chips}</div><p class="bl-count" id="bl-count" aria-live="polite"></p></section>')
def empty_box(lang):
    if lang == "de":
        return '<p class="bl-empty" id="bl-empty" hidden>Keine Artikel gefunden. Versuchen Sie ein anderes Wort oder <a href="../kontakt/">stellen Sie uns Ihre Frage direkt</a>.</p>'
    return '<p class="bl-empty" id="bl-empty" hidden>No articles match that search. Try another word, or <a href="../contact.html">ask us your question directly</a>.</p>'
# --- listing
p = "../"
cards = ""
for i, a in enumerate(ARTICLES):
    cards += f'''
      <article class="bl-card" data-t="{esc(a["tag"].lower(), True)}" data-s="{esc(a["title"] + " " + excerpt(a) + " " + a["tag"], True)}">
        <a href="{a["slug"]}/" class="bl-card-img" tabindex="-1" aria-hidden="true">{cover_img(a, p)}</a>
        <div class="bl-card-body">
          <p class="bl-meta"><span class="bl-tag">{a["tag"]}</span><time datetime="{a["date"]}">{long_date(a["date"])}</time><span>{a["mins"]} min read</span></p>
          <h2><a href="{a["slug"]}/">{esc(a["title"])}</a></h2>
          <p>{esc(excerpt(a))}</p>
          <a class="bl-more" href="{a["slug"]}/">Read article <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
        </div>
      </article>'''
lst_ld = {"@context": "https://schema.org", "@graph": [ORG, PERSON,
    {"@type": "Blog", "@id": SITE + "/blog/#blog", "name": "Moses Mastery Blog", "url": SITE + "/blog/", "publisher": {"@id": SITE + "/#org"},
     "blogPost": [{"@type": "BlogPosting", "headline": a["title"], "url": f'{SITE}/blog/{a["slug"]}/', "datePublished": a["date"], "image": f'{SITE}/asset/blog/{a["slug"]}.jpg'} for a in ARTICLES]},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}]}]}
first = ARTICLES[0]
page = head("Shopify, eCommerce & AI Blog | Moses Mastery", "Practical guides on Shopify conversion rate optimization, SEO, Meta ads, AI automation and store audits, written by Shopify growth specialist Moses Daniel of Moses Mastery.", SITE + "/blog/", p, f'{SITE}/asset/blog/{first["slug"]}.jpg', extra=ld(lst_ld))
page += f'''<body class="bl-page">
  {header(p, "blog")}
  <main id="main">
    <section class="bl-hero">
      <p class="bl-kicker"><span></span>Our blog</p>
      <h1>Insights &amp; <em>Articles.</em></h1>
      <p class="bl-lead">Practical guides on Shopify, conversion, SEO, ads and AI for eCommerce brands. No fluff, just what to do next.</p>
    </section>
    {search_bar("en", sorted({a["tag"] for a in ARTICLES}))}
    <section class="bl-list" aria-label="Articles">
      <div class="bl-grid">{cards}
      </div>
    </section>
    {empty_box("en")}
    <section class="bl-cta">
      <h2>Want these ideas applied to <em>your store</em>?</h2>
      <p>Send us your store link and we&rsquo;ll tell you where we&rsquo;d start.</p>
      <a class="bl-btn" href="../contact.html">Request a store review <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
    </section>
  </main>
  {footer(p)}
<script src="../js/blog-search.js" defer></script>
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "blog", "index.html"), page)

# --- articles
STITLES = {
    "sell-to-germany-and-eu-from-shopify": "Selling to Germany and the EU From Shopify: Setup Guide",
    "shopify-product-images-size-and-format": "Shopify Product Image Size, Format and Alt Text",
    "shopify-product-structured-data": "Shopify Product Structured Data for Google",
    "shopify-google-analytics-4-setup": "Google Analytics 4 for Shopify: Setup and Checks",
    "how-to-choose-a-shopify-theme": "How to Choose a Shopify Theme: Free vs Paid",
    "bigcommerce-open-payment-provider-fee": "BigCommerce Payment Fee 2026: Move to Shopify?",
    "bigcommerce-to-shopify-seo-redirects": "BigCommerce to Shopify Redirects and SEO Plan",
    "bigcommerce-to-shopify-what-transfers": "BigCommerce to Shopify: What Moves and What Does Not",
    "shopify-payouts-on-hold": "Shopify Payouts on Hold? What to Do First",
    "shopify-chargeback-item-not-received": "Item Not Received Chargeback on Shopify: What to Do",
    "shopify-emails-going-to-spam": "Shopify Emails Going to Spam? How to Fix It",
    "shopify-shipping-not-available-at-checkout": "Shipping Not Available at Shopify Checkout? Fix It",
    "shopify-store-no-reviews-build-trust": "New Shopify Store With No Reviews? Earn Trust",
    "shopify-traffic-but-no-sales": "Shopify Traffic but No Sales? Find the Real Cause",
    "shopify-fake-abandoned-checkouts": "Fake Abandoned Checkouts on Shopify: Stop the Bots",
    "sell-on-chatgpt-with-shopify": "How to Sell on ChatGPT with Shopify",
    "shopify-products-not-showing-on-google": "Shopify Products Not Showing on Google? How to Fix",
    "shopify-orders-do-not-match-meta-ga4": "Shopify Orders Not Matching Meta or GA4? Why",
    "shopify-conversion-rate-optimization-checklist": "Shopify CRO Checklist: 12 Fixes to Lift Conversions",
    "shopify-seo-guide": "Shopify SEO Guide: Rank Your Store on Google",
    "ai-automation-for-shopify-stores": "AI Automation for Shopify: 7 Workflows to Set Up",
    "meta-ads-for-shopify-stores": "Meta Ads for Shopify: Setup, Creative & Scaling",
    "shopify-store-audit-checklist": "Shopify Store Audit Checklist (Before You Run Ads)",
    "shopify-redesign-or-optimize": "Shopify Redesign vs Optimization: Which to Choose",
    "google-merchant-center-suspended": "Google Merchant Center Suspended? Causes & Fixes",
    "etsy-seo-titles-and-tags": "Etsy SEO: Titles & Tags That Match Buyer Searches",
    "shopify-product-page-seo": "Shopify Product Page SEO Checklist",
    "shopify-store-design-cost": "How Much Does Shopify Store Design Cost?",
    "seo-geo-aeo-explained": "SEO vs GEO vs AEO Explained for Shopify Stores",
    "shopify-speed-optimization": "Shopify Speed Optimization: Fix a Slow Mobile Store",
    "ai-chatbot-shopify-support": "AI Chatbots for Shopify Support: What They Can Do",
    "shopify-agency-or-freelancer": "Shopify Agency or Freelancer: How to Choose",
    "shopify-cro-audit-cost": "Shopify CRO Audit Cost: What to Expect",
    "shopify-abandoned-cart-emails": "Shopify Abandoned Cart Emails: A Simple 3 Email Flow",
    "shopify-seo-for-clothing-stores": "Shopify SEO for Clothing Stores: What to Fix First",
    "tiktok-ads-for-shopify": "TikTok Ads for Shopify: Set Up Your First Campaign",
    "shopify-mobile-optimization": "Shopify Mobile Optimization: Fix Low Mobile Conversion",
}

# icon decoration for article bodies (original icons, no stock images)
ICON_RULES = [("common questions", "circle-question"), ("question", "circle-question"), ("get help", "life-ring"), ("help with", "life-ring"), ("want a fixed", "life-ring"), ("mistake", "triangle-exclamation"), ("risk", "triangle-exclamation"), ("cause", "magnifying-glass-chart"), ("read the reason", "magnifying-glass-chart"),
    ("prevent", "shield-halved"), ("trust", "shield-halved"), ("policies", "shield-halved"), ("request a review", "paper-plane"), ("measur", "chart-line"), ("track", "chart-line"), ("numbers", "chart-line"), ("report", "chart-line"), ("recover", "rotate-left"), ("retention", "rotate-left"),
    ("speed", "gauge-high"), ("fast", "gauge-high"), ("mobile", "mobile-screen"), ("photo", "camera"), ("image", "camera"), ("video", "camera"), ("price", "tag"), ("cost", "tag"), ("charge", "tag"), ("quote", "tag"), ("ongoing", "tag"),
    ("keyword", "magnifying-glass"), ("seo", "magnifying-glass"), ("title", "heading"), ("structure", "sitemap"), ("navigation", "compass"), ("link", "link"), ("cart", "cart-shopping"), ("checkout", "credit-card"), ("shipping", "truck-fast"),
    ("social proof", "star"), ("review", "star"), ("product", "bag-shopping"), ("email", "envelope"), ("support", "headset"), ("inventory", "boxes-stacked"), ("order", "boxes-stacked"), ("creative", "palette"), ("design", "palette"), ("offer", "gift"), ("ad ", "bullhorn"), ("test", "flask"),
    ("scale", "arrow-trend-up"), ("decide", "scale-balanced"), ("differ", "scale-balanced"), ("which", "scale-balanced"), ("difference", "scale-balanced"), ("signs", "flag"), ("process", "list-check"), ("goal", "bullseye"), ("first screen", "bullseye"), ("start", "flag-checkered"), ("what ", "circle-info"), ("before you spend", "circle-info"), ("fix", "screwdriver-wrench"), ("prioritize", "list-check"), ("simplify", "wand-magic-sparkles")]
def _h2_icon(txt):
    t = re.sub(r"^\d+\.\s*", "", strip_tags_s(txt)).lower() + " "
    for k, ic in ICON_RULES:
        if k in t: return ic
    return "lightbulb"
def strip_tags_s(t): return re.sub(r"<[^>]+>", "", html.unescape(t)).strip()
def decorate(body):
    body = re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', lambda m: f'<h2 id="{m.group(1)}"><span class="ar-ico" aria-hidden="true"><i class="fa-solid fa-{_h2_icon(m.group(2))}"></i></span>{m.group(2)}</h2>', body)
    m = re.match(r"\s*<p>(.*?)</p>", body, re.S)
    if m:
        quick = f'<div class="ar-quick"><span class="ar-ico" aria-hidden="true"><i class="fa-solid fa-bolt"></i></span><div><p class="ar-quick-l">Quick answer</p><p>{m.group(1)}</p></div></div>'
        body = quick + body[m.end():]
    return body

import article_images
UPDATED = {a["slug"]: "2026-12-08" for a in ARTICLES if a["date"] < "2026-12-07"}
UPDATED.update({s: "2026-12-25" for s in ("shopify-seo-guide","shopify-conversion-rate-optimization-checklist","shopify-store-design-cost","google-merchant-center-suspended","seo-geo-aeo-explained","shopify-agency-or-freelancer")})
UPDATED.update({a["slug"]: "2026-12-27" for a in ARTICLES if a["slug"] in article_images.IMAGES and a["date"] < "2026-12-27"})
_T = {a["slug"]: a["title"] for a in ARTICLES}
_SV = {"cro": ("shopify-conversion-rate-optimization", "Shopify conversion rate optimization"), "design": ("shopify-store-design", "Shopify store design"), "seo": ("shopify-seo", "Shopify SEO"),
       "gmc": ("google-merchant-center-optimization", "Google Merchant Center optimization"), "meta": ("meta-ads-for-shopify", "Meta ads for Shopify"), "etsy": ("etsy-seo-and-store-optimization", "Etsy SEO and store optimization"), "ai": ("ai-automation-for-shopify", "AI automation for Shopify"), "migration": ("bigcommerce-to-shopify-migration", "BigCommerce to Shopify migration")}
_TOOL = {"audit": ("audit.html", "Run the free store audit"), "calc": ("calculator.html", "Try the free revenue checker"), "cost": ("shopify-cost-calculator.html", "Estimate your cost with the free Shopify store cost calculator")}
CLUSTERS = {
 "bigcommerce-open-payment-provider-fee": ("migration", ["bigcommerce-to-shopify-seo-redirects", "bigcommerce-to-shopify-what-transfers", "shopify-fees-and-profit-per-order"], "cost"),
 "bigcommerce-to-shopify-seo-redirects": ("migration", ["bigcommerce-to-shopify-what-transfers", "bigcommerce-open-payment-provider-fee", "shopify-google-analytics-4-setup"], "audit"),
 "bigcommerce-to-shopify-what-transfers": ("migration", ["bigcommerce-to-shopify-seo-redirects", "bigcommerce-open-payment-provider-fee", "shopify-store-audit-checklist"], "audit"),
 "sell-to-germany-and-eu-from-shopify": ("design", ["shopify-fees-and-profit-per-order", "shopify-return-policy-that-builds-trust", "shopify-shipping-not-available-at-checkout"], "cost"),
 "shopify-product-images-size-and-format": ("cro", ["shopify-speed-optimization", "shopify-mobile-optimization", "shopify-product-page-seo"], "audit"),
 "shopify-product-structured-data": ("seo", ["shopify-product-page-seo", "shopify-products-not-showing-on-google", "google-merchant-center-suspended"], "audit"),
 "shopify-google-analytics-4-setup": ("meta", ["shopify-orders-do-not-match-meta-ga4", "meta-ads-for-shopify-stores", "shopify-conversion-rate-optimization-checklist"], "audit"),
 "how-to-choose-a-shopify-theme": ("design", ["shopify-redesign-or-optimize", "shopify-speed-optimization", "shopify-store-design-cost"], "cost"),
 "shopify-payouts-on-hold": ("cro", ["shopify-chargeback-item-not-received", "shopify-fake-abandoned-checkouts"], "audit"),
 "shopify-chargeback-item-not-received": ("ai", ["shopify-payouts-on-hold", "shopify-emails-going-to-spam"], None),
 "shopify-emails-going-to-spam": ("ai", ["shopify-abandoned-cart-emails", "shopify-fake-abandoned-checkouts"], None),
 "shopify-shipping-not-available-at-checkout": ("design", ["shopify-traffic-but-no-sales", "shopify-store-audit-checklist"], "audit"),
 "shopify-store-no-reviews-build-trust": ("design", ["shopify-traffic-but-no-sales", "shopify-emails-going-to-spam"], "audit"),
 "shopify-traffic-but-no-sales": ("cro", ["shopify-conversion-rate-optimization-checklist", "shopify-mobile-optimization", "shopify-store-no-reviews-build-trust", "shopify-shipping-not-available-at-checkout"], "audit"),
 "shopify-fake-abandoned-checkouts": ("ai", ["shopify-abandoned-cart-emails", "ai-automation-for-shopify-stores", "shopify-payouts-on-hold"], None),
 "sell-on-chatgpt-with-shopify": ("seo", ["seo-geo-aeo-explained", "shopify-product-page-seo"], "audit"),
 "shopify-products-not-showing-on-google": ("seo", ["shopify-product-page-seo", "shopify-seo-guide"], "audit"),
 "shopify-orders-do-not-match-meta-ga4": ("meta", ["meta-ads-for-shopify-stores", "tiktok-ads-for-shopify"], "calc"),
 "shopify-conversion-rate-optimization-checklist": ("cro", ["shopify-store-audit-checklist", "shopify-cro-audit-cost", "shopify-traffic-but-no-sales"], "audit"),
 "shopify-store-audit-checklist": ("cro", ["shopify-conversion-rate-optimization-checklist", "shopify-cro-audit-cost", "shopify-shipping-not-available-at-checkout"], "audit"),
 "shopify-cro-audit-cost": ("cro", ["shopify-store-audit-checklist", "shopify-agency-or-freelancer"], "audit"),
 "shopify-redesign-or-optimize": ("design", ["shopify-store-design-cost", "shopify-conversion-rate-optimization-checklist"], "calc"),
 "shopify-store-design-cost": ("design", ["shopify-redesign-or-optimize", "shopify-agency-or-freelancer"], "cost"),
 "shopify-agency-or-freelancer": ("design", ["shopify-store-design-cost", "shopify-cro-audit-cost"], "cost"),
 "shopify-abandoned-cart-emails": ("cro", ["shopify-conversion-rate-optimization-checklist", "shopify-speed-optimization", "shopify-fake-abandoned-checkouts", "shopify-emails-going-to-spam"], "calc"),
 "shopify-mobile-optimization": ("cro", ["shopify-speed-optimization", "shopify-conversion-rate-optimization-checklist", "shopify-traffic-but-no-sales"], "audit"),
 "tiktok-ads-for-shopify": ("meta", ["meta-ads-for-shopify-stores", "shopify-speed-optimization", "shopify-orders-do-not-match-meta-ga4"], "audit"),
 "shopify-seo-for-clothing-stores": ("seo", ["shopify-product-page-seo", "shopify-speed-optimization"], "audit"),
 "shopify-seo-guide": ("seo", ["shopify-product-page-seo", "seo-geo-aeo-explained", "shopify-products-not-showing-on-google"], "audit"),
 "shopify-product-page-seo": ("seo", ["shopify-seo-guide", "shopify-speed-optimization", "shopify-products-not-showing-on-google"], "audit"),
 "seo-geo-aeo-explained": ("seo", ["shopify-seo-guide", "shopify-product-page-seo", "sell-on-chatgpt-with-shopify"], "audit"),
 "shopify-speed-optimization": ("cro", ["shopify-seo-guide", "shopify-conversion-rate-optimization-checklist"], "audit"),
 "etsy-seo-titles-and-tags": ("etsy", ["shopify-seo-guide", "shopify-product-page-seo"], None),
 "google-merchant-center-suspended": ("gmc", ["shopify-seo-guide", "meta-ads-for-shopify-stores"], "audit"),
 "meta-ads-for-shopify-stores": ("meta", ["google-merchant-center-suspended", "shopify-conversion-rate-optimization-checklist", "shopify-orders-do-not-match-meta-ga4"], "calc"),
 "ai-automation-for-shopify-stores": ("ai", ["ai-chatbot-shopify-support", "shopify-abandoned-cart-emails"], None),
 "ai-chatbot-shopify-support": ("ai", ["ai-automation-for-shopify-stores", "shopify-agency-or-freelancer"], None),
}
CTA_WHAT = {"cro": "turning more visitors into buyers", "design": "your Shopify store design", "seo": "your Shopify SEO", "gmc": "Google Merchant Center", "meta": "your ads", "etsy": "your Etsy shop", "ai": "automating your store", "migration": "moving your store to Shopify"}
def cta_svc(a):
    c = CLUSTERS.get(a["slug"]); k = c[0] if c else "design"
    ss, sl = _SV[k]; return ss, sl
def cta_what(a):
    c = CLUSTERS.get(a["slug"]); return CTA_WHAT[c[0] if c else "design"]
def mid_cta(body, a, p):
    parts = re.split(r'(?=<h2 id=")', body)
    if len(parts) < 6 or a.get("nomid"): return body  # nomid: the topic is not a job we can do for them
    ss, sl = cta_svc(a)
    box = f'<aside class="ar-mid"><p><strong>Short on time?</strong> We can do this for you. <a data-cta="Blog mid: Free quote" href="{p}contact.html">Get a free quote</a> or <a data-cta="Blog mid: Service page" href="{p}services/{ss}/">see our {sl.lower() if sl[:3] not in ("Goo","Met","Ets","Sho","AI ","Big") else sl} service</a>.</p></aside>'
    parts.insert(5 if 'id="ours"' in body else 3, box); return "".join(parts)  # keep clear of the "what we charge" buttons
def cluster_block(a):
    c = CLUSTERS.get(a["slug"])
    if not c: return ""
    sv, rel, tool = c; ss, sl = _SV[sv]
    li = [f'<li>Service: <a href="../../services/{ss}/">{sl}</a></li>'] + [f'<li>Related guide: <a href="../{r}/">{esc(_T[r])}</a></li>' for r in rel if r in _T]
    if tool: li.append(f'<li><a href="../../{_TOOL[tool][0]}">{_TOOL[tool][1]}</a></li>')
    if listicle.READY and a["slug"] in listicle.FROM_POSTS: li.insert(1, f'<li>Related guide: <a href="../../{listicle.SLUG}/">{esc(listicle.H1)}</a></li>')
    return '<h2 id="next-steps">Related guides and next steps</h2><ul>' + "".join(li) + "</ul>"
for idx, a in enumerate(ARTICLES):
    p = "../../"; url = f'{SITE}/blog/{a["slug"]}/'; img = f'{SITE}/asset/blog/{a["slug"]}.jpg'
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', a["body"])
    toc_html = "".join(f'<li><a href="#{i}">{re.sub(r"^\d+\.\s*", "", t)}</a></li>' for i, t in toc)
    faq_q = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", a["body"].split('id="faq"')[-1], re.S) if 'id="faq"' in a["body"] else []
    graph = [ORG, PERSON,
        {"@type": "BlogPosting", "@id": url + "#post", "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "headline": a["title"], "description": a["desc"],
         "image": [img], "datePublished": a["date"], "dateModified": UPDATED.get(a["slug"], a["date"]), "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#org"},
         "articleSection": a["tag"], "inLanguage": "en", "wordCount": len(re.sub(r"<[^>]+>", " ", a["body"]).split())},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}, {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}]
    if faq_q:
        strip = lambda s: re.sub(r"<[^>]+>", "", html.unescape(s)).strip()
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(ans)}} for q, ans in faq_q]})
    related = [r for r in ARTICLES if r["slug"] != a["slug"]]
    related = (related[idx:] + related[:idx])[:3] if related else []
    rel = "".join(f'''<article class="bl-card"><a href="../{r["slug"]}/" class="bl-card-img" tabindex="-1" aria-hidden="true">{cover_img(r, p)}</a><div class="bl-card-body"><p class="bl-meta"><span class="bl-tag">{r["tag"]}</span><span>{r["mins"]} min read</span></p><h3><a href="../{r["slug"]}/">{esc(r["title"])}</a></h3></div></article>''' for r in related)
    from de_blog import DE_ARTICLES as _DEA
    _tw = {x["en_slug"]: x["slug"] for x in _DEA}
    page = head(STITLES.get(a["slug"], a["title"] + " | Moses Mastery"), a["desc"], url, p, img, "article", (hreflang(url, f'{SITE}/de/blog/{_tw[a["slug"]]}/') if a["slug"] in _tw else "") + ld({"@context": "https://schema.org", "@graph": graph}))
    page += f'''<body class="bl-page">
  {header(p, "blog")}
  <main id="main">
    <article class="ar" itemscope itemtype="https://schema.org/BlogPosting">
      <header class="ar-head">
        <nav class="ar-crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span>/</span><a href="../">Blog</a><span>/</span><span aria-current="page">{esc(a["tag"])}</span></nav>
        <p class="bl-meta"><span class="bl-tag">{a["tag"]}</span><time datetime="{a["date"]}" itemprop="datePublished">{long_date(a["date"])}</time>{("<span>Updated <time datetime=" + chr(34) + UPDATED[a["slug"]] + chr(34) + " itemprop=" + chr(34) + "dateModified" + chr(34) + ">" + long_date(UPDATED[a["slug"]]) + "</time></span>") if a["slug"] in UPDATED else ""}<span>{a["mins"]} min read</span></p>
        <h1 itemprop="headline">{esc(a["title"])}</h1>
        <p class="ar-by">By <strong><a href="{p}about.html">Moses Daniel</a></strong>, founder of Moses Mastery</p>
      </header>
      <figure class="ar-cover">{cover_img(a, p, eager=True)}</figure>
      <div class="ar-wrap">
        <aside class="ar-toc" aria-label="On this page"><p>On this page</p><ol>{toc_html}</ol></aside>
        <div class="ar-body prose" itemprop="articleBody">{mid_cta(decorate(article_images.insert(a["body"], a["slug"], p)), a, p)}{cluster_block(a)}</div>
      </div>
      <section class="ar-cta"><h2>Need help with <em>{cta_what(a)}</em>? Let us do it for you.</h2><p>You have read the guide. If you would rather have it done properly, send us your store link. We will tell you what we would change first and give you a fixed quote, with no obligation.</p>
        <p class="ar-tools">Or try the free tools first: <a href="{p}audit.html">store audit</a>, <a href="{p}calculator.html">revenue checker</a> and <a href="{p}shopify-cost-calculator.html">store cost calculator</a>.</p>
        <div><a class="bl-btn" data-cta="Blog end: Hire us" href="{p}services/{cta_svc(a)[0]}/">Hire us for {cta_svc(a)[1]} <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" data-cta="Blog end: Book a call" href="https://calendly.com/onwenmoses/30min" onclick="Calendly.initPopupWidget({{url: 'https://calendly.com/onwenmoses/30min?hide_gdpr_banner=1&primary_color=f7cb1a'}});return false;">Book a free call</a> <a class="bl-btn bl-btn-ghost" data-cta="Blog end: Free quote" href="{p}contact.html">Get a free quote</a></div></section>
      <section class="ar-author"><img src="{p}asset/founder-600.webp" alt="Moses Daniel, founder of Moses Mastery" width="88" height="88" loading="lazy"><div><p class="ar-author-n">Moses Daniel</p><p>Founder of Moses Mastery. We lead strategy and stay hands-on in every project, from design and conversion optimization to SEO, ads and AI automation for Shopify stores.</p><p class="ar-author-l"><a href="{p}about.html">About us</a> <a href="https://www.linkedin.com/in/mosesmastery/" rel="me noopener" target="_blank">LinkedIn</a> <a href="https://x.com/moses_mastery" rel="me noopener" target="_blank">X</a></p></div></section>
    </article>
    <section class="bl-related" aria-label="More articles"><h2>Keep reading</h2><div class="bl-grid bl-grid-3">{rel}</div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, "blog", a["slug"], "index.html"), page)

# ---------- 2b. service landing pages ----------
def strip_tags(t): return re.sub(r"<[^>]+>", "", html.unescape(t)).strip()
TODAY = "2026-10-28"
for sv in SERVICES + NICHES + MIGRATIONS:
    p = "../../"; url = f'{SITE}/services/{sv["slug"]}/'
    graph = [ORG, PERSON,
        {"@type": "Service", "@id": url + "#service", "name": sv["title"], "description": sv["desc"], "url": url, "provider": {"@id": SITE + "/#org"}, "areaServed": "Worldwide", "serviceType": sv["title"]},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/services/"}, {"@type": "ListItem", "position": 3, "name": sv["title"], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in sv["faqs"]]}]
    _tw = {d["en_twin"].strip("/").split("/")[-1]: d for d in DE_PAGES if d["en_twin"]}
    _hl = hreflang(url, SITE + "/de/" + _tw[sv["slug"]]["slug"] + "/") if sv["slug"] in _tw else ""
    page = head(sv["stitle"], sv["desc"], url, p, OG, "website", _hl + ld({"@context": "https://schema.org", "@graph": graph}))
    secs = "".join(f'<h2 id="s{i}">{h}</h2>{b}' for i, (h, b) in enumerate(sv["sections"]))
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a_)}</p></details>' for q, a_ in sv["faqs"])
    rel = [a for a in ARTICLES if a["slug"] in sv["related"]]
    relh = "".join(f'<article class="bl-card"><a href="{p}blog/{r["slug"]}/" class="bl-card-img" tabindex="-1" aria-hidden="true">{cover_img(r, p)}</a><div class="bl-card-body"><p class="bl-meta"><span class="bl-tag">{r["tag"]}</span><span>{r["mins"]} min read</span></p><h3><a href="{p}blog/{r["slug"]}/">{esc(r["title"])}</a></h3></div></article>' for r in rel).replace('src="{}asset'.format(p), 'src="{}asset'.format(p))
    others = "".join(f'<li><a href="../{o["slug"]}/">{o["nav"]}</a></li>' for o in SERVICES if o["slug"] != sv["slug"])
    if sv in SERVICES or True: others += "".join(f'<li><a href="../{o["slug"]}/">Shopify for {o["nav"]}</a></li>' for o in NICHES if o["slug"] != sv["slug"])
    more = f'\n        <h2 id="more">Other services</h2><ul>{others}</ul>' if sv.get("more", True) else ""
    page += f'''<body class="bl-page">
  {header(p, "services")}
  <main id="main">
    <article class="ar">
      <header class="ar-head">
        <nav class="ar-crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span>/</span><a href="../">Services</a><span>/</span><span aria-current="page">{esc(sv["title"])}</span></nav>
        <h1>{esc(sv["h1"])}</h1>
        <p class="ar-by">By <strong><a href="{p}about.html">Moses Daniel</a></strong>, founder of Moses Mastery</p>
        <p class="bl-lead">{esc(sv["lead"])}</p>
      </header>
      <div class="ar-wrap sv-wrap"><div class="ar-body prose">{secs}
        <h2 id="faq">Frequently asked questions</h2><div class="sv-faq">{faq}</div>{more}
      </div></div>
      <section class="ar-cta"><h2>Ready to <em>get started</em>?</h2><p>Send your store link and goals. You will get a clear reply with where we would start and a fixed quote.</p>
        <div><a class="bl-btn" href="{p}contact.html">Request a quote <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" href="https://calendly.com/onwenmoses/30min" onclick="Calendly.initPopupWidget({{url: 'https://calendly.com/onwenmoses/30min?hide_gdpr_banner=1&primary_color=f7cb1a'}});return false;">Book a call</a> <a class="bl-btn bl-btn-ghost" href="{p}audit.html" data-cta="Service: Free scan">Free store scan</a> <a class="bl-btn bl-btn-ghost" href="https://wa.me/15818095630?text=Hi%20Moses%2C%20I%20am%20interested%20in%20{esc(sv['nav']).replace('&amp;','and')}" target="_blank" rel="noopener noreferrer" data-cta="Service: WhatsApp">WhatsApp</a></div>
        <p class="ar-cta-fine">See <a href="{p}pricing/">pricing and what affects your quote</a>. No guaranteed sales or rankings.</p></section>
    </article>
    <section class="bl-related" aria-label="Related guides"><h2>Related guides</h2><div class="bl-grid bl-grid-3">{relh}</div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, "services", sv["slug"], "index.html"), page)

# ---------- 2c. German section (/de/) ----------
def de_url(d): return SITE + "/de/" + (d["slug"] + "/" if d["slug"] else "")
for d in DE_PAGES:
    if not d["slug"]: continue  # German home is generated from the English home below
    p = "../" if not d["slug"] else "../../"
    p = "../" if not d["slug"] else "../../"
    url = de_url(d); en_url = SITE + "/" + d["en_twin"]
    en_rel = d["en_twin"]
    active = "leist"
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Start", "item": SITE + "/de/"}] + ([{"@type": "ListItem", "position": 2, "name": d["nav"], "item": url}] if d["slug"] else [])
    graph = [ORG, PERSON,
        {"@type": "Service", "@id": url + "#service", "name": d["title"], "description": d["desc"], "url": url, "inLanguage": "de", "provider": {"@id": SITE + "/#org"}, "areaServed": [{"@type": "Country", "name": "Deutschland"}, {"@type": "Country", "name": "Österreich"}, {"@type": "Country", "name": "Schweiz"}], "serviceType": d["title"]},
        {"@type": "BreadcrumbList", "itemListElement": crumbs},
        {"@type": "FAQPage", "inLanguage": "de", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in d["faqs"]]}]
    page = head(d["stitle"], d["desc"], url, p, OG, "website", hreflang(en_url, url).replace(f'hreflang="en" href="{en_url}"', f'hreflang="en" href="{en_url}"') + ld({"@context": "https://schema.org", "@graph": graph}), lang="de", locale="de_DE")
    page = page.replace('<link rel="alternate" hreflang="de" href="%s">' % url, '<link rel="alternate" hreflang="de" href="%s">' % url)
    secs = "".join(f'<h2 id="s{i}">{h}</h2>{b_.replace("{p}", p)}' for i, (h, b_) in enumerate(d["sections"]))
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a_)}</p></details>' for q, a_ in d["faqs"])
    crumb = f'<nav class="ar-crumbs" aria-label="Brotkrumen"><a href="{p}de/">Start</a>' + (f'<span>/</span><span aria-current="page">{esc(d["nav"])}</span>' if d["slug"] else "") + '</nav>'
    page += f'''<body class="bl-page">
  {header_de(p, active, en_rel)}
  <main id="main">
    <article class="ar">
      <header class="ar-head">
        {crumb}
        <h1>{esc(d["h1"])}</h1>
        <p class="ar-by">Von <strong>Moses Daniel</strong>, Gründer von Moses Mastery &middot; <a href="{p}{en_rel}" hreflang="en" lang="en">Read in English</a></p>
        <p class="bl-lead">{esc(d["lead"])}</p>
      </header>
      <div class="ar-wrap sv-wrap"><div class="ar-body prose">{secs}
        <h2 id="faq">Häufige Fragen</h2><div class="sv-faq">{faq}</div>
      </div></div>
      <section class="ar-cta"><h2>Bereit für den <em>nächsten Schritt</em>?</h2><p>Senden Sie den Link zu Ihrem Shop und Ihre Ziele. Sie erhalten eine klare Antwort, wo wir anfangen würden, und ein Festpreis-Angebot.</p>
        <div><a class="bl-btn" href="{p}contact.html">Angebot anfragen <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" href="{p}audit.html">Kostenloser Store-Scan</a></div></section>
    </article>
  </main>
  {footer_de(p)}
''' + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, "de", d["slug"], "index.html") if d["slug"] else os.path.join(ROOT, "de", "index.html"), page)

# ---------- 2e. German services hub ----------
_p = "../../"; _url = SITE + "/de/leistungen/"
_svc = [x for x in DE_PAGES if x["slug"]]
_cards = "".join('<article class="bl-card"><div class="bl-card-body"><h2><a href="%sde/%s/">%s</a></h2><p>%s</p><a class="bl-more" href="%sde/%s/">Mehr erfahren <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></div></article>' % (_p, d["slug"], esc(d["title"]), esc(d["desc"]), _p, d["slug"]) for d in _svc)
_graph = [ORG, PERSON, {"@type": "CollectionPage", "@id": _url + "#page", "name": "Shopify-Leistungen", "url": _url, "inLanguage": "de", "isPartOf": {"@id": SITE + "/#org"}},
    {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": SITE + "/de/" + d["slug"] + "/", "name": d["title"]} for i, d in enumerate(_svc)]},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": SITE + "/de/"}, {"@type": "ListItem", "position": 2, "name": "Leistungen", "item": _url}]}]
page = head("Shopify Leistungen: Design, CRO, SEO, Werbung & KI | Moses Mastery", "Shopify Webdesign, Conversion-Optimierung, SEO, Meta-, Google- und TikTok-Werbung, Google Merchant Center, Etsy SEO und KI-Automatisierung für E-Commerce-Marken, von Moses Mastery.", _url, _p, OG, "website", hreflang(SITE + "/services/", _url) + ld({"@context": "https://schema.org", "@graph": _graph}), lang="de", locale="de_DE")
page += f'''<body class="bl-page">
  {header_de(_p, "leist", "services/")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Leistungen</p><h1>Shopify <em>Leistungen.</em></h1>
      <p class="bl-lead">Design, Conversion, Suche, Werbung und KI-Automatisierung für Shopify-Shops, von einem Spezialisten. Wählen Sie, was Sie brauchen, oder senden Sie den Link zu Ihrem Shop, dann sagen wir Ihnen, wo wir anfangen würden. Projekte und Support laufen auf Englisch.</p></section>
    <section class="bl-list" aria-label="Leistungen"><div class="bl-grid">{_cards}</div></section>
    <section class="bl-cta"><h2>Unsicher, wo Sie <em>anfangen</em> sollen?</h2><p>Senden Sie uns den Link zu Ihrem Shop, dann sagen wir Ihnen, was wir zuerst beheben würden.</p><a class="bl-btn" href="{_p}de/kontakt/">Shop-Check anfragen <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></section>
  </main>
  {footer_de(_p)}
''' + TAIL % (_p, _p, _p, _p)
W(os.path.join(ROOT, "de", "leistungen", "index.html"), page)

# ---------- 2d. German home = the full English home page with German text ----------
def build_de_page(src, out, de_path, en_url, title, desc, active, en_rel, faqs=None, noindex=False, mark_form=False):
    """Generate a German twin of an English root page (same design/JS), with German text, header, footer and head."""
    t = open(os.path.join(ROOT, src), encoding="utf8").read()
    P = "../" * (len(out) - 1)
    def up(m):
        v = m.group(2)
        if v.startswith(("http", "/", "#", "mailto:", "tel:", "data:", "javascript:")) or not v: return m.group(0)
        return f'{m.group(1)}"{P}{v}"'
    t = re.sub(r'((?:src|href|data-src|data-src-m|poster|data-img)=)"([^"]*)"', up, t)
    t = t.replace("url(asset/", f"url({P}asset/")  # inline style pictures, such as the logo splash
    def up_set(m):
        parts = []
        for item in m.group(2).split(","):
            item = item.strip()
            if item and not item.startswith(("http", "/", "data:")): item = P + item
            parts.append(item)
        return f'{m.group(1)}"{", ".join(parts)}"'
    t = re.sub(r'((?:srcset|data-srcset)=)"([^"]*)"', up_set, t)
    for _d in DE_PAGES:
        if _d["en_twin"]: t = t.replace('"' + P + _d["en_twin"] + '"', '"' + P + 'de/' + _d["slug"] + '/"')
    t = t.replace('"' + P + 'services/"', '"' + P + 'de/leistungen/"').replace('"' + P + 'contact.html"', '"' + P + 'de/kontakt/"')
    t = re.sub(r"<!-- mm-header -->.*?<!-- /mm-header -->", lambda m: header_de(P, active, en_rel), t, flags=re.S)
    t = re.sub(r"<!-- mm-footer -->.*?<!-- /mm-footer -->", lambda m: footer_de(P), t, flags=re.S)
    if mark_form: t = t.replace('name="redirect" value="../thankyou.html"', 'name="redirect" value="https://www.mosesmastery.com/de/danke/"').replace('name="redirect" value="thankyou.html"', 'name="redirect" value="https://www.mosesmastery.com/de/danke/"')
    head_, body_ = t.split("</head>", 1)
    body_, miss = de_translate(body_)
    url = SITE + de_path
    def setm(h, pat, val): return re.sub(pat, lambda m: m.group(1) + val + '"', h)
    head_ = head_.replace('<html lang="en">', '<html lang="de">')
    head_ = re.sub(r"<title>.*?</title>", lambda m: f"<title>{esc(title)}</title>", head_, flags=re.S)
    for pat in (r'(<meta name="description" content=")[^"]*"', r'(<meta property="og:description" content=")[^"]*"', r'(<meta name="twitter:description" content=")[^"]*"'): head_ = setm(head_, pat, esc(desc, True))
    for pat in (r'(<meta property="og:title" content=")[^"]*"', r'(<meta name="twitter:title" content=")[^"]*"'): head_ = setm(head_, pat, esc(title, True))
    head_ = head_.replace('content="en_US"', 'content="de_DE"').replace("Moses Mastery: Shopify design, CRO, ads and AI automation", "Moses Mastery: Shopify Design, CRO, Werbung und KI-Automatisierung")
    head_ = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', head_)
    head_ = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', head_)
    head_ = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", head_)
    if not noindex:
        head_ = head_.replace(f'<link rel="canonical" href="{url}">', f'<link rel="canonical" href="{url}">\n' + hreflang(en_url, url).rstrip("\n"))
    graph = [ORG, PERSON, {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": SITE + "/de/"}] + ([{"@type": "ListItem", "position": 2, "name": title.split("|")[0].strip(), "item": url}] if de_path != "/de/" else [])}]
    if de_path == "/de/":
        D = [d for d in DE_PAGES if not d["slug"]][0]
        graph.insert(2, {"@type": "Service", "@id": url + "#service", "name": D["title"], "description": D["desc"], "url": url, "inLanguage": "de", "provider": {"@id": SITE + "/#org"}, "areaServed": [{"@type": "Country", "name": "Deutschland"}, {"@type": "Country", "name": "Österreich"}, {"@type": "Country", "name": "Schweiz"}], "serviceType": D["title"]})
        fq = [(re.sub(r"<[^>]+>", "", q), re.sub(r"<[^>]+>", "", a_)) for q, a_ in re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", body_, re.S)]
        graph.append({"@type": "FAQPage", "inLanguage": "de", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in fq]})
    head_ = re.sub(r'  <script type="application/ld\+json">.*?</script>\n?', "", head_, flags=re.S)
    head_ = head_.rstrip() + "\n" + ld({"@context": "https://schema.org", "@graph": graph}).rstrip("\n") + "\n"
    W(os.path.join(ROOT, *out), head_ + "</head>" + body_)
    return miss

_miss = build_de_page("index.html", ("de", "index.html"), "/de/", SITE + "/", [d for d in DE_PAGES if not d["slug"]][0]["stitle"], [d for d in DE_PAGES if not d["slug"]][0]["desc"], "home", "")
_miss += build_de_page("contact.html", ("de", "kontakt", "index.html"), "/de/kontakt/", SITE + "/contact.html", "Kontakt: Angebot für Ihren Shopify-Shop anfragen | Moses Mastery", "Erzählen Sie Moses Mastery von Ihrem Shopify-Shop oder E-Commerce-Projekt. Buchen Sie ein Strategiegespräch oder fragen Sie ein Festpreis-Angebot an. Projekte und Support laufen auf Englisch.", "contact", "contact.html", mark_form=True)
_miss += build_de_page("thankyou.html", ("de", "danke", "index.html"), "/de/danke/", SITE + "/thankyou.html", "Danke | Moses Mastery", "Danke für Ihre Nachricht an Moses Mastery.", "contact", "thankyou.html", noindex=True, mark_form=True)
_miss += build_de_page("projects.html", ("de", "projekte", "index.html"), "/de/projekte/", SITE + "/projects.html", "Projekte: Shopify-Shops und Websites, an denen wir gearbeitet haben | Moses Mastery", "Eine Auswahl der Shopify-Shops und Websites, an denen Moses Mastery gearbeitet hat, mit unserer jeweiligen Rolle. Ohne erfundene Umsatzzahlen.", "projects", "projects.html")
_miss = [m for m in _miss if m]
if _miss: print("German pages: still English ->", sorted(set(_miss)))

# hub page
p = "../"; url = SITE + "/services/"
hub_ld = {"@context": "https://schema.org", "@graph": [ORG, PERSON,
    {"@type": "CollectionPage", "@id": url + "#page", "name": "Shopify services", "url": url, "isPartOf": {"@id": SITE + "/#org"}},
    {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{SITE}/services/{sv["slug"]}/', "name": sv["title"]} for i, sv in enumerate(SERVICES)]},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Services", "item": url}]}]}
ncards = "".join(f'''<article class="bl-card"><div class="bl-card-body"><h2><a href="{n["slug"]}/">{esc(n["title"])}</a></h2><p>{esc(n["desc"])}</p><a class="bl-more" href="{n["slug"]}/">Learn more <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></div></article>''' for n in NICHES)
page = head("Shopify Services: Design, CRO, SEO, Ads & AI | Moses Mastery", "Shopify store design, conversion optimization, SEO, Meta, Google and TikTok ads, and AI automation for eCommerce brands, from Moses Mastery.", url, p, OG, "website", hreflang(url, SITE + "/de/leistungen/") + ld(hub_ld))
def _drop(sv):
    if not sv.get("drop"): return ""
    li = "".join(f'<li><a href="{m["slug"]}/">{esc(m["nav"])}</a></li>' for m in MIGRATIONS)
    return f'<details class="svc-drop"><summary>All platform migrations ({len(MIGRATIONS)})</summary><ul>{li}</ul></details>'
cards = "".join(f'''<article class="bl-card"><div class="bl-card-body"><h2><a href="{sv["slug"]}/">{esc(sv["title"])}</a></h2><p>{esc(sv["desc"])}</p><a class="bl-more" href="{sv["slug"]}/">Learn more <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>{_drop(sv)}</div></article>''' for sv in SERVICES)
_agencies = f' Comparing agencies? Read our guide to the <a href="../{listicle.SLUG}/">{listicle.LINK}</a>.' if listicle.READY else ""
page += f'''<body class="bl-page">
  {header(p, "services")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Services</p><h1>Shopify <em>services.</em></h1>
      <p class="bl-lead">Design, conversion, search, ads and AI automation for Shopify stores, from one specialist. Choose what you need, or send your store link and we will tell you where we would start.{_agencies}</p></section>
    <section class="bl-list" aria-label="Services"><div class="bl-grid">{cards}</div></section>
    <section class="bl-list" aria-label="By industry"><h2 style="max-width:1100px;margin:0 auto 1rem;padding:0 1.4rem">By industry</h2><div class="bl-grid">{ncards}</div></section>
    <section class="bl-cta"><h2>Not sure where to <em>start</em>?</h2><p>Send us your store link and we will tell you what we would fix first.</p><a class="bl-btn" href="{p}contact.html">Request a store review <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "services", "index.html"), page)

# privacy page (plain-language; keep in step with js/track.js)
p = ""; url = SITE + "/privacy.html"
PRIV = """<h2>The short version</h2>
<p>This site counts visits so we can see what works. It does not use advertising cookies, it does not sell data, and it never records what you type into a form.</p>
<h2>What is recorded when you visit</h2>
<ul>
<li>The pages you open, how long you stay, and how far you scroll.</li>
<li>Which buttons and links you click (for example Book a call, WhatsApp or email), and whether you start or send the contact form. The text you type is never recorded.</li>
<li>Your device type, browser, operating system, screen width, time zone, and the site you came from.</li>
<li>Your approximate location (country, region and city). To work this out, your browser asks a geolocation service (ipwho.is, or geojs.io or ipapi.co if the first is unavailable), which sees your IP address as any website you visit would. We never receive or store your IP address.</li>
<li>Technical signals that help us fix the site: page speed, and errors your browser hits.</li>
</ul>
<p>This data is stored in a database we control (Supabase). It carries a random identifier kept in your browser storage, not your name or email. The identifier is not a cookie and is not shared with advertisers.</p>
<h2>Session recordings and heatmaps</h2>
<p>If switched on, this site uses Microsoft Clarity to show us anonymised recordings and heatmaps of how pages are used. Everything typed into form fields is masked. Clarity is not started for visitors in European time zones. Microsoft\u2019s privacy statement is at <a href="https://privacy.microsoft.com/privacystatement" rel="noopener noreferrer">privacy.microsoft.com</a>.</p>
<p>This site also uses Google Analytics 4, which shows us in aggregate how many people visit, which pages they open and which actions they take. Google sets cookies for this. It is not started for visitors in European time zones, and it is switched off when your browser sends Do Not Track. Google’s privacy policy explains how Google handles that data.</p>
<h2>When you contact us</h2>
<p>The free store scan needs only a public store link, which is checked through Google PageSpeed Insights and our scanning function and is not tied to your name or email. If you send the contact form or the calculator review form, your answers, name and email are delivered to us by Web3Forms and are also saved in our database (Supabase) so a request is never lost. They are used only to reply to you. Please do not share passwords or card details in the forms. If you book a call, Calendly handles that booking under its own privacy policy.</p>
<h2>Your choices</h2>
<ul>
<li>If your browser sends <strong>Do Not Track</strong>, no analytics are recorded. Automated visitors such as search crawlers and speed-test tools are not counted.</li>
<li>You can also block the tracker with any content blocker, and the site still works.</li>
<li>To ask what is held about you, or to have it deleted, email <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a> and include the approximate date and device of your visit.</li>
</ul>
<h2>Who is responsible</h2>
<p>Moses Mastery, run by Moses Daniel. Questions: <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>. Last updated 28 October 2026.</p>"""
page = head("Privacy | Moses Mastery", "What Moses Mastery records when you visit this website, why, and how to opt out.", url, p, OG, "website")
page += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Privacy</p><h1>How this site <em>handles data.</em></h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem"><div class="prose">{PRIV}</div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "privacy.html"), page)


# ---------- 2f. About page ----------
ABOUT_BODY = """<p><strong>Moses Mastery is a Shopify design and growth business founded by Moses Daniel in March 2024.</strong> We work with eCommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. We design, optimize and grow online stores: better design, faster pages, clearer offers, search visibility and paid ads that send the right people to a store that is ready for them.</p>
<figure style="margin:1.6rem 0"><img src="asset/founder.webp" srcset="asset/founder-600.webp 600w, asset/founder.webp 1000w" sizes="(max-width: 720px) 92vw, 520px" width="1000" height="1333" alt="Moses Daniel, founder of Moses Mastery" loading="lazy" decoding="async" style="max-width:100%;height:auto;border-radius:18px"><figcaption>Moses Daniel, founder of Moses Mastery</figcaption></figure>

<h2>Who is behind Moses Mastery?</h2>
<p>Moses Mastery was founded by Moses Daniel, our CEO. We help online brands get more from the store they already have, through strategic branding, conversion-focused design and high-performance development.</p>
<p>Strategy, conversion optimization, user experience and brand have to work together as one system. Our CEO stays hands-on in every project, from strategy to design to marketing.</p>

<h2>What do we do?</h2>
<ul>
<li><a href="services/shopify-store-design/">Shopify store design and development</a></li>
<li><a href="services/shopify-conversion-rate-optimization/">Conversion rate optimization and store audits</a></li>
<li><a href="services/shopify-seo/">Shopify SEO</a> and <a href="services/google-merchant-center-optimization/">Google Merchant Center</a></li>
<li><a href="services/meta-ads-for-shopify/">Meta, Google and TikTok ads</a></li>
<li><a href="services/tiktok-shop-setup-and-management/">TikTok Shop setup and management</a></li>
<li><a href="services/etsy-seo-and-store-optimization/">Etsy SEO and shop optimization</a></li>
<li><a href="services/ai-automation-for-shopify/">AI automation for eCommerce stores</a></li>
</ul>

<h2>Who do we work with?</h2>
<p>Online brands across many niches, including pet, apparel, drinks, restaurants, skincare and supplements. You can see examples of the stores we have worked on on the <a href="projects.html">projects page</a>. We work with clients worldwide, and parts of this site are available in <a href="de/">German</a>.</p>

<h2>How do we work?</h2>
<ul>
<li><strong>We start with a free scan.</strong> The <a href="audit.html">store scanner</a> shows what can be measured from outside your store, and a personal review adds design, offer and checkout.</li>
<li><strong>Fixed quotes.</strong> You get a clear scope and price before work starts. Store packages are one-time project fees, and marketing packages are monthly.</li>
<li><strong>Honest expectations.</strong> We don&rsquo;t guarantee sales or rankings, because no one can. We show you what we change and why.</li>
</ul>

<h2>Where to find us</h2>
<p>You can find Moses Mastery on <a href="https://www.linkedin.com/in/mosesmastery/" rel="me noopener" target="_blank">LinkedIn</a>, <a href="https://x.com/moses_mastery" rel="me noopener" target="_blank">X</a>, <a href="https://www.instagram.com/moses__mastery" rel="me noopener" target="_blank">Instagram</a> and <a href="https://www.producthunt.com/@mosesmastery" rel="me noopener" target="_blank">Product Hunt</a>. You can also find our <a href="https://maps.google.com/?cid=4546486134499120893" rel="me noopener" target="_blank">Google Business Profile</a>. Worked with us? We would appreciate a <a href="https://g.page/r/Cf0WDw8NXRg_EBM/review" rel="noopener" target="_blank">review on Google</a>.</p>

<h2>Talk to us</h2>
<p>Have a store that should be growing faster? <a href="contact.html">Book a free strategy call</a>, run the <a href="audit.html">free store scan</a>, or email <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>.</p>"""
p = ""; url = SITE + "/about.html"
_ab_ld = ld({"@context": "https://schema.org", "@graph": [ORG, dict(PERSON, jobTitle="Founder", image=SITE + "/asset/founder.webp", sameAs=ORG["sameAs"]),
    {"@type": "AboutPage", "@id": url + "#page", "url": url, "name": "About Moses Mastery", "about": {"@id": SITE + "/#org"}, "mainEntity": {"@id": SITE + "/#person"}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "About", "item": url}]}]})
pg = head("About Moses Mastery | Shopify Design and Growth Agency", "Moses Mastery is a Shopify design and growth agency founded in March 2024 and led by Moses Daniel, CEO. We work with ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc.", url, p, OG, "website", _ab_ld)
pg += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>About</p><h1>About Moses Mastery</h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem"><div class="prose">{ABOUT_BODY}</div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "about.html"), pg)

# our approach page (helps Google understand the site structure; honest process, no results claims)
APPROACH_BODY = """<p>Every store is different, but the way we work is the same. We start by finding out what is actually holding your store back, we fix the biggest things first, and we measure what changed. Here is how a project runs from the first message to the first results report.</p>

<h2>1. Audit: we look before we touch anything</h2>
<p>We review your store, your traffic and your numbers to find where visitors drop off and why. You can start with the <a href="audit.html">free store audit</a>, which checks speed and common issues, and then we go deeper with you on a call. At the end you get a short list of what we would change first and why.</p>

<h2>2. Quote: a clear scope and a fixed price</h2>
<p>We agree the scope, the deliverables, the timeline and the price in writing before any work starts. Ad spend is paid by you straight to the ad platform and is never hidden inside our fee. You can read the details in our <a href="terms.html">terms</a> and <a href="refund-policy.html">refund policy</a>.</p>

<h2>3. Build: we design and fix the store</h2>
<p>We work on the parts that affect sales first: product pages, collection pages, the cart and checkout path, mobile layout and page speed. We ask you to give us access through each platform\u2019s proper collaborator or staff invitation, never by sharing a password. Depending on the project this is <a href="services/shopify-store-design/">store design and development</a>, <a href="services/shopify-conversion-rate-optimization/">conversion rate optimization</a> or <a href="services/shopify-seo/">Shopify SEO</a>.</p>

<h2>4. Launch: we ship and set up tracking</h2>
<p>We publish the changes carefully, check them on real phones and desktops, and set up tracking so every change can be measured. Nothing goes live that we have not tested.</p>

<h2>5. Grow: ads, testing and reporting</h2>
<p>Once the store is ready to convert, we can run <a href="services/meta-ads-for-shopify/">Meta, Google and TikTok ads</a> and keep testing improvements. You get plain language updates on what we changed, what the numbers show and what we plan to do next.</p>

<h2>What you can expect from us</h2>
<ul>
<li><strong>Honest scope.</strong> We tell you when something will not help, and we do not sell work you do not need.</li>
<li><strong>No invented numbers.</strong> We do not promise a specific rise in sales, rankings or return on ad spend, because results depend on your product, price, traffic and market.</li>
<li><strong>Clear communication.</strong> One main contact and regular updates, working remotely with brands worldwide, including the USA, UK, Canada, Germany, Australia, etc.</li>
<li><strong>You own the result.</strong> Once a project is paid in full, you own the deliverables made for you.</li>
</ul>

<h2>Ready to start?</h2>
<p>See the full list of <a href="services/">services</a>, look at <a href="projects.html">projects we have worked on</a>, or <a href="contact.html">contact us</a> for a free strategy call.</p>"""
p = ""; url = SITE + "/approach.html"
_ap_ld = ld({"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "@id": url + "#page", "url": url, "name": "Our Approach | Moses Mastery", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Our Approach", "item": url}]}]})
pg = head("Our Approach | How Moses Mastery Works on Shopify Stores", "How we work at Moses Mastery: audit, clear quote, build, launch with tracking, then grow with ads and testing. Honest scope and no invented promises.", url, p, OG, "website", extra=_ap_ld)
pg += f'''<body class="bl-page">
  {header(p, "approach")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>How we work</p><h1>Our Approach</h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem"><div class="prose">{APPROACH_BODY}</div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "approach.html"), pg)

# ---------- pricing page (/pricing/) ----------
PRICING_FAQS = [
 ("How much does a Shopify designer charge?", "Our one time store packages start at $500 (Starter), $1,500 (Growth) and $5,000 (Premium). The final figure depends on the number of products, pages and features, and you get it as a fixed written quote before any work starts."),
 ("Do you offer payment plans?", "Payment terms are written into your scope before work starts. If you need a larger project split into stages, mention it when you request your quote and we will confirm in writing what is possible."),
 ("What is not included in the price?", "Your Shopify plan, domain, paid apps, a paid theme licence on Starter and Growth (the Premium package includes one), product photography, and ad spend are paid by you directly to the provider. Anything outside the written scope is quoted separately before we do it."),
 ("How fast can we start?", "Once you accept the written scope and the first payment is made, we confirm a start date in writing. The date depends on our current workload and on how ready your products, images and copy are."),
 ("What if I only need an audit?", "Start with the free store scan, which needs no signup. If you want a personal review of your store: " + AUDIT_LINE + " Any fixes are quoted separately. " + CREDIT),
 ("Do you guarantee sales or rankings?", "No. Nobody can honestly promise sales or search rankings. We agree the work in writing, do it properly and report real numbers."),
]
_pr_faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a_)}</p></details>" for q, a_ in PRICING_FAQS)
PRICING_BODY = """<h2 id="store">Store launch packages (one time)</h2>
<p>Prices are starting points. Your fixed quote depends on the number of products, pages and features. To compare with the wider market, see <a href="../blog/shopify-store-design-cost/">what Shopify website design costs</a> or use the <a href="../shopify-cost-calculator.html">store cost calculator</a>.</p>
<table><thead><tr><th>Package</th><th>From</th><th>Included</th><th>Not included</th></tr></thead><tbody>
<tr><td><strong>Starter</strong><a class="pk-btn pk-alt" data-cta="Pricing: Choose Starter" href="../contact.html?package=Starter">Choose Starter</a></td><td>$500</td><td>Conversion focused store design, product and niche research, payment gateway setup, SSL certificate setup.</td><td>Premium design and UX work, multilanguage and multicurrency setup, advanced custom features.</td></tr>
<tr><td><strong>Growth</strong><span class="rec-badge">Recommended</span><a class="pk-btn" data-cta="Pricing: Choose Growth" href="../contact.html?package=Growth">Choose Growth</a></td><td>$1,500</td><td>Everything in Starter, plus premium store design and UX, and multilanguage and multicurrency setup.</td><td>Advanced custom features, privacy, terms and policy pages setup.</td></tr>
<tr><td><strong>Premium</strong><a class="pk-btn pk-alt" data-cta="Pricing: Choose Premium" href="../contact.html?package=Premium">Choose Premium</a></td><td>$5,000</td><td>Everything in Growth, plus a custom premium theme with its licence included, advanced custom features scoped to your store (for example bundles, subscriptions, quizzes or app integrations), migration of products, customers and orders from another platform with redirects for your old URLs, technical SEO setup, analytics and ad pixel setup, and privacy, terms and policy pages setup.</td><td>Ongoing marketing, ad spend, paid apps, and anything outside the written scope.</td></tr>
</tbody></table>
<h2 id="growth">Growth marketing plans (monthly)</h2>
<p>Monthly plans are quoted to your store and goals. Ad spend is paid directly to Meta, Google and TikTok and is not included in these prices.</p>
<table><thead><tr><th>Plan</th><th>From per month</th><th>Included</th></tr></thead><tbody>
<tr><td><strong>Launch</strong><a class="pk-btn pk-alt" data-cta="Pricing: Choose Launch" href="../contact.html?package=Launch">Choose Launch</a></td><td>$2,000</td><td>Conversion rate optimization, content strategy, search engine optimization, automated email flows, and Meta, Google and TikTok ad campaigns.</td></tr>
<tr><td><strong>Accelerate</strong><span class="rec-badge">Recommended</span><a class="pk-btn" data-cta="Pricing: Choose Accelerate" href="../contact.html?package=Accelerate">Choose Accelerate</a></td><td>$6,000</td><td>Everything in Launch, plus advanced email marketing and a social proof and review strategy.</td></tr>
<tr><td><strong>Elite</strong><a class="pk-btn pk-alt" data-cta="Pricing: Choose Elite" href="../contact.html?package=Elite">Choose Elite</a></td><td>$10,500</td><td>Everything in Accelerate, plus continuous performance optimization, multiplatform ad management and advanced retargeting funnels.</td></tr>
</tbody></table>
<h2 id="quote">What affects your quote</h2>
<ul><li><strong>Size of the catalogue:</strong> the number of products, collections and variants.</li>
<li><strong>Pages and features:</strong> custom sections, bundles, subscriptions, quizzes or integrations.</li>
<li><strong>Markets:</strong> extra languages, currencies, taxes and shipping zones.</li>
<li><strong>Migration:</strong> moving products, customers and orders from another platform, and redirecting old URLs.</li>
<li><strong>Content readiness:</strong> whether your photos, product facts and copy are ready or need work.</li>
<li><strong>Deadline:</strong> a tight launch date can limit what fits.</li></ul>
<h2 id="payment">How payment and access work</h2>
<ol><li><strong>Written scope.</strong> You send your store link and goals. We reply with a written scope and a fixed quote.</li>
<li><strong>Payment before work starts.</strong> Work begins after you accept the scope and the first payment is made.</li>
<li><strong>Revisions as scoped.</strong> The number of revision rounds is stated in your scope.</li>
<li><strong>Collaborator access.</strong> You give us access through a Shopify collaborator request, so your login stays yours.</li>
<li><strong>Never share passwords.</strong> We never need your passwords. If anyone asks you to send one in our name, do not.</li></ol>
<h2 id="audit">Audits</h2>
<p>The <a href="../audit.html">free store scan</a> checks speed, mobile setup, SEO basics and trust signals with no signup. If you want a person to review your store, choose the <a href="../services/shopify-conversion-rate-optimization/">Shopify CRO audit</a>.</p>
<p><strong>""" + AUDIT_LINE + """</strong> Any fixes are quoted separately.</p>
<p>""" + CREDIT + """</p>
<h2 id="faq">Pricing questions</h2>
<div class="sv-faq">""" + _pr_faq + """</div>
<h2 id="next">Next step</h2>
<p><a href="../audit.html">Run the free scan</a>, <a href="https://calendly.com/onwenmoses/30min" target="_blank" rel="noopener noreferrer" data-cta="Pricing: Calendly">book a free strategy call</a>, or <a href="https://wa.me/15818095630?text=PRICING" target="_blank" rel="noopener noreferrer" data-cta="Pricing: WhatsApp">message us on WhatsApp</a>. You can also <a href="../contact.html">request a quote</a>.</p>
"""
def _stack(h):
    def one(m):
        t = m.group(0)
        heads = re.findall(r"<th>(.*?)</th>", t)
        body = t.split("<tbody>")[1]
        rows = re.findall(r"<tr>(.*?)</tr>", body, re.S)
        out = ""
        for r in rows:
            rec = "rec-badge" in r
            cells = re.findall(r"<td>(.*?)</td>", r, re.S)
            out += ('<tr class="rec">' if rec else "<tr>") + "".join(f'<td data-label="{heads[i]}">{c}</td>' for i, c in enumerate(cells)) + "</tr>"
        return '<table class="stack"><thead><tr>' + "".join(f"<th>{x}</th>" for x in heads) + "</tr></thead><tbody>" + out + "</tbody></table>"
    return re.sub(r"<table>.*?</table>", one, h, flags=re.S)
PRICING_BODY = _stack(PRICING_BODY)
p = "../"; url = SITE + "/pricing/"
_pr_ld = ld({"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "@id": url + "#page", "url": url, "name": "Shopify Agency Pricing: Fixed Quotes | Moses Mastery", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Pricing", "item": url}]},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in PRICING_FAQS]}]})
pg = head("Shopify Agency Pricing: Fixed Quotes | Moses Mastery", "Moses Mastery store packages from $500, $1,500 and $5,000, and monthly growth plans from $2,000. Written scope and a fixed quote before work starts. No guaranteed sales or rankings.", url, p, OG, "website", extra=hreflang(SITE + "/pricing/", SITE + "/de/preise/") + _pr_ld)
pg += f'''<body class="bl-page">
  {header(p, "price")}
  <main id="main">
    <article class="ar">
      <header class="ar-head">
        <nav class="ar-crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span>/</span><span aria-current="page">Pricing</span></nav>
        <h1>Clear pricing. Fixed quote before work starts.</h1>
        <p class="ar-by">By <strong><a href="{p}about.html">Moses Daniel</a></strong>, founder of Moses Mastery</p>
        <p class="bl-lead">Moses Mastery store packages are one time projects from $500 (Starter), $1,500 (Growth) and $5,000 (Premium). Growth marketing plans are monthly from $2,000, ad spend paid directly to platforms and not included. Every project gets a written scope and fixed quote before work starts. No guaranteed sales or rankings.</p>
      </header>
      <div class="ar-wrap sv-wrap"><div class="ar-body prose">{PRICING_BODY}</div></div>
    </article>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "pricing", "index.html"), pg)

# best Shopify agencies for small stores (copy in tools/listicle.py)
if listicle.READY:
    url = f"{SITE}/{listicle.SLUG}/"
    _l_img = f"{SITE}/asset/blog/{listicle.SLUG}.jpg"
    _l_cover = {"slug": listicle.SLUG, "title": listicle.H1}
    _l_toc = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', listicle.BODY))
    _l_ld = ld({"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "headline": listicle.H1, "description": listicle.DESC, "image": _l_img,
         "datePublished": listicle.PUBLISHED, "dateModified": listicle.UPDATED, "author": {"@type": "Person", "name": "Moses Daniel", "url": SITE + "/about.html"},
         "publisher": {"@id": SITE + "/#org"}, "isPartOf": {"@id": SITE + "/#website"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog/"}, {"@type": "ListItem", "position": 3, "name": listicle.H1, "item": url}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in listicle.FAQS]}]})
    pg = head(listicle.TITLE, listicle.DESC, url, p, _l_img, "article", extra=_l_ld)
    pg += f'''<body class="bl-page">
  {header(p, "blog")}
  <main id="main">
    <article class="ar">
      <header class="ar-head">
        <nav class="ar-crumbs" aria-label="Breadcrumb"><a href="{p}">Home</a><span>/</span><a href="{p}blog/">Blog</a><span>/</span><span aria-current="page">{esc(listicle.H1)}</span></nav>
        <h1>{esc(listicle.H1)}</h1>
        <p class="ar-by">By <strong><a href="{p}about.html">Moses Daniel</a></strong>, founder of Moses Mastery &middot; Updated {long_date(listicle.UPDATED)}</p>
      </header>
      <figure class="ar-cover">{cover_img(_l_cover, p, eager=True)}</figure>
      <div class="ar-wrap">
        <aside class="ar-toc" aria-label="On this page"><p>On this page</p><ol>{_l_toc}</ol></aside>
        <div class="ar-body prose">{_stack(listicle.BODY)}</div>
      </div>
      <section class="ar-author"><img src="{p}asset/founder-600.webp" alt="Moses Daniel, founder of Moses Mastery" width="88" height="88" loading="lazy"><div><p class="ar-author-n">Moses Daniel</p><p>Founder of Moses Mastery. This guide includes our own agency, as disclosed at the top.</p><p class="ar-author-l"><a href="{p}about.html">About us</a> <a href="https://www.linkedin.com/in/mosesmastery/" rel="me noopener" target="_blank">LinkedIn</a></p></div></section>
    </article>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, listicle.SLUG, "index.html"), pg)

# case study pages: only entries with published=true in tools/case_studies.json are built (never invent content)
import json as _json
_cs = _json.load(open(os.path.join(ROOT, "tools", "case_studies.json"), encoding="utf-8"))["cases"]
CASE_URLS = []
def _esc(t): return html.escape(str(t))
def _cs_page(c):
    p = "../../"; url = f"{SITE}/case-studies/{c['slug']}/"
    shot = c.get("screenshot") or (f"asset/brands/{c['slug']}.webp" if os.path.exists(os.path.join(ROOT, "asset", "brands", c["slug"] + ".webp")) else "")
    facts = [("Website", f'<a href="{_esc(c["store_url"])}" rel="noopener nofollow" target="_blank">{_esc(re.sub(r"^https?://(www[.])?", "", c["store_url"]).rstrip("/"))}</a>' if c.get("store_url") else ""),
             ("Platform", _esc(c.get("platform", "Shopify"))), ("Industry", _esc(c.get("niche", ""))), ("Country", _esc(c.get("country", ""))),
             ("Our role", _esc(c.get("role", ""))), ("Timeline", _esc(c.get("duration", "")))]
    fl = "".join(f'<div class="cs-f"><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts if v)
    if c.get("areas"): fl += '<div class="cs-f"><dt>Services</dt><dd><ul>' + "".join(f"<li>{_esc(x)}</li>" for x in c["areas"]) + "</ul></dd></div>"
    img = f'<figure class="cs-shot"><img src="{p}{shot}" alt="{_esc(c["name"])} Shopify store homepage" width="1200" height="800" loading="eager" decoding="async"></figure>' if shot else ""
    s = f'<section class="cs-top"><dl class="cs-facts">{fl}</dl>{img}</section>'
    s += f'<div class="cs-wrap"><h2 class="cs-lead">{_esc(c.get("headline") or c["summary"])}</h2>' + (f'<p>{_esc(c["intro"])}</p>' if c.get("intro") else "") + '</div>'
    if c.get("stats"):
        s += '<section class="cs-wrap"><p class="cs-k">Impact</p><div class="cs-stats">' + "".join(f'<div class="cs-stat"><b>{_esc(x["value"])}</b><span>{_esc(x["label"])}</span></div>' for x in c["stats"] if x.get("value") and x.get("label")) + '</div></section>'
    if c.get("quote"):
        by = f'<cite>{_esc(c["quote_by"])}</cite>' if c.get("quote_by") else ""
        s += f'<section class="cs-quote"><p class="cs-k">Client feedback</p><blockquote>\u201c{_esc(c["quote"])}\u201d</blockquote>{by}</section>'
    cols = ""
    if c.get("problem"): cols += f'<div class="cs-col"><h2>Challenge</h2><p>{_esc(c["problem"])}</p></div>'
    if c.get("changes"): cols += '<div class="cs-col"><h2>What we did</h2><ul>' + "".join(f"<li>{_esc(x)}</li>" for x in c["changes"]) + "</ul></div>"
    if cols: s += f'<section class="cs-cols">{cols}</section>'
    if c.get("approach"): s += '<section class="cs-wrap"><p class="cs-k">Our approach</p><ol class="cs-steps">' + "".join(f"<li>{_esc(x)}</li>" for x in c["approach"]) + "</ol></section>"
    if c.get("store_today"):
        t = c["store_today"]
        s += f'<section class="cs-wrap"><h2 class="cs-h">The store today</h2><p>What the live store showed when we checked it on {_esc(t["checked"])}.</p><dl class="cs-today">' + "".join(f'<div><dt>{_esc(x["title"])}</dt><dd>{_esc(x["text"])}</dd></div>' for x in t["items"]) + "</dl></section>"
    if c.get("gallery"): s += '<section class="cs-wrap cs-gal">' + "".join(f'<figure><img src="{p}{_esc(x["src"])}" alt="{_esc(c["name"])}: {_esc(x["caption"])}" width="{x["w"]}" height="{x["h"]}" loading="lazy" decoding="async"><figcaption>{_esc(x["caption"])}</figcaption></figure>' for x in c["gallery"]) + "</section>"
    if c.get("limits"): s += f'<section class="cs-wrap"><h2 class="cs-h">What this page does not show</h2><p>{_esc(c["limits"])}</p></section>'
    if c.get("result"): s += f'<section class="cs-result"><h2>Result</h2><p>{_esc(c["result"])}</p></section>'
    svc = f' See our <a href="{p}services/{c["service_slug"]}/">service</a>.' if c.get("service_slug") else ""
    s += f'<section class="cs-cta"><h2>Want similar work?</h2><p>Send us your store link and we will tell you what we would change first, with a fixed quote.{svc}</p><a class="bl-btn" href="{p}contact.html">Get a free quote <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" href="{p}case-studies/">See all case studies</a></section>'
    ld_ = ld({"@context": "https://schema.org", "@graph": [{"@type": "WebPage", "@id": url + "#page", "url": url, "name": f"{c['name']} Shopify case study", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Case studies", "item": SITE + "/case-studies/"}, {"@type": "ListItem", "position": 3, "name": c["name"], "item": url}]}]})
    ttl = c.get("title") or f"{c['name']}: Shopify case study"
    pg = head(f"{ttl} | Moses Mastery", f"{c['summary']}. What Moses Mastery changed and why.", url, p, OG, "website", extra=ld_)
    pg += f'''<body class="bl-page">
  {header(p, "cases")}
  <main id="main" class="cs-page">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Case study</p><h1>{_esc(ttl)}</h1></section>
    {s}
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
    os.makedirs(os.path.join(ROOT, "case-studies", c["slug"]), exist_ok=True)
    W(os.path.join(ROOT, "case-studies", c["slug"], "index.html"), pg)
for c in _cs:
    if not c.get("published"): continue
    _cs_page(c); CASE_URLS.append((f"/case-studies/{c['slug']}/", "0.7", "2026-12-22"))

# case studies list page
p = "../"; url = SITE + "/case-studies/"
CASE_DESC = "Shopify case studies from Moses Mastery: an eBay to Shopify move, a supplement store redesign and an Australian store redesign, with where each store started and what we did."
pg = head("Shopify Case Studies: Store Moves and Redesigns | Moses Mastery", CASE_DESC, url, p, OG, "website", extra=ld({"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "@id": url + "#page", "url": url, "name": "Shopify case studies", "description": CASE_DESC, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"},
     "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{url}{c['slug']}/", "name": c.get("title") or c["name"]} for i, c in enumerate(cases.CASES)]}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Case studies", "item": url}]}]}))
pg += f'''<body class="bl-page">
  {header(p, "cases")}
  <main id="main" class="cs-page">
    <section class="bl-hero"><h1>Shopify case studies</h1><p class="bl-lead">Where each store started and the work we did on it. We leave out sales figures, because we only publish numbers a client has agreed to share.</p></section>
    <section class="csx csx-list">{cases.cards(p, "h2")}</section>
    <section class="cs-cta"><h2>Want similar work?</h2><p>Send us your store link and we will tell you what we would change first, with a fixed quote.</p><a class="bl-btn" href="{p}contact.html">Get a free quote <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" href="{p}projects.html">See our projects</a></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
W(os.path.join(ROOT, "case-studies", "index.html"), pg)
CASE_URLS.insert(0, ("/case-studies/", "0.8", "2026-12-27"))

# legal pages (terms, refund, cookies) -- plain-language, kept consistent with privacy.html
LEGAL_UPDATED = "8 November 2026"
def legal_page(fname, title, kicker, h1, desc, body):
    p = ""; url = SITE + "/" + fname
    pg = head(title + " | Moses Mastery", desc, url, p, OG, "website")
    pg += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>{kicker}</p><h1>{h1}</h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem"><div class="prose">{body}<p><em>Last updated {LEGAL_UPDATED}.</em></p></div></section>
  </main>
  {footer(p)}
''' + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, fname), pg)

TERMS = """<h2>1. Who we are</h2>
<p>These terms apply to this website and to services provided by Moses Mastery, run by Moses Daniel (\u201cwe\u201d, \u201cus\u201d, \u201cMoses Mastery\u201d). Contact: <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>. By using the site or hiring us you agree to these terms.</p>
<h2>2. What we do</h2>
<p>We provide Shopify store design and development, conversion-rate optimization and audits, Shopify SEO, Meta, Google and TikTok advertising management, TikTok Shop setup and management, and AI automation, content and chat set-up. The exact scope, deliverables, timeline and price of any project are agreed in writing (a proposal, quote or message thread) before work starts.</p>
<h2>3. Quotes, payment and timelines</h2>
<ul>
<li>A quote stays valid for the period stated on it. Work begins when you accept it and any agreed deposit or first payment is received.</li>
<li>Invoices are due by the date shown on them. Work may be paused while an invoice is overdue.</li>
<li>Timelines depend on you providing content, access and feedback promptly. Delays on your side move the dates.</li>
<li>Ad spend is paid by you directly to the ad platform and is never part of our fee unless the quote says so.</li>
</ul>
<h2>4. Your responsibilities</h2>
<p>You confirm that you own or have the right to use the content, products, images, trademarks and accounts you give us. You are responsible for your store\u2019s products, prices, shipping, taxes, refunds to your own customers and compliance with the laws and platform rules (Shopify, Meta, Google) that apply to your business.</p>
<h2>5. Results</h2>
<p>We work to improve your store\u2019s design, speed, conversion and traffic, but we cannot promise a specific increase in sales, rankings or return on ad spend. Results depend on your product, market, budget, competition and platform changes outside our control. Past work shown on this site is not a guarantee of future results.</p>
<h2>6. Ownership</h2>
<p>Once a project is paid in full, you own the final deliverables made specifically for you (such as your store design, copy and custom assets). We keep ownership of our own tools, templates, code snippets and know-how, and of third-party items such as themes, apps and fonts, which stay under their own licences. Unless you ask otherwise, we may mention the project and show non-confidential screenshots in our portfolio.</p>
<h2>7. Confidentiality and access</h2>
<p>We treat your business information and any store or account access you give us as confidential and use it only to do the agreed work. Please give access through each platform\u2019s proper collaborator or staff invitation rather than sharing passwords, and remove our access when the work ends.</p>
<h2>8. Third-party services</h2>
<p>Your store runs on third-party platforms and apps (for example Shopify, Meta, Google, Klaviyo or app developers). Their availability, pricing, policies and outages are outside our control and their own terms apply.</p>
<h2>9. Liability</h2>
<p>To the fullest extent the law allows, we are not liable for indirect or consequential loss, such as lost profit, lost sales or lost data. Our total liability for any claim relating to a project is limited to the fees you paid us for that project. Nothing in these terms limits liability that cannot be limited by law.</p>
<h2>10. Ending a project</h2>
<p>Either of us may end a project by written notice. You pay for work completed up to that point. Refunds are covered in the <a href="refund-policy.html">Refund Policy</a>.</p>
<h2>11. This website</h2>
<p>The content, design and code of this site belong to Moses Mastery and may not be copied or resold without permission. The information on the site is general and may change. Please do not misuse the site or try to disrupt it. How your data is handled is explained in the <a href="privacy.html">Privacy Policy</a> and <a href="cookie-policy.html">Cookie Policy</a>.</p>
<h2>12. Changes and contact</h2>
<p>We may update these terms; the date at the bottom shows the latest version, and the version you accepted for a project continues to apply to that project. Questions: <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>.</p>"""

REFUND = """<h2>In short</h2>
<p>We want you to be happy with the work. If something is not right, tell us first and we will fix it. This policy explains what happens if we cannot resolve it, and what is and is not refundable.</p>
<h2>Free items</h2>
<p>The strategy call, the store review and the revenue calculator are free, so there is nothing to refund.</p>
<h2>Fixed-price projects</h2>
<ul>
<li><strong>Before work starts:</strong> if you cancel after paying a deposit but before we begin, the deposit is refunded in full, less any payment-processor fees.</li>
<li><strong>During the project:</strong> if you cancel part-way, you pay for the work completed up to that point and the remainder of any prepayment is refunded.</li>
<li><strong>After delivery:</strong> We will correct anything that does not match the agreed scope, free of charge, for 14 days after delivery. Once the project is approved and delivered, fees are non-refundable.</li>
</ul>
<h2>Monthly and retainer services</h2>
<p>Monthly services (such as ad management or ongoing optimization) can be cancelled with 14 days\u2019 written notice before the next billing date. The current month is not refunded once the work for it has started, and there are no refunds for past months.</p>
<h2>What is not refundable</h2>
<ul>
<li>Ad spend paid to Meta, Google or any other platform, which is charged by them and not by us.</li>
<li>Third-party costs such as themes, apps, domains, licences and stock assets.</li>
<li>Work you asked us to stop using, or changes outside the agreed scope.</li>
<li>Results that differ from your expectations when the agreed work was delivered as described (see section 5 of the <a href="terms.html">Terms &amp; Conditions</a>).</li>
</ul>
<h2>How to ask for a refund</h2>
<p>Email <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a> with your name, the project and what went wrong. We reply within 3 business days. Approved refunds go back to the original payment method and usually arrive within 5 to 10 business days, depending on your bank or payment provider.</p>"""

COOKIES = """<h2>The short version</h2>
<p>This site does not use advertising or tracking cookies, and it does not sell data. It stores a small random identifier in your browser (not a cookie) for its own visit counting, and a few optional services may set cookies of their own, listed below.</p>
<h2>What a cookie is</h2>
<p>A cookie is a small file a website saves on your device. Browser storage (localStorage and sessionStorage) works in a similar way. Both let a site remember something between pages or visits.</p>
<h2>What this site stores</h2>
<ul>
<li><strong>Visit counting (browser storage, not a cookie).</strong> A random identifier and a session marker, so we can count visitors and pages without knowing who you are. It holds no name or email. Details are in the <a href="privacy.html">Privacy Policy</a>.</li>
<li><strong>Preferences (browser storage).</strong> Small conveniences such as a remembered choice. Nothing here identifies you.</li>
<li><strong>Sign-in (browser storage).</strong> Only if you or an admin sign in to an account area, to keep you signed in.</li>
</ul>
<h2>Third-party services that may set cookies</h2>
<ul>
<li><strong>Microsoft Clarity</strong> (session recordings and heatmaps, when switched on): may set its own cookies. It is not started for visitors in European time zones, and form fields are masked. See <a href="https://privacy.microsoft.com/privacystatement" rel="noopener noreferrer">Microsoft\u2019s privacy statement</a>.</li>
<li><strong>Calendly</strong> (booking a call): loads only when you open the booking widget and may set cookies under its own policy.</li>
<li><strong>Font and icon providers</strong> and embedded media (for example video) may set cookies when they load.</li>
<li><strong>WhatsApp</strong> links open WhatsApp, which then follows its own policy.</li>
</ul>
<h2>Your choices</h2>
<ul>
<li>If your browser sends <strong>Do Not Track</strong>, this site records no analytics.</li>
<li>You can block or delete cookies and site data in your browser settings, or use a content blocker. The site keeps working.</li>
<li>To ask what is held about you or to have it removed, email <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>.</li>
</ul>"""

legal_page("terms.html", "Terms & Conditions", "Legal", "Terms &amp; <em>Conditions.</em>", "Terms and conditions for using the Moses Mastery website and hiring Moses Mastery for Shopify services.", TERMS)
legal_page("refund-policy.html", "Refund Policy", "Legal", "Refund <em>Policy.</em>", "How refunds and cancellations work for Moses Mastery projects and monthly services.", REFUND)
legal_page("cookie-policy.html", "Cookie Policy", "Legal", "Cookie <em>Policy.</em>", "What cookies and browser storage the Moses Mastery website uses, and how to control them.", COOKIES)

# free store audit page
p = ""; url = SITE + "/audit.html"
AUDIT = """
<section class="calc-lead aud" id="audit">
  <h2>Paste your store link. <em>See your results in seconds.</em></h2>
  <p>No signup, no email. The scan runs right here and shows your score, what is hurting sales and what to fix first, in under 15 seconds. Free.</p>
  <form id="auditForm" class="aud-form" aria-label="Free store scan">
    <input name="store" type="text" inputmode="url" required placeholder="yourstore.com" autocomplete="url" autocapitalize="off" spellcheck="false" pattern="[^ ]+\\.[^ ]+" title="Enter your store address, for example yourstore.com" aria-label="Your store link">
    <button type="submit" class="mm-cta"><span class="mm-cta-tx">Scan my store</span><span class="mm-cta-ar" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></button>
    <p class="calc-status" id="auditStatus" role="status"></p>
  </form>
</section>
<section class="aud-what"><h2>What the scan checks</h2><div class="aud-wg">
  <div><b>Page Speed</b><span>How fast your store loads on a phone, and what slows it down.</span></div>
  <div><b>Mobile Experience</b><span>Viewport, tap targets and readable text on small screens.</span></div>
  <div><b>SEO Basics</b><span>Titles, descriptions and the signals Google needs to find you.</span></div>
  <div><b>Technical Health</b><span>HTTPS, script errors and outdated code.</span></div>
  <div><b>UX &amp; Accessibility</b><span>Contrast, labels and structure that keep visitors moving.</span></div>
  <div><b>Marketing Tools</b><span>Analytics, ad pixels, email capture and reviews detected on load.</span></div>
  <div><b>Trust &amp; Credibility</b><span>Policies, contact details, reviews and payment badges.</span></div>
  <div><b>Conversion Signals</b><span>Buttons, search, offers, shipping messages and email signup.</span></div>
  <div><b>Product Page SEO</b><span>Product schema, price data, images and headings.</span></div>
</div></section>
<section class="aud-how cost-how">
  <h2>How it works</h2>
  <ol>
    <li><strong>You paste the link.</strong> Only the public store address. No name, no email.</li>
    <li><strong>The scan runs on this page.</strong> Most of the report appears in under 15 seconds: an overall score, a score for each area and a ranked list of fixes, from our own store checks. The Google PageSpeed score fills in by itself when it finishes.</li>
    <li><strong>Want help with the fixes?</strong> Book a free call or message us on WhatsApp. The scan measures what can be checked from outside; a personal review adds design, offer and checkout.</li>
  </ol>
  <p class="aud-talk">Prefer to talk it through? <a href="https://calendly.com/onwenmoses/30min" rel="noopener" onclick="Calendly.initPopupWidget({url: 'https://calendly.com/onwenmoses/30min?hide_gdpr_banner=1&primary_color=f7cb1a'});return false;">Book a free strategy call</a> instead.</p>
  <h2>What a free audit cannot see</h2>
  <p>A scan reads code. It cannot place an order, judge your photos and offer, or look inside your analytics to see where shoppers leave. That is the job of a personal <a href="services/shopify-conversion-rate-optimization/">Shopify CRO audit</a>, where we review the store ourselves and rank the fixes.</p>
  <h2>After your scan</h2>
  <ol>
    <li><strong>Fix anything marked as a problem</strong> on speed, contact details and policies first. These affect every visitor.</li>
    <li><strong>Check the rest by hand</strong> with our <a href="blog/shopify-store-audit-checklist/">Shopify store audit checklist</a>.</li>
    <li><strong>Thinking of paying for a review?</strong> Read <a href="blog/shopify-cro-audit-cost/">what a CRO audit costs</a> before you ask for quotes.</li>
  </ol>
  <h2>Common questions</h2>
  <details><summary>Does it work for stores that are not on Shopify?</summary><p>Yes, for the general checks such as speed, mobile setup, SEO basics, contact details and policies. It is built around how Shopify stores are set up, so some checks may miss things on other platforms.</p></details>
  <details><summary>Is it really free?</summary><p>Yes. The scan is free and there is no obligation. If you want help with the fixes, we will send a fixed quote, and you can say no.</p></details>
  <details><summary>Will you need access to my store?</summary><p>No. The scan only reads your public store. Never share passwords with anyone.</p></details>
  <details><summary>Do you guarantee results?</summary><p>No one can honestly promise a sales increase. The scan and review point out real problems and what to fix first; results depend on your product, traffic and market.</p></details>
</section>
"""
page = head("Free Shopify Store Audit & Speed Scanner | Moses Mastery", "Free Shopify store audit and speed scanner: paste your store link and see your score plus speed, mobile, SEO, trust and conversion checks in seconds. No signup, no email.", url, p, OG, "website")
page += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Free offer</p><h1>Free Shopify store audit. <em>See what is costing you sales.</em></h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:0"><p class="ar-quick"><strong>A free webshop audit in seconds.</strong> Paste your link and this tool checks your homepage and one product page for speed, mobile, SEO, trust and conversion problems, then ranks what to fix first. It is built for Shopify, and the general checks also work on other online stores. No signup, no email.</p></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem">{AUDIT}</section>
  </main>
  {footer(p)}
''' + (TAIL % (p, p, p, p)).replace("</body>", '<script src="js/audit.js"></script>\n</body>')
W(os.path.join(ROOT, "audit.html"), page)

# revenue-leak calculator page
p = ""; url = SITE + "/calculator.html"
CALC = """
<div class="calc-tabs" role="group" aria-label="Which store do you want to check?">
  <button type="button" id="tabMine" aria-pressed="true" aria-controls="calc">My store</button>
  <button type="button" id="tabOther" aria-pressed="false" aria-controls="calcOther">Another store</button>
</div>
<div class="calc" id="calcOther" hidden>
  <form class="calc-in" onsubmit="return false" aria-label="Numbers for the store you are checking">
    <h2>The store you are checking</h2>
    <label class="calc-f"><span>Estimated monthly visits</span><input id="xVis" type="number" inputmode="numeric" min="0" step="100" value="10000"></label>
    <label class="calc-f"><span>Typical order value ($)</span><input id="xAov" type="number" inputmode="decimal" min="0" step="1" value="60"></label>
    <p class="calc-note">Type the store's address into a free traffic checker, such as Similarweb, to get monthly visits. For order value, start with the price of its best selling products.</p>
  </form>
  <div class="calc-out" aria-live="polite">
    <h2>What that store could be making</h2>
    <p class="calc-now">Rough range: <strong id="xRange">$0</strong> a month.</p>
    <div class="calc-rows">
      <div class="calc-row"><span class="calc-l">Low <em>0.65% conversion, half the average</em></span><span class="calc-v" id="x1">$0</span><i class="calc-bar"><b id="xb1"></b></i></div>
      <div class="calc-row"><span class="calc-l">Average <em>1.3% conversion</em></span><span class="calc-v" id="x2">$0</span><i class="calc-bar"><b id="xb2"></b></i></div>
      <div class="calc-row"><span class="calc-l">Strong <em>2.8% conversion, top 20% of stores</em></span><span class="calc-v" id="x3">$0</span><i class="calc-bar"><b id="xb3"></b></i></div>
    </div>
    <p class="calc-note">This is a rough range, not the store's real sales. Real revenue is private. The result is only as good as the visits and order value you enter.</p>
    <p class="calc-note calc-next">Have a store of your own? <a href="audit.html">Scan it for free</a> to see what is costing you sales.</p>
  </div>
</div>
<div class="calc" id="calc">
  <form class="calc-in" id="calcForm" onsubmit="return false" aria-label="Store numbers">
    <h2>Your store today</h2>
    <label class="calc-f"><span>Monthly visitors</span><input id="cVis" type="number" inputmode="numeric" min="0" step="100" value="10000"></label>
    <label class="calc-f"><span>Conversion rate (%)</span><input id="cCr" type="number" inputmode="decimal" min="0" max="100" step="0.1" value="1.2"></label>
    <label class="calc-f"><span>Average order value ($)</span><input id="cAov" type="number" inputmode="decimal" min="0" step="1" value="60"></label>
    <p class="calc-note">Find these in Shopify under Analytics. Use last month's numbers. Nothing here is sent anywhere until you choose to request a review.</p>
  </form>
  <div class="calc-out" aria-live="polite">
    <h2>What a better conversion rate is worth</h2>
    <p class="calc-now">Right now your store makes about <strong id="oNow">$0</strong> a month from this traffic.</p>
    <div class="calc-rows">
      <div class="calc-row"><span class="calc-l">Small lift <em>+15% conversion</em></span><span class="calc-v" id="o1">$0</span><i class="calc-bar"><b id="b1"></b></i></div>
      <div class="calc-row"><span class="calc-l">Medium lift <em>+30% conversion</em></span><span class="calc-v" id="o2">$0</span><i class="calc-bar"><b id="b2"></b></i></div>
      <div class="calc-row"><span class="calc-l" id="l3">Top 20% of stores</span><span class="calc-v" id="o3">$0</span><i class="calc-bar"><b id="b3"></b></i></div>
    </div>
    <p class="calc-big">Extra revenue per year at the medium lift: <strong id="oYear">$0</strong></p>
    <p class="calc-note">These are estimates from simple math (visitors &times; conversion rate &times; order value), not a promise. Real results depend on your traffic quality, product and offer. The average Shopify store converts at about 1.3%, and the top 20% at 2.8% or more, according to figures Shopify published in December 2026.</p>
    <div class="calc-cta" id="calcCta" hidden>
      <p><strong>Want to know where that money is leaking?</strong> We will review your store and send the three biggest fixes we would make first. Free, no obligation.</p>
      <div class="calc-cta-row"><a class="mm-cta" href="#calcLead" id="calcCtaBtn"><span class="mm-cta-tx">Get my free review</span></a><a class="calc-wa" id="calcWa" href="https://wa.me/15818095630" target="_blank" rel="noopener">Or message us on WhatsApp</a></div>
      <p class="calc-cta-alt">Prefer an instant check? <a href="audit.html">Scan your store for free</a> and get a score in seconds.</p>
    </div>
  </div>
</div>
<section class="calc-lead" id="calcLead">
  <h2>Want us to find where <em>your</em> store leaks?</h2>
  <p>Send your store link. We will review it and email you the three biggest fixes we would make first. Free, no obligation.</p>
  <form id="calcLeadForm" class="calc-lf">
    <input type="hidden" name="access_key" value="896c5acf-3836-46a7-a264-a2d359446e95">
    <input type="hidden" name="subject" value="Calculator lead: store review request">
    <input type="hidden" name="from_name" value="Moses Mastery calculator">
    <input type="hidden" name="numbers" id="lNum" value="">
    <input type="checkbox" name="botcheck" class="mm-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label><span>Your name</span><input name="name" required autocomplete="name"></label>
    <label><span>Email</span><input name="email" type="email" required autocomplete="email"></label>
    <label class="calc-wide"><span>Store link</span><input name="store" type="url" required placeholder="https://yourstore.com" autocomplete="url"></label>
    <button type="submit" class="mm-cta"><span class="mm-cta-tx">Send my free review</span><span class="mm-cta-ar" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></button>
    <p class="calc-status" id="calcStatus" role="status"></p>
  </form>
</section>
"""
SH = '<a href="https://www.shopify.com/blog/ecommerce-benchmarks" rel="noopener" target="_blank">'
CALC_HOW = f"""
<section class="aud-how cost-how">
  <h2>How do you check a Shopify store's revenue?</h2>
  <p><strong>Short answer:</strong> Multiply monthly visits by the conversion rate, then by the average order value. For your own store the three numbers are in Shopify. For any other store you have to estimate them, so the answer is a range.</p>
  <p>Example: 10,000 visits, a 1.3% conversion rate and a $60 order value is 10,000 &times; 0.013 &times; 60 = $7,800 a month.</p>
  <h2>How to estimate another store's revenue</h2>
  <ol>
    <li><strong>Get its monthly visits.</strong> Put the store address into a free traffic checker. Small stores often show no data, because there are too few visits to measure.</li>
    <li><strong>Estimate the order value.</strong> Look at the best selling products, any bundles and the free shipping limit. Many stores set that limit a little above their usual order.</li>
    <li><strong>Choose Another store above</strong> and enter both numbers. The checker applies a low, an average and a strong conversion rate.</li>
    <li><strong>Compare with other signs.</strong> Look at how often new reviews appear, how many products are sold out and how many ads the store runs. They will not give you a number, but they show whether the low or the strong end is more likely.</li>
  </ol>
  <h2>How accurate are Shopify revenue checkers?</h2>
  <p>None of them can see real sales, including this one. Tools that show a figure from a store address are using estimates of visits, orders or stock changes. Two tools can give very different answers for the same store. Use the result to compare stores or judge a niche, not as proof of what a store earns.</p>
  <p>Remember that revenue is not profit. Product cost, ads, shipping, apps and refunds all come out of it.</p>
  <h2>What is a good conversion rate for a Shopify store?</h2>
  <p>{SH}Shopify's December 2026 benchmarks</a>, using data from Littledata, put the average Shopify store at 1.3%, and the top 20% of stores at 2.8% or more. The average order value across the stores tracked was $111. Your product, price and traffic source matter, so compare your store with its own past results first.</p>
  <h2>How can your store earn more from the same visitors?</h2>
  <ul>
    <li><strong>Find the problems.</strong> Run the <a href="audit.html">free store audit</a> for speed, mobile, trust and conversion checks.</li>
    <li><strong>Fix the basics yourself.</strong> Work through the <a href="blog/shopify-conversion-rate-optimization-checklist/">conversion rate checklist</a>, starting with your best selling product page.</li>
    <li><strong>Get a full review.</strong> Our <a href="services/shopify-conversion-rate-optimization/">Shopify CRO audit</a> ranks the fixes by impact. {AUDIT_LINE}</li>
  </ul>
</section>
"""
CALC_FAQ = [
 ("Can this check another store's revenue from its URL?", "No, and you do not enter a web address here. A store's real revenue is private. Choose Another store, enter its estimated visits and order value, and you get a rough monthly range."),
 ("Is the Shopify revenue checker free?", "Yes. It is free, needs no signup and shows the result straight away. The numbers you enter are not sent to us unless you ask for a review."),
 ("How is the revenue calculated?", "Monthly revenue is visitors multiplied by conversion rate multiplied by average order value. For your own store, the checker also shows what a higher conversion rate would add."),
 ("Where do I find my conversion rate?", "In your Shopify admin, open Analytics and look at the online store conversion rate for the period you want. Use the same period for your visitors and average order value."),
 ("Can I see how much a Shopify store makes in total?", "Only the owner can see that. This checker covers online store sales from website visits. Wholesale, marketplace, social shop and in person sales are not part of the estimate."),
 ("Does a higher conversion rate guarantee more revenue?", "No. The result is an estimate from the numbers you enter, not a prediction or a promise. Real results depend on traffic quality, product, price and how well changes are made."),
]
CALC_FAQ_HTML = '<section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:3rem"><h2 id="faq">Revenue checker questions</h2><div class="sv-faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in CALC_FAQ) + "</div></section>"
CALC_FAQ_LD = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in CALC_FAQ]})
page = head("Shopify Revenue Checker (Free): See What Your Store Could Earn | Moses Mastery", "Free Shopify revenue checker. Enter your own traffic, conversion rate and order value to see monthly revenue and what a small conversion lift could add. An estimate, no signup.", url, p, OG, "website", extra=CALC_FAQ_LD)
page += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Free tool</p><h1>Shopify revenue checker. <em>See what a store could be making.</em></h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:0"><p class="ar-quick">Check your own store with your real numbers, or estimate another store from its visits and order value. Free, with no signup. Results are estimates, not a promise.</p></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:2rem">{CALC}</section>
    {CALC_HOW}
    {CALC_FAQ_HTML}
  </main>
  {footer(p)}
''' + (TAIL % (p, p, p, p)).replace("</body>", '<script src="js/calculator.js"></script>\n</body>')
W(os.path.join(ROOT, "calculator.html"), page)

# Shopify store cost calculator page
p = ""; url = SITE + "/shopify-cost-calculator.html"
COST_TITLE = "Shopify Store Cost Calculator: Free Estimate | Moses Mastery"
COST_DESC = "Free Shopify store cost calculator: pick your store size, design level and extras to see a typical build price range, monthly costs and first-year total. No signup."
COST = """
<div class="calc calc-cost" id="costCalc">
  <form class="calc-in" id="costForm" onsubmit="return false" aria-label="Your project">
    <h2>Your project</h2>
    <label class="calc-f"><span>What do you need?</span><select id="eType">
      <option value="new">A new store</option>
      <option value="redo">A redesign of my store</option>
      <option value="move">Move my store to Shopify</option></select></label>
    <label class="calc-f"><span>Store size</span><select id="eSize">
      <option value="small">Small: up to ~25 products</option>
      <option value="mid">Mid-sized: ~25 to 250 products</option>
      <option value="large">Large: 250+ or complex needs</option></select></label>
    <label class="calc-f"><span>Design level</span><select id="eDesign">
      <option value="theme">Customized theme</option>
      <option value="layout">Custom layout and sections</option>
      <option value="custom">Fully custom design</option></select></label>
    <fieldset class="calc-x" id="eExtras"><legend>Extras you need</legend>
      <label class="calc-chk"><input type="checkbox" value="copy"><span>Copywriting for product and brand pages</span></label>
      <label class="calc-chk"><input type="checkbox" value="multi"><span>Multi-language or multi-currency selling</span></label>
      <label class="calc-chk"><input type="checkbox" value="subs"><span>Subscriptions or product bundles</span></label>
      <label class="calc-chk"><input type="checkbox" value="cust"><span>Custom features or app integrations</span></label>
      <label class="calc-chk"><input type="checkbox" value="mail"><span>Email flows (welcome, abandoned cart)</span></label>
      <label class="calc-chk"><input type="checkbox" value="seo"><span>SEO setup and redirects</span></label>
    </fieldset>
    <p class="calc-note">Nothing here is sent anywhere until you choose to ask for a quote.</p>
  </form>
  <div class="calc-out" aria-live="polite">
    <h2>What it typically costs</h2>
    <p class="calc-now">One-time build with a freelancer or small studio: <strong id="oFree">$0</strong></p>
    <div class="calc-rows">
      <div class="calc-row"><span class="calc-l">Do it yourself <em>theme cost, plus your own time</em></span><span class="calc-v" id="r1">$0</span><i class="calc-bar"><b id="k1"></b></i></div>
      <div class="calc-row"><span class="calc-l">Freelancer or small studio <em>one-time build</em></span><span class="calc-v" id="r2">$0</span><i class="calc-bar"><b id="k2"></b></i></div>
      <div class="calc-row"><span class="calc-l">Agency <em>one-time build</em></span><span class="calc-v" id="r3">$0</span><i class="calc-bar"><b id="k3"></b></i></div>
    </div>
    <p class="calc-big">First year with a freelancer or small studio, build plus 12 months of running costs: <strong id="oFy">$0</strong></p>
    <p class="calc-now calc-mo">Monthly running costs (Shopify plan, apps and tools): <strong id="oMo">$0</strong></p>
    <p class="calc-why" id="oWhy"></p>
    <p class="calc-note">These are planning ranges from published pricing guides, in US dollars. They are not a quote. Ad spend, payment processing fees (a percentage of each order), photography and Shopify Plus are not included. Shopify&rsquo;s own guide lists plans at $29, $79 and $299 a month on yearly billing, so check Shopify&rsquo;s pricing page for current prices.</p>
  </div>
</div>
<section class="calc-lead" id="costLead">
  <h2>Want a fixed quote instead of <em>a range?</em></h2>
  <p>Send your details and we will email a fixed quote for your scope. Our <a href="services/shopify-store-design/">store launch packages</a> start at $500, $1,500 and $5,000, and the final price depends on your products, pages and features. Free, no obligation.</p>
  <form id="costLeadForm" class="calc-lf">
    <input type="hidden" name="access_key" value="896c5acf-3836-46a7-a264-a2d359446e95">
    <input type="hidden" name="subject" value="Cost estimator lead: fixed quote request">
    <input type="hidden" name="from_name" value="Moses Mastery cost estimator">
    <input type="checkbox" name="botcheck" class="mm-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <label><span>Your name</span><input name="name" required autocomplete="name"></label>
    <label><span>Email</span><input name="email" type="email" required autocomplete="email"></label>
    <label class="calc-wide"><span>Current store link (optional)</span><input name="store" type="url" placeholder="https://yourstore.com" autocomplete="url"></label>
    <button type="submit" class="mm-cta"><span class="mm-cta-tx">Get our fixed quote</span><span class="mm-cta-ar" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></button>
    <p class="calc-status" id="costStatus" role="status"></p>
  </form>
</section>
<section class="aud-how cost-how">
  <h2>How this estimate works</h2>
  <p>Each range comes from published pricing guides, not from a guess. Your answers decide where in the range your project lands: a fully custom design, subscriptions or custom integrations push you toward the top, and a customized theme with a small catalogue keeps you near the bottom.</p>
  <ul>
    <li><strong>GoodFirms (June 2025 edition, since rewritten with different size groups)</strong>: one-time project ranges by store size, for freelancers and for agencies.</li>
    <li><strong>DesignRush (updated November 2025)</strong>: agency-built stores at $5,000 to $30,000, and premium themes at $150 to $350.</li>
    <li><a href="https://www.shopify.com/blog/ecommerce-website-cost" rel="noopener" target="_blank">Shopify (November 2026)</a>: themes at $0 to $500, plan prices and typical monthly budgets by business stage.</li>
  </ul>
  <p>Large and complex projects can run above these ranges. For a deeper look at what drives the price, read <a href="blog/shopify-store-design-cost/">How much does Shopify store design cost?</a></p>
  <h2>Common questions</h2>
  <details><summary>How much does it cost to build a Shopify store?</summary><p>It depends on size, design and who builds it. Published guides put a basic store built by a freelancer at about $500 to $2,000 and a mid-sized store at about $2,000 to $10,000, with agency builds starting higher. Your Shopify plan, apps and tools come on top as monthly costs.</p></details>
  <details><summary>Is a freelancer cheaper than an agency?</summary><p>Usually, for the same scope, because there is less overhead. An agency can suit complex projects and larger budgets. Compare written scopes, not only totals. The guide on <a href="blog/shopify-agency-or-freelancer/">choosing between an agency and a freelancer</a> explains how.</p></details>
  <details><summary>What is not included in this estimate?</summary><p>Ad spend, payment processing fees, photography and Shopify Plus. Apps and tools are counted in the monthly running costs.</p></details>
  <details><summary>Is this a quote?</summary><p>No. It is a planning range built from public pricing guides and your answers. A real quote depends on your products, pages, features and content. Send the form above and we will reply with a fixed quote.</p></details>
</section>
"""
page = head(COST_TITLE, COST_DESC, url, p, OG, "website", ld({"@context": "https://schema.org", "@graph": [ORG, PERSON,
    {"@type": "WebApplication", "@id": url + "#app", "name": "Shopify Store Cost Calculator", "url": url, "description": COST_DESC, "applicationCategory": "BusinessApplication", "operatingSystem": "Any", "browserRequirements": "Requires JavaScript", "inLanguage": "en", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#org"}},
    {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Shopify store cost calculator", "item": url}]}]}))
page += f'''<body class="bl-page">
  {header(p, "")}
  <main id="main">
    <section class="bl-hero"><p class="bl-kicker"><span></span>Free tool</p><h1>What will your Shopify store <em>really cost?</em></h1></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:0"><p class="ar-quick"><strong>Shopify store cost calculator.</strong> Choose your store size, design level and extras to see a typical one-time build price range, monthly running costs and a first-year total. These are planning estimates from published pricing guides, not a quote.</p></section>
    <section class="ar-wrap sv-wrap legal-wrap" style="padding-bottom:4rem">{COST}</section>
  </main>
  {footer(p)}
''' + (TAIL % (p, p, p, p)).replace("</body>", '<script src="js/cost-estimator.js"></script>\n</body>')
W(os.path.join(ROOT, "shopify-cost-calculator.html"), page)

# ---------- 3. sitemap ----------
# ---------- 2c. German blog (/de/blog/) ----------
from de_blog import DE_ARTICLES
import covers as _covers
for _d in DE_ARTICLES:
    _covers.COVERS[_d["slug"]] = dict(h=_d["cover_h"], size=_d["cover_size"], photo=_d["en_slug"], dx=_d.get("cover_dx", 0))
def _de_card(d, p):
    return (f'<article class="bl-card" data-t="{esc(d["tag"].lower(), True)}" data-s="{esc(d["title"] + " " + d["desc"] + " " + d["tag"], True)}"><a href="{p}de/blog/{d["slug"]}/" class="bl-card-img" tabindex="-1" aria-hidden="true">'
            f'<img src="{p}asset/blog/{d["slug"]}.jpg" alt="{esc(d["title"], True)}" width="1200" height="630" loading="lazy" decoding="async"></a>'
            f'<div class="bl-card-body"><p class="bl-meta"><span class="bl-tag">{d["tag"]}</span><span>{d["mins"]} Min. Lesezeit</span></p>'
            f'<h3><a href="{p}de/blog/{d["slug"]}/">{esc(d["title"])}</a></h3><p>{esc(d["desc"])}</p></div></article>')
_months = ["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"]
def _de_date(iso):
    y, m, d_ = iso.split("-"); return f"{int(d_)}. {_months[int(m) - 1]} {y}"
_DE_SV = ("shopify-agentur", "Shopify Agentur")
for idx, d in enumerate(DE_ARTICLES):
    p = "../../../"; url = f'{SITE}/de/blog/{d["slug"]}/'; en_url = f'{SITE}/blog/{d["en_slug"]}/'; img = f'{SITE}/asset/blog/{d["slug"]}.jpg'
    body = d["body"].replace("{r}", p)
    toc = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    toc_html = "".join(f'<li><a href="#{i}">{re.sub(r"^\d+\.\s*", "", t)}</a></li>' for i, t in toc)
    faq_q = re.findall(r"<h3>(.*?)</h3>\s*<p>(.*?)</p>", body.split('id="faq"')[-1], re.S)
    strip = lambda s_: re.sub(r"<[^>]+>", "", html.unescape(s_)).strip()
    graph = [ORG, PERSON,
        {"@type": "BlogPosting", "@id": url + "#post", "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "headline": d["title"], "description": d["desc"],
         "image": [img], "datePublished": d["date"], "dateModified": d["date"], "author": {"@id": SITE + "/#person"}, "publisher": {"@id": SITE + "/#org"},
         "articleSection": d["tag"], "inLanguage": "de", "wordCount": len(re.sub(r"<[^>]+>", " ", body).split())},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Start", "item": SITE + "/de/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/de/blog/"}, {"@type": "ListItem", "position": 3, "name": d["title"], "item": url}]},
        {"@type": "FAQPage", "inLanguage": "de", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a_)}} for q, a_ in faq_q]}]
    others = [x for x in DE_ARTICLES if x["slug"] != d["slug"]]
    rel = "".join(_de_card(x, p) for x in others)
    ss = _DE_SV[0]
    dec = decorate(body).replace("Quick answer", "Kurzantwort")
    page = head(d["stitle"], d["desc"], url, p, img, "article", hreflang(en_url, url) + ld({"@context": "https://schema.org", "@graph": graph}), lang="de", locale="de_DE")
    page += f"""<body class="bl-page">
  {header_de(p, "", "blog/" + d["en_slug"] + "/")}
  <main id="main">
    <article class="ar" itemscope itemtype="https://schema.org/BlogPosting">
      <header class="ar-head">
        <nav class="ar-crumbs" aria-label="Brotkrumen"><a href="{p}de/">Start</a><span>/</span><a href="../">Blog</a><span>/</span><span aria-current="page">{esc(d["tag"])}</span></nav>
        <p class="bl-meta"><span class="bl-tag">{d["tag"]}</span><time datetime="{d["date"]}" itemprop="datePublished">{_de_date(d["date"])}</time><span>{d["mins"]} Min. Lesezeit</span></p>
        <h1 itemprop="headline">{esc(d["title"])}</h1>
        <p class="ar-by">Von <strong><a href="{p}about.html" hreflang="en" lang="en">Moses Daniel</a></strong>, Gründer von Moses Mastery</p>
        <p class="ar-by"><a href="{p}blog/{d["en_slug"]}/" hreflang="en" lang="en">Read this article in English</a></p>
      </header>
      <figure class="ar-cover"><img src="{p}asset/blog/{d["slug"]}.jpg" alt="{esc(d["title"], True)}" width="1200" height="630" fetchpriority="high"></figure>
      <div class="ar-wrap">
        <aside class="ar-toc" aria-label="Auf dieser Seite"><p>Auf dieser Seite</p><ol>{toc_html}</ol></aside>
        <div class="ar-body prose" itemprop="articleBody">{dec}</div>
      </div>
      <section class="ar-cta"><h2>Sie möchten, dass wir das für Sie erledigen?</h2><p>Sie haben den Leitfaden gelesen. Wenn Sie es lieber gleich richtig machen lassen, senden Sie uns Ihren Shop-Link. Wir sagen Ihnen, was wir zuerst ändern würden, mit Festpreis-Angebot und ohne Verpflichtung.</p>
        <div><a class="bl-btn" data-cta="DE Blog end: Hire us" href="{p}de/{ss}/">Shopify Agentur beauftragen <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a> <a class="bl-btn bl-btn-ghost" data-cta="DE Blog end: Contact" href="{p}de/kontakt/">Kontakt aufnehmen</a></div></section>
    </article>
    <section class="bl-related" aria-label="Weitere Artikel"><h2>Weiterlesen</h2><div class="bl-grid bl-grid-3">{rel}</div></section>
  </main>
  {footer_de(p)}
""" + TAIL % (p, p, p, p)
    W(os.path.join(ROOT, "de", "blog", d["slug"], "index.html"), page)
# hub
_hp = "../../"
_hub = head("Shopify Blog auf Deutsch: Leitfäden für Shop-Betreiber | Moses Mastery", "Praktische Leitfäden zu Shopify: Agentur oder Freelancer, Redesign oder Optimierung und Geschwindigkeit. Ehrlich, ohne erfundene Zahlen.", f"{SITE}/de/blog/", _hp, OG, "website", hreflang(f"{SITE}/blog/", f"{SITE}/de/blog/"), lang="de", locale="de_DE")
_hub += f"""<body class="bl-page">
  {header_de(_hp, "", "blog/")}
  <main id="main">
    <section class="bl-hero"><h1>Shopify Blog: praktische Leitfäden</h1><p>Ehrliche Antworten für Shop-Betreiber, ohne erfundene Zahlen. Weitere Artikel gibt es auf <a href="{_hp}blog/" hreflang="en" lang="en">Englisch</a>.</p></section>
    {search_bar("de", sorted({x["tag"] for x in DE_ARTICLES}))}
    <section class="bl-list"><div class="bl-grid bl-grid-3">{"".join(_de_card(x, _hp) for x in DE_ARTICLES)}</div></section>
    {empty_box("de")}
  </main>
  {footer_de(_hp)}
<script src="../../js/blog-search.js" defer></script>
""" + TAIL % (_hp, _hp, _hp, _hp)
W(os.path.join(ROOT, "de", "blog", "index.html"), _hub)

urls = CASE_URLS + [("/", "1.0", "2026-10-28"), ("/services/", "0.9", "2026-10-28"), ("/projects.html", "0.8", "2026-10-27"), ("/contact.html", "0.7", "2026-10-27"), ("/about.html", "0.7", "2026-11-18"), ("/approach.html", "0.8", "2026-12-20"), ("/privacy.html", "0.2", "2026-10-28"), ("/terms.html", "0.2", "2026-11-08"), ("/refund-policy.html", "0.2", "2026-11-08"), ("/cookie-policy.html", "0.2", "2026-11-08"), ("/calculator.html", "0.7", "2026-10-29"), ("/audit.html", "0.8", "2026-12-08"), ("/pricing/", "0.9", "2026-12-24"), *([(f"/{listicle.SLUG}/", "0.9", listicle.UPDATED)] if listicle.READY else []), ("/shopify-cost-calculator.html", "0.8", "2026-12-08"), ("/blog/", "0.9", "2026-10-28")] + [(f'/services/{sv["slug"]}/', "0.9", "2026-10-28") for sv in SERVICES] + [(f'/services/{sv["slug"]}/', "0.8", "2026-11-08") for sv in NICHES] + [(f'/services/{sv["slug"]}/', "0.8", "2026-12-25") for sv in MIGRATIONS] + [(f'/blog/{a["slug"]}/', "0.8", UPDATED.get(a["slug"], a["date"])) for a in ARTICLES] + [("/de/" + (d["slug"] + "/" if d["slug"] else ""), "0.8", "2026-11-13") for d in DE_PAGES] + [("/de/projekte/", "0.8", "2026-12-30")] + [("/de/blog/", "0.8", "2026-12-30")] + [(f'/de/blog/{d["slug"]}/', "0.8", d["date"]) for d in DE_ARTICLES] + [("/de/leistungen/", "0.8", "2026-11-14"), ("/de/kontakt/", "0.7", "2026-11-14")]
# lastmod: the last commit that changed what a reader sees on the page (its text, title or description), or today if
# that is being changed now. Menu, footer, style and link-only edits do not count, so shared changes never bump every page.
import subprocess, datetime
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'entity_pass.py')], cwd=ROOT)  # keep entity schema in every build
subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'splash_pass.py')], cwd=ROOT)  # brand logo splash on every page
def _git(*a):
    try: return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, timeout=30).stdout
    except Exception: return ""
_ignore = [l.strip() for l in open(os.path.join(ROOT, 'tools', 'lastmod-ignore.txt')) if l.strip() and not l.startswith('#')]
def _visible(page):
    main = re.search(r"<main.*?</main>", page, re.S)
    body = main.group(0) if main else re.sub(r"<(head|header|nav|footer)\b.*?</\1>", "", page, flags=re.S)
    body = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", "", body, flags=re.S)
    meta = re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>', page, re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip(), meta
def _lastmod(u, fallback):
    if u.startswith("/blog/") and u != "/blog/": return fallback   # articles keep their own content date
    p = "index.html" if u == "/" else (u[1:] + "index.html" if u.endswith("/") else u[1:])
    if not os.path.exists(os.path.join(ROOT, p)): return fallback
    commits = [l.split() for l in _git("log", "--format=%h %cs", "--", p).splitlines()]
    now = _visible(open(os.path.join(ROOT, p), encoding="utf-8").read())
    if not commits or now != _visible(_git("show", f"HEAD:{p}")): return datetime.date.today().isoformat()
    for i, (h, d) in enumerate(commits):
        older = _visible(_git("show", f"{commits[i + 1][0]}:{p}")) if i + 1 < len(commits) else None
        if now != older and not any(h.startswith(x) for x in _ignore): return d
        now = older
    return fallback
urls = [(u, pr, _lastmod(u, d)) for u, pr, d in urls]
W(os.path.join(ROOT, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, pr, d in urls) + "</urlset>\n")
print("built:", len(ARTICLES), "articles; header/footer refreshed on", ", ".join(PAGES))

# ---------- 4. optional: cover images ----------
if "--covers" in sys.argv:
    import covers
    covers.render(ARTICLES + [{"slug": d["slug"]} for d in DE_ARTICLES] + ([{"slug": listicle.SLUG}] if listicle.READY else []), ROOT)
    print("covers rendered")
if "--pictures" in sys.argv:
    article_images.render(ROOT)
    print("article pictures rendered")
