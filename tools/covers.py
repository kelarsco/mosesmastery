"""Blog thumbnails: real photo covers (1200x630) with a big headline and a topic screen.
Run through:  python3 tools/build_blog.py --covers      (needs playwright + chromium)
Photos live in tools/cover-photos/<slug>.jpg, already cropped and graded. Sources and licence: tools/cover-photos/CREDITS.md.
Colors come from the logo: black, white and the yellow to red orange gradient. Nothing else (no cream, peach, green or red).
The headline sits on a black panel. Photos are 660x630, or 1200x630 with "dx" to move the photo right, clear of the panel.
Rules: no result figures or growth charts on screens, headline of four lines at most, readable at 390 px."""
import os

ORANGE = "#ff6a00"
INK = "#17110c"


# ---------- headline markup:  _underlined words_   [highlighted words]   | new line ----------
def headline(text):
    line = (f'<svg height="22" viewBox="0 0 300 22" preserveAspectRatio="none"><path d="M4 15C80 4 210 3 296 10" '
            f'fill="none" stroke="var(--line)" stroke-width="8" stroke-linecap="round"/></svg>')
    out, under = "", False
    for ch in text:
        if ch == "_":
            out += f"{line}</span>" if under else '<span class="u">'
            under = not under
        else:
            out += {"[": '<span class="pill">', "]": "</span>", "|": "<br>"}.get(ch, ch)
    return out


# ---------- small drawing helpers for the screens ----------
def bar(w, h=24, c="#dcdfe2"):
    return f'<i style="display:block;width:{w}px;height:{h}px;border-radius:99px;background:{c}"></i>'


def tick(w=68, c=ORANGE):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="{c}"/>'
            '<path d="M13 25l8 8 15-17" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def badge(inner, w=104):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 48 48"><rect width="48" height="48" rx="12" fill="{ORANGE}"/>'
            f'<g fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>')


MAIL = '<rect x="9" y="14" width="30" height="21" rx="3"/><path d="M10 16l14 11 14-11"/>'
CHAT = '<path d="M10 12h28v19H23l-8 7v-7h-5z"/>'
BOX = '<path d="M24 9l14 7v16l-14 7-14-7V16zM10 16l14 7 14-7M24 23v16"/>'
TAG = '<path d="M10 24L24 10h14v14L24 38z"/><circle cx="31" cy="17" r="1.6"/>'
LINES = '<path d="M13 15h22M13 24h22M13 33h14"/>'
LENS = '<circle cx="21" cy="21" r="10"/><path d="M29 29l9 9"/>'
SPARK = '<path d="M24 9l4 11 11 4-11 4-4 11-4-11-11-4 11-4z"/>'


def rows(title, chip, items, w=1400, h=940, icon=104, font=76):
    """A titled list. items: (icon, label, note)."""
    li = "".join(
        f'<div class="row" style="flex:1;gap:36px;background:#fff;border-radius:30px;padding:0 40px;box-shadow:0 8px 24px rgba(60,30,0,.1)">'
        f'{badge(i, icon)}<b style="font-size:{font}px">{a}</b><span style="margin-left:auto;font-size:56px;font-weight:700;color:#b84600">{n}</span></div>'
        for i, a, n in items)
    chip = f'<span style="margin-left:auto;background:{INK};color:#fff;font-size:54px;font-weight:700;border-radius:99px;padding:12px 40px">{chip}</span>' if chip else ""
    return w, h, (f'<div style="height:100%;background:#fff1e2;padding:54px 60px 60px;display:flex;flex-direction:column;gap:32px">'
                  f'<div class="row" style="font-size:96px;font-weight:800">{title}{chip}</div>{li}</div>')


def checks(items, size=66, gap=44, c=ORANGE):
    return f'<div style="display:grid;gap:{gap}px">' + "".join(
        f'<div class="row" style="gap:26px;font-size:{size}px;font-weight:700;white-space:nowrap">{tick(size + 4, c)}{t}</div>' for t in items) + "</div>"


# ---------- screens: each returns (width, height, html) ----------
def s_seo(img):
    return 1440, 900, (
        f'<div style="padding:54px 64px"><div class="row" style="height:126px;border-radius:99px;border:5px solid #d5d8db;gap:28px;padding:0 42px;font-size:60px;font-weight:600">'
        f'<svg width="62" viewBox="0 0 48 48" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"><circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/></svg>linen shirt</div>'
        f'<div style="display:flex;gap:64px;margin-top:52px"><div style="width:660px"><div style="font-size:236px;font-weight:800;line-height:.9;letter-spacing:-.06em">SEO</div>'
        f'<div class="row" style="margin-top:46px;gap:30px;padding:24px;border-radius:30px;background:#fff1e4;border:5px solid {ORANGE}"><img src="{img("_shirt")}" style="width:220px;height:220px;border-radius:18px;object-fit:cover">'
        f'<div style="display:grid;gap:24px"><b style="font-size:62px;white-space:nowrap">Your store</b>{bar(300, 24, "#e2cfbd")}{bar(210, 24, "#eddccc")}</div></div></div>'
        f'<div style="padding:30px 0 0 56px;border-left:5px solid #eceef0">{checks(["Keywords", "Collections", "Page speed", "Content"])}</div></div></div>')


def s_chat(img):
    def msg(t, mine):
        side = f"margin-left:auto;background:{ORANGE};color:#fff;border-bottom-right-radius:8px" if mine else "background:#eef0f2;border-bottom-left-radius:8px"
        return f'<div style="max-width:86%;width:fit-content;font-size:42px;line-height:1.18;font-weight:700;padding:22px 26px;border-radius:32px;{side}">{t}</div>'
    return 460, 1046, (
        f'<div style="padding:44px 26px;display:grid;gap:24px"><div class="row" style="gap:18px;font-size:42px;font-weight:800">{badge(SPARK, 72)}Store chat</div>'
        + msg("Where is my order?", True) + msg("It is on the way. Here is your tracking link.", False) + msg("Can I change the size?", True)
        + msg("Let me get a person to help.", False) + "</div>")


def s_suspended(img):
    steps = "".join(f'<div class="row" style="gap:34px;font-size:74px;font-weight:700"><span style="width:96px;height:96px;border-radius:50%;background:{INK};color:#fff;display:grid;place-items:center;font-size:56px;font-weight:800">{i}</span>{t}</div>'
                    for i, t in enumerate(("Read the reason", "Fix the cause", "Request a review"), 1))
    return 1400, 880, (
        f'<div style="padding:56px 64px"><div class="row" style="gap:36px;background:#fde8e6;border:5px solid #d92d20;border-radius:32px;padding:34px 44px;font-size:86px;font-weight:800;color:#b42318">'
        f'<svg width="110" viewBox="0 0 48 48"><path d="M24 4l21 38H3z" fill="#d92d20"/><path d="M24 18v11M24 35v.6" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>Account suspended</div>'
        f'<div style="display:grid;gap:50px;margin:62px 0 0 10px">{steps}</div></div>')


def s_ad(img):
    return 1400, 880, (
        f'<div style="padding:52px 60px;display:flex;gap:66px"><div style="width:600px;border:5px solid #e3e6e8;border-radius:34px;overflow:hidden"><div class="row" style="gap:22px;padding:24px 30px;font-size:46px;font-weight:800">'
        f'<i style="width:70px;height:70px;border-radius:50%;background:{ORANGE}"></i>Your store<span style="margin-left:auto;font-size:36px;color:#6b7075;font-weight:600">Ad</span></div>'
        f'<img src="{img("_tote")}" style="width:100%;height:470px;object-fit:cover;object-position:50% 60%;display:block"><div style="margin:28px 30px;background:{ORANGE};color:#fff;border-radius:20px;text-align:center;font-size:54px;font-weight:800;padding:26px">Shop now</div></div>'
        f'<div style="padding-top:26px"><div style="font-size:104px;font-weight:800;margin-bottom:54px">Meta ads</div>{checks(["Tracking", "Creative", "Offer", "Testing"], 74, 46)}</div></div>')


def s_store(img):
    card = lambda n, t: (f'<div><img src="{img(n)}" style="width:600px;height:420px;object-fit:cover;object-position:50% 40%;border-radius:26px;display:block"><div style="font-size:60px;font-weight:800;margin:24px 0">{t}</div>'
                         f'<div style="background:{ORANGE};color:#fff;border-radius:20px;text-align:center;font-size:56px;font-weight:800;padding:26px">Add to cart</div></div>')
    return 1400, 960, (f'<div style="padding:48px 64px"><div class="row" style="font-size:76px;font-weight:800;margin-bottom:38px">Your store<span style="margin-left:auto;font-size:52px;font-weight:700;background:{INK};color:#fff;border-radius:99px;padding:12px 38px">Cart</span></div>'
                       f'<div style="display:flex;gap:70px">{card("_shirt", "Linen shirt")}{card("_tote", "Canvas tote")}</div></div>')


def s_mobile(img):
    return 414, 902, (
        f'<div style="padding:62px 22px 0"><div class="row" style="font-size:38px;font-weight:800;margin-bottom:18px">Your store</div><img src="{img("_tote")}" style="width:370px;height:380px;object-fit:cover;object-position:50% 60%;border-radius:24px;display:block">'
        f'<div style="font-size:48px;font-weight:800;margin:22px 0 16px">Canvas tote</div>{bar(300, 18)}<div style="height:14px"></div>{bar(220, 18)}'
        f'<div style="margin-top:34px;background:{ORANGE};color:#fff;font-size:44px;font-weight:800;text-align:center;padding:30px 0;border-radius:22px">Add to cart</div></div>')


def s_product(img):
    return 414, 850, (
        f'<div style="padding:64px 24px 0"><img src="{img("_shirt")}" style="width:366px;height:320px;object-fit:cover;object-position:50% 40%;border-radius:24px;display:block">'
        f'<div style="font-size:52px;font-weight:800;margin:20px 0 26px">Linen shirt</div>{checks(["Page title", "Description", "Alt text", "Reviews"], 44, 24)}</div>')


def s_audit(img):
    return 760, 504, f'<div style="height:100%;background:repeating-linear-gradient(#e9e7e8 0 43px,#c3c1c4 43px 45px);padding:66px 0 0 74px">{checks(["Speed", "Product pages", "Checkout", "Tracking"], 58, 32, INK)}</div>'


def s_quote(img):
    return 620, 940, f'<div style="padding:150px 0 0 70px"><div style="font-size:92px;font-weight:800;margin-bottom:56px">Your quote</div>{checks(["Pages", "Theme", "Apps", "Content"], 70, 52)}</div>'


def s_flagged(img):
    def line(t, n):
        x = '<svg width="92" height="92" viewBox="0 0 48 48"><circle cx="24" cy="24" r="24" fill="#d92d20"/><path d="M15 15l18 18M33 15L15 33" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>'
        return f'<div class="row" style="flex:1;gap:36px;background:#fff;border-radius:30px;padding:0 40px;font-size:74px;font-weight:800;box-shadow:0 8px 24px rgba(60,30,0,.1)">{x}{t}<span style="margin-left:auto;font-size:56px;font-weight:700;color:#b42318">{n}</span></div>'
    return 1400, 876, (f'<div style="height:100%;background:#fdeceb;padding:50px 56px 56px;display:flex;flex-direction:column;gap:30px"><div style="font-size:92px;font-weight:800">Checkouts</div>'
                       + line("Same address", "Bot") + line("Same product", "Bot") + line("Card declined", "Bot") + "</div>")


def s_missing(img):
    return 1440, 768, (
        f'<div style="padding:52px 70px"><div class="row" style="height:136px;border-radius:99px;border:5px solid #d5d8db;gap:30px;padding:0 44px;font-size:68px;font-weight:600">'
        f'<svg width="68" viewBox="0 0 48 48" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"><circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/></svg>your product</div>'
        f'<div style="font-size:104px;font-weight:800;margin:62px 0 44px;line-height:1.05">No results found</div><div style="display:grid;gap:34px">{bar(1180, 40)}{bar(900, 40)}{bar(1040, 40)}</div></div>')


def s_ask(img):
    return 460, 980, (
        f'<div style="padding:92px 26px 0"><div style="margin-left:auto;width:372px;background:{ORANGE};color:#fff;border-radius:34px;border-bottom-right-radius:8px;padding:24px 26px;font-size:46px;line-height:1.14;font-weight:700">Find me a canvas tote for work</div>'
        f'<div style="margin-top:28px;background:#eef0f2;border-radius:34px;padding:20px"><img src="{img("_tote")}" style="width:100%;height:330px;object-fit:cover;object-position:50% 60%;border-radius:22px;display:block"><div style="font-size:50px;font-weight:800;margin:18px 6px 0">Canvas tote</div>'
        f'<div style="margin-top:18px;background:{INK};color:#fff;border-radius:20px;text-align:center;font-size:46px;font-weight:800;padding:20px">View store</div></div></div>')


def s_spam(img):
    line = lambda t, n: f'<div class="row" style="flex:1;gap:36px;background:#fff;border-radius:30px;padding:0 40px;box-shadow:0 8px 24px rgba(60,30,0,.1)">{badge(MAIL, 110)}<b style="font-size:76px">{t}</b><span style="margin-left:auto;font-size:56px;font-weight:700;color:#b84600">{n}</span></div>'
    return 1400, 900, (f'<div style="height:100%;background:#fff1e2;padding:54px 60px 60px;display:flex;flex-direction:column;gap:32px"><div class="row" style="font-size:100px;font-weight:800">Spam<span style="margin-left:auto;background:{INK};color:#fff;font-size:60px;border-radius:99px;padding:10px 44px">3</span></div>'
                       + line("Order confirmed", "Today") + line("Your parcel", "Today") + line("Your cart", "Friday") + "</div>")


def s_no_shipping(img):
    row = lambda a, b: f'<div class="row" style="justify-content:space-between;font-size:38px;font-weight:700;padding:20px 0;border-top:3px solid #e3e6e8"><span>{a}</span><b>{b}</b></div>'
    return 414, 910, (f'<div style="padding:70px 26px 0"><div style="font-size:56px;font-weight:800;margin-bottom:26px">Checkout</div>{row("Canvas tote", "$47")}{row("Ship to", "Canada")}'
                      f'<div style="margin-top:18px;border:5px solid {INK};border-radius:26px;padding:28px 24px"><svg width="76" viewBox="0 0 48 48" style="display:block;margin-bottom:16px"><path d="M24 4l21 38H3z" fill="#d92d20"/><path d="M24 18v11M24 35v.6" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>'
                      '<div style="font-size:50px;font-weight:800;line-height:1.06">Shipping not available</div></div><div style="margin-top:30px;background:#dcdfe2;color:#777;border-radius:22px;text-align:center;font-size:44px;font-weight:800;padding:28px 0">Pay now</div></div>')


# ---------- per article: layout, headline, size, screen, corners of the screen in the 1200x630 cover ----------
# corners run top left, top right, bottom right, bottom left. blend=True keeps the photo's own glare, for screens that are white in the photo.
COVERS = {
    "shopify-fees-and-profit-per-order": dict(h="Shopify Fees:|_What $100_|Really [Leaves]|You", size=76),
    "why-shoppers-leave-shopify-checkout": dict(h="Why Buyers|_Leave Your_|Shopify|[Checkout]", size=80),
    "shopify-no-sales-first-month": dict(h="No Sales in|_Month One?_|A [30 Day]|[Plan]", size=78),
    "shopify-return-policy-that-builds-trust": dict(h="Shopify|_Return Policy_|That Builds|[Trust]", size=76),
    "shopify-store-feedback-from-the-community": dict(h="Real Store|_Feedback_ from|the [Shopify]|[Community]", size=68),
    "shopify-payouts-on-hold": dict(h="Shopify|_Payouts_|[On Hold?]|Do This First", size=78),
    "shopify-chargeback-item-not-received": dict(h="Customer Says|_Not Received?_|Answer the|[Chargeback]", size=70),
    "shopify-emails-going-to-spam": dict(h="Shopify|_Emails Going_|to [Spam?]|Fix the Sender", size=72, screen=s_spam, blend=True,
        at=[(762.5, 104.5), (1105.5, 134.0), (1020.5, 432.5), (676.0, 357.5)]),
    "shopify-shipping-not-available-at-checkout": dict(h="Shipping|_Not Available_|at Checkout?|[Fix It]", size=76, screen=s_no_shipping, blend=True,
        at=[(775.5, 34.0), (1023.0, 32.0), (1031.5, 589.5), (775.5, 590.5)]),
    "shopify-store-no-reviews-build-trust": dict(h="New Store,|_No Reviews?_|How to Earn|[Trust]", size=78),
    "shopify-traffic-but-no-sales": dict(h="Traffic|_but No Sales?_|Find the|[Real Cause]", size=78),
    "shopify-fake-abandoned-checkouts": dict(h="Fake Shopify|_Checkouts:_|How to Stop|[the Bots]", size=78, screen=s_flagged, blend=True,
        at=[(688.0, 140.3), (1170.3, 141.8), (1170.3, 443.7), (688.0, 443.7)]),
    "sell-on-chatgpt-with-shopify": dict(h="How to Sell|_on ChatGPT_|with|[Shopify]", size=84, screen=s_ask, blend=True,
        at=[(859.0, 164.0), (1030.0, 121.0), (1110.0, 446.0), (937.0, 493.0)]),
    "shopify-products-not-showing-on-google": dict(h="Products|_Not Showing_|on Google?|[Check This]", size=80, screen=s_missing, blend=True,
        at=[(686.8, 39.8), (1141.6, 39.8), (1120.5, 282.1), (713.1, 282.1)]),
    "shopify-orders-do-not-match-meta-ga4": dict(h="Orders Do|_Not Match_|Meta or GA4?|[Who Is Right?]", size=70, blend=True,
        at=[(690.7, 205.9), (1127.7, 187.9), (1145.7, 483.9), (710.7, 517.9)],
        screen=lambda img: rows("One order", "3 tools", [(BOX, "Shopify", "Order"), (TAG, "Meta", "Ad credit"), (LINES, "GA4", "Visit")], h=960)),
    "shopify-seo-guide": dict(dx=110, h="How to Rank|_Your Shopify_|Store on|[Google]", size=82, screen=s_seo, at=[(561.7, 251.9), (936.0, 248.2), (969.4, 470.0), (597.6, 485.1)]),
    "shopify-abandoned-cart-emails": dict(h="Abandoned|_Cart Emails:_|A Simple|[3 Email] Flow", size=82, at=[(679.6, 276.9), (999.1, 225.9), (1024.6, 454.2), (705.1, 518.4)],
        screen=lambda img: rows("Cart emails", "3 emails", [(MAIL, "Reminder", "1 hour"), (MAIL, "Answer doubts", "1 day"), (MAIL, "Final nudge", "2 to 3 days")], h=980)),
    "ai-automation-for-shopify-stores": dict(h="AI Automation:|_7 Workflows_|for Your|[Shopify] Store", size=70, blend=True,
        at=[(691.8, 149.0), (1167.2, 150.4), (1168.6, 446.9), (691.8, 447.9)],
        screen=lambda img: rows("Workflows", "", [(CHAT, "Support triage", "On"), (BOX, "Stock alerts", "On"), (TAG, "Order tagging", "On"), (LINES, "Reports", "On")], h=872, icon=92, font=70)),
    "ai-chatbot-shopify-support": dict(h="AI Chatbots:|What They|_Can and_|[Cannot Do]", size=80, screen=s_chat, blend=True,
        at=[(791.9, 56.6), (1063.5, 53.9), (1074.3, 671.3), (792.2, 673.7)]),
    "etsy-seo-titles-and-tags": dict(h="Etsy SEO:|_Titles and Tags_|That Match|[Buyer Searches]", size=66),
    "google-merchant-center-suspended": dict(h="Google|_Merchant Center_|[Suspended?]|How to Fix It", size=64, screen=s_suspended, blend=True,
        at=[(705.8, 209.8), (1116.1, 208.6), (1117.4, 465.6), (707.0, 466.4)]),
    "meta-ads-for-shopify-stores": dict(h="Meta Ads|_for Shopify:_|From Setup|to [Scaling]", size=80, screen=s_ad,
        at=[(650.2, 128.1), (1042.6, 23.2), (1110.4, 277.0), (725.0, 386.9)]),
    "seo-geo-aeo-explained": dict(h="SEO, GEO|_and AEO_|Explained for|[Shopify]", size=76, blend=True,
        at=[(697.1, 133.2), (1181.3, 133.2), (1181.3, 435.8), (697.1, 435.8)],
        screen=lambda img: rows("Get found on", "", [(LENS, "SEO", "Search results"), (SPARK, "GEO", "AI tools"), (CHAT, "AEO", "Direct answers")], h=875, font=92)),
    "best-shopify-agencies-for-small-stores": dict(h="Best Shopify|_Agencies_ for|[Small Stores]", size=78),
    "shopify-agency-or-freelancer": dict(h="Shopify|_Agency_ or|[Freelancer?]|How to Choose", size=69),
    "shopify-conversion-rate-optimization-checklist": dict(h="[12 Fixes] for|_Your Shopify_|Conversion Rate", size=65, screen=s_store,
        at=[(679.6, 209.9), (963.4, 209.9), (994.7, 411.7), (707.1, 436.5)]),
    "shopify-cro-audit-cost": dict(h="Shopify CRO|_Audit Cost:_|What to|[Expect]", size=82),
    "shopify-mobile-optimization": dict(h="Store Not|_Converting_|on Phones?|[Fix It]", size=82, screen=s_mobile, blend=True,
        at=[(777.2, 63.5), (1016.4, 62.8), (1017.4, 583.5), (778.8, 581.8)]),
    "shopify-product-page-seo": dict(dx=40, h="Shopify|_Product Page_|SEO: The|[Checklist]", size=76, screen=s_product, blend=True,
        at=[(685.5, 83.5), (887.5, 68.0), (925.0, 476.5), (726.0, 498.0)]),
    "shopify-redesign-or-optimize": dict(dx=40, h="Shopify:|[Redesign]|or _Optimize?_", size=80),
    "sell-to-germany-and-eu-from-shopify": dict(h="Selling to|_Germany & EU_|from Shopify:|[Set Up First]", size=72),
    "shopify-product-images-size-and-format": dict(h="Shopify|_Product Images_|Size, Format|[Alt Text]", size=64),
    "shopify-product-structured-data": dict(h="Product|_Structured Data_|for Shopify|[Explained]", size=66),
    "shopify-google-analytics-4-setup": dict(h="Google|_Analytics 4_|for Shopify:|[Set It Up]", size=76),
    "bigcommerce-open-payment-provider-fee": dict(h="BigCommerce|_Payment Fee_|Move to|[Shopify?]", size=68),
    "bigcommerce-to-shopify-seo-redirects": dict(h="BigCommerce to|_Shopify SEO:_|Keep Your|[Rankings]", size=64),
    "bigcommerce-to-shopify-what-transfers": dict(h="BigCommerce|_to Shopify:_|What Moves,|[What Does Not]", size=62),
    "how-to-choose-a-shopify-theme": dict(h="How to Choose|_a Shopify_|Theme: Free|vs [Paid]", size=76),
    "shopify-seo-for-clothing-stores": dict(h="Shopify SEO|_for Clothing_|Stores: What|to [Fix First]", size=74),
    "shopify-speed-optimization": dict(dx=110, h="Why Is Your|_Shopify Store_|[Slow] on|Mobile?", size=80),
    "shopify-store-audit-checklist": dict(dx=20, h="Shopify|_Store Audit_|[Checklist]", size=88, screen=s_audit,
        at=[(707, 342), (1141, 342), (1141, 630), (707, 630)]),
    "shopify-store-design-cost": dict(h="How Much|Does Shopify|_Store Design_|[Cost?]", size=78, screen=s_quote, blend=True,
        at=[(773.0, 82.4), (1065.0, 98.0), (1033.8, 544.8), (732.2, 518.0)]),
    "tiktok-ads-for-shopify": dict(h="TikTok Ads|_for Shopify:_|Your First|[Campaign]", size=80),
}


# ---------- brand look: black, white and the logo gradient, sampled from the logo files ----------
# yellow top left to red orange bottom right. Text on the gradient is black, because white is unreadable on the yellow end.
GRADIENT = "linear-gradient(135deg,#ffca00,#ffaa01 25%,#ff7300 58%,#ff3f00)"


def in_brand(h):
    """Turn the flat orange, brown and cream used in the drawings into the brand colors."""
    for a, b in ((f"background:{ORANGE};color:#fff", f"background:{GRADIENT};color:#000"), (f"background:{ORANGE}", f"background:{GRADIENT}"), (ORANGE, "#ff7300"), (INK, "#000"),
                 ("#fff1e2", "#f2f2f2"), ("#fff1e4", "#f2f2f2"), ("#e2cfbd", "#d0d0d0"), ("#eddccc", "#dedede"), ("#fde8e6", "#f2f2f2"), ("#fdeceb", "#f2f2f2"), ("#b84600", "#000"), ("#b42318", "#000"), ("#d92d20", "#000"), ("#5b5047", "#4a4a4a"), ("rgba(60,30,0", "rgba(0,0,0")):
        h = h.replace(a, b)
    return h


def warp(w, h, corners):
    """CSS matrix3d that maps a w x h box onto four corners."""
    m = []
    for (x, y), (u, v) in zip([(0, 0), (w, 0), (w, h), (0, h)], corners):
        m += [[x, y, 1, 0, 0, 0, -u * x, -u * y, u], [0, 0, 0, x, y, 1, -v * x, -v * y, v]]
    for i in range(8):
        k = max(range(i, 8), key=lambda r: abs(m[r][i]))
        m[i], m[k] = m[k], m[i]
        m[i] = [c / m[i][i] for c in m[i]]
        for r in range(8):
            if r != i:
                m[r] = [c - m[r][i] * d for c, d in zip(m[r], m[i])]
    a, b, c, d, e, f, g, j = (r[8] for r in m)
    return "matrix3d(" + ",".join(f"{n:.10f}" for n in (a, d, 0, g, b, e, 0, j, 0, 0, 1, 0, c, f, 0, 1)) + ")"


def page(a, root):
    c = dict(COVERS[a["slug"]]); c.setdefault("photo", a["slug"])
    img = lambda n: "file://" + os.path.join(root, "tools", "cover-photos", n + ".jpg")
    screen = ""
    if "screen" in c:
        w, h, inner = c["screen"](img)
        # the clear 12px margin around the screen lets the browser smooth its slanted edges
        screen = (f'<div style="position:absolute;left:0;top:0;transform-origin:0 0;transform:{warp(w, h, c["at"])};{"mix-blend-mode:multiply" if c.get("blend") else ""}">'
                  f'<div style="position:absolute;left:-12px;top:-12px;padding:12px;will-change:transform"><div style="width:{w}px;height:{h}px;background:#fff;overflow:hidden">{inner}</div></div></div>')
    return brand_page(c, img, in_brand(screen))


def brand_page(c, img, screen):
    stops = '<stop stop-color="#ffca00"/><stop offset=".25" stop-color="#ffaa01"/><stop offset=".58" stop-color="#ff7300"/><stop offset="1" stop-color="#ff3f00"/>'
    return f"""<!doctype html><meta charset="utf-8"><style>*{{margin:0;box-sizing:border-box}}
body{{width:1200px;height:630px;position:relative;overflow:hidden;background:#000;color:#000;font-family:'Inter',Arial,sans-serif;letter-spacing:-.03em;--line:url(#g)}}
.row{{display:flex;align-items:center}}
h1{{position:absolute;left:52px;top:0;height:528px;display:flex;align-items:center;font-size:{c["size"]}px;line-height:1.18;font-weight:800;letter-spacing:-.045em;white-space:nowrap;color:#fff}}
.u{{position:relative;z-index:0;display:inline-block}} .u svg{{position:absolute;left:0;bottom:-9px;width:100%;z-index:-1}}
.pill{{display:inline-block;background:{GRADIENT};color:#000;padding:0 .16em .05em;border-radius:.16em}}
.foot{{position:absolute;left:52px;bottom:34px;gap:24px;color:#fff;font-size:27px;font-weight:600;letter-spacing:-.02em}}
</style><body><div style="position:absolute;left:{c.get("dx", 0)}px;top:0;width:1200px;height:630px"><img src="{img(c["photo"])}" style="position:absolute;right:0;top:0">{screen}</div>
<svg width="1200" height="630" style="position:absolute;inset:0"><defs><linearGradient id="g">{stops}</linearGradient><linearGradient id="b" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient></defs>
<path d="M0 0H738C698 120 610 190 604 330C600 440 638 540 598 630H0z" fill="url(#b)"/><path d="M0 0H692C652 120 568 190 562 330C558 440 596 540 556 630H0z"/></svg>
<h1><span>{headline(c["h"])}</span></h1>
<div class="foot row"><img src="{img("_brand-logo")}" style="height:64px"><i style="width:2px;height:44px;background:#fff;opacity:.35"></i>mosesmastery.com</div></body>"""


def render(articles, root):
    from playwright.sync_api import sync_playwright
    out = os.path.join(root, "asset", "blog")
    os.makedirs(out, exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        for a in articles:
            if a["slug"] not in COVERS:
                print("no cover set up in tools/covers.py for", a["slug"])
                continue
            open("/tmp/_cover.html", "w", encoding="utf8").write(page(a, root))
            pg.goto("file:///tmp/_cover.html")
            pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(out, a["slug"] + ".jpg"), type="jpeg", quality=88)
        b.close()
