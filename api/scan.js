// supabase/functions/scan/index.ts
var UA = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Mobile Safari/537.36 (compatible; MosesMasteryScanner/2.0; +https://www.mosesmastery.com)";
var ALLOW = ["https://www.mosesmastery.com", "https://mosesmastery.com", "https://kelarsco.github.io", "http://localhost", "http://127.0.0.1"];
var TOTAL_MS = 11e3;
function badHost(h) {
  h = (h || "").toLowerCase();
  if (!h || !h.includes(".") || /^(localhost|.*\.local|.*\.internal|.*\.localhost)$/.test(h)) return true;
  if (/^\[/.test(h) || h.includes(":")) return true;
  const m = h.match(/^(\d+)\.(\d+)\.(\d+)\.(\d+)$/);
  if (m) {
    const a = +m[1], b = +m[2];
    if (a === 10 || a === 127 || a === 0 || a === 169 && b === 254 || a === 172 && b >= 16 && b <= 31 || a === 192 && b === 168 || a >= 224) return true;
  }
  return false;
}
async function get(url, max = 9e5, ms = 6e3) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), ms);
  const t0 = Date.now();
  try {
    const r = await fetch(url, { signal: ctl.signal, redirect: "follow", headers: { "User-Agent": UA, Accept: "text/html,application/xhtml+xml", "Accept-Language": "en-US,en;q=0.9" } });
    const ttfb = Date.now() - t0;
    const fin = new URL(r.url);
    if (badHost(fin.hostname) || !/^https?:$/.test(fin.protocol)) return null;
    if (!r.ok) return null;
    const ct = r.headers.get("content-type") || "";
    if (!/html|xml/i.test(ct) || !r.body) return null;
    const rd = r.body.getReader();
    const dec = new TextDecoder();
    let out = "", n = 0;
    while (true) {
      const { done, value } = await rd.read();
      if (done) break;
      n += value.length;
      out += dec.decode(value, { stream: true });
      if (n > max || /<\/body>/i.test(out.slice(-400))) {
        ctl.abort();
        break;
      }
    }
    const password = /^\/password\/?$/.test(fin.pathname) || /<form[^>]+action=["'][^"']*\/password["']/i.test(out);
    return { html: out, url: r.url, ttfb, bytes: n, password };
  } catch (_) {
    return null;
  } finally {
    clearTimeout(t);
  }
}
async function probe(url, ms = 3e3) {
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), ms);
  try {
    const r = await fetch(url, { signal: ctl.signal, redirect: "follow", headers: { "User-Agent": UA } });
    const ok = r.ok && !badHost(new URL(r.url).hostname);
    try {
      await r.body?.cancel();
    } catch (_) {
    }
    return ok;
  } catch (_) {
    return false;
  } finally {
    clearTimeout(t);
  }
}
var pct = (items) => items.length ? Math.round(items.filter((i) => i.ok).length / items.length * 100) : 0;
function analyzeHome(html) {
  const h = html.toLowerCase();
  const has = (re) => re.test(h);
  const trust = [
    { label: "Contact page or contact details", ok: has(/href=["'][^"']*contact/) || has(/mailto:|tel:/) },
    { label: "About page", ok: has(/href=["'][^"']*(about|our-story|story)/) },
    { label: "Refund / returns policy linked", ok: has(/(refund|return)[-_ ]?(policy|polic)|policies\/refund|returns?[-_ ]?(and|&)?[-_ ]?exchange/) },
    { label: "Shipping policy linked", ok: has(/shipping[-_ ]?(policy|info|and)|policies\/shipping|delivery[-_ ]?(info|policy)/) },
    { label: "Privacy policy and terms linked", ok: has(/privacy/) && has(/terms/) },
    { label: "Payment methods shown (Visa, PayPal, Shop Pay...)", ok: has(/visa|mastercard|paypal|amex|shop[ _-]?pay|apple[ _-]?pay|klarna|afterpay|google[ _-]?pay/) },
    { label: "Reviews or ratings app detected", ok: has(/judge\.me|loox|yotpo|stamped|okendo|trustpilot|reviews\.io|junip|rivyo|ali-?reviews|shopper-approved/) },
    { label: "Social profiles linked", ok: has(/instagram\.com|facebook\.com|tiktok\.com|twitter\.com|x\.com|pinterest\./) }
  ];
  const conv = [
    { label: "Clear shop / buy button", ok: has(/add to (cart|bag|basket)|buy now|shop now|shop all|shop the/) },
    { label: "Product search available", ok: has(/type=["']search|name=["']q["']|predictive-search|search-form|search-modal/) },
    { label: "Email signup / newsletter capture", ok: has(/newsletter|klaviyo|mailchimp|omnisend|privy|subscribe|type=["']email/) },
    { label: "Shipping, returns or guarantee message", ok: has(/free shipping|free delivery|free returns|money[- ]back|guarantee|easy returns|days? (return|refund)/) },
    { label: "Offer or urgency message", ok: has(/\d+% off|sale|limited|ends (soon|today|in)|save \d|bundle|discount|code/) },
    { label: "Cart link present", ok: has(/href=["'][^"']*\/cart/) },
    { label: "Prominent buttons / calls to action", ok: (h.match(/class=["'][^"']*(button|btn)/g) || []).length >= 2 }
  ];
  const ld = /"@type"\s*:\s*"(organization|store|website)"/.test(h);
  const shopify = /cdn\.shopify\.com|shopify\.theme|myshopify\.com|shopify-section/.test(h);
  const m = html.match(/href=["']([^"'#?]*\/products\/[^"'#?]+)["']/i);
  return { trust: { score: pct(trust), items: trust }, conversion: { score: pct(conv), items: conv }, shopify, hasOrgSchema: ld, productPath: m ? m[1] : null };
}
function analyzeProduct(html) {
  const h = html.toLowerCase();
  const blocks = [...html.matchAll(/<script[^>]+application\/ld\+json[^>]*>([\s\S]*?)<\/script>/gi)].map((x) => x[1]);
  let prod = null;
  const walk = (o) => {
    if (!o || prod) return;
    if (Array.isArray(o)) return o.forEach(walk);
    if (typeof o === "object") {
      const t = o["@type"];
      if (t === "Product" || Array.isArray(t) && t.includes("Product")) {
        prod = o;
        return;
      }
      if (o["@graph"]) walk(o["@graph"]);
    }
  };
  for (const b of blocks) {
    try {
      walk(JSON.parse(b));
    } catch (_) {
    }
  }
  const imgs = [...html.matchAll(/<img\b[^>]*>/gi)].map((x) => x[0]);
  const withAlt = imgs.filter((i) => /\balt=["'][^"']{3,}/i.test(i)).length;
  const desc = metaDesc(html);
  const items = [
    { label: "Product structured data (schema.org Product)", ok: !!prod },
    { label: "Price and availability in structured data", ok: !!(prod && prod.offers) },
    { label: "Star rating in structured data", ok: !!(prod && prod.aggregateRating) },
    { label: "One clear H1 heading", ok: (h.match(/<h1[\s>]/g) || []).length === 1 },
    { label: "Meta description of a good length", ok: desc.length >= 50 && desc.length <= 170 },
    { label: "Share image (og:image) set", ok: /property=["']og:image/.test(h) },
    { label: "Most product images have alt text", ok: imgs.length > 0 && withAlt / imgs.length >= 0.7 },
    { label: "Canonical URL set", ok: /rel=["']canonical/.test(h) }
  ];
  return { score: pct(items), items };
}
function metaDesc(html) {
  const a = html.match(/<meta[^>]+name=["']description["'][^>]*content=["']([^"']*)["']/i);
  const b = html.match(/<meta[^>]+content=["']([^"']*)["'][^>]*name=["']description["']/i);
  return ((a || b || [])[1] || "").trim();
}
function analyzeSeo(html, x) {
  const h = html.toLowerCase();
  const title = ((html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || "").replace(/\s+/g, " ").trim();
  const desc = metaDesc(html);
  const imgs = [...html.matchAll(/<img\b[^>]*>/gi)].map((m) => m[0]);
  const withAlt = imgs.filter((i) => /\balt=["'][^"']{3,}/i.test(i)).length;
  const items = [
    { label: "Page title of a good length (20 to 65 characters)", ok: title.length >= 20 && title.length <= 65 },
    { label: "Meta description of a good length (70 to 160 characters)", ok: desc.length >= 70 && desc.length <= 160 },
    { label: "One clear H1 heading on the homepage", ok: (h.match(/<h1[\s>]/g) || []).length === 1 },
    { label: "Canonical URL set", ok: /rel=["']canonical/.test(h) },
    { label: "Page language set", ok: /<html[^>]+\blang=["'][a-z]/i.test(html) },
    { label: "Share title and image set (Open Graph)", ok: /property=["']og:title/.test(h) && /property=["']og:image/.test(h) },
    { label: "Page is allowed in search (no noindex)", ok: !/<meta[^>]+name=["']robots["'][^>]*noindex/.test(h) },
    { label: "Structured data found (schema.org)", ok: /application\/ld\+json/.test(h) },
    ...imgs.length ? [{ label: "Most images have alt text", ok: withAlt / imgs.length >= 0.7 }] : [],
    { label: "XML sitemap found", ok: x.sitemap },
    { label: "robots.txt found", ok: x.robots }
  ];
  return { score: pct(items), items };
}
function analyzeMobile(html) {
  const h = html.toLowerCase();
  const vp = (h.match(/<meta[^>]+name=["']viewport["'][^>]*>/) || [""])[0];
  const imgs = [...html.matchAll(/<img\b[^>]*>/gi)].map((m) => m[0]);
  const items = [
    { label: "Mobile viewport set (width=device-width)", ok: /width\s*=\s*device-width/.test(vp) },
    { label: "Visitors can pinch to zoom", ok: !!vp && !/user-scalable\s*=\s*(no|0)|maximum-scale\s*=\s*1(\.0)?(?![0-9])/.test(vp) }
  ];
  if (imgs.length) items.push({ label: "Images adapt to the screen size (srcset)", ok: imgs.filter((i) => /\bsrcset=/i.test(i)).length / imgs.length >= 0.5 });
  if (imgs.length >= 4) items.push({ label: "Images below the top load lazily", ok: imgs.filter((i) => /\bloading=["']lazy/i.test(i)).length / imgs.length >= 0.4 });
  return { score: pct(items), items };
}
function analyzeTech(html, x) {
  let host = "";
  let https = false;
  try {
    const u = new URL(x.url);
    host = u.hostname.replace(/^www\./, "");
    https = u.protocol === "https:";
  } catch (_) {
  }
  const tags = [...html.matchAll(/<script\b[^>]*>/gi)].map((m) => m[0]);
  const third = tags.filter((t) => {
    const s = (t.match(/\bsrc=["']([^"']+)["']/i) || [])[1];
    if (!s) return false;
    try {
      const hh = new URL(s, x.url).hostname.replace(/^www\./, "");
      return !(hh === host || hh.endsWith("." + host) || /(^|\.)shopify(cdn|svc)?\.com$/.test(hh));
    } catch (_) {
      return false;
    }
  }).length;
  const headEnd = html.search(/<\/head>/i);
  const head = headEnd > 0 ? html.slice(0, headEnd) : html.slice(0, 2e4);
  const blocking = [...head.matchAll(/<script\b[^>]*\bsrc=[^>]*>/gi)].map((m) => m[0]).filter((t) => !/\b(async|defer)\b/i.test(t) && !/type=["']module/i.test(t)).length;
  const mixed = https && /<(script|img|link|iframe)\b[^>]+\b(src|href)=["']http:\/\//i.test(html);
  const items = [
    { label: "Store is served over secure HTTPS", ok: https },
    { label: "Server answers quickly (under 1 second)", ok: x.ttfb > 0 && x.ttfb < 1e3 },
    { label: "Homepage HTML is a sensible size (under 500 KB)", ok: x.bytes < 5e5 },
    { label: "Limited third-party scripts (15 or fewer)", ok: third <= 15 },
    { label: "Few render-blocking scripts in the head (3 or fewer)", ok: blocking <= 3 },
    { label: "No insecure (http) files on the page", ok: !mixed }
  ];
  return { score: pct(items), items };
}
function analyzeTools(html) {
  const h = html.toLowerCase();
  const items = [
    { label: "Analytics detected", ok: /googletagmanager\.com|google-analytics\.com|gtag\(|plausible\.io|cdn\.segment\.com|mixpanel|hotjar|clarity\.ms|fullstory|heap-?analytics|triplewhale|northbeam/.test(h) },
    { label: "Ad pixel detected", ok: /connect\.facebook\.net|fbq\(|facebook\.com\/tr|analytics\.tiktok\.com|ttq\.|sc-static\.net\/scevent|s\.pinimg\.com\/ct|googleadservices\.com|googleads\.g\.doubleclick/.test(h) },
    { label: "Email / SMS capture tool detected", ok: /klaviyo|omnisend|mailchimp|privy|attentive|postscript|smsbump|sendlane|mailerlite|getdrip|justuno|optinmonster|popupsmart|name=["']contact\[email\]/.test(h) },
    { label: "Reviews app detected", ok: /judge\.me|loox|yotpo|stamped|okendo|junip|trustpilot|reviews\.io|rivyo|ali-?reviews|shopper-approved|fera\.ai|air-reviews/.test(h) }
  ];
  return { score: pct(items), items };
}
async function scan(raw) {
  let u;
  try {
    u = new URL(/^https?:\/\//i.test(raw) ? raw : "https://" + raw);
  } catch (_) {
    return { ok: false, error: "bad_url" };
  }
  if (!/^https?:$/.test(u.protocol) || badHost(u.hostname)) return { ok: false, error: "bad_url" };
  const t0 = Date.now();
  const [home, robots, sitemap] = await Promise.all([get(u.origin + "/"), probe(u.origin + "/robots.txt"), probe(u.origin + "/sitemap.xml")]);
  if (!home) return { ok: false, error: "unreachable" };
  if (home.password) return { ok: false, error: "password" };
  const a = analyzeHome(home.html);
  const out = {
    ok: true,
    shopify: a.shopify,
    trust: a.trust,
    conversion: a.conversion,
    product: null,
    productUrl: null,
    seo: analyzeSeo(home.html, { sitemap, robots }),
    mobile: analyzeMobile(home.html),
    tech: analyzeTech(home.html, { url: home.url, ttfb: home.ttfb, bytes: home.bytes }),
    tools: analyzeTools(home.html)
  };
  if (a.productPath) {
    try {
      const pu = new URL(a.productPath, home.url).toString();
      const p = await get(pu, 7e5, 4e3);
      if (p) {
        out.product = analyzeProduct(p.html);
        out.productUrl = pu;
      }
    } catch (_) {
    }
  }
  out.ms = Date.now() - t0;
  return out;
}
async function scanWithin(raw) {
  return await Promise.race([scan(raw), new Promise((ok) => setTimeout(() => ok({ ok: false, error: "timeout" }), TOTAL_MS))]);
}
if (typeof Deno !== "undefined") {
  Deno.serve(async (req) => {
    const origin = req.headers.get("origin") || "";
    const okOrigin = ALLOW.some((o) => origin === o || origin.startsWith(o + ":"));
    const hdr = { "Access-Control-Allow-Origin": okOrigin ? origin : ALLOW[0], "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info", "Access-Control-Allow-Methods": "POST, OPTIONS", Vary: "Origin", "Content-Type": "application/json" };
    if (req.method === "OPTIONS") return new Response("ok", { headers: hdr });
    if (!okOrigin) return new Response(JSON.stringify({ ok: false, error: "forbidden" }), { status: 403, headers: hdr });
    try {
      const b = await req.json();
      const r = await scanWithin(String(b.url || "").slice(0, 300));
      return new Response(JSON.stringify(r), { headers: hdr });
    } catch (_) {
      return new Response(JSON.stringify({ ok: false, error: "bad_request" }), { status: 400, headers: hdr });
    }
  });
}

// tools/_b/scan_entry.ts
var ALLOW2 = ["https://www.mosesmastery.com", "https://mosesmastery.com", "http://localhost", "http://127.0.0.1"];
var TOTAL_MS2 = 12e3;
module.exports = async (req, res) => {
  res.setHeader("Content-Type", "application/json");
  res.setHeader("Cache-Control", "no-store");
  const origin = String(req.headers.origin || "");
  if (origin && !ALLOW2.some((o) => origin === o || origin.startsWith(o + ":"))) {
    res.statusCode = 403;
    return res.end(JSON.stringify({ ok: false, error: "forbidden" }));
  }
  if (req.method !== "POST") {
    res.statusCode = 405;
    return res.end(JSON.stringify({ ok: false, error: "bad_request" }));
  }
  try {
    const b = typeof req.body === "string" ? JSON.parse(req.body) : req.body || {};
    const r = await Promise.race([scan(String(b.url || "").slice(0, 300)), new Promise((ok) => setTimeout(() => ok({ ok: false, error: "timeout" }), TOTAL_MS2))]);
    res.statusCode = 200;
    return res.end(JSON.stringify(r));
  } catch (_) {
    res.statusCode = 400;
    return res.end(JSON.stringify({ ok: false, error: "bad_request" }));
  }
};
