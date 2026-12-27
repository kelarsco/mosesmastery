"""Drawings for the articles in articles_questions.py. Same rules and helpers as article_drawings.py."""
from article_drawings import G1, G2, INK, ORANGE, arrow, bar, cross, on_clipboard, on_phone, panel, photo, pill, points, side, step, tick

# Brand look: black background, white cards, the logo gradient for the good or important part and grey for the bad part.
# covers.in_brand() turns ORANGE backgrounds into the logo gradient with black text.
GREY, MID = "#333", "#8a8a8a"
fill = lambda good: f"background:{ORANGE};color:#fff" if good else f"background:{GREY};color:#ffffff"


def cream(inner, style=""):
    return f'<div class="in" style="background:#000;color:#fff;{style}">{inner}</div>'


def verdict(good, text):
    return f'<div class="row" style="gap:18px;font-size:50px;font-weight:800;color:#fff">{tick(60, ORANGE) if good else cross(60, MID)}{text}</div>'

NOTE = "font-size:44px;font-weight:600;line-height:1.16;color:#5b5047"


# ---------- traffic but no sales ----------
def d_chance(img):
    row = lambda n, w, t, c: (f'<div class="row" style="gap:28px"><div style="width:250px;font-size:50px;font-weight:800;white-space:nowrap">{n} visits</div><div class="row" style="flex:1;gap:22px">'
                              f'<div style="width:{w}px;height:104px;border-radius:22px;background:{c}"></div><b style="font-size:58px">{t}</b></div></div>')
    return cream('<div class="t">Chance of zero orders<br>in an average store</div><div style="display:grid;gap:34px">' + row(50, 600, "49%", "#ffca00") + row(100, 294, "24%", "#ffaa01")
                 + row(200, 74, "6%", "#ff7300") + row(300, 20, "1.5%", "#ff3f00") + "</div>", "justify-content:center;gap:56px")


def d_leave(img):
    c = lambda t, why, fix: (f'<div class="card row" style="padding:32px 40px;gap:30px"><div style="flex:1"><div style="font-size:52px;font-weight:800;line-height:1.08">{t}</div><div style="{NOTE};margin-top:10px">{why}</div></div>'
                             f'{arrow("right", ORANGE, 64)}<div style="width:400px;background:{INK};color:#fff;border-radius:26px;padding:26px 28px 30px;font-size:46px;font-weight:800;line-height:1.1;text-align:center">{fix}</div></div>')
    return cream('<div class="t">Where do they leave?</div>' + c("Product page", "They look but do not add to cart", "Check price, photos and details") + c("Cart", "They add but do not check out", "Show delivery cost early")
                 + c("Checkout", "They start but do not pay", "Place a test order"), "justify-content:center;gap:36px")


def d_answers(img):
    li = lambda a, b: f'<div style="display:flex;justify-content:space-between;font-size:33px;font-weight:700;padding:11px 0;border-top:3px solid #e9e3dc"><span>{a}</span><b>{b}</b></div>'
    ui = (f'<div style="padding:50px 20px 0">{photo(img, "tote-studio", 300, "35% 50%", style="border-radius:22px")}<div style="font-size:42px;font-weight:800;margin:18px 0 14px">Canvas tote, $40</div>'
          f'{li("Delivery", "$5")}{li("Arrives", "3 to 5 days")}{li("Returns", "30 days")}<div style="background:{ORANGE};color:#fff;font-size:44px;font-weight:800;text-align:center;padding:24px 0;border-radius:22px;margin-top:16px">Add to cart</div></div>')
    return on_phone(img, "phone-in-hand", ui, ("Full cost,<br>no surprise", "A real<br>delivery range", "Returns in<br>plain words", "Then the<br>button"))


# ---------- fake checkouts ----------
def d_bot_or_not(img):
    return cream('<div class="t">Which one is it?</div>' + side(
        panel("Bot", points(["Many in minutes", "Same cheap item", "Same address, new names", "Cards declined"], "tick", c=MID), GREY),
        panel("Real shopper", points(["Spread over the day", "Mixed products", "One name, one address", "Pays or leaves"]))), "justify-content:center")


def d_attack_day(img):
    return on_clipboard(img, "Attack day", ["Pause cart emails", "Capture by hand", "Find the target item", "Hold risky orders", "Contact Shopify"], "num", 50)


def d_swap(img):
    c = lambda ok, head, note, col: (f'<div class="card" style="flex:1;">{photo(img, "tote-front", 290, "50% 60%", style="" if ok else "filter:grayscale(1);opacity:.45")}<div style="padding:26px 32px 34px">'
                                     f'<div class="row" style="gap:18px;font-size:52px;font-weight:800;">{tick(60, ORANGE) if ok else cross(60, MID)}{head}</div><div style="{NOTE};margin-top:14px">{note}</div></div></div>')
    return cream('<div class="t">Take away the link they use</div>' + f'<div class="row" style="gap:26px;align-items:stretch">{c(False, "Old product", "Archived. The link the bots saved stops working.", GREY)}<div class="row">{arrow("right", ORANGE, 80)}</div>'
                 f'{c(True, "Fresh copy", "Published. Real shoppers can still buy it.", ORANGE)}</div>', "justify-content:center;gap:44px")


# ---------- ChatGPT ----------
def d_gpt_ready(img):
    r = lambda t, n: (f'<div class="row" style="gap:24px;padding:24px 0;border-top:4px solid #eee8e1"><span style="flex:none;display:flex">{tick(64, ORANGE)}</span><div style="font-size:50px;font-weight:800;line-height:1.1">{t}'
                      f'<span style="display:block;{NOTE};margin-top:4px">{n}</span></div></div>')
    return cream(f'<div class="card" style="padding:38px 44px 22px"><div class="t" style="margin-bottom:26px">Is your store ready?</div>{r("You sell to US customers", "You can be based anywhere")}{r("Policies are filled in", "Terms, privacy and returns")}'
                 f'{r("No store password", "The store is open to everyone")}{r("Products are complete", "Title, image, price and category")}</div>', "justify-content:center")


def d_gpt_data(img):
    c = lambda t, d: f'<div class="card" style="padding:34px 42px 40px"><div style="font-size:56px;font-weight:800;line-height:1.1">{t}</div><div style="font-size:46px;font-weight:600;line-height:1.24;color:#3c4043;margin-top:16px">{d}</div></div>'
    ask = f'<div style="align-self:flex-end;max-width:960px;background:{ORANGE};color:#fff;border-radius:38px;border-bottom-right-radius:8px;padding:26px 36px 30px;font-size:48px;font-weight:700;line-height:1.14">Which carry on backpack fits a 16 inch laptop?</div>'
    return cream(ask + verdict(False, "Nothing to match") + c("The Voyager", "Made for dreamers.") + verdict(True, "Answers the question")
                 + c("Voyager 28L Carry On Backpack", "Fits a 16 inch laptop. Weighs 1.1 kg. Handles light rain."), "justify-content:center;gap:26px")


def d_gpt_sources(img):
    c = lambda t, n: f'<div class="card" style="flex:1;padding:30px 22px 34px;text-align:center"><div style="font-size:50px;font-weight:800;line-height:1.08">{t}</div><div style="{NOTE};margin-top:14px">{n}</div></div>'
    return cream(pill("A shopper asks ChatGPT", ORANGE, s=58, style="align-self:center;padding:28px 60px 32px") + f'<div style="display:flex;justify-content:space-around">{arrow("up", ORANGE)}{arrow("up", ORANGE)}{arrow("up", ORANGE)}</div>'
                 + f'<div style="display:flex;gap:26px">{c("Shopify Catalog", "Price, stock, options")}{c("Your website", "Guides and answers")}{c("Reviews", "What buyers say")}</div>'
                 + '<div class="t" style="text-align:center;font-size:54px;margin-top:20px">Keep the facts the same in all three</div>', "justify-content:center;gap:30px")


# ---------- not on Google ----------
def d_not_on_google(img):
    return cream('<div class="t">Which problem is it?</div><div style="display:grid;gap:22px">' + step(1, "Blocked", "Remove the hidden setting") + step(2, "Not visited yet", "Link to it, then wait")
                 + step(3, "Read, but left out", "Make the page more useful") + step(4, "On Google, but low", "Improve the title and links") + "</div>", "justify-content:center")


def d_links_in(img):
    b = lambda t, n: f'<div class="card" style="flex:1;padding:28px 18px 32px;text-align:center"><div style="font-size:50px;font-weight:800;line-height:1.06">{t}</div><div style="{NOTE};margin-top:10px">{n}</div></div>'
    return cream(f'<div style="display:flex;gap:26px">{b("Homepage", "Best sellers")}{b("Collection", "Slim wallets")}{b("Blog guide", "Wallet care")}</div><div style="display:flex;justify-content:space-around">{arrow("down", ORANGE, 72)}{arrow("down", ORANGE, 72)}{arrow("down", ORANGE, 72)}</div>'
                 f'<div class="card row" style="width:860px;align-self:center">{photo(img, "wallet", 320, w="380px")}<div style="padding:0 40px"><div style="font-size:54px;font-weight:800;line-height:1.08">Your product page</div><div style="{NOTE};margin-top:12px">Easy to find now</div></div></div>', "justify-content:center;gap:34px")


def d_thin(img):
    c = lambda body, col: f'<div class="card" style="flex:1;height:790px">{photo(img, "wallet", 280)}<div style="padding:28px 32px">{body}</div></div>'
    thin = f'<div style="font-size:48px;font-weight:800">Wallet</div><div style="{NOTE};margin:16px 0 30px">High quality product. Best gift.</div><div style="display:grid;gap:18px;opacity:.6">{bar(380, 26, G1)}{bar(240, 26, G2)}</div>'
    good = f'<div style="font-size:48px;font-weight:800;margin-bottom:24px">Slim leather wallet</div>{points(["Size and weight", "Type of leather", "Holds six cards", "How to clean it", "Real questions"], s=44, gap=18)}'
    return cream(f'<div style="display:flex;gap:34px"><div style="flex:1">{verdict(False, "Left out")}</div><div style="flex:1">{verdict(True, "Worth keeping")}</div></div><div style="display:flex;gap:34px">{c(thin, GREY)}{c(good, ORANGE)}</div>', "justify-content:center;gap:26px")


# ---------- numbers do not match ----------
def d_three_reports(img):
    day = lambda d, t: f'<div class="card" style="flex:1;padding:26px 32px 30px"><div style="font-size:44px;font-weight:800;color:#4a4a4a">{d}</div><div style="font-size:50px;font-weight:800;line-height:1.1;margin-top:6px">{t}</div></div>'
    r = lambda t, n, c: f'<div class="row" style="{fill(c)};border-radius:28px;padding:30px 38px 34px;font-size:50px;font-weight:800"><span style="width:290px">{t}</span><span style="font-weight:600">{n}</span></div>'
    return cream(f'<div class="t">One shopper, one order</div><div class="row" style="gap:22px;align-items:stretch">{day("Monday", "Sees your ad")}<div class="row">{arrow("right", ORANGE, 70)}</div>{day("Wednesday", "Searches and buys")}</div>'
                 f'<div style="font-size:54px;font-weight:800;margin-top:14px">What each tool says</div><div style="display:grid;gap:20px">{r("Shopify", "One order", True)}{r("Meta", "My ad did it", False)}{r("GA4", "It came from Google", False)}</div>', "justify-content:center")


def d_duplicate(img):
    s = lambda t: f'<div class="card" style="padding:26px 28px 30px;font-size:46px;font-weight:800;line-height:1.1;text-align:center">{t}</div>'
    col = lambda ok, head, src, n, c: (f'<div style="flex:1;display:flex;flex-direction:column;gap:22px;align-items:center"><div style="align-self:flex-start">{verdict(ok, head)}</div><div style="height:270px;width:100%;display:grid;gap:22px;align-content:center">{src}</div>{arrow("down", "#fff", 66)}'
                                       f'<div style="width:100%;{fill(c)};border-radius:28px;padding:30px 20px 34px;text-align:center;font-size:54px;font-weight:800;line-height:1.1">{n}</div></div>')
    return cream('<div class="t">One order arrives</div>' + f'<div style="display:flex;gap:40px">{col(False, "Two senders", s("Old theme pixel") + s("Tracking app"), "Meta counts 2", False)}{col(True, "One sender", s("Official Meta connection"), "Meta counts 1", True)}</div>', "justify-content:center;gap:40px")


def d_test_result(img):
    c = lambda n, t, d, col: (f'<div class="card" style="flex:1;text-align:center;display:flex;flex-direction:column"><div style="{fill(col)};font-size:130px;font-weight:800;line-height:1;padding:30px 0 38px">{n}</div>'
                              f'<div style="padding:28px 18px 34px"><div style="font-size:50px;font-weight:800">{t}</div><div style="{NOTE};margin-top:12px">{d}</div></div></div>')
    return cream('<div class="t">Place one order. How many purchase events do you see?</div>' + f'<div style="display:flex;gap:26px">{c("0", "Broken", "The event is not sent", False)}{c("1", "Working", "Check the value too", True)}{c("2", "Duplicate", "Remove one sender", False)}</div>', "justify-content:center;gap:48px")


DRAW = {
    "chance-of-no-sales-by-visits": d_chance, "shopify-where-shoppers-leave": d_leave, "product-page-answers-before-checkout": d_answers,
    "bot-checkout-or-real-customer": d_bot_or_not, "bot-attack-first-steps": d_attack_day, "replace-the-product-bots-target": d_swap,
    "chatgpt-shopify-requirements": d_gpt_ready, "product-description-for-ai-assistants": d_gpt_data, "how-chatgpt-finds-shopify-products": d_gpt_sources,
    "why-product-is-not-on-google": d_not_on_google, "internal-links-to-a-shopify-product": d_links_in, "thin-product-page-versus-useful-page": d_thin,
    "one-order-three-reports": d_three_reports, "duplicate-purchase-events": d_duplicate, "test-order-purchase-event-results": d_test_result,
}
