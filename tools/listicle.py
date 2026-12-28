"""Best Shopify agencies for small stores: /best-shopify-agencies-for-small-stores/
The wording is Moses's own copy. While BODY is empty the page, its sitemap entry and every link to it are left out.
Rules: disclosure stays at the top, other agencies are named in plain text and never linked, no guarantees, no revenue
caps, and the audit price comes from tools/offer.py. Table headings become labels on phone cards.
When it goes live, also add its line to llms.txt by hand."""
SLUG = "best-shopify-agencies-for-small-stores"
PUBLISHED = UPDATED = ""   # ISO dates, set on publishing
TITLE = ""                 # browser and Google title
H1 = ""
DESC = ""
BODY = ""                  # HTML: disclosure, table, notes, FAQ. Links to our own pages start with ../
FAQS = []                  # (question, answer) pairs, word for word as shown in BODY
LINK = "best Shopify agencies for small stores"
FROM_POSTS = ("shopify-agency-or-freelancer", "shopify-store-design-cost", "shopify-cro-audit-cost")
READY = bool(BODY)
