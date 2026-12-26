"""Blog thumbnails: bright, headline-first covers (1200x630) with a topic illustration.
Run through:  python3 tools/build_blog.py --covers      (needs playwright + chromium)
Every cover is drawn here from the article's title, tag and highlight words. No stock photos, no client logos."""
import os, html

ORANGE = "#ff6a00"
INK = "#17110c"


def esc(s):
    return html.escape(s, quote=True)


# ---------- icons (48x48 box, drawn white inside an orange badge) ----------
ICONS = {
    "cart": '<path d="M5 8h6l5 22h22l4-15H13" /><circle cx="19" cy="39" r="3" fill="#fff"/><circle cx="35" cy="39" r="3" fill="#fff"/>',
    "megaphone": '<path d="M7 19v10h8l17 10V9L15 19z"/><path d="M39 18v12"/>',
    "shield": '<path d="M24 4l16 6v12c0 10-7 18-16 22C15 40 8 32 8 22V10z"/><path d="M24 16v12"/><path d="M24 34v.5"/>',
    "tag": '<path d="M5 24L24 5h17v17L22 41z"/><circle cx="33" cy="13" r="2.5" fill="#fff"/>',
    "dollar": '<circle cx="24" cy="24" r="18"/><path d="M24 11v26"/><path d="M31 18c-2-4-14-4-14 3s14 3 14 10-12 6-14 2"/>',
    "bolt": '<path d="M27 4L10 27h12l-3 17 19-25H26z" fill="#fff"/>',
    "sparkle": '<path d="M24 4l5 15 15 5-15 5-5 15-5-15-15-5 15-5z" fill="#fff"/>',
    "search": '<circle cx="20" cy="20" r="12"/><path d="M29 29l13 13"/>',
    "people": '<circle cx="17" cy="16" r="7"/><path d="M4 41c0-10 6-14 13-14s13 4 13 14"/><circle cx="35" cy="18" r="5"/><path d="M32 28c8-2 13 3 13 12"/>',
    "mail": '<rect x="5" y="11" width="38" height="26" rx="4"/><path d="M6 14l18 14 18-14"/>',
    "shirt": '<path d="M17 5L4 12l5 9 6-3v24h18V18l6 3 5-9-13-7c-1 4-4 6-8 6s-7-2-8-6z"/>',
    "play": '<path d="M16 9l23 15-23 15z" fill="#fff"/>',
    "phone": '<rect x="13" y="4" width="22" height="40" rx="5"/><path d="M21 38h6"/>',
    "scale": '<path d="M24 6v34M12 40h24M8 14h32"/><path d="M8 14l-5 12h10zM40 14l-5 12h10z"/>',
    "check": '<path d="M9 25l10 10L39 13"/>',
    "star": '<path d="M24 5l5.5 12 13 1.5-9.6 9 2.6 13L24 33.5 12.5 40.5l2.6-13-9.6-9 13-1.5z" fill="#fff"/>',
}


def badge(icon, size=124):
    s = size / 48
    return (f'<g><circle cx="{size/2}" cy="{size/2}" r="{size/2}" fill="{ORANGE}"/>'
            f'<circle cx="{size/2}" cy="{size/2}" r="{size/2-7}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>'
            f'<g transform="translate({size*0.22},{size*0.22}) scale({s*0.56})" fill="none" stroke="#fff" stroke-width="4" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g></g>')


# ---------- laptop screen contents (drawn in a 356 x 226 box) ----------
def s_chart():
    bars = "".join(f'<rect x="{40+i*50}" y="{170-h}" width="30" height="{h}" rx="6" fill="{c}"/>'
                   for i, (h, c) in enumerate([(34, "#ffd9bd"), (56, "#ffc08f"), (82, "#ff9d52"), (108, "#ff8124"), (138, ORANGE)]))
    return (f'<rect x="24" y="22" width="90" height="10" rx="5" fill="#e7e0d6"/><rect x="24" y="40" width="54" height="8" rx="4" fill="#f0ebe3"/>'
            f'{bars}<path d="M52 150L110 120L160 96L212 64L284 30" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M262 28h24v24" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<line x1="24" y1="184" x2="332" y2="184" stroke="#e7e0d6" stroke-width="3"/>')


def s_list():
    cards = ""
    for i in range(6):
        x, y = 24 + (i % 3) * 104, 22 + (i // 3) * 98
        cards += (f'<rect x="{x}" y="{y}" width="92" height="88" rx="10" fill="#faf6f0" stroke="#ece5da"/>'
                  f'<rect x="{x+8}" y="{y+8}" width="76" height="46" rx="7" fill="{["#ffd9bd", "#ffe9a8", "#ffc08f"][i % 3]}"/>'
                  f'<rect x="{x+8}" y="{y+62}" width="52" height="7" rx="3.5" fill="#d9d2c8"/><rect x="{x+8}" y="{y+74}" width="30" height="7" rx="3.5" fill="{ORANGE}"/>')
    return cards


def s_chat():
    return (f'<rect x="24" y="22" width="190" height="44" rx="16" fill="#f0ebe3"/><rect x="40" y="38" width="120" height="8" rx="4" fill="#d9d2c8"/><rect x="40" y="52" width="70" height="8" rx="4" fill="#d9d2c8"/>'
            f'<rect x="122" y="82" width="210" height="52" rx="16" fill="{ORANGE}"/><rect x="140" y="98" width="150" height="8" rx="4" fill="#fff"/><rect x="140" y="114" width="96" height="8" rx="4" fill="#ffe0c8"/>'
            f'<rect x="24" y="150" width="160" height="44" rx="16" fill="#f0ebe3"/><rect x="40" y="166" width="100" height="8" rx="4" fill="#d9d2c8"/>'
            f'<circle cx="300" cy="176" r="14" fill="{INK}"/><path d="M294 176h12M300 170v12" stroke="#fff" stroke-width="3" stroke-linecap="round"/>')


def s_rows():
    rows = ""
    for i, w in enumerate([210, 170, 230, 150]):
        y = 26 + i * 46
        ok = i != 2
        rows += (f'<rect x="24" y="{y}" width="308" height="36" rx="10" fill="#faf6f0" stroke="#ece5da"/>'
                 f'<circle cx="48" cy="{y+18}" r="11" fill="{"#1f9d55" if ok else ORANGE}"/>'
                 + (f'<path d="M42 {y+18}l5 5 8-10" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' if ok
                    else f'<path d="M48 {y+11}v8M48 {y+24}v.5" stroke="#fff" stroke-width="3.2" stroke-linecap="round"/>')
                 + f'<rect x="70" y="{y+14}" width="{w-60}" height="8" rx="4" fill="#d9d2c8"/>')
    return rows


def s_vs():
    return (f'<rect x="24" y="24" width="140" height="170" rx="14" fill="#faf6f0" stroke="#ece5da"/><rect x="40" y="42" width="70" height="10" rx="5" fill="#d9d2c8"/>'
            + "".join(f'<rect x="40" y="{72+i*28}" width="{[96, 80, 100, 70][i]}" height="8" rx="4" fill="#e7e0d6"/>' for i in range(4))
            + f'<rect x="192" y="24" width="140" height="170" rx="14" fill="#fff4ea" stroke="{ORANGE}" stroke-width="2.5"/><rect x="208" y="42" width="70" height="10" rx="5" fill="{ORANGE}"/>'
            + "".join(f'<rect x="208" y="{72+i*28}" width="{[96, 80, 100, 70][i]}" height="8" rx="4" fill="#ffc08f"/>' for i in range(4))
            + f'<circle cx="178" cy="109" r="22" fill="{INK}"/><text x="178" y="116" text-anchor="middle" font-size="19" font-weight="800" fill="#fff" font-family="Inter,Arial">VS</text>')


SCREENS = {"chart": s_chart, "list": s_list, "chat": s_chat, "rows": s_rows, "vs": s_vs}


def laptop(screen):
    return (f'<rect x="14" y="316" width="452" height="20" rx="10" fill="#d9d2c8"/><rect x="190" y="316" width="100" height="8" rx="4" fill="#bdb4a7"/>'
            f'<rect x="50" y="50" width="380" height="268" rx="20" fill="{INK}"/><rect x="62" y="62" width="356" height="244" rx="10" fill="#fff"/>'
            f'<g transform="translate(62,72)">{SCREENS[screen]()}</g>')


def phone(screen_inner):
    return (f'<rect x="150" y="14" width="190" height="380" rx="34" fill="{INK}"/><rect x="162" y="26" width="166" height="356" rx="24" fill="#fff"/>'
            f'<rect x="222" y="34" width="46" height="8" rx="4" fill="{INK}"/>{screen_inner}')


def gauge():
    return (f'<g transform="translate(162,70)"><path d="M26 130a57 57 0 0 1 114 0" fill="none" stroke="#f0ebe3" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M26 130a57 57 0 0 1 100-38" fill="none" stroke="{ORANGE}" stroke-width="18" stroke-linecap="round"/>'
            f'<text x="83" y="128" text-anchor="middle" font-size="44" font-weight="800" fill="{INK}" font-family="Inter,Arial">98</text>'
            f'<rect x="20" y="170" width="126" height="10" rx="5" fill="#e7e0d6"/><rect x="36" y="190" width="94" height="10" rx="5" fill="#f0ebe3"/>'
            f'<rect x="20" y="222" width="126" height="46" rx="14" fill="{ORANGE}"/><rect x="46" y="241" width="74" height="9" rx="4.5" fill="#fff"/></g>')


# ---------- per article: (device screen, badge icon, [chip labels]) ----------
MOTIFS = {
    "shopify-conversion-rate-optimization-checklist": ("chart", "bolt", ["12 fixes", "More orders"]),
    "shopify-seo-guide": ("chart", "search", ["Rankings", "Organic traffic"]),
    "ai-automation-for-shopify-stores": ("chat", "sparkle", ["7 workflows", "Saves hours"]),
    "meta-ads-for-shopify-stores": ("chart", "megaphone", ["Setup", "Creative"]),
    "shopify-store-audit-checklist": ("rows", "check", ["Checklist", "Quick wins"]),
    "shopify-redesign-or-optimize": ("vs", "scale", ["Redesign", "Optimize"]),
    "google-merchant-center-suspended": ("rows", "shield", ["Causes", "Fixes"]),
    "etsy-seo-titles-and-tags": ("list", "tag", ["Titles", "Tags"]),
    "shopify-product-page-seo": ("list", "search", ["Checklist", "Product pages"]),
    "shopify-store-design-cost": ("list", "dollar", ["Pricing", "Packages"]),
    "seo-geo-aeo-explained": ("chat", "search", ["Google", "AI answers"]),
    "shopify-speed-optimization": ("PHONE", "bolt", ["Faster pages", "Mobile first"]),
    "ai-chatbot-shopify-support": ("chat", "sparkle", ["Can do", "Cannot do"]),
    "shopify-agency-or-freelancer": ("vs", "people", ["Agency", "Freelancer"]),
    "shopify-cro-audit-cost": ("rows", "dollar", ["What to expect", "Pricing"]),
    "shopify-abandoned-cart-emails": ("chat", "mail", ["Simple flow", "Recover sales"]),
    "shopify-seo-for-clothing-stores": ("list", "shirt", ["Fix first", "Fashion SEO"]),
    "tiktok-ads-for-shopify": ("chart", "play", ["First campaign", "Setup"]),
    "shopify-mobile-optimization": ("PHONE", "phone", ["Mobile", "Convert more"]),
}


def illustration(slug):
    screen, icon, chips = MOTIFS.get(slug, ("chart", "star", ["Guide", "Shopify"]))
    dev = phone(gauge()) if screen == "PHONE" else laptop(screen)
    chip_svgs = ""
    for (x, y), label in zip([(262, 4), (-4, 238)], chips):
        w = 52 + len(label) * 12.5
        chip_svgs += (f'<g transform="translate({x},{y})"><rect width="{w}" height="50" rx="25" fill="#fff" stroke="#ece5da" stroke-width="2"/>'
                      f'<circle cx="27" cy="25" r="12" fill="{ORANGE}"/><path d="M21 25l4 4 7-8" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                      f'<text x="48" y="32" font-size="20" font-weight="700" fill="{INK}" font-family="Inter,Arial">{esc(label)}</text></g>')
    return (f'<svg width="480" height="440" viewBox="-10 0 500 440" xmlns="http://www.w3.org/2000/svg"><ellipse cx="240" cy="372" rx="210" ry="22" fill="#000" opacity=".07"/>'
            f'{dev}<g transform="translate(346,296)">{badge(icon)}</g>{chip_svgs}</svg>')


def headline(a):
    t = esc(a["ctitle"])
    first = True
    for w in a["chi"]:
        e = esc(w)
        if first and len(w) <= 14 and e in t:
            t = t.replace(e, f'<span class="pill">{e}</span>', 1)
        else:
            t = t.replace(e, f'<b>{e}</b>', 1)
        first = False
    return t


def page(a, logo):
    n = len(a["ctitle"])
    size = 72 if n <= 38 else 64 if n <= 52 else 56 if n <= 66 else 48
    return f"""<html><style>*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;font-family:'Inter',Arial,sans-serif;position:relative;overflow:hidden;color:{INK};
background:linear-gradient(135deg,#fffaf3 0%,#fff1e2 55%,#ffe2c8 100%)}}
.blob{{position:absolute;right:-120px;top:-60px;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle at 40% 40%,#ffd2a8,#ffe9d6 70%,transparent 72%);opacity:.9}}
.dots{{position:absolute;left:40px;top:34px;width:150px;height:90px;background-image:radial-gradient(#e9c9a8 2.5px,transparent 3px);background-size:22px 22px;opacity:.8}}
.tag{{position:absolute;left:64px;top:58px;background:{INK};color:#fff;font-weight:800;font-size:19px;letter-spacing:.14em;text-transform:uppercase;padding:9px 18px;border-radius:999px}}
.hl{{position:absolute;left:64px;top:118px;width:610px;height:390px;display:flex;align-items:center}}
h1{{font-size:{size}px;line-height:1.08;font-weight:800;letter-spacing:-.035em}}
h1 b{{color:{ORANGE};font-weight:800}}
.pill{{background:{ORANGE};color:#fff;padding:0 .2em;border-radius:.2em;-webkit-box-decoration-break:clone;box-decoration-break:clone;white-space:nowrap}}
.il{{position:absolute;left:706px;top:92px}}
.foot{{position:absolute;left:64px;bottom:44px;display:flex;align-items:center;gap:14px}}
.foot img{{width:46px;height:46px;border-radius:50%}}
.foot span{{font-weight:800;font-size:23px}}
.url{{background:{ORANGE};color:#fff;font-weight:700;font-size:19px;padding:9px 18px;border-radius:999px;margin-left:8px}}
</style><body><div class="blob"></div><div class="dots"></div><div class="tag">{esc(a["tag"])}</div>
<div class="hl"><h1>{headline(a)}</h1></div><div class="il">{illustration(a["slug"])}</div>
<div class="foot"><img src="{logo}"><span>Moses Mastery</span><span class="url">mosesmastery.com</span></div></body></html>"""


def render(articles, root):
    from playwright.sync_api import sync_playwright
    logo = "file://" + os.path.join(root, "asset", "logo.png")
    out = os.path.join(root, "asset", "blog")
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        for a in articles:
            open("/tmp/_cover.html", "w", encoding="utf8").write(page(a, logo))
            pg.goto("file:///tmp/_cover.html")
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, a["slug"] + ".jpg"), type="jpeg", quality=90)
        b.close()
