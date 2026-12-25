"""Shared header, mobile menu and footer markup for every page (used by build_blog.py)."""
try:
    from migrations import PLATFORMS as _PL, slug as _mslug, title as _mtitle
except ImportError:
    from tools.migrations import PLATFORMS as _PL, slug as _mslug, title as _mtitle
SVC_MENU = [("shopify-store-design", "Shopify design &amp; development"), ("shopify-conversion-rate-optimization", "Conversion optimization &amp; audits"), ("shopify-seo", "Shopify SEO"),
    ("meta-ads-for-shopify", "Meta, Google &amp; TikTok ads"), ("tiktok-shop-setup-and-management", "TikTok Shop"), ("google-merchant-center-optimization", "Google Merchant Center"),
    ("etsy-seo-and-store-optimization", "Etsy SEO"), ("ai-automation-for-shopify", "AI automation &amp; content")]

def svc_menu(p, cls="dd"):
    """Services list with a Website Migration drop-down inside it (used by the desktop menu and the phone menu)."""
    plain = "".join(f'<li><a href="{p}services/{sl}/">{t}</a></li>' for sl, t in SVC_MENU)
    mig = f'<li><a href="{p}services/website-migration/">Migrate to Shopify overview</a></li>' + "".join(f'<li><a href="{p}services/{_mslug(x)}/">{_mtitle(x)}</a></li>' for x in _PL)
    return (f'<ul class="svc-{cls}">{plain}<li class="svc-mig"><details><summary>Website Migration</summary><ul>{mig}</ul></details></li>'
            f'<li class="svc-all"><a href="{p}services/">All services</a></li></ul>')

CAL = "https://calendly.com/onwenmoses/30min"
CAL_ONCLICK = ("Calendly.initPopupWidget({url: '%s?hide_gdpr_banner=1&primary_color=f7cb1a'});return false;" % CAL)

SOCIALS = [  # (label, short, icon class, url)
    ("Instagram", "IG", "fa-brands fa-instagram", "https://www.instagram.com/moses__mastery"),
    ("X (Twitter)", "X", "fa-brands fa-x-twitter", "https://x.com/moses_mastery"),
    ("Pinterest", "PIN", "fa-brands fa-pinterest-p", "https://pin.it/7k7AHvYYQ"),
    ("Telegram", "TG", "fa-brands fa-telegram", "https://t.me/moses_mastery"),
    ("LinkedIn", "IN", "fa-brands fa-linkedin-in", "https://www.linkedin.com/in/mosesmastery/"),
    ("Google Business Profile", "G", "fa-brands fa-google", "https://maps.google.com/?cid=4546486134499120893"),
    ("WhatsApp", "WA", "fa-brands fa-whatsapp", "https://wa.me/15818095630"),
]

def links(p):
    return [
        ("Home", p or "./", "home"),
        ("Services", p + "services/", "services"),
        ("Our Approach", p + "approach.html", "approach"),
        ("Projects", p + "projects.html", "projects"),
        ("Pricing", p + "pricing/", "price"),
        ("Blog", p + "blog/", "blog"),
        ("Free Calculator", p + "calculator.html", "calc"),
        ("Contact", p + "contact.html", "contact"),
    ]

def header(p, active=""):
    def _d(t, h, k):
        a = f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>'
        return f'<div class="nav-dd">{a}<div class="nav-dd-menu">{svc_menu(p, "dd")}</div></div>' if k == "services" else a
    des = "".join(_d(("Calculator" if k == "calc" else t), h, k) for t, h, k in links(p)[1:])
    return f'''<!-- mm-header -->
  <header class="header">
    <div class="hd-cont">
      <div class="logo">
        <a href="{p or './'}" aria-label="Moses Mastery home"><img src="{p}asset/logo.webp" class="des_loo" alt="Moses Mastery logo" width="192" height="192"><img src="{p}asset/logo.webp" class="mob_loo" alt="" width="192" height="192"></a>
      </div>
      <nav class="nav-menu_des" aria-label="Main">{des}</nav>
      <div class="rgt-hd">
        <a class="hd-sign" href="{p}account.html"><i class="fa-regular fa-user" aria-hidden="true"></i> Sign in</a>
        <div class="hd-cll">
          <a href="{p}audit.html"><i class="fa-solid fa-circle"><span></span></i> Free Audit</a>
        </div>
        <div class="nav-togg">
          <button type="button" class="menu-icon" aria-label="Open menu" aria-expanded="false" aria-controls="mmMenu" onclick="toggleMenu(event)">
            <span class="line line1"></span><span class="line line2"></span>
          </button>
        </div>
      </div>
    </div>
  </header>
  <div class="mm-menu" id="mmMenu" aria-hidden="true" role="dialog" aria-label="Site menu">
    <div class="mm-menu-top">
      <a href="{p or './'}" class="mm-menu-logo" aria-label="Moses Mastery home"><img src="{p}asset/logo.webp" alt="" width="256" height="256"><span>Moses Mastery</span></a>
      <button type="button" class="mm-menu-close" aria-label="Close menu" onclick="toggleMenu(event)"><i class="fa-solid fa-xmark" aria-hidden="true"></i></button>
    </div>
    <nav class="mm-menu-links" aria-label="Menu">
      {"".join((f'<a href="{h}"{" class=\"is-active\" aria-current=\"page\"" if k == active else ""} style="--i:{i}">{t}</a>' + (f'<button type="button" class="mm-sub-t" aria-expanded="false" aria-controls="mmSub" onclick="mmSub(this)" style="--i:{i}">Show all services</button><div class="mm-sub" id="mmSub" hidden>{svc_menu(p, "mm")}</div>' if k == "services" else "")) for i, (t, h, k) in enumerate(links(p)))}
      <a href="{p}audit.html" class="mm-menu-cta" style="--i:7">Free store audit <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
      <div class="mm-menu-auth" style="--i:7"><a href="{p}account.html">Sign in</a><span>/</span><a href="{p}account.html?mode=signup">Sign up</a></div>
    </nav>
    <div class="mm-menu-foot">
      <div class="mm-menu-soc">{"".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{l}">{s}</a>' for l, s, i, u in SOCIALS)}</div>
      <p>&copy; Moses Mastery 2026</p>
    </div>
  </div>
  <!-- /mm-header -->'''

def footer(p):
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{l}"><i class="{i}" aria-hidden="true"></i></a>' for l, s, i, u in SOCIALS)
    co = "".join(f'<li><a href="{h}">{t}</a></li>' for t, h, k in links(p)) + f'<li><a href="{p}shopify-cost-calculator.html">Store cost calculator</a></li><li><a href="{p}about.html">About</a></li><li><a href="https://g.page/r/Cf0WDw8NXRg_EBM/review" target="_blank" rel="noopener">Review us on Google</a></li><li><a href="{p}de/" hreflang="de" lang="de">Deutsch</a></li>'
    sv = "".join(f'<li><a href="{p}services/{sl}/">{t}</a></li>' for sl, t in (
        ("shopify-store-design", "Shopify design &amp; development"), ("shopify-conversion-rate-optimization", "Conversion optimization &amp; audits"), ("shopify-seo", "Shopify SEO"),
        ("website-migration", "Website migration to Shopify"), ("meta-ads-for-shopify", "Meta, Google &amp; TikTok ads"), ("tiktok-shop-setup-and-management", "TikTok Shop"), ("google-merchant-center-optimization", "Google Merchant Center"), ("ai-automation-for-shopify", "AI automation, content &amp; chat")))
    return f'''<!-- mm-footer -->
  <footer class="mm-foot">
    <div class="mm-foot-in">
      <div class="mm-foot-brand">
        <a href="{p or './'}" class="mm-foot-logo" aria-label="Moses Mastery home"><img src="{p}asset/logo.webp" alt="" width="256" height="256" loading="lazy"><span>Moses<br>Mastery</span></a>
        <p class="mm-foot-tag">Shopify design, growth and AI for eCommerce brands.</p>
        <address class="mm-foot-contact">
          <span>Contact</span>
          <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>
          <a href="tel:+15818095630">+1 (581) 809-5630</a>
        </address>
        <div class="mm-foot-soc">{soc}</div>
      </div>
      <nav class="mm-foot-col" aria-label="Company"><h3>Company</h3><ul>{co}</ul></nav>
      <nav class="mm-foot-col" aria-label="Services"><h3>Services</h3><ul>{sv}</ul></nav>
      <nav class="mm-foot-col" aria-label="Legal"><h3>Legal</h3><ul><li><a href="{p}privacy.html">Privacy Policy</a></li><li><a href="{p}terms.html">Terms &amp; Conditions</a></li><li><a href="{p}refund-policy.html">Refund Policy</a></li><li><a href="{p}cookie-policy.html">Cookie Policy</a></li></ul></nav>
      <div class="mm-foot-col mm-foot-book"><h3>Let&rsquo;s talk</h3><p>Have a store to grow? Get a free audit with 3 specific fixes.</p><a class="mm-foot-btn" href="{p}audit.html">Get my free audit <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></div>
    </div>
    <div class="mm-foot-bar"><p>&copy; 2026 Moses Mastery. All rights reserved. <a href="{p}account.html" class="mm-foot-sign">Sign in</a><a href="{p}privacy.html" class="mm-foot-sign">Privacy</a></p><button type="button" class="mm-totop" aria-label="Back to top" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">Back to top <i class="fa-solid fa-arrow-up" aria-hidden="true"></i></button></div>
  </footer>
  <a class="mm-wa" href="https://wa.me/15818095630?text=Hi%20Moses%2C%20I%27d%20like%20to%20talk%20about%20my%20Shopify%20store." target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp"><svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true" fill="currentColor"><path d="M16.04 3C9.4 3 4 8.4 4 15.03c0 2.12.55 4.19 1.6 6.01L4 29l8.14-1.56a12 12 0 0 0 3.9.65C22.68 28.09 28 22.7 28 16.06 28 9.4 22.68 3 16.04 3zm0 22.1c-1.2 0-2.38-.3-3.42-.9l-.25-.14-4.83.93.96-4.71-.16-.26a9.1 9.1 0 0 1-1.4-4.9c0-5.04 4.1-9.14 9.14-9.14 5.02 0 9.1 4.1 9.1 9.15 0 5.02-4.08 9.13-9.14 9.13zm5.03-6.84c-.28-.14-1.63-.8-1.88-.9-.25-.09-.43-.14-.62.14-.18.27-.7.89-.86 1.07-.16.18-.32.2-.6.07-.27-.14-1.15-.42-2.2-1.35-.8-.72-1.35-1.6-1.5-1.88-.16-.27-.02-.42.12-.55.12-.12.27-.32.4-.48.14-.16.18-.27.27-.46.09-.18.05-.34-.02-.48-.07-.14-.62-1.5-.85-2.05-.22-.54-.45-.46-.62-.47h-.53c-.18 0-.48.07-.73.34-.25.27-.96.94-.96 2.3 0 1.37.99 2.69 1.13 2.87.14.18 1.95 2.98 4.73 4.18.66.28 1.18.45 1.58.58.66.21 1.27.18 1.75.11.53-.08 1.63-.67 1.86-1.31.23-.64.23-1.19.16-1.31-.07-.11-.25-.18-.53-.32z"/></svg></a>
  <!-- /mm-footer -->'''


# ---------- German variants (used by /de/ pages) ----------
def header_de(p, active="", en_url="index.html"):
    nav = [("Start", p + "de/", "home"), ("Leistungen", p + "de/leistungen/", "leist"),
           ("Kostenloser Scan", p + "audit.html", "scan"), ("Kontakt", p + "de/kontakt/", "contact")]
    des = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == active else ""}>{t}</a>' for t, h, k in nav[1:])
    des += f'<a href="{p}{en_url}" hreflang="en" lang="en">English</a>'
    mob = "".join(f'<a href="{h}"{" class=\"is-active\" aria-current=\"page\"" if k == active else ""} style="--i:{i}">{t}</a>' for i, (t, h, k) in enumerate(nav))
    return f'''<!-- mm-header -->
  <header class="header">
    <div class="hd-cont">
      <div class="logo">
        <a href="{p}de/" aria-label="Moses Mastery Startseite"><img src="{p}asset/logo.webp" class="des_loo" alt="Moses Mastery Logo" width="192" height="192"><img src="{p}asset/logo.webp" class="mob_loo" alt="" width="192" height="192"></a>
      </div>
      <nav class="nav-menu_des" aria-label="Hauptmenü">{des}</nav>
      <div class="rgt-hd">
        <div class="hd-cll">
          <a href="{p}audit.html"><i class="fa-solid fa-circle"><span></span></i> Gratis-Scan</a>
        </div>
        <div class="nav-togg">
          <button type="button" class="menu-icon" aria-label="Menü öffnen" aria-expanded="false" aria-controls="mmMenu" onclick="toggleMenu(event)">
            <span class="line line1"></span><span class="line line2"></span>
          </button>
        </div>
      </div>
    </div>
  </header>
  <div class="mm-menu" id="mmMenu" aria-hidden="true" role="dialog" aria-label="Seitenmenü">
    <div class="mm-menu-top">
      <a href="{p}de/" class="mm-menu-logo" aria-label="Moses Mastery Startseite"><img src="{p}asset/logo.webp" alt="" width="256" height="256"><span>Moses Mastery</span></a>
      <button type="button" class="mm-menu-close" aria-label="Menü schließen" onclick="toggleMenu(event)"><i class="fa-solid fa-xmark" aria-hidden="true"></i></button>
    </div>
    <nav class="mm-menu-links" aria-label="Menü">
      {mob}
      <a href="{p}{en_url}" hreflang="en" lang="en" style="--i:4">English version</a>
      <a href="{p}audit.html" class="mm-menu-cta" style="--i:5">Gratis Store-Scan <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a>
    </nav>
    <div class="mm-menu-foot">
      <div class="mm-menu-soc">{"".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{l}">{s}</a>' for l, s, i, u in SOCIALS)}</div>
      <p>&copy; Moses Mastery 2026</p>
    </div>
  </div>
  <!-- /mm-header -->'''

def footer_de(p):
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{l}"><i class="{i}" aria-hidden="true"></i></a>' for l, s, i, u in SOCIALS)
    sv = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in ((p + "de/shopify-agentur/", "Shopify Agentur &amp; Webdesign"), (p + "de/shopify-seo-agentur/", "Shopify SEO Agentur"), (p + "de/shopify-conversion-optimierung/", "Conversion-Optimierung"), (p + "de/meta-google-werbung-shopify/", "Meta- &amp; Google-Werbung"), (p + "de/ki-automatisierung-shopify/", "KI-Automatisierung"), (p + "de/google-merchant-center-hilfe/", "Google Merchant Center"), (p + "de/etsy-seo-und-shop-optimierung/", "Etsy SEO")))
    co = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in ((p + "de/", "Start"), (p + "de/kontakt/", "Kontakt"), (p + "audit.html", "Kostenloser Store-Scan"), (p + "index.html", "English version")))
    return f'''<!-- mm-footer -->
  <footer class="mm-foot">
    <div class="mm-foot-in">
      <div class="mm-foot-brand">
        <a href="{p}de/" class="mm-foot-logo" aria-label="Moses Mastery Startseite"><img src="{p}asset/logo.webp" alt="" width="256" height="256" loading="lazy"><span>Moses<br>Mastery</span></a>
        <p class="mm-foot-tag">Shopify Design, Wachstum und KI für E-Commerce-Marken.</p>
        <address class="mm-foot-contact">
          <span>Kontakt</span>
          <a href="mailto:mosesdanielmanagement@gmail.com">mosesdanielmanagement@gmail.com</a>
          <a href="tel:+15818095630">+1 (581) 809-5630</a>
        </address>
        <div class="mm-foot-soc">{soc}</div>
      </div>
      <nav class="mm-foot-col" aria-label="Unternehmen"><h3>Unternehmen</h3><ul>{co}</ul></nav>
      <nav class="mm-foot-col" aria-label="Leistungen"><h3>Leistungen</h3><ul>{sv}</ul></nav>
      <nav class="mm-foot-col" aria-label="Rechtliches"><h3>Rechtliches</h3><ul><li><a href="{p}privacy.html">Datenschutz (Englisch)</a></li><li><a href="{p}terms.html">Bedingungen (Englisch)</a></li><li><a href="{p}refund-policy.html">Rückerstattung (Englisch)</a></li><li><a href="{p}cookie-policy.html">Cookies (Englisch)</a></li></ul></nav>
      <div class="mm-foot-col mm-foot-book"><h3>Sprechen wir</h3><p>Sie haben einen Shop, der wachsen soll? Starten Sie den kostenlosen Scan.</p><a class="mm-foot-btn" href="{p}audit.html">Zum Gratis-Scan <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></a></div>
    </div>
    <div class="mm-foot-bar"><p>&copy; 2026 Moses Mastery. Alle Rechte vorbehalten.</p><button type="button" class="mm-totop" aria-label="Nach oben" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">Nach oben <i class="fa-solid fa-arrow-up" aria-hidden="true"></i></button></div>
  </footer>
  <!-- /mm-footer -->'''
