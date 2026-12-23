#!/usr/bin/env python3
"""Clickable static DRAFT of the VÉRITÉ «المعرض» theme, built on render.py's environment.

Pages: index (home, ONYX hero), fragrances (collection), one page per fragrance, golden-guarantee.
Relative links only, local assets only, web-optimised WebP images, no video, cart = inline preview note.
Usage: python3 -I draft.py <theme_dir> <out_dir>
"""
import os, re, sys, shutil, urllib.parse
from PIL import Image

THEME_ARG, OUT_DIR = sys.argv[1], os.path.abspath(sys.argv[2])
HERE_ = os.path.dirname(os.path.abspath(__file__))
TMP = "/tmp/vdraft-render"

# ── reuse render.py's environment (everything before its page loop) ──
src = open(os.path.join(HERE_, "render.py"), encoding="utf-8").read()
src = src.split("which = sys.argv")[0]
sys.argv = ["render.py", THEME_ARG, TMP]
g = {"__file__": os.path.join(HERE_, "render.py"), "__name__": "render_draft"}
# Zid widget placeholder → nothing in the draft.
src = src.replace('"products/payment_widgets.jinja": \'<div style="border:1px dashed #e2e0da;padding:12px 14px;font-size:13px;color:#6b6963">[ودجت زد] tabby · tamara</div>\'',
                  '"products/payment_widgets.jinja": ""')
exec(compile(src, "render.py", "exec"), g)

THEME, IMG, P, by, ORDER, page = g["THEME"], g["IMG"], g["P"], g["by"], g["ORDER"], g["page"]
env, wrap, STORE = g["env"], g["wrap"], g["STORE"]

if os.path.isdir(OUT_DIR):
    shutil.rmtree(OUT_DIR)
os.makedirs(os.path.join(OUT_DIR, "img"))

# ── images: 01, 02, 04 per fragrance (transparent PNG → WebP, max 1600 px, q85). No 03. ──
SRC = "/mnt/user-data/outputs/verite/product-images"
NAME = {}
P = g["products"]   # the wrapped objects render.py's `by` points at
for p in P:
    latin = p["name"].split("—")[0].strip()
    NAME[p["slug"]] = latin.lower()
    files = []
    for v in ("01_main_bottle+sample", "02_front", "04_cap-detail"):
        s = os.path.join(SRC, latin, "gallery", f"{latin}_{v}.png")
        dst = f"{latin.lower()}-{v[:2]}.webp"
        im = Image.open(s); im.thumbnail((1600, 1600), Image.LANCZOS)
        im.save(os.path.join(OUT_DIR, "img", dst), "WEBP", quality=85, method=4)
        files.append(dst)
    p["images"] = [wrap({"image": {"full_size": f"@@DIMG@@{f}", "large": f"@@DIMG@@{f}"}}) for f in files]
    p["main_image"] = p["images"][0]
for p in P:  # related products carry copies made by render.py: refresh them
    p["related_products"] = [g["O"]({k: v for k, v in by[s_].items() if k != "related_products"}) for s_ in ORDER if s_ != p["slug"]]

PAGES = {"verite-%s-perfume" % n: f"{n}.html" for n in ("signature", "noir", "onyx", "aurum")}
PAGES["verite-embre-perfume"] = "ember.html"
COLL = "/categories/1651917/عطور-للجنسين"
LINKS = {"/": "index.html", "": "index.html", COLL: "fragrances.html", urllib.parse.quote(COLL): "fragrances.html",
         "/pages/refund-exchange-policy": "golden-guarantee.html", "/products": "fragrances.html",
         **{f"/products/{s}": f for s, f in PAGES.items()}}

NOTE_CSS = """<style>
.vr-draftnote{display:block;margin-top:10px;font:13px/1.6 'VR Sans',sans-serif;color:#6b6963;text-align:center}
.vr-draftpill{position:fixed;z-index:9999;top:76px;left:50%;transform:translateX(-50%);background:#fbfbf9;border:1px solid #e2e0da;
 color:#3d3b37;font:13px/1.6 'VR Sans',sans-serif;padding:6px 14px;white-space:nowrap;box-shadow:0 4px 18px rgba(0,0,0,.06)}
</style>"""
NOTE_JS = """<script>
(function(){
  var CART='معاينة — السلة تعمل بعد الرفع على زد', SOON='معاينة — هذه الصفحة تعمل بعد الرفع على زد';
  var pill, t;
  function show(el,msg){
    var inline = el.closest('form, .vr-buy') && !el.closest('.vr-sticky, header, [data-vr-drawer], dialog');
    if(inline){
      var n = el.parentNode.querySelector(':scope > .vr-draftnote');
      if(!n){ n=document.createElement('span'); n.className='vr-draftnote'; n.setAttribute('role','status'); el.insertAdjacentElement('afterend', n); }
      n.textContent = msg; return;
    }
    if(!pill){ pill=document.createElement('div'); pill.className='vr-draftpill'; pill.setAttribute('role','status'); document.body.appendChild(pill); }
    pill.textContent = msg; pill.hidden=false; clearTimeout(t); t=setTimeout(function(){pill.hidden=true},3500);
  }
  document.addEventListener('click', function(e){
    var c = e.target.closest && e.target.closest('[data-add-to-cart-form],[data-buy-now-form],.vr-sticky .vr-btn,[data-vr-cart],[data-vr-cartlink]');
    var s = !c && e.target.closest && e.target.closest('[data-vr-soon],[data-vr-lang],[data-auth-guest]');
    if(!c && !s) return;
    e.preventDefault(); e.stopImmediatePropagation();
    // Preview the live add-to-cart feel (the theme's 1.5 s success state, its cart:updated event, the badge the header mirrors).
    var add = c && (c.matches('[data-add-to-cart-form]') ? c : (c.closest('.vr-sticky') ? document.querySelector('[data-add-to-cart-form]') : null));
    if(add && !add.disabled){
      var orig = add.innerHTML, badge = document.querySelector('[data-cart-badge]');
      add.disabled = true; add.textContent = add.getAttribute('data-success-text') || '';
      window.dispatchEvent(new CustomEvent('cart:updated', {detail:{formId:add.getAttribute('data-add-to-cart-form'), action:'add'}}));
      if(badge){ badge.textContent = String((parseInt(badge.textContent,10)||0)+1); badge.hidden = false; }
      setTimeout(function(){ add.innerHTML = orig; add.disabled = false; }, 1500);
      if(add !== c) return;
    }
    show(c||s, c?CART:SOON);
  }, true);
})();
</script>"""


INDEX_HEAD = ('<title>VÉRITÉ — معاينة التصميم</title>\n    '
              '<meta name="claude:search" content="معاينة قابلة للتصفح لتصميم متجر عطور جديد على خلفية فاتحة. '
              'تتنقل بين الواجهة وصفحة العطور وصفحة كل عطر وصفحة الضمان. مسودة تصميم متجر إلكتروني قبل الرفع.">')


# ── bottle turn (DRAFT ONLY): on when all 72 real ONYX frames exist at 1200 and 600; otherwise the section stays hidden ──
TURN_SRC = "/mnt/user-data/outputs/verite/product-360/ONYX/frames"
def turn_frames(size):
    d = os.path.join(TURN_SRC, size)
    fs = [f for f in os.listdir(d) if f.lower().endswith((".png", ".webp", ".jpg"))] if os.path.isdir(d) else []
    return [os.path.join(d, f) for f in sorted(fs, key=lambda f: int((re.findall(r"\d+", f) or [0])[-1]))]
TURN = {s: turn_frames(s) for s in ("1200", "600")}
if all(len(v) == 72 for v in TURN.values()):
    for size, files in TURN.items():
        os.makedirs(os.path.join(OUT_DIR, "img", "turn", size))
        for i, f in enumerate(files):
            dst = os.path.join(OUT_DIR, "img", "turn", size, "%02d.webp" % i)
            if f.lower().endswith(".webp"):
                shutil.copyfile(f, dst)  # already web-ready: no second lossy pass over the label
            else:
                Image.open(f).save(dst, "WEBP", quality=86, method=4)
    g["os"].environ["VR_SETTINGS"] = '{"verite_turn_frames": "img/turn/1200/{n}.webp", "verite_turn_name": "ONYX", "verite_turn_count": "72"}'
    print("bottle turn: enabled")
else:
    os.environ.pop("VR_SETTINGS", None)
    print("bottle turn: hidden (frames 1200=%d 600=%d)" % (len(TURN["1200"]), len(TURN["600"])))


def rel_href(m):
    q, h = m.group(1), m.group(2)
    if not h.startswith("/") or h.startswith("//"):
        return m.group(0)
    key = urllib.parse.unquote(h.split("?")[0].rstrip("/")) or "/"
    key2 = h.split("?")[0].rstrip("/") or "/"
    for k in (h, key2, key):
        if k in LINKS:
            return f'href={q}{LINKS[k]}{q}'
    if key == "/cart":
        return f'href={q}#{q} data-vr-cart'
    return f'href={q}#{q} data-vr-soon'


def finish(fn, out_name):
    h = open(fn, encoding="utf-8").read()
    h = h.replace('<div class="prose prose-theme max-w-none">', '<div>')
    h = h.replace("file://" + os.path.join(THEME, "assets") + "/", "assets/")
    h = h.replace(IMG + "/", "img/").replace("@@DIMG@@", "img/")
    h = re.sub(r'<img[^>]*flagcdn\.com[^>]*>', '', h, flags=re.S)
    h = re.sub(r'href=(["\'])([^"\']*)\1', rel_href, h)
    h = re.sub(r"<video\b.*?</video>", "", h, flags=re.S)
    h = h.replace("</head>", NOTE_CSS + "\n</head>").replace("</body>", NOTE_JS + "\n</body>")
    h = h.lstrip()  # each page must open with the doctype
    if out_name == "index.html":
        h = re.sub(r"\s*<title>.*?</title>", "", h, count=1, flags=re.S)
        h = h.replace('<meta charset="utf-8" />', '<meta charset="utf-8" />\n    ' + INDEX_HEAD, 1)
    open(os.path.join(OUT_DIR, out_name), "w", encoding="utf-8").write(h)


os.makedirs(TMP, exist_ok=True)
home_sections = [("sections/verite-collection.jinja", {"products": {"results": [by[s] for s in ORDER]}}),
                 ("sections/verite-chapter.jinja", {"products": {"results": [by["verite-noir-perfume"]]}, "flip": True})]
finish(page("templates/home.jinja", "home", {}, "ar", home_sections), "index.html")
finish(page("templates/category.jinja", "category", {
    "category": wrap({"name": "عطور للجنسين — Perfumes", "description": "عطور للجنسين، 50 مل لكل منها. اختر بالمزاج."}),
    "products": wrap({"results": [by[s] for s in ORDER], "count": len(ORDER), "page": 1})}, "ar"), "fragrances.html")
for s in ORDER:
    finish(page("templates/product.jinja", "product", {"product": by[s]}, "ar"), PAGES[s])
gg = env.get_template("components/verite/guarantee.jinja").render(is_ar=True, settings=wrap({}))
gg = re.sub(r'\s*<h2 id="vr-gg-title">[^<]*</h2>', "", gg).replace('aria-labelledby="vr-gg-title"', 'aria-label="الضمان الذهبي"')  # the page h1 already says it
gg = re.sub(r'\s*<a class="vr-link" href="[^"]*refund-exchange-policy">[^<]*</a>', "", gg)  # no self-link on its own page
finish(page("templates/page.jinja", "page", {"page": wrap({"title": "الضمان الذهبي", "slug": "golden-guarantee", "content": gg})}, "ar"),
       "golden-guarantee.html")

# ── local assets actually referenced ──
used = set()
for f in os.listdir(OUT_DIR):
    if f.endswith(".html"):
        used |= set(re.findall(r'assets/[^"\'\)\s?]+', open(os.path.join(OUT_DIR, f), encoding="utf-8").read()))
for a in sorted(used):
    s = os.path.join(THEME, a)
    if os.path.isfile(s):
        os.makedirs(os.path.dirname(os.path.join(OUT_DIR, a)), exist_ok=True)
        shutil.copy2(s, os.path.join(OUT_DIR, a))
    else:
        print("missing asset:", a)

# ── fonts: browsers block @font-face over file:// (CORS), so the draft carries them as data: URIs
#    inside one local stylesheet (assets/fonts.css) that works both opened from disk and hosted. ──
import base64
faces = {}
for f in sorted(os.listdir(OUT_DIR)):
    if not f.endswith(".html"):
        continue
    fn = os.path.join(OUT_DIR, f); h = open(fn, encoding="utf-8").read()
    for m in re.findall(r"@font-face\s*\{[^}]*\}", h):
        faces[m] = 1
    h = re.sub(r"@font-face\s*\{[^}]*\}", "", h)
    h = re.sub(r'<link rel="preload" as="font"[^>]*>\s*', "", h)
    h = h.replace('<link rel="stylesheet" href="assets/styles.css" />',
                  '<link rel="stylesheet" href="assets/fonts.css" />\n<link rel="stylesheet" href="assets/styles.css" />')
    open(fn, "w", encoding="utf-8").write(h)
def inline(m):
    data = open(os.path.join(OUT_DIR, m.group(1)), "rb").read()
    return 'url("data:font/woff2;base64,' + base64.b64encode(data).decode() + '")'
css = "\n".join(re.sub(r'url\("(assets/fonts/[^"]+)"\)', inline, f) for f in faces)
# data: URIs cannot be preloaded like the live font files, so the draft blocks briefly instead of using "optional".
css = css.replace("font-display:optional", "font-display:block")
# the live store takes its favicon from Zid; the static draft ships a typeset «V» (Cormorant Garamond outline).
shutil.copy2(os.path.join(HERE_, "favicon.svg"), os.path.join(OUT_DIR, "assets", "favicon.svg"))
for f in os.listdir(OUT_DIR):
    if f.endswith(".html"):
        fn = os.path.join(OUT_DIR, f); h = open(fn, encoding="utf-8").read()
        h = h.replace("</head>", '<link rel="icon" type="image/svg+xml" href="assets/favicon.svg" />\n</head>', 1)
        open(fn, "w", encoding="utf-8").write(h)
open(os.path.join(OUT_DIR, "assets", "fonts.css"), "w").write("/* VÉRITÉ draft fonts — IBM Plex Sans Arabic, Amiri, Cormorant Garamond (OFL) */\n" + css + "\n")
shutil.rmtree(os.path.join(OUT_DIR, "assets", "fonts"))
# theme.js draws country flags from a CDN in the (closed) sign-in dialog: drop them in the draft.
tj = os.path.join(OUT_DIR, "assets", "dist", "theme.js")
t = open(tj, encoding="utf-8").read()
t = re.sub(r'<img\s+class="size-full object-cover"\s+src="https://flagcdn\.com[^>]*/>', "", t)
open(tj, "w", encoding="utf-8").write(t)
# returns form script is only for the live refund page; not used here.
rj = os.path.join(OUT_DIR, "assets", "js", "verite-returns.js")
if os.path.exists(rj): os.remove(rj)
print("\n".join(sorted(os.listdir(OUT_DIR))))
