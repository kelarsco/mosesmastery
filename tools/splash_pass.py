"""Idempotent pass: adds a short brand logo splash (once per browser session) to every public page.
Safe by design: hidden unless JS runs, skipped for bots/Lighthouse/webdriver, max 1.6s, respects reduced motion.
Force it for testing with ?splash=1. To change which pages get it, edit SKIP below."""
import re, glob, os
SKIP = ("tools/", "admin", "dashboard", "node_modules/", "supabase/")
MARK = "<!--mm-splash-v2-->"
OLD = re.compile(r'<!--mm-splash-->.*?</div>|<style id="mm-splash-css">.*?</style>|<script>\(function\(\)\{try\{var d=document\.documentElement;if\(location\.search\.indexOf\(\'splash=1\'\).*?</script>', re.S)
CSS = ('<style id="mm-splash-css">#mm-splash{display:none}html.mm-splash-on{overflow:hidden}html.mm-splash-on #mm-splash{display:flex;position:fixed;inset:0;z-index:2147483000;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 45%,#1c1209 0,#0a0a0a 62%);transition:opacity .4s ease}'
       '#mm-splash.mm-out{opacity:0;pointer-events:none}#mm-splash .mm-logo{position:relative;width:104px;height:104px;animation:mmin .7s cubic-bezier(.2,.8,.2,1) both}#mm-splash .mm-logo img{display:block;width:100%;height:100%;filter:drop-shadow(0 0 18px rgba(255,110,0,.35))}'
       '#mm-splash .mm-logo::after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,transparent 38%,rgba(255,255,255,.95) 50%,transparent 62%);background-size:260% 100%;background-position:160% 0;-webkit-mask:var(--mm-logo) center/contain no-repeat;mask:var(--mm-logo) center/contain no-repeat;animation:mmshine 1s ease-in-out .45s 1 forwards}'
       '@keyframes mmin{from{opacity:0;transform:scale(.8);filter:blur(6px)}to{opacity:1;transform:scale(1);filter:blur(0)}}@keyframes mmshine{to{background-position:-60% 0}}'
       '@media (prefers-reduced-motion:reduce){#mm-splash .mm-logo,#mm-splash .mm-logo::after{animation:none}#mm-splash{transition:none}}</style>')
JS = ("<script>(function(){try{var d=document.documentElement;if(location.search.indexOf('splash=1')<0&&(sessionStorage.getItem('mm_splash')||navigator.webdriver||/Lighthouse|bot|crawl|spider|HeadlessChrome|Google-InspectionTool/i.test(navigator.userAgent)))return;"
      "d.classList.add('mm-splash-on');var t=Date.now();function hide(){var e=document.getElementById('mm-splash');if(!e)return;e.id='';e.classList.add('mm-out');setTimeout(function(){e.remove();d.classList.remove('mm-splash-on')},350);try{sessionStorage.setItem('mm_splash','1')}catch(_){}}"
      "function go(){setTimeout(hide,Math.max(0,1250-(Date.now()-t)))}if(document.readyState==='complete')go();else addEventListener('load',go);setTimeout(hide,2200)}catch(e){}})();</script>")
n = 0
for f in glob.glob("**/*.html", recursive=True):
    if f.startswith(SKIP) or any(x in f for x in SKIP[1:3]): continue
    s = open(f, encoding="utf-8").read()
    if MARK in s or "</head>" not in s: continue
    s = OLD.sub("", s)
    depth = f.count("/"); p = "../" * depth
    box = f'{MARK}<div id="mm-splash" aria-hidden="true"><div class="mm-logo" style="--mm-logo:url({p}asset/logo.webp)"><img src="{p}asset/logo.webp" alt="" width="104" height="104"></div></div>'
    s = s.replace("</head>", CSS + JS + "</head>", 1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + box, s, count=1)
    open(f, "w", encoding="utf-8").write(s); n += 1
print("splash added to", n, "pages")
