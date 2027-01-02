"""Original illustrated cover art (660x630) for articles without a stock photo. No third party material.
Run:  python3 tools/cover_art.py   -> writes tools/cover-photos/<slug>.jpg.  Colours: logo black, white, orange gradient only."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG = "background:linear-gradient(150deg,#ff5b00 0%,#ff8a00 55%,#ffc400 100%)"
SH = "filter:drop-shadow(0 22px 30px rgba(60,20,0,.35))"
def bar(w, h=16, c="#e7e7e7"): return f'<i style="display:block;width:{w}px;height:{h}px;border-radius:9px;background:{c}"></i>'

def box(x, y, w, h, top="#fff", side="#ffe1c2", tape="#17110c"):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{side};border-radius:10px;{SH}">'
            f'<div style="position:absolute;left:0;top:0;width:100%;height:34%;background:{top};border-radius:10px 10px 0 0"></div>'
            f'<div style="position:absolute;left:42%;top:0;width:16%;height:34%;background:{tape}"></div>'
            f'<div style="position:absolute;left:12%;bottom:18%;width:34%;height:10px;border-radius:6px;background:#17110c33"></div></div>')

ART = {
"bigcommerce-open-payment-provider-fee": f'''
 <div style="position:absolute;left:60px;top:110px;width:430px;height:270px;border-radius:26px;background:#17110c;{SH};transform:rotate(-7deg)">
  <div style="height:56px;background:#ffc400;margin-top:44px"></div>
  <div style="display:flex;gap:14px;padding:34px 40px">{bar(120,18,"#ffffff88")}{bar(80,18,"#ffffff55")}</div></div>
 <div style="position:absolute;right:44px;bottom:70px;width:250px;height:250px;border-radius:50%;background:#fff;{SH};display:flex;align-items:center;justify-content:center;font:800 104px/1 Inter,Arial,sans-serif;color:#ff5b00">%</div>''',
"bigcommerce-to-shopify-seo-redirects": f'''
 <div style="position:absolute;left:44px;top:90px;width:250px;height:300px;border-radius:22px;background:#fff;{SH}"><div style="height:50px;background:#17110c;border-radius:22px 22px 0 0"></div><div style="padding:26px;display:flex;flex-direction:column;gap:16px">{bar(170,18)}{bar(120,14)}{bar(150,14)}</div></div>
 <div style="position:absolute;right:44px;bottom:90px;width:250px;height:300px;border-radius:22px;background:#fff;{SH}"><div style="height:50px;background:#ff5b00;border-radius:22px 22px 0 0"></div><div style="padding:26px;display:flex;flex-direction:column;gap:16px">{bar(170,18)}{bar(120,14)}{bar(150,14)}</div></div>
 <svg style="position:absolute;left:0;top:0" width="660" height="630"><path d="M240 420 C 300 500, 360 500, 400 440" fill="none" stroke="#17110c" stroke-width="14" stroke-linecap="round"/><path d="M380 412 L410 444 L372 458" fill="none" stroke="#17110c" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>''',
"bigcommerce-to-shopify-what-transfers": f'''
 <div style="position:absolute;left:110px;top:90px;width:430px;height:450px;border-radius:26px;background:#fff;{SH};padding:40px 40px;display:flex;flex-direction:column;gap:30px">
  <div style="display:flex;gap:22px;align-items:center"><i style="display:block;width:46px;height:46px;border-radius:12px;background:#ff5b00"></i>{bar(220,20)}</div>
  <div style="display:flex;gap:22px;align-items:center"><i style="display:block;width:46px;height:46px;border-radius:12px;background:#ff5b00"></i>{bar(170,20)}</div>
  <div style="display:flex;gap:22px;align-items:center"><i style="display:block;width:46px;height:46px;border-radius:12px;background:#ff5b00"></i>{bar(240,20)}</div>
  <div style="display:flex;gap:22px;align-items:center"><i style="display:block;width:46px;height:46px;border-radius:12px;background:#17110c22;border:4px dashed #17110c66"></i>{bar(190,20)}</div></div>''',
"sell-to-germany-and-eu-from-shopify": f'''
 <svg style="position:absolute;left:0;top:0" width="660" height="630"><path d="M70 520 C 180 330, 330 330, 430 200" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="4 20" stroke-linecap="round"/>
 <g transform="translate(430,110)"><path d="M0 90 C0 40 90 40 90 90 C90 125 45 160 45 190 C45 160 0 125 0 90Z" fill="#17110c" style="{SH}"/><circle cx="45" cy="88" r="20" fill="#fff"/></g></svg>
 {box(60,330,220,190)}{box(230,250,190,170,side="#fff",top="#ffd2a6")}{box(340,400,230,170,top="#17110c",side="#fff",tape="#ff5b00")}''',
"shopify-product-images-size-and-format": f'''
 <div style="position:absolute;left:70px;top:70px;width:520px;height:470px;border-radius:26px;background:#fff;{SH}">
  <div style="position:absolute;inset:34px;border:6px solid #17110c;border-radius:10px;background:linear-gradient(160deg,#fff1e2,#ffd7b0)"></div>
  <div style="position:absolute;left:232px;top:122px;width:66px;height:40px;background:#17110c;border-radius:10px 10px 0 0"></div>
  <div style="position:absolute;left:200px;top:158px;width:130px;height:210px;background:linear-gradient(90deg,#ff5b00,#ff9a00);border-radius:22px"></div>
  <div style="position:absolute;left:222px;top:222px;width:86px;height:80px;background:#fff;border-radius:8px"></div>
  <div style="position:absolute;left:236px;top:238px;width:58px;height:10px;background:#17110c;border-radius:6px"></div>
  <div style="position:absolute;left:236px;top:262px;width:40px;height:10px;background:#17110c55;border-radius:6px"></div></div>
 <div style="position:absolute;right:58px;bottom:62px;width:110px;height:110px;border-radius:50%;background:#17110c;{SH};display:flex;align-items:center;justify-content:center">
  <svg width="58" height="58" viewBox="0 0 48 48" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="12" width="32" height="24" rx="4"/><circle cx="24" cy="24" r="7"/><path d="M17 12l2-4h10l2 4"/></svg></div>''',
"shopify-product-structured-data": f'''
 <div style="position:absolute;left:60px;top:80px;width:540px;height:440px;border-radius:26px;background:#17110c;{SH};padding:38px 42px">
  <div style="display:flex;gap:10px;margin-bottom:30px"><i style="width:16px;height:16px;border-radius:50%;background:#ff5b00"></i><i style="width:16px;height:16px;border-radius:50%;background:#ffc400"></i><i style="width:16px;height:16px;border-radius:50%;background:#fff"></i></div>
  <div style="font:700 70px/1 monospace;color:#ff8a00;margin-bottom:22px">{{ }}</div>
  <div style="display:flex;flex-direction:column;gap:20px">
   <div style="display:flex;gap:16px">{bar(90,18,"#ff8a00")}{bar(190,18,"#fff")}</div>
   <div style="display:flex;gap:16px;padding-left:34px">{bar(70,18,"#ffc400")}{bar(150,18,"#ffffff88")}</div>
   <div style="display:flex;gap:16px;padding-left:34px">{bar(110,18,"#ffc400")}{bar(110,18,"#ffffff88")}</div>
   <div style="display:flex;gap:16px">{bar(90,18,"#ff8a00")}{bar(140,18,"#fff")}</div></div></div>
 <div style="position:absolute;right:28px;top:34px;background:#fff;border-radius:99px;padding:16px 30px;font:800 34px/1 Inter,Arial,sans-serif;color:#17110c;{SH}">Price</div>
 <div style="position:absolute;right:60px;bottom:40px;background:#ffc400;border-radius:99px;padding:16px 30px;font:800 34px/1 Inter,Arial,sans-serif;color:#17110c;{SH}">In stock</div>''',
"shopify-google-analytics-4-setup": f'''
 <div style="position:absolute;left:60px;top:70px;width:540px;height:490px;border-radius:26px;background:#fff;{SH};padding:40px 44px">
  <div style="display:flex;gap:12px;align-items:center;margin-bottom:34px"><i style="width:26px;height:26px;border-radius:7px;background:#ff5b00"></i>{bar(150,16,"#17110c")}</div>
  <div style="display:flex;flex-direction:column;gap:22px;align-items:center">
   <i style="display:block;width:452px;height:62px;border-radius:14px;background:#17110c"></i>
   <i style="display:block;width:372px;height:62px;border-radius:14px;background:#ff5b00"></i>
   <i style="display:block;width:292px;height:62px;border-radius:14px;background:#ff9a00"></i>
   <i style="display:block;width:212px;height:62px;border-radius:14px;background:#ffc400"></i></div>
  <div style="display:flex;gap:14px;margin-top:30px;justify-content:center">{bar(120,14)}{bar(80,14)}{bar(100,14)}</div></div>''',
"how-to-choose-a-shopify-theme": f'''
 <div style="position:absolute;left:50px;top:80px;width:560px;height:430px;border-radius:22px;background:#fff;{SH};overflow:hidden">
  <div style="height:54px;background:#17110c;display:flex;align-items:center;padding:0 22px;gap:10px"><i style="width:14px;height:14px;border-radius:50%;background:#ff5b00"></i><i style="width:14px;height:14px;border-radius:50%;background:#ffc400"></i><i style="width:14px;height:14px;border-radius:50%;background:#fff"></i></div>
  <div style="padding:26px 30px;display:grid;grid-template-columns:1.3fr 1fr;gap:22px">
   <div style="height:150px;border-radius:14px;background:linear-gradient(135deg,#ff5b00,#ffc400)"></div>
   <div style="display:flex;flex-direction:column;gap:16px;padding-top:10px">{bar(170,22,"#17110c")}{bar(140,14)}{bar(160,14)}<i style="display:block;width:120px;height:40px;border-radius:99px;background:#ff5b00"></i></div>
   <div style="height:110px;border-radius:14px;background:#f1f1f1"></div><div style="height:110px;border-radius:14px;background:#f1f1f1"></div></div></div>
 <div style="position:absolute;right:36px;bottom:50px;display:flex;gap:0;{SH}">
  <i style="display:block;width:84px;height:84px;border-radius:50%;background:#17110c;border:6px solid #fff"></i>
  <i style="display:block;width:84px;height:84px;border-radius:50%;background:#ff5b00;border:6px solid #fff;margin-left:-22px"></i>
  <i style="display:block;width:84px;height:84px;border-radius:50%;background:#ffc400;border:6px solid #fff;margin-left:-22px"></i></div>''',
}
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 660, "height": 630})
        for slug, art in ART.items():
            pg.set_content(f'<body style="margin:0;width:660px;height:630px;position:relative;overflow:hidden;{BG}"><div style="position:absolute;inset:0;transform-origin:100% 50%;transform:scale(.78) translateX(-8px)">{art}</div></body>')
            pg.screenshot(path=os.path.join(ROOT, "tools", "cover-photos", slug + ".jpg"), type="jpeg", quality=92)
            print("art", slug)
        b.close()
