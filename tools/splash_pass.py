"""Idempotent pass: adds a short brand logo splash (once per browser session) to every public page.
Safe by design: hidden unless JS runs, skipped for bots/Lighthouse/webdriver, max 1.6s, respects reduced motion.
Force it for testing with ?splash=1. To change which pages get it, edit SKIP below."""
import re, glob, os
SKIP = ("tools/", "admin", "dashboard", "node_modules/", "supabase/")
MARK = "<!--mm-splash-->"
CSS = ('<style id="mm-splash-css">#mm-splash{display:none}html.mm-splash-on{overflow:hidden}html.mm-splash-on #mm-splash{display:flex;position:fixed;inset:0;z-index:2147483000;align-items:center;justify-content:center;background:#0a0a0a;transition:opacity .35s ease}'
       '#mm-splash.mm-out{opacity:0;pointer-events:none}#mm-splash img{width:88px;height:88px;animation:mmp 1.1s ease-in-out infinite alternate}@keyframes mmp{from{transform:scale(.94);opacity:.85}to{transform:scale(1);opacity:1}}'
       '@media (prefers-reduced-motion:reduce){#mm-splash img{animation:none}#mm-splash{transition:none}}</style>')
JS = ("<script>(function(){try{var d=document.documentElement;if(location.search.indexOf('splash=1')<0&&(sessionStorage.getItem('mm_splash')||navigator.webdriver||/Lighthouse|bot|crawl|spider|HeadlessChrome|Google-InspectionTool/i.test(navigator.userAgent)))return;"
      "d.classList.add('mm-splash-on');var t=Date.now();function hide(){var e=document.getElementById('mm-splash');if(!e)return;e.id='';e.classList.add('mm-out');setTimeout(function(){e.remove();d.classList.remove('mm-splash-on')},350);try{sessionStorage.setItem('mm_splash','1')}catch(_){}}"
      "function go(){setTimeout(hide,Math.max(0,650-(Date.now()-t)))}if(document.readyState==='complete')go();else addEventListener('load',go);setTimeout(hide,1600)}catch(e){}})();</script>")
n = 0
for f in glob.glob("**/*.html", recursive=True):
    if f.startswith(SKIP) or any(x in f for x in SKIP[1:3]): continue
    s = open(f, encoding="utf-8").read()
    if MARK in s or "</head>" not in s: continue
    depth = f.count("/"); p = "../" * depth
    box = f'{MARK}<div id="mm-splash" aria-hidden="true"><img src="{p}asset/logo.webp" alt="" width="88" height="88"></div>'
    s = s.replace("</head>", CSS + JS + "</head>", 1)
    s = re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + box, s, count=1)
    open(f, "w", encoding="utf-8").write(s); n += 1
print("splash added to", n, "pages")
