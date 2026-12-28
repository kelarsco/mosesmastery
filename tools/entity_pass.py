"""Idempotent entity pass over every built HTML page: sets founding date, location, service area and sameAs in JSON-LD.
Run after tools/build_blog.py. Facts come from the owner: founded March 2024, works worldwide. No public location (owner request, Dec 2026)."""
import re, json, glob
SITE = "https://www.mosesmastery.com"
AREA = "Worldwide"
SAME = ["https://www.linkedin.com/in/mosesmastery/", "https://www.linkedin.com/company/moses-mastery/", "https://www.pinterest.com/moses_mastery/", "https://www.instagram.com/moses__mastery", "https://x.com/moses_mastery", "https://t.me/moses_mastery", "https://maps.google.com/?cid=4546486134499120893"]
def fix(n):
    if isinstance(n, list): return [fix(x) for x in n]
    if not isinstance(n, dict): return n
    for k, v in list(n.items()):
        if k == "areaServed": n[k] = AREA
        else: n[k] = fix(v)
    i = str(n.get("@id", ""))
    if i.endswith("#org"):
        n["foundingDate"] = "2024-03"; n.pop("address", None); n["areaServed"] = AREA
        n.setdefault("sameAs", [])
        n["sameAs"] = SAME + [u for u in n["sameAs"] if u not in SAME and "pin.it" not in u]
        n["description"] = "Moses Mastery is a Shopify design and growth agency founded in March 2024 and led by Moses Daniel, CEO. We work with ecommerce brands worldwide, including the USA, UK, Canada, Germany, Australia, etc. Contact mosesdanielmanagement@gmail.com +1 (581) 809-5630"
    if n.get("@type") == "OfferCatalog" and isinstance(n.get("itemListElement"), list):
        if not any("TikTok Shop" in json.dumps(x) for x in n["itemListElement"]):
            n["itemListElement"].append({"@type": "Offer", "itemOffered": {"@type": "Service", "name": "TikTok Shop Setup & Management", "description": "TikTok Shop seller setup, Shopify catalog connection, listings, creative direction and TikTok ads for ecommerce brands.", "url": SITE + "/services/tiktok-shop-setup-and-management/"}})
    if n.get("@type") == "OfferCatalog" and isinstance(n.get("itemListElement"), list):
        if not any("Website Migration" in json.dumps(x) for x in n["itemListElement"]):
            n["itemListElement"].append({"@type": "Offer", "itemOffered": {"@type": "Service", "name": "Website Migration to Shopify", "description": "Migration of stores from Wix, Squarespace, Webflow, WooCommerce, WordPress, Magento, PrestaShop, Shopware, OpenCart, BigCommerce, Square, eBay and other Shopify stores, with products, content and redirects.", "url": SITE + "/services/website-migration/"}})
    if n.get("@type") == "WebApplication" and isinstance(n.get("offers"), dict) and str(n["offers"].get("price")) == "0":
        n.pop("offers")  # no zero price Offer markup
    if i.endswith("#person"):
        n["name"] = "Moses Daniel"; n["url"] = SITE + "/about.html"
    if i.endswith("#founder") or i.endswith("#person"):
        n["jobTitle"] = "Founder and CEO"; n.pop("homeLocation", None)
        n["sameAs"] = SAME + [u for u in n.get("sameAs", []) if u not in SAME]
    return n
EXTRA = {
 "audit.html": ("Free Shopify store audit and speed scanner", "/audit.html", "Paste a store link to check speed, mobile setup, SEO basics, trust signals and conversion issues. Free, no signup."),
 "calculator.html": ("Shopify revenue checker", "/calculator.html", "Work out your own Shopify store revenue and what a better conversion rate could add, or estimate a rough revenue range for another store."),
}
def extra_block(f):
    name, path, desc = EXTRA[f]
    g = [{"@type": "WebApplication", "@id": SITE + path + "#app", "name": name, "url": SITE + path, "description": desc, "applicationCategory": "BusinessApplication", "operatingSystem": "Web", "provider": {"@id": SITE + "/#org"}},
         {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]}]
    return json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False)
pat = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
changed = 0
for f in glob.glob("**/*.html", recursive=True):
    s = open(f, encoding="utf-8").read()
    def sub(m):
        try: d = json.loads(m.group(2))
        except Exception: return m.group(0)
        return m.group(1) + json.dumps(fix(d), ensure_ascii=False) + m.group(3)
    t = pat.sub(sub, s)
    if f in EXTRA and '"WebApplication"' not in t:
        t = t.replace("</head>", '  <script type="application/ld+json">' + extra_block(f) + "</script>\n</head>", 1)
    if t != s: open(f, "w", encoding="utf-8").write(t); changed += 1
print("pages updated:", changed)
