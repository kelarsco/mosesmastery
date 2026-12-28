"""Drawings for the articles in articles_questions_2.py. Same brand look and helpers as article_drawings_questions.py."""
from article_drawings import ORANGE, arrow, decision, on_clipboard, on_phone, panel, photo, points, side, step
from article_drawings_questions import GREY, MID, NOTE, cream, fill, verdict


# ---------- payouts on hold ----------
def d_hold_or_delay(img):
    r = lambda t, n, hot=False: (f'<div class="card row"><div style="width:470px;flex:none;align-self:stretch;display:grid;align-content:center;{fill(hot)};padding:30px 34px;font-size:48px;font-weight:800;line-height:1.08">{t}</div>'
                                 f'<div style="padding:30px 36px;font-size:46px;font-weight:700;line-height:1.14">{n}</div></div>')
    return cream('<div class="t">Is it really a hold?</div><div style="display:grid;gap:24px">' + r("Just paid out", "The bank needs 1 to 3 days") + r("New bank account", "4 day pause, then normal")
                 + r("Payout failed", "Correct the bank details") + r("Held or in review", "Shopify needs something from you", True) + "</div>", "justify-content:center;gap:44px")


def d_hold_day(img):
    return on_clipboard(img, "First 24 hours", ["Log in as the owner", "Search the owner's email", "Check that it is real", "Send one full reply", "Ship every open order"], "num", 48)


def d_cash_days(img):
    r = lambda t, n, w, hot: (f'<div><div style="font-size:48px;font-weight:800;margin-bottom:18px">{t}</div><div class="row" style="gap:28px"><div style="width:{w}px;height:120px;border-radius:26px;{fill(hot)}"></div><b style="font-size:62px;white-space:nowrap">{n}</b></div></div>')
    return cream('<div class="t">How long does $4,000 last?</div>' + r("Ads on, $260 a day", "15 days", 480, False) + r("Ads paused, $160 a day", "25 days", 800, True), "justify-content:center;gap:60px")


# ---------- item not received ----------
def d_proof_order(img):
    return cream('<div class="t">Send the strongest proof first</div><div style="display:grid;gap:22px">' + step(1, "Delivery confirmation", "From the carrier, with date and time") + step(2, "The address match", "Checkout next to the label")
                 + step(3, "The dates", "Delivered before the dispute") + step(4, "Customer messages", "Anything that mentions the item") + "</div>", "justify-content:center")


def d_dispute_dates(img):
    r = lambda d, t, hot=False: (f'<div class="row" style="gap:34px"><div style="width:230px;flex:none;text-align:right;font-size:50px;font-weight:800">{d}</div><i style="flex:none;width:52px;height:52px;border-radius:50%;background:{ORANGE if hot else "#fff"}"></i>'
                                 f'<div class="card" style="flex:1;{fill(True) if hot else ""};padding:30px 36px 34px;font-size:52px;font-weight:800;line-height:1.08">{t}</div></div>')
    return cream('<div class="t">Let the dates tell the story</div><div style="position:relative;display:grid;gap:30px"><div style="position:absolute;left:286px;top:60px;bottom:60px;width:8px;background:#5a5a5a"></div><div style="position:relative;display:grid;gap:30px">'
                 + r("28 Nov", "Ordered") + r("29 Nov", "Shipped with tracking") + r("4 Dec", "Delivered to the same address", True) + r("11 Dec", "Dispute opened") + "</div></div>", "justify-content:center;gap:48px")


def d_fight(img):
    return cream(decision("Proof of delivery to the right address?", ("Yes, and the dates fit", "Fight it"), ("No, or tracking stopped", "Accept it or refund early")), "justify-content:center;gap:20px")


# ---------- emails going to spam ----------
def d_sender(img):
    m = lambda who, note: (f'<div class="card row" style="gap:28px;padding:34px 36px"><i style="flex:none;width:92px;height:92px;border-radius:50%;background:{ORANGE if note else "#bdbdbd"}"></i><div style="min-width:0"><div style="font-size:47px;font-weight:800;line-height:1.1;letter-spacing:-.04em">{who}</div>'
                           '<div style="font-size:44px;font-weight:600;color:#5b5047;margin-top:10px">Your order is confirmed</div></div></div>')
    return cream('<div class="t">Who does the email come from?</div>' + verdict(False, "Customers do not know this name") + m("store+123@shopifyemail.com", False) + '<div style="height:4px"></div>' + verdict(True, "They know this one") + m("hello@yourstore.com", True), "justify-content:center;gap:28px")


def d_three_passes(img):
    r = lambda t, n: (f'<div class="row" style="justify-content:space-between;padding:26px 0;border-top:4px solid #eee8e1"><div style="font-size:56px;font-weight:800">{t}<span style="display:block;{NOTE};margin-top:4px">{n}</span></div>'
                      f'<span style="background:{ORANGE};color:#fff;border-radius:99px;padding:14px 40px 18px;font-size:48px;font-weight:800">PASS</span></div>')
    return cream(f'<div class="card" style="padding:40px 46px 24px"><div class="t" style="margin-bottom:12px">Gmail, Show original</div><div style="{NOTE};margin-bottom:26px">You want to see three passes</div>{r("SPF", "Allowed to send")}{r("DKIM", "Signed by your domain")}{r("DMARC", "Your rule is in place")}</div>', "justify-content:center")


def d_complaints(img):
    c = lambda n, t, d, hot: (f'<div class="card" style="flex:1;text-align:center"><div style="{fill(hot)};font-size:150px;font-weight:800;line-height:1;padding:34px 0 44px">{n}</div><div style="padding:30px 22px 38px"><div style="font-size:50px;font-weight:800;line-height:1.08">{t}</div><div style="{NOTE};margin-top:12px">{d}</div></div></div>')
    return cream('<div class="t">Spam complaints from 1,000 emails that reach Gmail</div>' + f'<div style="display:flex;gap:36px">{c(1, "Still fine", "0.1%, the level to stay under", True)}{c(3, "Already too many", "0.3%, the level never to reach", False)}</div>', "justify-content:center;gap:48px")


# ---------- shipping not available ----------
def d_rate_gap(img):
    r = lambda a, b, ok: f'<div class="row" style="gap:24px"><div class="card" style="width:470px;flex:none;padding:32px 34px;font-size:50px;font-weight:800;white-space:nowrap">{a}</div>{arrow("right", ORANGE if ok else MID, 58)}<div style="flex:1;{fill(ok)};border-radius:34px;padding:32px 30px;font-size:46px;font-weight:800;line-height:1.05;white-space:nowrap">{b}</div></div>'
    return cream(f'<div><div class="t">Two rates with a gap</div><div style="font-size:46px;font-weight:600;line-height:1.2;margin-top:18px">$6 from $0 to $45. Free from $50.</div></div><div style="display:grid;gap:24px">' + r("$40 cart", "$6 shipping", True) + r("$47 cart", "Not available", False)
                 + r("$55 cart", "Free shipping", True) + r("$55, 10% off", "Not available", False) + "</div>", "justify-content:center;gap:48px")


def d_mixed_cart(img):
    b = lambda t, n, ok: f'<div class="card" style="flex:1;text-align:center"><div style="padding:32px 24px"><div style="font-size:52px;font-weight:800;line-height:1.08">{t}</div></div><div style="{fill(ok)};padding:26px 20px 32px;font-size:46px;font-weight:800;line-height:1.1">{n}</div></div>'
    return cream(f'<div class="t">One cart, two shipping profiles</div><div style="display:flex;gap:36px">{b("Small parcels", "Has a rate", True)}{b("Heavy items", "No rate here", False)}</div><div style="display:flex;justify-content:space-around">{arrow("down", "#fff", 72)}{arrow("down", "#fff", 72)}</div>'
                 '<div class="card" style="padding:38px 40px 42px;text-align:center"><div style="font-size:58px;font-weight:800">Shipping not available</div>' + f'<div style="{NOTE};margin-top:10px">Every profile in the cart needs a rate</div></div>', "justify-content:center;gap:34px")


def d_test_carts(img):
    return on_clipboard(img, "Five test carts", ["One small order", "One large order", "Two product types", "With a discount code", "To another country"], "num", 50)


# ---------- no reviews yet ----------
def d_new_store(img):
    ui = (f'<div style="padding:50px 20px 0">{photo(img, "tote-scale", 330, "50% 40%", style="border-radius:22px")}<div style="font-size:42px;font-weight:800;margin:20px 0 14px">Canvas tote, $40</div>'
          f'<div style="font-size:33px;font-weight:700;line-height:1.3;border-top:3px solid #e9e3dc;padding-top:14px">Delivery $5, 3 to 5 days<br>30 day returns<br>Made by Ana, Lisbon</div><div style="background:{ORANGE};color:#fff;font-size:42px;font-weight:800;text-align:center;padding:22px 0;border-radius:22px;margin-top:20px">Add to cart</div>'
          '<div style="font-size:31px;font-weight:700;text-align:center;margin-top:18px">hello@yourstore.com</div></div>')
    return on_phone(img, "phone-in-hand", ui, ("Your own photo,<br>with a person", "Full delivery<br>cost and time", "A name behind<br>the store", "A real way<br>to reach you"))


def d_real_or_fake(img):
    return cream('<div class="t">How a new store looks to a stranger</div>' + side(
        panel("Looks fake", points(["Restarting timer", "Supplier photos", "Ten badges", "Gmail contact"], "cross"), GREY),
        panel("Looks real", points(["Clear delivery", "Your own photos", "Your name", "Your own domain"]))), "justify-content:center")


def d_first_five(img):
    c = lambda n, t, d, hot: (f'<div class="card" style="flex:1;text-align:center"><div style="{fill(hot)};padding:30px 0 36px"><div style="font-size:140px;font-weight:800;line-height:1">{n}</div><div style="font-size:48px;font-weight:800">orders</div></div><div style="padding:30px 22px 38px"><div style="font-size:50px;font-weight:800;line-height:1.08">{t}</div><div style="{NOTE};margin-top:12px">{d}</div></div></div>')
    return cream('<div class="t">Orders you need for five reviews</div>' + f'<div style="display:flex;gap:36px">{c(50, "Automatic email", "If 1 buyer in 10 replies", False)}{c(20, "Personal message", "If 1 buyer in 4 replies", True)}</div>', "justify-content:center;gap:48px")


DRAW = {
    "shopify-payout-delay-or-hold": d_hold_or_delay, "shopify-payout-hold-first-day": d_hold_day, "cash-runway-during-payout-hold": d_cash_days,
    "chargeback-evidence-order": d_proof_order, "item-not-received-dispute-timeline": d_dispute_dates, "fight-or-accept-a-chargeback": d_fight,
    "shopify-sender-email-comparison": d_sender, "gmail-spf-dkim-dmarc-pass": d_three_passes, "gmail-spam-complaint-limits": d_complaints,
    "shopify-shipping-rate-gap": d_rate_gap, "shopify-mixed-shipping-profiles": d_mixed_cart, "shopify-checkout-test-carts": d_test_carts,
    "new-store-product-page-trust": d_new_store, "fake-or-real-looking-store": d_real_or_fake, "orders-needed-for-five-reviews": d_first_five,
}
