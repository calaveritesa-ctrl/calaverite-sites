import sys
from playwright.sync_api import sync_playwright
src, out, w = sys.argv[1], sys.argv[2], int(sys.argv[3])
full = (sys.argv[4] if len(sys.argv) > 4 else "full") == "full"
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": w, "height": 900 if w > 800 else 844}, device_scale_factor=1)
    pg.goto("file://" + src)
    pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>{i.loading='eager'})")
    h = pg.evaluate("document.body.scrollHeight")
    for y in range(0, h, 600):
        pg.evaluate(f"window.scrollTo(0,{y})"); pg.wait_for_timeout(120)
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(400)
    pg.wait_for_function("[...document.images].every(i=>i.complete)", timeout=30000)
    pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>0)))")
    pg.wait_for_timeout(600)
    pg.wait_for_timeout(1200)
    # full-page captures do not move scroll timelines: show scroll-driven / kinetic content in its landed state
    pg.add_style_tag(content=".vr-consent{display:none!important} .vr-sticky{display:none!important} .vr-sda{animation:none!important} .vr-kh{opacity:1!important}")
    pg.evaluate("document.querySelectorAll('video').forEach(v=>{v.pause()})")
    pg.wait_for_timeout(800)
    pg.wait_for_timeout(300)
    pg.screenshot(path=out, full_page=full)
    b.close()
