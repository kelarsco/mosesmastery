"""Idempotent entity pass over every built HTML page: sets founding date, location, service area and sameAs in JSON-LD.
Run after tools/build_blog.py. Facts come from the owner: founded March 2024, Lagos State Nigeria, serves USA, UK, Germany, Australia."""
import re, json, glob
SITE = "https://www.mosesmastery.com"
AREA = [{"@type": "Country", "name": n} for n in ("United States", "United Kingdom", "Germany", "Australia")]
LOC = {"@type": "PostalAddress", "addressRegion": "Lagos State", "addressCountry": "NG"}
SAME = ["https://www.linkedin.com/in/moses-daniel-onwen/", "https://www.linkedin.com/in/moses-daniel-89029b41b/", "https://www.instagram.com/moses__mastery", "https://x.com/moses_mastery", "https://t.me/moses_mastery"]
def fix(n):
    if isinstance(n, list): return [fix(x) for x in n]
    if not isinstance(n, dict): return n
    for k, v in list(n.items()):
        if k == "areaServed" and v == "Worldwide": n[k] = AREA
        else: n[k] = fix(v)
    i = str(n.get("@id", ""))
    if i.endswith("#org"):
        n["foundingDate"] = "2024-03"; n["address"] = LOC; n["areaServed"] = AREA
        n.setdefault("sameAs", [])
        n["sameAs"] = SAME + [u for u in n["sameAs"] if u not in SAME and "pin.it" not in u]
        n["description"] = "Moses Mastery is a Shopify design and growth agency founded in March 2024 and led by Moses Daniel, CEO. We work remotely from Lagos State, Nigeria with clients in the USA, UK, Germany, Australia etc."
    if i.endswith("#founder") or i.endswith("#person"):
        n["jobTitle"] = "Founder and CEO"; n["homeLocation"] = LOC
        n["sameAs"] = SAME + [u for u in n.get("sameAs", []) if u not in SAME]
    return n
pat = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)
changed = 0
for f in glob.glob("**/*.html", recursive=True):
    s = open(f, encoding="utf-8").read()
    def sub(m):
        try: d = json.loads(m.group(2))
        except Exception: return m.group(0)
        return m.group(1) + json.dumps(fix(d), ensure_ascii=False) + m.group(3)
    t = pat.sub(sub, s)
    if t != s: open(f, "w", encoding="utf-8").write(t); changed += 1
print("pages updated:", changed)
