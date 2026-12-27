"""Case study picture cards, shared by the home page, projects.html and /case-studies/ (used by build_blog.py).
Only entries with "published": true in tools/case_studies.json appear, in the "card" order below; new ones are added at the end."""
import html, json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CASES = [c for c in json.load(open(os.path.join(ROOT, "tools", "case_studies.json"), encoding="utf-8"))["cases"] if c.get("published")]
_e = lambda t: html.escape(str(t))

def cards(p, tag="h3"):
    out = ""
    for i, c in enumerate(CASES):
        d = c.get("card", {})
        pic = (f'<span class="csx-pic"><img src="{p}{c["screenshot"]}" alt="{_e(c["name"])} Shopify store" width="1200" height="800" '
               + ('loading="eager" fetchpriority="high"' if tag == "h2" and i == 0 else 'loading="lazy"') + ' decoding="async"></span>') if c.get("screenshot") else ""
        meta = f'<span>{_e(c["name"])}</span>' + (f'<span>{_e(c["country"])}</span>' if c.get("country") and c["country"] not in c.get("title", "") and pic else "")
        out += (f'<a class="csx-card{"" if pic else " csx-plain"}" href="{p}case-studies/{c["slug"]}/">{pic}<span class="csx-body"><span class="csx-meta">{meta}</span>'
                f'<{tag}>{_e(d.get("title") or c.get("title") or c["summary"])}</{tag}><span class="csx-tx">{_e(d.get("text") or c["summary"])}</span>'
                f'<span class="csx-go">Read the case study <i aria-hidden="true">&rarr;</i></span></span></a>\n')
    return f'<div class="csx-grid">\n{out}</div>'

def section(p):
    return f'''<!-- mm-cases -->
  <section class="csx" id="case-studies" aria-labelledby="csx-h">
    <div class="csx-head">
      <div><h2 id="csx-h" class="mm-h">Case studies</h2>
      <p class="csx-lead">Where each store started and the work we did on it.</p></div>
      <a class="csx-all" href="{p}case-studies/">See all case studies</a>
    </div>
    {cards(p)}
  </section>
  <!-- /mm-cases -->'''

def refresh(t):
    """Replace the case study section in a root page (index.html, projects.html)."""
    return re.sub(r"<!-- mm-cases -->.*?<!-- /mm-cases -->", lambda m: section(""), t, flags=re.S)
