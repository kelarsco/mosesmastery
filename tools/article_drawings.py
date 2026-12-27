"""Drawings for the pictures inside blog articles, one function per picture. article_images.py places and renders them.
Every picture is 1200 px wide and is shown at about 352 px on a phone, so text stays at 42 px or more."""
from covers import BOX, CHAT, INK, LENS as LENS_ICON, LINES, MAIL, ORANGE, SPARK, TAG, badge, bar, tick, warp

CREAM, GREEN, RED, LINE = "#fff1e2", "#1a7f45", "#b42318", "#d9a679"
STYLE = """
.row{display:flex;align-items:center}
.in{position:absolute;inset:0;padding:48px;display:flex;flex-direction:column;gap:34px}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.card{background:#fff;border-radius:34px;box-shadow:0 12px 30px rgba(60,30,0,.13);overflow:hidden}
.t{font-size:62px;font-weight:800;line-height:1.08}
b{font-weight:800}
"""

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


# ---------- shared pieces ----------
PHONES = {"phone-in-hand": (414, 882, [(673, 39), (1046, 39), (1050, 844), (677, 844)]),
          "phone-tap": (414, 860, [(690, 49), (1078, 47), (1079, 856), (692, 853)]),
          "phone-garden": (400, 880, [(740, 47), (1096, 43), (1108, 850), (740, 853)])}


def cross(w=62, c=RED):
    return (f'<svg width="{w}" height="{w}" viewBox="0 0 48 48" style="flex:none"><circle cx="24" cy="24" r="24" fill="{c}"/>'
            '<path d="M15 15l18 18M33 15L15 33" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>')


def arrow(way="down", c=INK, s=56):
    turn = {"down": 0, "right": -90, "left": 90, "up": 180}[way]
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 48 48" style="flex:none;transform:rotate({turn}deg)" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M24 5v36M9 27l15 15 15-15"/></svg>')


def cream(inner, style=""):
    return f'<div class="in" style="background:{CREAM};{style}">{inner}</div>'


def scene(img, name, inner, pos="50% 50%", shade="", style="", left=0):
    """Content on top of a photo. shade is a CSS background that keeps text readable. left moves the photo to the right."""
    return (f'<div style="position:absolute;inset:0;background:{CREAM}"></div><img class="bg" src="{img(name)}" style="left:{left}px;width:{1200 - left}px;object-position:{pos}"><div style="position:absolute;inset:0;background:{shade or "none"}"></div>'
            f'<div class="in" style="{style}">{inner}</div>')


def pill(t, bg=INK, c="#fff", s=46, style=""):
    return f'<div style="background:{bg};color:{c};border-radius:28px;padding:20px 30px 23px;font-size:{s}px;font-weight:800;line-height:1.1;text-align:center;{style}">{t}</div>'


def points(items, icon="tick", s=46, gap=28, c=ORANGE):
    """A plain list. icon: tick, cross or num."""
    mark = {"tick": lambda i: f'<span style="flex:none;display:flex">{tick(s + 10, c)}</span>', "cross": lambda i: cross(s + 10), "num": lambda i: num(i, s + 22)}[icon]
    return f'<div style="display:grid;gap:{gap}px">' + "".join(
        f'<div class="row" style="gap:22px;font-size:{s}px;font-weight:700;line-height:1.12">{mark(i)}<span>{t}</span></div>' for i, t in enumerate(items, 1)) + "</div>"


def panel(head, body, color=ORANGE, style=""):
    """A white card with a colored heading."""
    return (f'<div class="card" style="flex:1;min-width:0;{style}"><div style="background:{color};color:#fff;font-size:52px;font-weight:800;line-height:1.08;padding:24px 34px 28px">{head}</div>'
            f'<div style="padding:36px 34px 40px">{body}</div></div>')


def side(*cards, gap=36):
    return f'<div style="display:flex;gap:{gap}px;flex:1;min-height:0">{"".join(cards)}</div>'


def verdict(good, text):
    c = GREEN if good else RED
    return f'<div class="row" style="gap:18px;font-size:50px;font-weight:800;color:{c}">{tick(60, c) if good else cross(60)}{text}</div>'


def photo(img, name, h, pos="50% 50%", w="100%", style=""):
    return f'<img src="{img(name)}" style="display:block;width:{w};height:{h}px;object-fit:cover;object-position:{pos};{style}">'


def tile(img, name, label, note="", h=330, pos="50% 50%"):
    note = f'<div style="font-size:42px;line-height:1.15;color:#5b5047;font-weight:600;margin-top:8px">{note}</div>' if note else ""
    return f'<div class="card" style="flex:1;min-width:0">{photo(img, name, h, pos)}<div style="padding:22px 26px 28px"><div style="font-size:48px;font-weight:800;line-height:1.08">{label}</div>{note}</div></div>'


def step(n, t, note=""):
    note = f'<span style="display:block;font-size:42px;font-weight:600;color:#5b5047;margin-top:4px">{note}</span>' if note else ""
    return f'<div class="card row" style="gap:28px;padding:24px 32px;font-size:50px;font-weight:800;line-height:1.1">{num(n, 80)}<span>{t}{note}</span></div>'


def decision(question, left, right):
    """A question with two answers. left and right: (when, what to do)."""
    col = lambda when, do, c: (f'<div style="flex:1;display:flex;flex-direction:column;align-items:center;gap:14px">{arrow("down", INK, 60)}<div class="card" style="width:100%;flex:1;text-align:center;display:flex;flex-direction:column"><div style="flex:1;display:grid;place-items:center;font-size:46px;font-weight:700;line-height:1.14;padding:30px 26px">{when}</div>'
                               f'<div style="background:{c};color:#fff;min-height:168px;display:grid;place-items:center;font-size:52px;font-weight:800;line-height:1.08;padding:20px 24px 24px">{do}</div></div></div>')
    return pill(question, "#fff", INK, 58, "box-shadow:0 12px 30px rgba(60,30,0,.13);padding:32px 40px 36px") + f'<div style="display:flex;gap:36px">{col(*left, ORANGE)}{col(*right, INK)}</div>'


def on_phone(img, name, ui, legend, dark=False):
    w, h, corners = PHONES[name]
    leg = "".join(f'<div class="row" style="gap:24px;font-size:48px;font-weight:800;line-height:1.08">{num(n, 80)}<span>{t}</span></div>' for n, t in enumerate(legend, 1))
    return (f'<img class="bg" src="{img(name)}"><div style="position:absolute;left:0;top:0;transform-origin:0 0;mix-blend-mode:multiply;transform:{warp(w, h, corners)}"><div style="width:{w}px;height:{h}px;background:#fff;overflow:hidden">{ui}</div></div>'
            f'<div style="position:absolute;left:52px;top:0;width:520px;height:900px;display:grid;align-content:center;gap:58px;color:{"#fff" if dark else INK}">{leg}</div>')


def chat(items, s=36):
    out = ""
    for t, mine in items:
        look = f"margin-left:auto;background:{ORANGE};color:#fff;border-bottom-right-radius:8px" if mine else "background:#eceef0;border-bottom-left-radius:8px"
        out += f'<div style="max-width:88%;width:fit-content;font-size:{s}px;line-height:1.16;font-weight:700;padding:18px 22px;border-radius:28px;{look}">{t}</div>'
    return f'<div style="display:grid;gap:20px">{out}</div>'


def wire(blocks, w=300, h=420, hot=()):
    """A small page sketch. blocks: (height, color) from top to bottom."""
    body = "".join(f'<i style="display:block;height:{bh}px;border-radius:12px;background:{ORANGE if i in hot else c}"></i>' for i, (bh, c) in enumerate(blocks))
    return f'<div style="width:{w}px;height:{h}px;margin:0 auto;border:5px solid #d8cfc6;border-radius:26px;background:#fff;padding:18px;display:flex;flex-direction:column;gap:14px;overflow:hidden">{body}</div>'


G1, G2 = "#e3e0dc", "#eeebe7"


# ---------- conversion checklist ----------
def d_funnel(img):
    rows = [("Visits", 1104, "#ffb27a", INK), ("Product views", 940, "#ff9a4d", INK), ("Add to cart", 776, ORANGE, "#fff"), ("Checkout", 612, "#c94f00", "#fff"), ("Order", 448, INK, "#fff")]
    return cream('<div class="t" style="text-align:center">Where do shoppers leave?</div><div style="display:grid;gap:16px;justify-items:center">' + "".join(
        f'<div style="width:{w}px;height:126px;background:{c};color:{f};display:grid;place-items:center;font-size:56px;font-weight:800;border-radius:26px">{t}</div>' for t, w, c, f in rows) + "</div>")


def d_cro_product(img):
    ui = (f'<div style="padding:50px 20px 0"><div style="position:relative">{photo(img, "tote-studio", 330, "35% 50%", style="border-radius:24px")}<div style="position:absolute;left:12px;top:12px">{num(1, 66)}</div></div>'
          f'<div class="row" style="gap:14px;margin-top:22px;font-size:40px;font-weight:800">{num(2, 66)}<span>Canvas tote<br>$40</span></div>'
          f'<div class="row" style="gap:14px;margin-top:22px">{num(3, 66)}<i style="width:62px;height:62px;border-radius:50%;background:#c98b4b;border:6px solid {INK}"></i><i style="width:62px;height:62px;border-radius:50%;background:#e9e1d3"></i><i style="width:62px;height:62px;border-radius:50%;background:#39332e"></i></div>'
          f'<div class="row" style="gap:14px;margin-top:24px;background:{INK};border-radius:22px;padding:14px;font-size:40px;font-weight:800;color:#fff">{num(4, 66)}Add to cart</div></div>')
    return on_phone(img, "phone-in-hand", ui, ("Photo of the<br>product in use", "Name and<br>clear price", "Easy options", "Button within<br>thumb reach"))


def d_photos(img):
    t = lambda n, l, pos: tile(img, n, l, h=390, pos=pos)
    return cream(side(t("tote-front", "Whole product", "50% 60%"), t("tote-detail", "Close detail", "50% 80%")) + side(t("tote-scale", "Size on a person", "50% 38%"), t("tote-person", "In real use", "50% 20%")), "gap:32px")


def d_delivery(img):
    li = lambda a, b: f'<div class="row" style="justify-content:space-between;font-size:48px;font-weight:700;padding:22px 0;border-top:4px solid #eee8e1"><span>{a}</span><b>{b}</b></div>'
    return scene(img, "shopper", f'<div class="card" style="width:680px;padding:40px 44px"><div style="font-size:60px;font-weight:800;margin-bottom:24px">Your cart</div>{li("Canvas tote", "$40")}{li("Delivery", "$5")}{li("Arrives", "3 to 5 days")}{li("Returns", "30 days")}'
                 f'{li("Total", "$45")}{pill("Checkout", ORANGE, s=54, style="margin-top:16px")}</div>', style="justify-content:center", left=620)


# ---------- AI automation ----------
def d_automate(img):
    return cream('<div class="t">Who should do the task?</div>' + side(
        panel("Automate it", points(["Happens often", "Same steps each time", "Low risk if wrong", "Easy to check"])),
        panel("Keep a person", points(["Special refunds", "Legal wording", "Upset customers", "Final approval"], c=INK), INK)))


def d_support_flow(img):
    return scene(img, "support-person", f'<div style="width:640px;display:grid;gap:14px;justify-items:center">'
                 + pill("Customer asks a question", "#fff", INK, 48, "width:100%;box-shadow:0 10px 26px rgba(0,0,0,.18)") + arrow() + pill("AI answers from your own policy pages", ORANGE, s=48, style="width:100%") + arrow()
                 + pill("Not sure? It hands over to a person", INK, s=48, style="width:100%") + "</div>", "55% 50%", style="justify-content:center", left=400)


def d_order_tags(img):
    tag = lambda t, c, x, y: f'<div class="row" style="position:absolute;left:{x}px;top:{y}px;gap:16px;background:{c};color:#fff;border-radius:22px;padding:16px 28px 18px 20px;font-size:50px;font-weight:800;box-shadow:0 12px 28px rgba(0,0,0,.3)"><i style="width:26px;height:26px;border-radius:50%;background:#fff"></i>{t}</div>'
    return f'<img class="bg" src="{img("parcels")}" style="object-position:50% 45%">' + tag("First order", ORANGE, 90, 90) + tag("Preorder", INK, 760, 215) + tag("High value", GREEN, 330, 470) + tag("Check address", RED, 520, 690)


def d_stock(img):
    return scene(img, "stock-shelves", '<div style="display:grid;gap:22px">' + step(1, "Stock runs low", "Your store notices first") + step(2, "You get an alert", "By email or team chat") + step(3, "It joins the reorder list", "Nobody copies it by hand") + "</div>", "50% 50%", "rgba(20,10,4,.25)", "justify-content:center;padding:48px 110px")


# ---------- Meta ads ----------
def d_events(img):
    ev = lambda t: f'<div class="card row" style="gap:26px;padding:26px 34px;font-size:54px;font-weight:800">{tick(66, GREEN)}{t}</div>'
    return scene(img, "phone-and-card", f'<div style="width:600px;display:grid;gap:24px"><div class="t" style="font-size:56px;width:420px">Is each one recorded once?</div>{ev("Product view")}{ev("Add to cart")}{ev("Checkout started")}{ev("Purchase")}</div>', "36% 50%", style="justify-content:center", left=480)


def d_campaigns(img):
    return cream(pill("Your ad budget", INK, s=58, style="align-self:center;padding:24px 60px 28px") + f'<div style="display:flex;justify-content:space-around;margin:-14px 0 -14px">{arrow()}{arrow()}</div>' + side(
        panel("Prospecting", '<div style="font-size:46px;font-weight:700;line-height:1.15;margin-bottom:28px">People who have not bought yet</div>' + points(["New shoppers", "New ad ideas"])),
        panel("Retargeting", '<div style="font-size:46px;font-weight:700;line-height:1.15;margin-bottom:28px">People who already know you</div>' + points(["Store visitors", "Left a cart", "Past customers"]), INK)))


def d_angles(img):
    t = lambda n, l, s, pos="50% 50%": tile(img, n, l, s, 330, pos)
    return cream(side(t("phone-and-card", "The problem", "What annoys them"), t("filming", "The demo", "Show it working")) + side(t("unboxing", "The unboxing", "What arrives"), t("tote-person", "In real life", "Who it is for", "50% 22%")), "gap:32px")


def d_ad_match(img, ad="The ad", page_="The page it opens", name="tote-studio", label="Canvas tote, $40"):
    c = lambda head, btn, bg: (f'<div style="flex:1;min-width:0"><div style="font-size:50px;font-weight:800;margin-bottom:20px;text-align:center">{head}</div><div class="card">{photo(img, name, 400, "35% 50%")}'
                               f'<div style="padding:26px 28px 30px"><div style="font-size:46px;font-weight:800;margin-bottom:22px;white-space:nowrap">{label}</div>{pill(btn, bg, s=48)}</div></div></div>')
    return cream(f'<div class="row" style="gap:24px;flex:1">{c(ad, "Shop now", INK)}{arrow("right", ORANGE, 90)}{c(page_, "Add to cart", ORANGE)}</div>')


# ---------- store audit ----------
def d_three_pages(img):
    w = lambda n, t, b, hot: f'<div style="flex:1;text-align:center">{wire(b, 320, 500, hot)}<div class="row" style="justify-content:center;gap:16px;margin-top:26px;font-size:46px;font-weight:800">{num(n, 66)}{t}</div></div>'
    return cream('<div class="t" style="text-align:center">Test these three pages on mobile</div>' + side(
        w(1, "Homepage", [(28, G1), (170, "#ffb27a"), (54, INK), (70, G2), (70, G2)], ()),
        w(2, "Collection", [(28, G1), (120, "#ffb27a"), (120, "#ffb27a"), (120, "#ffb27a")], ()),
        w(3, "Product", [(28, G1), (210, "#ffb27a"), (30, G1), (30, G2), (72, ORANGE)], ()), gap=20))


def d_test_order(img):
    return scene(img, "phone-and-card", '<div style="width:600px;display:grid;gap:30px"><div class="t">Place a test order on your phone</div>' + points(["Shipping cost is clear", "Discount code works", "Payment options show", "Confirmation email arrives"], s=48, gap=34) + "</div>", "42% 50%", style="justify-content:center", left=680)


def d_trust(img):
    b = lambda t, n: f'<div class="card" style="padding:30px 32px 34px"><div class="row" style="gap:20px;font-size:50px;font-weight:800">{tick(62, GREEN)}{t}</div><div style="font-size:42px;font-weight:600;color:#5b5047;line-height:1.18;margin-top:14px">{n}</div></div>'
    return cream('<div class="t" style="text-align:center">Can shoppers find these fast?</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">'
                 + b("Contact", "Email, phone or chat") + b("About page", "Who is behind the store") + b("Policies", "Shipping and returns in plain words") + b("Real reviews", "From real customers only") + "</div>")


def d_priority(img):
    q = lambda t, ex, bg, c: f'<div style="background:{bg};color:{c};border-radius:30px;padding:30px 32px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-size:54px;font-weight:800;line-height:1.05">{t}</div><div style="font-size:44px;font-weight:600;line-height:1.16">{ex}</div></div>'
    lab = lambda t: f'<div style="font-size:46px;font-weight:800;text-align:center">{t}</div>'
    return cream(f'<div style="display:grid;grid-template-columns:70px 1fr 1fr;grid-template-rows:60px 340px 340px;gap:22px"><i></i>{lab("Easy to do")}{lab("Hard to do")}'
                 f'<div style="writing-mode:vertical-rl;transform:rotate(180deg)">{lab("Big impact")}</div>{q("Do first", "Fix a broken checkout step", ORANGE, "#fff")}{q("Plan next", "Rebuild the product page", INK, "#fff")}'
                 f'<div style="writing-mode:vertical-rl;transform:rotate(180deg)">{lab("Small impact")}</div>{q("When free", "Tidy the menu labels", "#fff", INK)}{q("Skip for now", "Custom animations", "#eadccd", INK)}</div>')


# ---------- redesign or optimize ----------
def d_redesign_diff(img):
    old = [(28, G1), (150, G2), (34, G1), (34, G2), (62, G1)]
    new = [(28, INK), (180, "#ffb27a"), (62, ORANGE), (90, "#ffd9bd")]
    c = lambda t, n, a, b, hot: (f'<div class="card" style="padding:34px 36px"><div class="row" style="gap:30px"><div style="flex:1"><div style="font-size:58px;font-weight:800">{t}</div><div style="font-size:46px;font-weight:600;line-height:1.16;margin-top:14px;color:#5b5047">{n}</div></div>'
                                 f'<div>{wire(a, 220, 350)}</div>{arrow("right", ORANGE, 60)}<div>{wire(b, 220, 350, hot)}</div></div></div>')
    return cream(c("Optimize", "Fix the parts that hold sales back", old, old, (4,)) + c("Redesign", "Rebuild the structure and look", old, new, ()))


def d_redirect(img):
    u = lambda t, c: f'<div class="card row" style="gap:22px;padding:28px 32px;font-size:48px;font-weight:700;border-left:14px solid {c}">{t}</div>'
    return cream('<div class="t">Changed a page address?<br>Send the old one to the new one</div><div style="display:grid;gap:12px;justify-items:center">'
                 + f'<div style="width:100%">{u("yourstore.com/old&#8209;tote&#8209;bag", "#b9b0a6")}</div><div class="row" style="gap:20px;font-size:46px;font-weight:800;color:#b84600">{arrow("down", ORANGE)}Redirect</div><div style="width:100%">{u("yourstore.com/canvas&#8209;tote", ORANGE)}</div></div>'
                 + points(["Shoppers land on the right page", "Google can follow the move"], s=48), "justify-content:center;gap:44px")


def d_process(img):
    it = lambda n, t: f'<div class="card row" style="gap:20px;padding:20px 24px;font-size:50px;font-weight:800">{num(n, 74)}{t}</div>'
    left = "".join(it(i, t) for i, t in enumerate(("Audit", "Set goals", "Plan pages", "Design"), 1))
    right = "".join(it(i, t) for i, t in enumerate(("Build", "Test on phones", "Launch and watch"), 5))
    return scene(img, "small-team", f'<div style="display:grid;grid-template-columns:1fr 1.18fr;gap:24px"><div style="display:grid;gap:20px;align-content:start">{left}</div><div style="display:grid;gap:20px;align-content:start">{right}</div></div>', "50% 30%", "linear-gradient(rgba(20,10,4,0) 30%,rgba(20,10,4,.45))", "justify-content:flex-end")


def d_redesign_decide(img):
    return cream(decision("What did the audit find?", ("A few clear problems you can fix", "Optimize first"), ("Deep problems in the theme or structure", "Plan a redesign")), "justify-content:center;gap:20px")


# ---------- Merchant Center ----------
def d_mismatch(img):
    c = lambda head, price, col: f'<div class="card" style="flex:1"><div style="font-size:44px;font-weight:800;padding:22px 28px">{head}</div>{photo(img, "wallet", 250)}<div class="row" style="justify-content:space-between;padding:22px 28px 26px;font-size:46px;font-weight:700">Wallet<b style="font-size:60px;color:{col}">{price}</b></div></div>'
    return cream(verdict(False, "Prices do not match") + f'<div style="display:flex;gap:32px">{c("Google feed", "$40", RED)}{c("Store page", "$45", RED)}</div>' + verdict(True, "Prices match") + f'<div style="display:flex;gap:32px">{c("Google feed", "$45", GREEN)}{c("Store page", "$45", GREEN)}</div>', "gap:26px")


def d_website_info(img):
    r = lambda t, n: f'<div class="row" style="gap:24px;padding:24px 0;border-top:4px solid #eee8e1"><span style="flex:none;display:flex">{tick(64, GREEN)}</span><div style="font-size:50px;font-weight:800;line-height:1.1">{t}<span style="display:block;font-size:42px;font-weight:600;color:#5b5047;margin-top:4px">{n}</span></div></div>'
    return cream(f'<div class="card" style="padding:38px 44px 22px"><div class="t" style="margin-bottom:26px">Your website should show</div>{r("Contact details", "Real email, phone and address")}{r("Return and refund policy", "Clear rules in plain words")}{r("Shipping information", "Costs, times and regions")}{r("The same price everywhere", "Page, checkout and product feed")}</div>', "justify-content:center")


def d_review_order(img):
    return cream('<div style="display:grid;gap:24px">' + step(1, "Read the exact reason", "It is in your Merchant Center account") + step(2, "Fix your website", "This is what Google checks") + step(3, "Fix the product feed", "Make both sides match") + step(4, "Request one review", "Say briefly what you changed") + "</div>", "justify-content:center")


def on_clipboard(img, title, items, icon="tick", s=46):
    """A checklist on the clipboard photo, cropped so the sheet fills the picture."""
    return (f'<div style="position:absolute;inset:0;background:#f4f3f3"></div><img src="{img("clipboard")}" style="position:absolute;width:2600px;left:-698px;top:-186px">'
            f'<div style="position:absolute;left:274px;top:310px;width:660px"><div style="font-size:60px;font-weight:800;line-height:1.06;margin-bottom:44px">{title}</div>{points(items, icon, s, 34)}</div>')


def d_weekly(img):
    return on_clipboard(img, "Weekly check", ["Look at Diagnostics", "Compare sale prices", "Check stock status", "Read each policy page", "Test the checkout"], s=50)


# ---------- Etsy ----------
def d_etsy_search(img):
    s = "".join(f'<div class="row" style="gap:24px;padding:21px 34px;font-size:48px;font-weight:600;border-top:4px solid #f0ebe5">{LENS}<span>leather wallet <b>{t}</b></span></div>' for t in ("for men", "personalized", "with initials", "slim"))
    return (f'<div style="position:absolute;inset:0;background:#e9eaec"></div><img src="{img("wallet")}" style="position:absolute;left:0;bottom:0;width:1200px;height:900px;object-fit:cover">'
            f'<div class="in" style="padding:48px 90px"><div class="card"><div class="row" style="gap:24px;padding:28px 34px;font-size:54px;font-weight:800">{LENS}leather wallet<i style="width:5px;height:60px;background:{ORANGE}"></i></div>{s}</div></div>')


def d_etsy_title(img):
    p = lambda t, n, c: f'<div class="card" style="border-left:16px solid {c};padding:26px 32px 28px"><div style="font-size:54px;font-weight:800;line-height:1.1">{t}</div><div style="font-size:44px;font-weight:600;color:#5b5047;margin-top:8px">{n}</div></div>'
    return cream(photo(img, "wallet-flat", 300, "50% 45%", style="border-radius:34px") + p("Personalized Leather Wallet for Men", "First: what it is and who it is for", ORANGE) + p("Engraved Gift for Him", "Then: the occasion", INK) + p("Minimalist Card Holder", "Last: the style", "#b9764a"), "gap:28px")


def d_etsy_tags(img):
    groups = [("What it is", ORANGE, "#fff", ["leather wallet men", "slim card holder", "mens bifold wallet", "brown leather bifold"]), ("Style", INK, "#fff", ["minimalist wallet", "custom initials", "engraved wallet"]),
              ("Occasion", "#ffb27a", INK, ["anniversary gift", "fathers day gift", "groomsmen gift"]), ("Who it is for", "#fff", INK, ["gift for him", "husband birthday", "gift for dad"])]
    return cream('<div class="t">13 different tags for one wallet</div>' + "".join(
        f'<div><div style="font-size:44px;font-weight:800;margin-bottom:14px">{g}</div><div style="display:flex;flex-wrap:wrap;gap:16px">' + "".join(f'<span style="background:{bg};color:{c};border-radius:99px;padding:14px 28px 17px;font-size:44px;font-weight:700">{t}</span>' for t in ts) + "</div></div>" for g, bg, c, ts in groups), "gap:30px")


def d_etsy_photo(img):
    c = lambda ok, t, im: f'<div style="flex:1"><div style="margin-bottom:24px">{verdict(ok, t)}</div><div class="card">{im}<div style="padding:26px 28px 32px;display:grid;gap:18px">{bar(400, 26)}{bar(250, 26)}</div></div></div>'
    far = f'<div style="height:520px;overflow:hidden">{photo(img, "card-holder", 520, "0 100%", style="filter:brightness(.42) blur(4px)")}</div>'
    return cream(f'<div style="display:flex;gap:36px">{c(False, "Dark, unclear", far)}{c(True, "Bright, clear", photo(img, "wallet", 520, "55% 60%"))}</div>', "justify-content:center")


# ---------- product page SEO ----------
def d_listing(img):
    lab = lambda n, t: f'<div class="row" style="gap:24px;font-size:48px;font-weight:700;line-height:1.12">{num(n, 76)}<span>{t}</span></div>'
    return cream(f'<div class="card" style="padding:38px 42px 42px"><div class="row" style="gap:18px;font-size:40px;color:#5b5f63;font-weight:600"><i style="width:52px;height:52px;border-radius:50%;background:{ORANGE}"></i>Your store</div>'
                 f'<div style="font-size:60px;line-height:1.14;font-weight:700;color:#1a3fb0;margin:18px 0 14px">Leather Card Holder for Men, Slim Front Pocket</div><div style="font-size:44px;line-height:1.28;color:#3c4043;letter-spacing:-.02em">Slim leather card holder for front pockets. See sizes, colors and delivery times.</div></div>'
                 + f'<div style="display:grid;gap:26px;padding:0 10px">{lab(1, "Start with what the product is")}{lab(2, "Add one detail that sets it apart")}{lab(3, "Aim for about 60 characters")}{lab(4, "Use the description as a short pitch")}</div>', "gap:44px;justify-content:center")


def d_file_names(img):
    r = lambda ok, f, a: f'<div class="card" style="padding:28px 34px 32px"><div class="row" style="gap:20px;font-size:47px;font-weight:800;color:{GREEN if ok else RED}"><span style="flex:none;display:flex">{tick(58, GREEN) if ok else cross(58)}</span>{f}</div><div style="font-size:45px;font-weight:600;line-height:1.16;margin-top:14px;color:{INK if ok else "#6b625a"}">{a}</div></div>'
    return cream(photo(img, "card-holder", 420, "50% 50%", style="border-radius:34px") + r(False, "IMG_4821.jpg", "Alt text: empty") + r(True, "brown&#8209;leather&#8209;card&#8209;holder.jpg", "Alt text: hand holding a brown leather card holder with white stitching"), "gap:28px")


def d_canonical(img):
    u = lambda t: f'<div class="card" style="padding:26px 30px;font-size:44px;font-weight:700;line-height:1.14">{t}</div>'
    return cream('<div class="t" style="text-align:center">Several addresses, one main page</div>' + f'<div style="display:grid;gap:18px">{u("/collections/<b>gifts</b>/products/card&#8209;holder")}{u("/collections/<b>wallets</b>/products/card&#8209;holder")}</div>'
                 + f'<div class="row" style="justify-content:center;gap:22px;font-size:46px;font-weight:800;color:#b84600">{arrow("down", ORANGE, 70)}Canonical tag points here</div>'
                 + f'<div class="card row" style="border:7px solid {ORANGE}">{photo(img, "card-holder", 250, w="360px")}<div style="padding:0 34px;font-size:50px;font-weight:800;line-height:1.14">/products/<br>card&#8209;holder</div></div>', "justify-content:center")


def d_stock_out(img):
    return cream(decision("Is the product coming back?", ("Yes, it will be back in stock", "Keep the page and say so"), ("No, it is gone for good", "Redirect to the closest match")), "justify-content:center;gap:20px")


# ---------- store design cost ----------
def d_cost_parts(img):
    c = lambda h, items, col: panel(h, points(items, s=48, gap=30, c=col), col, "flex:none")
    return cream(f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:36px;align-items:start">{c("Once", ["Store design", "Paid theme", "Photos and copy", "Store migration"], ORANGE)}{c("Ongoing", ["Shopify plan", "Apps", "Domain, yearly", "Payment fees", "Ads, if used"], INK)}</div>', "justify-content:center")


def d_who_builds(img):
    dots = lambda n, c: "".join(f'<i style="width:44px;height:44px;border-radius:50%;background:{c if i < n else "#e8dfd6"}"></i>' for i in range(4))
    def r(name, im, pos, m, t):
        line = lambda l, n, c: f'<div class="row" style="gap:14px;font-size:44px;font-weight:700"><span style="width:216px;white-space:nowrap">{l}</span>{dots(n, c)}</div>'
        return f'<div class="card row">{photo(img, im, 290, pos, "400px")}<div style="padding:0 36px;display:grid;gap:20px"><div style="font-size:52px;font-weight:800;line-height:1.05">{name}</div>{line("Money", m, ORANGE)}{line("Your time", t, INK)}</div></div>'
    return cream(r("Do it yourself", "solo", "60% 40%", 1, 4) + r("Freelancer or studio", "small-team", "0 40%", 2, 2) + r("Agency", "big-team", "50% 40%", 4, 1), "gap:28px")


def d_quote_check(img):
    return on_clipboard(img, "Is it in the quote?", ["Pages and products", "Number of revisions", "Who writes the copy", "Mobile and speed", "Help after launch"], s=50)


# ---------- SEO, GEO, AEO ----------
def d_three_places(img):
    def c(name, place, body, col):
        return (f'<div class="card" style="display:flex"><div style="width:330px;flex:none;background:{col};color:#fff;padding:30px 30px;display:flex;flex-direction:column;justify-content:center"><div style="font-size:84px;font-weight:800">{name}</div><div style="font-size:42px;font-weight:700;line-height:1.1;margin-top:6px">{place}</div></div>'
                f'<div style="padding:30px 34px;flex:1;display:grid;align-content:center;gap:16px;height:290px;font-size:46px;line-height:1.18;font-weight:600">{body}</div></div>')
    res = lambda t, hot: f'<div style="border-radius:16px;padding:10px 18px;font-size:44px;font-weight:{800 if hot else 600};color:{"#1a3fb0" if hot else "#8a8f94"};background:{"#eaf0ff" if hot else "none"}">{t}</div>'
    return cream(c("SEO", "Search results", res("Your store", True) + res("Another store", False) + res("Another store", False), ORANGE)
                 + c("GEO", "AI answers", '<span>For washable dog beds, look at <b style="background:#ffe1c9;border-radius:10px;padding:0 10px">Your store</b> and two others.</span>', INK)
                 + c("AEO", "Direct answers", '<b>How often should you wash a dog bed?</b><span>Your short answer is shown right here.</span>', "#a84a12"), "gap:30px;justify-content:center")


def d_answer_page(img):
    n = lambda k, t: f'<div class="row" style="gap:20px;font-size:46px;font-weight:800;line-height:1.1">{num(k, 74)}<span>{t}</span></div>'
    return cream(f'<div style="display:grid;grid-template-columns:1fr 390px;gap:40px;align-items:center;flex:1"><div class="card" style="padding:40px 38px 44px;display:grid;gap:30px"><div style="font-size:60px;font-weight:800;line-height:1.08">How do I wash a canvas tote?</div>'
                 f'<div style="background:{CREAM};border-left:12px solid {ORANGE};border-radius:16px;padding:22px 26px;font-size:46px;font-weight:700;line-height:1.2">Hand wash it in cold water and let it air dry.</div><div style="display:grid;gap:22px">{bar(600, 24)}{bar(560, 24)}{bar(420, 24)}</div>'
                 f'{photo(img, "tote-front", 230, "50% 12%", style="border-radius:22px")}</div><div style="display:grid;gap:110px">{n(1, "Question as the heading")}{n(2, "Short answer first")}{n(3, "Details after")}</div></div>')


def d_seo_order(img):
    s = [("Fix the basics", 1), ("Clear product pages", 2), ("Answer real questions", 3), ("Same details everywhere", 4), ("Collect real reviews", 5)]
    return cream("".join(f'<div class="row" style="gap:24px;margin-left:{(n - 1) * 62}px;background:{ORANGE if n == 1 else "#fff"};color:{"#fff" if n == 1 else INK};border-radius:28px;padding:24px 30px;font-size:52px;font-weight:800;box-shadow:0 10px 26px rgba(60,30,0,.12)">'
                         f'<span style="flex:none;width:78px;height:78px;border-radius:50%;background:{"#fff" if n == 1 else ORANGE};color:{ORANGE if n == 1 else "#fff"};display:grid;place-items:center;font-size:46px">{n}</span>{t}</div>' for t, n in reversed(s)), "gap:24px;justify-content:center")


# ---------- speed ----------
def d_image_size(img):
    return (f'<div style="position:absolute;inset:0;background:{CREAM}"></div><img src="{img("tote-studio")}" style="position:absolute;left:48px;top:48px;width:700px;height:804px;object-fit:cover;object-position:35% 50%;border-radius:34px">'
            f'<div style="position:absolute;left:76px;top:76px">{pill("Uploaded: 4000 px wide", RED, s=48)}</div>'
            f'<div style="position:absolute;left:800px;top:48px;width:352px"><div style="border:14px solid {INK};border-radius:52px;background:#fff;padding:22px;height:510px">{photo(img, "tote-studio", 280, "35% 50%", style="border-radius:20px")}<div style="display:grid;gap:18px;margin-top:26px">{bar(240, 22)}{bar(170, 22)}</div></div>'
            f'<div style="margin-top:26px">{pill("Shown: 400 px wide", GREEN, s=46)}</div><div style="font-size:44px;font-weight:700;line-height:1.14;text-align:center;margin-top:22px">Resize it before you upload</div></div>')


def d_apps(img):
    app = lambda t, on: f'<div class="card row" style="gap:18px;padding:20px 24px;font-size:45px;font-weight:700;{"" if on else "opacity:.62"}">{tick(56, GREEN) if on else cross(56)}{t}</div>'
    col = lambda h, a: f'<div style="flex:1;display:grid;gap:20px;align-content:start"><div style="font-size:54px;font-weight:800">{h}</div>{a}</div>'
    return cream(f'<div style="display:flex;gap:36px">{col("Before", "".join(app(t, False) for t in ("Popup app", "Second popup app", "Old review app", "Countdown app")) + app("Email app", True) + app("Review app", True))}'
                 f'<div style="flex:1;display:grid;gap:20px;align-content:start"><div style="font-size:54px;font-weight:800">After</div>{app("Email app", True)}{app("Review app", True)}<div style="background:{ORANGE};color:#fff;border-radius:34px;padding:34px 34px 38px;font-size:50px;font-weight:800;line-height:1.14">Fewer apps means fewer scripts on every page</div></div></div>', "justify-content:center")


def d_homepages(img):
    heavy = f'<div style="display:grid;gap:14px"><div style="display:flex;gap:10px">{"".join(photo(img, n, 170, w="33%", style="border-radius:12px") for n in ("tote-scale", "wallet", "tees-folded"))}</div>{pill("Autoplay video", "#6b625a", s=42)}{pill("Popup", "#6b625a", s=42)}{pill("Another slider", "#6b625a", s=42)}{pill("Animations", "#6b625a", s=42)}</div>'
    light = f'<div style="display:grid;gap:18px">{photo(img, "tote-studio", 330, "35% 50%", style="border-radius:18px")}<div style="font-size:48px;font-weight:800;line-height:1.08">Canvas totes that last</div>{pill("Shop totes", ORANGE, s=46)}</div>'
    c = lambda ok, t, b: f'<div style="flex:1;min-width:0"><div style="margin-bottom:22px">{verdict(ok, t)}</div><div class="card" style="padding:26px;min-height:640px">{b}</div></div>'
    return cream(f'<div style="display:flex;gap:36px">{c(False, "Heavy homepage", heavy)}{c(True, "Simple homepage", light)}</div>', "justify-content:center")


def d_load_order(img):
    r = lambda n, t, note, c: f'<div class="card row" style="gap:26px;padding:24px 30px;border-left:16px solid {c}">{num(n, 78)}<div style="font-size:52px;font-weight:800;line-height:1.08">{t}<span style="display:block;font-size:42px;font-weight:600;color:#5b5047;margin-top:4px">{note}</span></div></div>'
    return cream('<div class="t">What should load first?</div>' + r(1, "Main photo and headline", "What the shopper came for", ORANGE) + r(2, "Price and buy button", "So they can act", ORANGE) + r(3, "Photos further down", "Only when they scroll", "#d8cfc6") + r(4, "Chat, popups and extras", "After the page is ready", "#d8cfc6"), "justify-content:center;gap:28px")


# ---------- chatbot ----------
def d_bot_or_person(img):
    face = f'<div style="height:300px;background:#ffe1c9;display:grid;place-items:center">{badge(CHAT, 190)}</div>'
    c = lambda top, h, items, col: f'<div class="card" style="flex:1">{top}<div style="padding:28px 32px 38px"><div style="font-size:56px;font-weight:800;margin-bottom:28px">{h}</div>{points(items, s=46, gap=26, c=col)}</div></div>'
    return cream(side(c(face, "Chatbot", ["Delivery times", "Returns policy", "Product details", "After hours"], ORANGE), c(photo(img, "support-man", 300, "50% 30%"), "Person", ["Refund decisions", "Upset customers", "Lost orders", "Safety questions"], INK)))


def d_bot_setup(img):
    ui = (f'<div style="padding:58px 18px 0"><div class="row" style="gap:12px;font-size:32px;font-weight:800;margin-bottom:20px">{badge(CHAT, 60)}Store assistant (AI)</div>'
          + chat([("How long is delivery?", True), ("3 to 5 days. Here is our shipping page.", False), ("My parcel arrived damaged", True), ("Sorry about that. I will pass you to a person now.", False)], 34) + "</div>")
    return on_phone(img, "phone-tap", ui, ("Says it is an AI", "Answers from<br>your own pages", "Passes hard<br>cases to a person"))


def d_bot_worth(img):
    return cream(decision("What messages do you get?", ("The same questions every day", "A chatbot can save time"), ("A few messages each week", "Use a clear FAQ page")), "justify-content:center;gap:20px")


# ---------- agency or freelancer ----------
def d_providers(img):
    r = lambda im, pos, h, a, b: f'<div class="card row">{photo(img, im, 300, pos, "440px")}<div style="padding:0 34px;flex:1"><div style="font-size:56px;font-weight:800;margin-bottom:14px">{h}</div><div style="font-size:45px;font-weight:700;line-height:1.16">{a}</div><div style="font-size:42px;font-weight:600;line-height:1.16;color:#5b5047;margin-top:10px">{b}</div></div></div>'
    return cream(r("solo", "60% 40%", "Freelancer", "Clear, defined jobs", "One person does the work") + r("small-team", "0 40%", "Small studio", "Design and some marketing", "You talk to the lead") + r("big-team", "50% 40%", "Agency", "Large, complex projects", "Specialists in each role"), "gap:28px")


def d_ask_first(img):
    return on_clipboard(img, "Ask before hiring", ["Who does the work?", "Can I see live stores?", "What is included?", "When do I pay?", "Who owns the files?"], "num", 48)


def d_access(img):
    c = lambda ok, h, items: f'<div class="card" style="padding:36px 42px 42px">{verdict(ok, h)}<div style="height:26px"></div>{points(items, "tick" if ok else "cross", 48, 24, GREEN)}</div>'
    return cream(c(False, "Sharing your main password", ["They can see and change everything", "Hard to take back later"]) + c(True, "Inviting a collaborator", ["Only the permissions they need", "You can remove access any time"]), "justify-content:center")


# ---------- CRO audit cost ----------
def d_audit_price(img):
    t = lambda ic, h, n: f'<div class="card" style="padding:32px 32px 36px">{badge(ic, 100)}<div style="font-size:52px;font-weight:800;margin:20px 0 8px">{h}</div><div style="font-size:44px;font-weight:600;line-height:1.16;color:#5b5047">{n}</div></div>'
    return cream('<div class="t" style="text-align:center">What changes the audit price</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:30px">' + t(BOX, "Store size", "Products, templates and apps") + t(LENS_ICON, "Depth", "Main pages or full funnel")
                 + t(LINES, "Your data", "With or without analytics") + t(SPARK, "What comes after", "A report, or the fixes too") + "</div>")


def d_audit_report(img):
    r = lambda n, page_, p, f: f'<div style="border-top:5px solid #eee8e1;padding:26px 0;display:flex;gap:26px">{num(n, 78)}<div><div style="font-size:50px;font-weight:800">{page_}</div><div style="font-size:43px;font-weight:600;color:{RED};margin-top:6px;line-height:1.16">{p}</div><div style="font-size:43px;font-weight:700;color:{GREEN};margin-top:6px;line-height:1.16">{f}</div></div></div>'
    return (f'<img class="bg" src="{img("paper")}" style="filter:brightness(.97)"><div style="position:absolute;left:62px;right:62px;top:56px;bottom:0;background:#fff;border-radius:12px 12px 0 0;box-shadow:0 18px 50px rgba(0,0,0,.22);padding:44px 48px"><div class="t" style="margin-bottom:28px">Audit report: fix in this order</div>'
            + r(1, "Checkout", "Problem: delivery cost appears late", "Fix: show it on the product page") + r(2, "Product page", "Problem: buy button is hard to reach", "Fix: keep it visible on phones") + r(3, "Homepage", "Problem: main image is too heavy", "Fix: resize and compress it") + "</div>")


def d_audit_ready(img):
    return cream(decision("How much traffic do you get?", ("Not much yet", "Fix the obvious problems first"), ("Enough to compare two versions", "Audit, then test changes")), "justify-content:center;gap:20px")


# ---------- abandoned cart emails ----------
def d_three_emails(img):
    e = lambda n, when, h, t: f'<div class="row" style="gap:28px"><div style="width:250px;flex:none;text-align:right;font-size:46px;font-weight:800;line-height:1.08">{when}</div>{num(n, 84)}<div class="card" style="flex:1;padding:30px 34px"><div class="row" style="gap:20px;font-size:52px;font-weight:800">{badge(MAIL, 70)}{h}</div><div style="font-size:43px;font-weight:600;line-height:1.18;color:#5b5047;margin-top:14px">{t}</div></div></div>'
    return cream('<div style="position:absolute;left:366px;top:130px;bottom:130px;width:8px;background:#e8c9ac"></div><div style="position:relative;display:grid;gap:36px">' + e(1, "After<br>1 hour", "Reminder", "Show the product and a button back to the cart") + e(2, "After<br>1 day", "Answers", "Delivery, returns and other common doubts") + e(3, "After 2 to 3 days", "Last nudge", "The cart is still saved. Any offer goes here") + "</div>", "justify-content:center")


def d_email_parts(img):
    ui = (f'<div style="padding:52px 20px 0"><div class="row" style="gap:12px;font-size:33px;font-weight:800;line-height:1.1;margin-bottom:18px">{num(1, 60)}<span>You left something in your cart</span></div><div style="position:relative">{photo(img, "tote-studio", 340, "35% 50%", style="border-radius:22px")}<div style="position:absolute;left:12px;top:12px">{num(2, 60)}</div></div>'
          f'<div style="font-size:36px;font-weight:800;margin:18px 0">Canvas tote, $40</div><div class="row" style="gap:12px;background:{INK};color:#fff;border-radius:20px;padding:14px;font-size:30px;font-weight:800;white-space:nowrap">{num(3, 60)}Return to my cart</div>'
          f'<div class="row" style="gap:12px;margin-top:20px;font-size:32px;font-weight:700;line-height:1.1">{num(4, 60)}<span>Questions? Just reply</span></div></div>')
    return on_phone(img, "phone-garden", ui, ("Subject says<br>what it is", "Photo, name<br>and price", "One main<br>button", "A real reply<br>address"), True)


def d_email_honest(img):
    m = lambda s, t: f'<div class="card row" style="gap:26px;padding:28px 32px"><i style="flex:none;width:84px;height:84px;border-radius:50%;background:{ORANGE}"></i><div style="font-size:48px;font-weight:800;line-height:1.12">{s}<span style="display:block;font-size:42px;font-weight:600;color:#5b5047;margin-top:6px">{t}</span></div></div>'
    return cream(verdict(False, "Fake pressure") + m("LAST CHANCE! Only 2 left!!!", "When it is not true, you lose trust") + m("50% off, today only", "Teaches people to leave their cart") + '<div style="height:6px"></div>' + verdict(True, "Plain and helpful") + m("You left something in your cart", "Clear and honest") + m("Questions about delivery?", "Answers a real doubt"), "gap:24px;justify-content:center")


# ---------- clothing SEO ----------
def d_collection_name(img):
    c = lambda ok, v, t, n: f'<div class="card row">{photo(img, "tees-folded", 330, "50% 60%", "400px", "" if ok else "filter:grayscale(1) opacity(.6)")}<div style="padding:0 36px;flex:1">{verdict(ok, v)}<div style="font-size:60px;font-weight:800;line-height:1.08;margin:18px 0 10px">{t}</div><div style="font-size:43px;font-weight:600;color:#5b5047;line-height:1.16">{n}</div></div></div>'
    return cream(c(False, "Hard to find", "The Drift Edit", "Nobody types this into Google") + c(True, "Easy to find", "Plain Cotton Tees", "Says what is on the page"), "justify-content:center")


def d_tee_photos(img):
    t = lambda n, l, a, pos: tile(img, n, l, a, 330, pos)
    return cream(side(t("tee-front", "Front", "Black cotton tee on a white hanger", "50% 60%"), t("tee-collar", "Close up", "Ribbed collar of a black cotton tee", "50% 80%"))
                 + side(t("tee-model", "On a model", "Man wearing a black oversized tee", "50% 30%"), t("tees-folded", "Colors", "Folded tees from dark red to white", "50% 60%")), "gap:32px")


def d_variants(img):
    dot = lambda c, on=False: f'<i style="width:88px;height:88px;border-radius:50%;background:{c};border:4px solid #d8cfc6;{"outline:7px solid " + ORANGE + ";outline-offset:6px" if on else ""}"></i>'
    mini = lambda c: f'<div class="card" style="flex:1;padding:22px"><i style="display:block;height:120px;border-radius:16px;background:{c}"></i><div style="display:grid;gap:14px;margin-top:20px">{bar(190, 20)}{bar(130, 20)}</div></div>'
    return cream(verdict(False, "A separate page for every color") + f'<div style="display:flex;gap:24px">{mini("#17110c")}{mini("#7c1f22")}{mini("#a85a45")}{mini("#ead6cd")}</div>' + '<div style="height:4px"></div>' + verdict(True, "One strong page with color options")
                 + f'<div class="card row">{photo(img, "tee-model", 420, "50% 35%", "440px")}<div style="padding:0 40px"><div style="font-size:56px;font-weight:800;margin-bottom:34px">Oversized tee</div><div class="row" style="gap:26px">{dot("#17110c", True)}{dot("#7c1f22")}{dot("#a85a45")}{dot("#ead6cd")}</div><div style="font-size:46px;font-weight:700;margin-top:40px;letter-spacing:.02em">S&ensp;M&ensp;L&ensp;XL</div></div></div>', "gap:28px;justify-content:center")


def d_links(img):
    box = lambda x, y, w, h, im, pos, t, n: f'<div class="card" style="position:absolute;left:{x}px;top:{y}px;width:{w}px">{photo(img, im, h, pos)}<div style="padding:18px 24px 26px;text-align:center"><div style="font-size:50px;font-weight:800">{t}</div><div style="font-size:42px;font-weight:600;color:#5b5047">{n}</div></div></div>'
    return (f'<div style="position:absolute;inset:0;background:{CREAM}"></div><svg width="1200" height="960" style="position:absolute;inset:0" fill="none" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M356 400L270 520M262 486l6 36 36-6M322 414l34-14 6 36M844 400L930 520M938 486l-6 36-36-6M878 414l-34-14-6 36M540 730H660M568 702l-30 28 30 28M632 702l30 28-30 28"/></svg>'
            + box(350, 44, 500, 220, "tees-folded", "50% 60%", "Collection", "Cotton tees") + box(48, 534, 480, 230, "tee-model", "50% 24%", "Product", "Black oversized tee") + box(672, 534, 480, 230, "tee-collar", "50% 80%", "Guide", "How a tee should fit"))


# ---------- TikTok ----------
def d_tiktok_setup(img):
    return scene(img, "filming", '<div style="display:grid;gap:24px;width:680px">' + step(1, "Connect TikTok") + step(2, "Turn on the Pixel") + step(3, "Place a test order") + step(4, "See each event once") + step(5, "Then start spending") + "</div>", "35% 50%", style="justify-content:center", left=540)


def d_budget_split(img):
    coin = lambda s: f'<i style="width:{s}px;height:{s}px;border-radius:50%;background:{ORANGE};border:6px solid #ffb27a;display:block"></i>'
    g = lambda s, t: f'<div class="card" style="flex:1;padding:22px 14px 24px;display:grid;justify-items:center;align-content:end;gap:14px;font-size:42px;font-weight:700;height:{250 if s > 60 else 190}px">{coin(s)}{t}</div>'
    return cream(verdict(False, "Budget spread too thin") + '<div style="display:flex;gap:18px">' + "".join(g(46, f"Group {i}") for i in range(1, 6)) + "</div>" + '<div style="height:10px"></div>' + verdict(True, "Enough for each group to learn")
                 + f'<div style="display:flex;gap:30px">{g(130, "Ad group 1")}{g(130, "Ad group 2")}</div>', "justify-content:center;gap:28px")


def d_hooks(img):
    v = lambda im, pos, t: (f'<div style="flex:1;position:relative;height:640px;border-radius:34px;overflow:hidden;box-shadow:0 12px 30px rgba(60,30,0,.2)">{photo(img, im, 640, pos)}<div style="position:absolute;inset:0;background:linear-gradient(rgba(0,0,0,0) 45%,rgba(0,0,0,.75))"></div>'
                            f'<div style="position:absolute;left:22px;right:18px;bottom:26px;color:#fff;font-size:46px;font-weight:800;line-height:1.1">{t}</div><svg width="96" height="96" viewBox="0 0 48 48" style="position:absolute;left:50%;top:34%;margin-left:-48px"><circle cx="24" cy="24" r="23" fill="rgba(255,255,255,.88)"/><path d="M19 14l16 10-16 10z" fill="{ORANGE}"/></svg></div>')
    return cream('<div class="t">One bag, three different videos</div>' + f'<div style="display:flex;gap:26px">{v("tote-scale", "50% 40%", "Fits a laptop and lunch")}{v("tote-person", "30% 20%", "How I carry it to work")}{v("tote-detail", "50% 80%", "A close look at the fabric")}</div>', "justify-content:center")


def d_tiktok_page(img):
    play = f'<svg width="110" height="110" viewBox="0 0 48 48" style="position:absolute;left:50%;top:50%;margin:-55px"><circle cx="24" cy="24" r="23" fill="rgba(255,255,255,.9)"/><path d="M19 14l16 10-16 10z" fill="{ORANGE}"/></svg>'
    h = lambda t: f'<div style="font-size:50px;font-weight:800;margin-bottom:20px;text-align:center">{t}</div>'
    return cream(f'<div class="row" style="gap:26px;flex:1"><div style="flex:1">{h("The video")}<div class="card" style="position:relative">{photo(img, "tote-person", 720, "30% 20%")}{play}</div></div>{arrow("right", ORANGE, 90)}'
                 f'<div style="flex:1">{h("The product page")}<div class="card" style="height:720px">{photo(img, "tote-front", 340, "50% 60%")}<div style="padding:26px 28px"><div style="font-size:48px;font-weight:800">Canvas tote, $40</div><div style="font-size:42px;font-weight:600;color:#5b5047;line-height:1.2;margin:12px 0 26px">Delivery $5, arrives in 3 to 5 days</div>{pill("Add to cart", ORANGE, s=50)}</div></div></div></div>')


# ---------- mobile ----------
def d_first_screen(img):
    ui = (f'<div style="padding:52px 20px 0"><div class="row" style="justify-content:space-between;font-size:36px;font-weight:800;margin-bottom:16px">Your store{bar(48, 34, INK)}</div>{photo(img, "card-holder", 330, "60% 50%", style="border-radius:22px")}'
          f'<div style="font-size:42px;font-weight:800;margin-top:20px;line-height:1.05">Leather card holder</div><div style="font-size:42px;font-weight:800;color:#b84600;margin-top:10px">$35</div><div style="font-size:32px;font-weight:600;color:#5b5047;margin:10px 0 18px">Free returns, 30 days</div>'
          f'<div style="background:{ORANGE};color:#fff;font-size:44px;font-weight:800;text-align:center;padding:26px 0;border-radius:22px">Add to cart</div></div>')
    return on_phone(img, "phone-in-hand", ui, ("Product photo", "Name and price", "Returns info", "Buy button,<br>no scrolling"))


def d_tap(img):
    small = '<div style="display:grid;gap:7px;padding:10px 0">' + "".join(f'<div style="border:3px solid #cfc6bd;border-radius:8px;font-size:38px;font-weight:600;padding:3px 16px;width:fit-content">{t}</div>' for t in ("New in", "Bags", "Wallets", "Card holders", "Belts", "Sale", "Gift cards", "Help")) + "</div>"
    big = '<div style="display:grid;gap:22px">' + "".join(f'<div style="background:{c};color:#fff;border-radius:22px;font-size:48px;font-weight:800;padding:23px 30px 25px">{t}</div>' for t, c in (("New in", INK), ("Bags", INK), ("Wallets", INK), ("Sale", ORANGE))) + "</div>"
    thumb = '<i style="position:absolute;left:70px;top:112px;width:170px;height:170px;border-radius:50%;background:rgba(180,35,24,.22);border:6px solid #b42318"></i>'
    c = lambda ok, t, b, n: f'<div style="flex:1"><div style="margin-bottom:22px">{verdict(ok, t)}</div><div class="card" style="position:relative;padding:34px;height:560px">{b}</div><div style="font-size:44px;font-weight:700;line-height:1.15;margin-top:22px">{n}</div></div>'
    return cream(f'<div style="display:flex;gap:36px">{c(False, "Too small", small + thumb, "One thumb covers three links")}{c(True, "Easy to tap", big, "About 44 to 48 pixels tall, with space between")}</div>', "justify-content:center")


def d_short_checkout(img):
    return scene(img, "shopper", '<div style="width:640px;display:grid;gap:16px;justify-items:center">' + pill("Product page", "#fff", INK, 52, "width:100%;box-shadow:0 10px 26px rgba(0,0,0,.14)") + arrow() + pill("Cart with the full total", "#fff", INK, 52, "width:100%;box-shadow:0 10px 26px rgba(0,0,0,.14)") + arrow()
                 + pill("Checkout in one tap", ORANGE, s=52, style="width:100%") + '<div style="font-size:46px;font-weight:700;line-height:1.16;margin-top:16px;width:540px;justify-self:start">Shop Pay, Apple Pay and Google Pay save typing</div></div>', style="justify-content:center", left=620)


def d_real_phone(img):
    return on_clipboard(img, "Test on a real phone", ["Open it from an ad", "Find a product", "Choose an option", "Add it to the cart", "Start checkout"], "num", 48)


DRAW = {
    "shopify-keyword-intent-example": d_intent, "shopify-store-structure-for-seo": d_structure, "shopify-product-page-seo-elements": d_product, "shopify-title-tag-example": d_title,
    "shopify-conversion-funnel-steps": d_funnel, "shopify-product-page-layout-mobile": d_cro_product, "product-photo-types-for-shopify": d_photos, "shopify-cart-delivery-and-returns": d_delivery,
    "what-to-automate-in-a-shopify-store": d_automate, "ai-customer-support-handover": d_support_flow, "shopify-automatic-order-tags": d_order_tags, "shopify-low-stock-alert-workflow": d_stock,
    "meta-pixel-events-to-test": d_events, "meta-ads-campaign-structure": d_campaigns, "meta-ad-creative-angles": d_angles, "ad-matches-landing-page": d_ad_match,
    "shopify-pages-to-speed-test": d_three_pages, "shopify-test-order-checklist": d_test_order, "shopify-trust-signals": d_trust, "shopify-audit-priority-matrix": d_priority,
    "shopify-optimize-versus-redesign": d_redesign_diff, "shopify-url-redirect-example": d_redirect, "shopify-redesign-process": d_process, "shopify-redesign-decision": d_redesign_decide,
    "merchant-center-price-mismatch": d_mismatch, "merchant-center-website-requirements": d_website_info, "merchant-center-review-steps": d_review_order, "merchant-center-weekly-check": d_weekly,
    "etsy-search-suggestions-example": d_etsy_search, "etsy-title-example": d_etsy_title, "etsy-13-tags-example": d_etsy_tags, "etsy-first-photo-example": d_etsy_photo,
    "product-page-title-and-description": d_listing, "product-image-file-name-and-alt-text": d_file_names, "shopify-canonical-url-example": d_canonical, "out-of-stock-product-page-decision": d_stock_out,
    "shopify-store-one-time-and-ongoing-costs": d_cost_parts, "diy-freelancer-or-agency-cost-and-time": d_who_builds, "shopify-design-quote-checklist": d_quote_check,
    "seo-geo-aeo-where-you-appear": d_three_places, "answer-first-page-layout": d_answer_page, "seo-first-steps-for-shopify": d_seo_order,
    "resize-shopify-product-images": d_image_size, "remove-unused-shopify-apps": d_apps, "heavy-and-simple-shopify-homepage": d_homepages, "shopify-page-loading-order": d_load_order,
    "chatbot-or-person-for-support": d_bot_or_person, "shopify-ai-chatbot-handover-example": d_bot_setup, "is-a-shopify-chatbot-worth-it": d_bot_worth,
    "freelancer-studio-or-agency": d_providers, "questions-before-hiring-a-shopify-expert": d_ask_first, "shopify-collaborator-access": d_access,
    "shopify-cro-audit-price-factors": d_audit_price, "shopify-cro-audit-report-example": d_audit_report, "do-you-need-a-cro-audit": d_audit_ready,
    "abandoned-cart-three-email-flow": d_three_emails, "abandoned-cart-email-layout": d_email_parts, "abandoned-cart-honest-subject-lines": d_email_honest,
    "clothing-collection-name-example": d_collection_name, "clothing-product-photos-and-alt-text": d_tee_photos, "clothing-color-variants-one-product": d_variants, "clothing-store-internal-links": d_links,
    "tiktok-pixel-setup-steps": d_tiktok_setup, "tiktok-ad-group-budget": d_budget_split, "tiktok-video-hooks": d_hooks, "tiktok-video-to-product-page": d_tiktok_page,
    "mobile-product-page-first-screen": d_first_screen, "mobile-tap-target-size": d_tap, "short-mobile-checkout-path": d_short_checkout, "test-your-store-on-a-real-phone": d_real_phone,
}
