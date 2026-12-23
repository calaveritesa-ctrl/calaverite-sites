#!/usr/bin/env python3
"""Local preview renderer for the VÉRITÉ Vitrin theme.

Renders the theme's real Jinja templates with representative store data and stubs for
Vitrin-only tags (vitrin_head, vitrin_body, template_components) and `vitrin:` platform
partials. It is a faithful layout preview, not the Zid runtime: platform widgets
(Tabby/Tamara, cart rows, checkout) are drawn as labelled placeholders.

Usage: python3 -I render.py <theme_dir> <out_dir>
"""
import json, os, re, sys
from jinja2 import Environment, FileSystemLoader, ChoiceLoader, FunctionLoader, ChainableUndefined, nodes
from jinja2.ext import Extension
from markupsafe import Markup

THEME = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
HERE = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUT, exist_ok=True)


class O(dict):
    """dict with attribute access; missing keys -> chainable undefined-ish None."""
    def __getattr__(self, k):
        try:
            return self[k]
        except KeyError:
            raise AttributeError(k)


def wrap(x):
    if isinstance(x, dict):
        return O({k: wrap(v) for k, v in x.items()})
    if isinstance(x, list):
        return [wrap(v) for v in x]
    return x


STUBS = {
    "products/payment_widgets.jinja": '<div style="border:1px dashed #e2e0da;padding:12px 14px;font-size:13px;color:#6b6963">[ودجت زد] tabby · tamara</div>',
    "cart/payment_widgets.jinja": '<div style="border:1px dashed #e2e0da;padding:12px 14px;font-size:13px;color:#6b6963">tabby / tamara</div>',
    "v2/cart/products_list.jinja": '<div style="display:flex;gap:16px;align-items:center;padding:20px 0;border-bottom:1px solid #e2e0da"><span style="width:84px;height:105px;background:#f1f0ec;display:grid;place-items:center"><img src="IMG/onyx-01.png" style="width:100%;height:100%;object-fit:contain;mix-blend-mode:multiply"></span><div style="flex:1"><div style="font-family:Cormorant Garamond;font-weight:500;letter-spacing:.06em;font-size:19px">ONYX</div><div style="font-size:12.5px;color:#6b6963">50 مل · الكمية 1 <span style="opacity:.6">[صف السلة من زد]</span></div></div><div style="font-size:14px">475.00 ر.س</div></div>',
}


def vitrin_loader(name):
    if name.startswith("vitrin:"):
        return STUBS.get(name[7:], "")
    return None


class VitrinExt(Extension):
    tags = {"vitrin_head", "vitrin_body", "template_components"}

    def parse(self, parser):
        tok = next(parser.stream)
        call = self.call_method("_render", [nodes.Const(tok.value)], lineno=tok.lineno)
        return nodes.Output([nodes.MarkSafe(call)], lineno=tok.lineno)

    def _render(self, name):
        if name == "template_components":
            return Markup(self.environment.globals.get("__sections_html", ""))
        if name == "vitrin_body":
            return Markup("<script>window.zid={cart:{get:async()=>({products:[]})}};</script>")
        return Markup("")


env = Environment(
    loader=ChoiceLoader([FunctionLoader(vitrin_loader), FileSystemLoader(THEME)]),
    undefined=ChainableUndefined,
    extensions=[VitrinExt, "jinja2.ext.do"],
)


def asset_url(p):
    p = str(p).split("?")[0]
    return "file://" + os.path.join(THEME, "assets", p)


def image_url(u, **kw):
    return u or ""


def url_for(name, **kw):
    if name == "product_details":
        return "/products/" + kw.get("slug", "")
    return {"home": "/", "cart_page": "/cart", "profile": "/account-profile", "list_products": "/products",
            "list_categories": "/categories"}.get(name, "/" + name)


def safeget(obj, path, default=None):
    cur = obj
    for part in str(path).split("."):
        if cur is None:
            return default
        cur = cur.get(part) if isinstance(cur, dict) else getattr(cur, part, None)
    return default if cur is None else cur


env.filters["asset_url"] = asset_url
env.filters["localized_url"] = lambda u: u
def load_po(path):
    tr, mid = {}, None
    cur = None
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line.startswith("msgid "):
            mid = json.loads(line[6:]); cur = "id"
        elif line.startswith("msgstr "):
            tr[mid] = json.loads(line[7:]); cur = "str"
        elif line.startswith('"') and cur == "str" and mid is not None:
            tr[mid] += json.loads(line)
        elif line.startswith('"') and cur == "id":
            mid += json.loads(line)
    return {k: v for k, v in tr.items() if k and v}
PO = load_po(os.path.join(THEME, "locale/ar/LC_MESSAGES/messages.po"))
env.globals.update(image_url=image_url, url_for=url_for, safeget=safeget, _=lambda s, *a, **k: PO.get(s, s))

IMG = "file://" + os.path.join(HERE, "img")
SRC = "/mnt/user-data/outputs/verite/product-images"
CAMPAIGN = "/mnt/user-data/outputs/verite/campaign-2026"


def prep_images(name):
    """Real product shots when the image agent has delivered them (<NAME>/gallery/*.png), else a labelled placeholder."""
    from PIL import Image
    g = os.path.join(SRC, name, "gallery")
    files = sorted(f for f in os.listdir(g) if f.lower().endswith(".png")) if os.path.isdir(g) else []
    out = []
    for f in files:
        dst = os.path.join(HERE, "img", f"{name.lower()}-{f.split('_')[1] if '_' in f else f}.png".replace(".png.png", ".png"))
        src = os.path.join(g, f)
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            im = Image.open(src); im.thumbnail((1000, 1000), Image.LANCZOS); im.save(dst, optimize=True)
        out.append(os.path.basename(dst))
    return out or ["placeholder.png"]


def campaign(name):
    d = os.path.join(CAMPAIGN, name)
    if not os.path.isdir(d):
        return None
    fs = sorted(f for f in os.listdir(d) if "4x5" in f and f.endswith(".jpg"))
    lifted = [f for f in fs if "LIFTED" in f]
    f = (lifted or fs or [None])[0]
    if not f:
        return None
    from PIL import Image
    dst = os.path.join(HERE, "img", f"{name.lower()}-campaign.jpg")
    if not os.path.exists(dst):
        Image.open(os.path.join(d, f)).convert("RGB").resize((1200, 1500), Image.LANCZOS).save(dst, quality=86)
    return f"{IMG}/{name.lower()}-campaign.jpg"


P = json.load(open(os.path.join(HERE, "products.json"), encoding="utf-8"))
PLACEHOLDER = set()
for p in P:
    p.pop("img", None)
    latin = p["name"].split("—")[0].strip()
    files = prep_images(latin)
    if files == ["placeholder.png"]:
        PLACEHOLDER.add(p["slug"])
    p["images"] = [{"image": {"full_size": f"{IMG}/{f}", "large": f"{IMG}/{f}"}} for f in files]
    p["main_image"] = p["images"][0]
    p["selected_product"] = {"id": p["id"], "in_stock": True, "is_infinite": False, "quantity": 60}
    p.update(in_stock=True, quantity=60, is_infinite=False, formatted_price="475.00 ر.س", formatted_sale_price=None,
             related_products=[], has_options=False, has_fields=False)
products = wrap(P)
by = {p.slug: p for p in products}

STORE = wrap({
    "name": "فيريت | VÉRITÉ", "languages": ["ar", "en"], "countries": ["sa"],
    "settings": {"products": {"low_stock_label_enabled": False, "low_stock_quantity_threshold": 5, "reviews_enabled": False},
                 "checkout": {"is_loyalty_enabled": False, "show_checkout_as_popup": False,
                              "gift_order_settings": {"is_gift_order_enabled": "0"}},
                 "menus": {"main_menu": {"items": []}}},
})


def session(template, lang="ar"):
    return wrap({"lang": lang, "template": template, "currency": {"code": "SAR"},
                 "locale": {"language": {"direction": "rtl" if lang == "ar" else "ltr"}},
                 "country": {"code": "SA", "name": "السعودية"}, "query_params": {}})


def render_sections(order, lang):
    html = []
    for i, (tpl, settings) in enumerate(order):
        t = env.get_template(tpl)
        html.append(t.render(settings=wrap(settings), sectionId=f"s{i}", session=session("home", lang), store=STORE))
    return "".join(html)


def page(template, name, ctx, lang="ar", sections=None):
    env.globals["__sections_html"] = Markup(render_sections(sections, lang)) if sections else ""
    base = dict(store=STORE, session=session(name, lang), settings=wrap({}), request=wrap({"path": "/"}))
    base.update(ctx)
    html = env.get_template(template).render(**base)
    html = html.replace("IMG/", IMG + "/")
    html = html.replace("</head>", "<style>.vr-card__tile:has(img[src$='placeholder.png'])::after,.vr-gal__slide:has(img[src$='placeholder.png'])::after{content:'صورة مؤقتة';position:absolute;top:8px;inset-inline-start:8px;font:11px/20px 'VR Sans';color:#6b6963;border:1px solid #e2e0da;background:#fbfbf9;padding:0 6px}.vr-gal__slide{position:relative}</style></head>")
    # TailwindPlus elements CDN is not reachable offline; drop it.
    html = html.replace('<script src="https://cdn.jsdelivr.net/npm/@tailwindplus/elements@1.0.22" type="module"></script>', "")
    html = re.sub(r'tiktokPixel: "[^"]*"', 'tiktokPixel: ""', html)
    fn = os.path.join(OUT, f"{name}-{lang}.html")
    open(fn, "w", encoding="utf-8").write(html)
    return fn


ORDER = ["verite-signature-perfume", "verite-noir-perfume", "verite-onyx-perfume", "verite-aurum-perfume", "verite-embre-perfume"]
home_sections = [("sections/verite-collection.jinja", {"products": {"results": [by[s] for s in ORDER]}})]
MEDIA = "file://" + os.path.join(THEME, "assets", "media")
# NOIR: its real film in the story section (poster = a still of the film). The hero already tells ONYX.
home_sections.append(("sections/verite-chapter.jinja", {"products": {"results": [by["verite-noir-perfume"]]},
                      "house_film": True, "flip": True}))
for p in products:
    p["related_products"] = [O({k: v for k, v in by[s_].items() if k != "related_products"}) for s_ in ORDER if s_ != p["slug"]]

which = sys.argv[3:] or ["home", "category", "product", "cart", "404"]
for lang in (["ar", "en"] if os.environ.get("VR_EN") else ["ar"]):
    if "home" in which:
        print(page("templates/home.jinja", "home", {}, lang, home_sections))
    if "category" in which:
        print(page("templates/category.jinja", "category", {
            "category": wrap({"name": "عطور للجنسين — Perfumes", "description": "عطور للجنسين، 50 مل لكل منها. اختر بالمزاج."}),
            "products": wrap({"results": [by[s] for s in ORDER], "count": len(ORDER), "page": 1})}, lang))
    if "product" in which:
        print(page("templates/product.jinja", "product", {"product": by["verite-onyx-perfume"]}, lang))
        MED = "file://" + os.path.join(THEME, "assets", "media")
        print(page("templates/product.jinja", "product-noir", {"product": by["verite-noir-perfume"], "settings": wrap({
            "verite_pdp_videos": [{"slug": "verite-noir-perfume", "poster": f"{MED}/verite-noir-film-1350.webp",
                                   "video_webm": f"{MED}/verite-noir-film-900.webm", "video_mp4": f"{MED}/verite-noir-film-900.mp4"}]})}, lang))
    if "cart" in which:
        print(page("templates/cart.jinja", "cart", {"cart": wrap({"products_count": 1, "total_value": 475, "gift_card_details": {}, "totals": []})}, lang))
    if "404" in which:
        print(page("templates/404_not_found.jinja", "404", {}, lang))
