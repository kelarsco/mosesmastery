"""Drawings for the articles in articles_questions_3.py. Same brand look and helpers as article_drawings_questions.py.
Example numbers are labelled as examples in the pictures. No result figures."""
from article_drawings import INK, ORANGE, arrow, cross, on_clipboard, on_phone, panel, photo, pill, points, side, step, tick
from article_drawings_questions import GREY, MID, cream, fill, verdict

GRAD_BAR = f"background:{ORANGE}"
SUB = "font-size:42px;font-weight:600;color:#bdbdbd;line-height:1.14"


def bar_row(label, value, text, w, hot=False, lw=330):
    """A label, a bar whose width is w px, and a value."""
    return (f'<div class="row" style="gap:26px"><div style="width:{lw}px;flex:none;font-size:48px;font-weight:800;line-height:1.05">{label}</div>'
            f'<div style="width:{w}px;height:78px;border-radius:22px;{fill(hot)};flex:none"></div><b style="font-size:54px;white-space:nowrap">{text}</b></div>')


# ---------- fees and profit ----------
def d_fee_by_plan(img):
    rows = (bar_row("Basic", 3.20, "$3.20", 320, True) + bar_row("Grow", 3.00, "$3.00", 300) + bar_row("Advanced", 2.80, "$2.80", 280))
    return cream('<div class="t">Card fee on one $100 order</div>' + f'<div style="display:grid;gap:36px;margin-top:14px">{rows}</div>'
                 + f'<div style="{SUB};margin-top:10px">US online card rates: 2.9%, 2.7% and 2.5%, plus 30¢. Plans cost $39, $105 and $399 a month.</div>', "justify-content:center;gap:40px")


def d_where_100_goes(img):
    k = 14
    rows = [("Product", 35, "$35", False), ("Shipping", 8, "$8", False), ("Card fee", 3.2, "$3.20", False), ("Ads", 22, "$22", False),
            ("Apps", 2, "$2", False), ("Plan", 1.3, "$1.30", False), ("Left over", 28.5, "$28.50", True)]
    body = "".join(bar_row(a, v, t, max(int(v * k), 18), hot, 250) for a, v, t, hot in rows)
    return cream('<div class="t">Where one $100 order goes</div>' + f'<div style="display:grid;gap:26px">{body}</div>'
                 + f'<div style="{SUB}">Example numbers on the Basic plan. Use your own.</div>', "justify-content:center;gap:34px")


def d_break_even(img):
    big = lambda a, b, hot=False: (f'<div class="card" style="padding:32px 40px 36px;{fill(hot)}"><div style="font-size:44px;font-weight:700;opacity:.85">{a}</div>'
                                   f'<div style="font-size:70px;font-weight:800;line-height:1.05;margin-top:8px">{b}</div></div>')
    return cream('<div class="t">Your break even ad return</div>' + big("Left from $100 before ads", "$100 − $49.50 costs = $50.50")
                 + f'<div style="display:flex;justify-content:center">{arrow("down", "#fff", 60)}</div>' + big("Divide the price by that", "$100 ÷ $50.50 ≈ 2.0", True)
                 + f'<div style="{SUB}">Below about 2.0 in this example, each ad order loses money.</div>', "justify-content:center;gap:24px")


# ---------- checkout ----------
def d_abandon_reasons(img):
    k = 10.8
    rows = [("Extra costs", 40), ("Slow delivery", 20), ("Did not trust site", 19), ("Account needed", 18), ("Long checkout", 17), ("Errors or crashes", 17)]
    body = "".join(bar_row(a, v, f"{v}%", int(v * k), i == 0, 410) for i, (a, v) in enumerate(rows))
    return cream('<div class="t">Why shoppers leave checkout</div>' + f'<div style="display:grid;gap:26px">{body}</div>'
                 + f'<div style="{SUB}">Baymard survey of US shoppers, "just browsing" left out.</div>', "justify-content:center;gap:34px")


def d_total_early(img):
    line = lambda a, b, hot=False: f'<div class="row" style="justify-content:space-between;font-size:46px;font-weight:{800 if hot else 700};padding:12px 0;border-top:3px solid #eee"><span>{a}</span><span>{b}</span></div>'
    late = panel("Surprise at the end", f'<div style="font-size:42px;font-weight:700;margin-bottom:12px">Cart</div>{line("Item", "$40")}<div style="height:26px"></div><div style="font-size:42px;font-weight:700;margin:8px 0 12px">Checkout</div>{line("Shipping", "$9")}{line("Tax", "$3.20")}{line("Total", "$52.20", True)}', GREY)
    early = panel("Clear from the cart", f'<div style="font-size:42px;font-weight:700;margin-bottom:12px">Cart</div>{line("Item", "$40")}{line("Shipping", "$9")}{line("Tax", "$3.20")}{line("Total", "$52.20", True)}<div style="height:30px"></div><div style="font-size:40px;font-weight:700;color:#444">Same price. No surprise.</div>', ORANGE)
    return cream(f'<div class="t">Show the total early</div><div style="display:flex;gap:30px;align-items:stretch">{late}{early}</div>', "justify-content:center;gap:40px")


def d_checkout_test(img):
    return on_clipboard(img, "Test your checkout", ["Use a phone", "Note every cost", "Count the fields", "Try a discount code", "Place one small order"], "num", 46)


# ---------- first month ----------
def d_traffic_or_store(img):
    from article_drawings import decision
    return cream(decision("Few visits, or visits and no orders?", ("Almost nobody visits", "Work on getting seen"), ("Visitors, but no orders", "Work on the page")), "justify-content:center;gap:20px")


def d_plan_30(img):
    return cream('<div class="t">The 30 day plan</div><div style="display:grid;gap:22px">' + step(1, "Fix the basics", "Links, contact page, clear photos") + step(2, "Get honest eyes on it", "5 to 10 people try to buy")
                 + step(3, "Get seen for free", "Short videos, communities, emails") + step(4, "Give a reason to buy", "A small first order offer") + "</div>", "justify-content:center;gap:34px")


def d_tester_questions(img):
    return cream('<div class="t">Ask each tester three things</div>' + points(["What would stop you from buying?", "What did you not understand?", "What did you expect to see and did not?"], "num", 54, 40)
                 + f'<div style="{SUB}">Then fix the thing two or more of them hit.</div>', "justify-content:center;gap:50px")


# ---------- return policy ----------
def d_policy_parts(img):
    return cream('<div class="t">What a return policy needs</div>' + points(["Return window", "What can be returned", "How you refund", "Who pays postage", "Any restocking fee", "Steps and timing", "Who to contact"], "tick", 52, 30),
                 "justify-content:center;gap:40px")


def d_returns_where(img):
    ui = (f'<div style="padding:46px 20px 0">{photo(img, "tote-scale", 300, "50% 40%", style="border-radius:22px")}<div style="font-size:42px;font-weight:800;margin:18px 0 10px">Canvas tote, $40</div>'
          f'<div style="font-size:35px;font-weight:800;background:#f3f3f3;border-radius:14px;padding:12px 16px;margin-bottom:14px">30 day returns</div>'
          f'<div style="background:{ORANGE};color:#fff;font-size:42px;font-weight:800;text-align:center;padding:20px 0;border-radius:22px">Add to cart</div>'
          '<div style="font-size:30px;font-weight:700;text-align:center;margin-top:22px;color:#555">Shipping · Returns · Contact</div></div>')
    return on_phone(img, "phone-in-hand", ui, ("One line by the<br>buy button", "A reminder<br>in the cart", "A link in<br>the footer", "Its own page,<br>apart from shipping"))


def d_vague_or_clear(img):
    bad = panel("Vague", '<div style="font-size:46px;font-weight:700;line-height:1.2">Returns accepted within a reasonable time. Fees may apply.</div>', GREY)
    good = panel("Clear", '<div style="font-size:46px;font-weight:700;line-height:1.2">30 days from delivery. Refund in 5 business days. You pay return postage.</div>', ORANGE)
    return cream(f'<div class="t">Same rule, two ways to say it</div><div style="display:flex;gap:30px;align-items:stretch">{bad}{good}</div>', "justify-content:center;gap:44px")


# ---------- community feedback ----------
def d_weak_vs_useful_post(img):
    weak = panel("Weak post", '<div style="font-size:46px;font-weight:700;line-height:1.2;margin-bottom:26px">"Why no sales? Help!"</div>' + points(["No link", "No numbers", "No question"], "cross", 44, 26), GREY)
    good = panel("Useful post", points(["Store link", "Weeks live", "Visits and source", "What you sell", "What you tried", "One question"], "tick", 44, 18), ORANGE)
    return cream(f'<div class="t">What to put in your post</div><div style="display:flex;gap:30px;align-items:stretch">{weak}{good}</div>', "justify-content:center;gap:44px")


def d_triage(img):
    from article_drawings import decision
    return cream(decision("A reply gives advice. Can you check it?", ("It names a page and a reason", "Test it for two weeks"), ("It only asks for a call or a login", "Skip it")), "justify-content:center;gap:20px")


def d_tester_task(img):
    return cream('<div class="t">Give testers a task</div>' + f'<div class="card" style="padding:34px 40px;font-size:54px;font-weight:800;line-height:1.12">"Find a gift under $50 and get to checkout."</div>'
                 + '<div style="display:grid;gap:22px">' + step(1, "Say nothing else", "Do not explain the store") + step(2, "Watch on a phone", "Note where they stop") + step(3, "Fix the repeat", "What two or more people hit") + "</div>", "justify-content:center;gap:32px")


DRAW = {
    "shopify-card-fee-by-plan": d_fee_by_plan, "where-one-hundred-dollars-goes": d_where_100_goes, "break-even-ad-return": d_break_even,
    "why-shoppers-abandon-checkout": d_abandon_reasons, "show-total-cost-early": d_total_early, "test-your-own-checkout": d_checkout_test,
    "traffic-or-store-problem": d_traffic_or_store, "shopify-30-day-plan": d_plan_30, "tester-questions": d_tester_questions,
    "return-policy-seven-parts": d_policy_parts, "where-to-show-returns": d_returns_where, "vague-or-clear-return-wording": d_vague_or_clear,
    "weak-or-useful-community-post": d_weak_vs_useful_post, "triage-store-feedback": d_triage, "tester-task-example": d_tester_task,
}
