"""Pictures inside blog articles.
IMAGES places each picture at the end of a section (by h2 id). build_blog.py calls insert() for every article.
Redraw the files in asset/blog/in/ with:  python3 tools/build_blog.py --pictures      (needs playwright + chromium)
Rules: every picture explains a point made in the text, text stays readable at 390 px, no invented results or figures.
Photos live in tools/article-photos/. Sources: tools/article-photos/CREDITS.md."""
import html, os, re
from covers import INK, ORANGE, bar, tick, warp

CREAM = "#fff1e2"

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


# ---------- drawings ----------
LENS = (f'<svg width="52" height="52" viewBox="0 0 48 48" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round" style="flex:none">'
        '<circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/></svg>')
num = lambda n, s=76: f'<span style="flex:none;width:{s}px;height:{s}px;border-radius:50%;background:{ORANGE};color:#fff;display:grid;place-items:center;font-size:{s * .58:.0f}px;font-weight:800">{n}</span>'


def d_intent(img):
    def col(x, query, kind, page):
        return (f'<div style="position:absolute;left:{x}px;top:48px;width:530px;text-align:center"><div class="row" style="background:#fff;border-radius:34px;gap:22px;padding:26px 30px;font-size:46px;font-weight:700;line-height:1.12;text-align:left;box-shadow:0 14px 34px rgba(60,30,50,.16)">{LENS}<span>{query}</span></div>'
                f'<svg width="40" height="58" viewBox="0 0 40 58" style="display:block;margin:10px auto 8px" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M20 4v46M5 36l15 15 15-15"/></svg>'
                f'<div style="background:{kind};color:#fff;border-radius:30px;padding:22px 20px 26px;font-size:50px;font-weight:800;line-height:1.1">{page}</div></div>')
    return (f'<img src="{img("dog-bed-scene")}" style="position:absolute;inset:0">'
            + col(48, "waterproof dog bed large", ORANGE, "Shop page") + col(622, "how to wash a dog bed", INK, "Blog guide"))


def d_structure(img):
    box = lambda x, y, w, t, bg="#fff", c=INK, s=50: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:112px;border-radius:28px;background:{bg};color:{c};display:grid;place-items:center;font-size:{s}px;font-weight:800;box-shadow:0 10px 26px rgba(60,30,0,.12)">{t}</div>'
    prod = lambda x, f, t: (f'<div style="position:absolute;left:{x}px;top:560px;width:330px;background:#fff;border-radius:30px;padding:16px 16px 24px;box-shadow:0 10px 26px rgba(60,30,0,.12)"><img src="{img(f)}" style="width:298px;height:258px;object-fit:cover;border-radius:20px;display:block">'
                            f'<div style="font-size:44px;font-weight:800;text-align:center;margin-top:18px;white-space:nowrap">{t}</div></div>')
    return (f'<div style="position:absolute;inset:0;background:{CREAM}"></div><svg width="1200" height="1000" style="position:absolute;inset:0" fill="none" stroke="#d9a679" stroke-width="6">'
            f'<path d="M600 160V226M185 290V226H1030V290M457 226V290M738 226V290"/><path d="M185 400V480M225 560V480M185 480H975V560M600 480V560"/></svg>'
            f'<svg width="1200" height="1000" style="position:absolute;inset:0" fill="none" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M1030 402C1030 470 430 480 300 420" stroke-dasharray="4 16"/><path d="M328 408L298 419L314 447"/></svg>'
            + box(420, 48, 360, "Homepage", INK, "#fff", 56)
            + box(48, 290, 274, "Dog beds", ORANGE, "#fff") + box(346, 290, 222, "Leads") + box(592, 290, 292, "Dog bowls") + box(908, 290, 244, "Guides")
            + prod(60, "dog-bed-washable", "Washable") + prod(435, "dog-bed-raised", "Raised") + prod(810, "dog-bed-large", "Large"))


def d_product(img):
    ui = (f'<div style="width:414px;height:882px;background:#fff;padding:52px 22px 0"><div style="position:relative"><img src="{img("dog-bed-washable")}" style="width:370px;height:322px;object-fit:cover;border-radius:24px;display:block"><div style="position:absolute;left:12px;top:12px">{num(1, 70)}</div></div>'
          f'<div class="row" style="gap:16px;margin-top:26px;font-size:41px;font-weight:800;line-height:1.05">{num(2, 70)}<span>Washable Dog Bed, Large</span></div>'
          f'<div class="row" style="gap:16px;margin-top:30px">{num(3, 70)}<div style="display:grid;gap:15px">{bar(260, 17)}{bar(272, 17)}{bar(190, 17)}</div></div>'
          f'<div style="margin-top:30px;border:4px solid #e3e6e8;border-radius:22px;padding:18px" class="row">{num(4, 70)}<span style="font-size:35px;font-weight:700;margin-left:16px">Can I wash it?</span></div></div>')
    leg = "".join(f'<div class="row" style="gap:26px;font-size:50px;font-weight:800;line-height:1.08">{num(n, 84)}<span>{t}</span></div>'
                  for n, t in enumerate(("Clear photo<br>with alt text", "Title with<br>the keyword", "Your own<br>description", "Answers to<br>questions"), 1))
    return (f'<img src="{img("phone-in-hand")}" style="position:absolute;inset:0"><div style="position:absolute;left:0;top:0;transform-origin:0 0;mix-blend-mode:multiply;transform:{warp(414, 882, [(673, 39), (1046, 39), (1050, 844), (677, 844)])}">{ui}</div>'
            f'<div style="position:absolute;left:56px;top:0;height:900px;display:grid;align-content:center;gap:62px">{leg}</div>')


def d_title(img):
    def card(y, tag, good, title, desc):
        c = "#1a7f45" if good else "#b42318"
        mark = tick(62, c) if good else f'<svg width="62" height="62" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="{c}"/><path d="M15 15l18 18M33 15L15 33" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>'
        return (f'<div style="position:absolute;left:52px;top:{y}px;width:1096px"><div class="row" style="gap:18px;font-size:50px;font-weight:800;color:{c};margin-bottom:20px">{mark}{tag}</div>'
                f'<div style="background:#fff;border-radius:34px;padding:34px 42px 38px;box-shadow:0 12px 30px rgba(60,30,0,.12)"><div class="row" style="gap:18px;font-size:38px;color:#5b5f63;font-weight:600"><i style="width:52px;height:52px;border-radius:50%;background:{ORANGE}"></i>Your store</div>'
                f'<div style="font-size:60px;line-height:1.12;font-weight:700;color:#1a3fb0;margin:16px 0 14px">{title}</div><div style="font-size:42px;line-height:1.3;color:#3c4043;letter-spacing:-.02em">{desc}</div></div></div>')
    return (f'<div style="position:absolute;inset:0;background:{CREAM}"></div>'
            + card(44, "Too vague", False, "Home | Products", "Welcome to our online store.")
            + card(452, "Clear", True, "Washable Dog Beds for Large Dogs", "Machine washable beds in three sizes, with a size guide to help you choose."))


DRAW = {"shopify-keyword-intent-example": d_intent, "shopify-store-structure-for-seo": d_structure,
        "shopify-product-page-seo-elements": d_product, "shopify-title-tag-example": d_title}


def page(name, w, h, root):
    img = lambda n: "file://" + os.path.join(root, "tools", "article-photos", n + ".jpg")
    return (f'<!doctype html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;color:{INK};font-family:Inter,Arial,sans-serif;letter-spacing:-.03em}}'
            f'.row{{display:flex;align-items:center}}</style><body>{DRAW[name](img)}</body>')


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
