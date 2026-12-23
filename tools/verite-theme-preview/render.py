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
    "products/payment_widgets.jinja": '<div style="border:1px solid #c9bfaf;padding:12px 14px;font-size:13px;color:#5e5850">tabby · قسّمها على 4 دفعات بدون فوائد<br>tamara · ادفع لاحقًا أو قسّطها</div>',
    "cart/payment_widgets.jinja": '<div style="border:1px solid #c9bfaf;padding:12px 14px;font-size:13px;color:#5e5850">tabby / tamara</div>',
    "v2/cart/products_list.jinja": '<div style="display:flex;gap:18px;align-items:center;padding:22px 0;border-bottom:1px solid rgba(27,25,23,.2)"><img src="IMG/onyx-panel.jpg" style="width:84px;height:105px;object-fit:cover;background:#ece5d8"><div style="flex:1"><div style="font-family:Cormorant Garamond;letter-spacing:.2em;font-size:18px">ONYX</div><div style="font-family:Amiri;font-size:16px">أونيكس</div><div style="font-size:13px;color:#5e5850">50 مل · الكمية 1</div></div><div style="font-size:15px">475.00 ر.س</div></div>',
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
P = json.load(open(os.path.join(HERE, "products.json"), encoding="utf-8"))
for p in P:
    p["images"] = [{"image": {"full_size": f"{IMG}/{f}", "large": f"{IMG}/{f}"}} for f in p.pop("img")]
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
    # TailwindPlus elements CDN is not reachable offline; drop it.
    html = html.replace('<script src="https://cdn.jsdelivr.net/npm/@tailwindplus/elements@1.0.22" type="module"></script>', "")
    html = re.sub(r'tiktokPixel: "[^"]*"', 'tiktokPixel: ""', html)
    fn = os.path.join(OUT, f"{name}-{lang}.html")
    open(fn, "w", encoding="utf-8").write(html)
    return fn


home_sections = [("sections/verite-collection.jinja", {"products": {"results": [by[s] for s in [
    "verite-signature-perfume", "verite-noir-perfume", "verite-onyx-perfume", "verite-aurum-perfume", "verite-embre-perfume"]]}})]
for i, s in enumerate(["verite-signature-perfume", "verite-noir-perfume", "verite-onyx-perfume", "verite-aurum-perfume", "verite-embre-perfume"]):
    home_sections.append(("sections/verite-chapter.jinja", {"products": {"results": [by[s]]}, "tone": "dark" if i % 2 == 0 else "light", "flip": i % 2 == 1}))

which = sys.argv[3:] or ["home", "category", "product", "cart", "404"]
for lang in ["ar"]:
    if "home" in which:
        print(page("templates/home.jinja", "home", {}, lang, home_sections))
    if "category" in which:
        print(page("templates/category.jinja", "category", {
            "category": wrap({"name": "المجموعة الأولى — La Première", "description": "خمسة عطور للجنسين، 50 مل لكل منها، وسعر واحد: 475 ر.س. اختر بالمزاج."}),
            "products": wrap({"results": [by[s] for s in ["verite-signature-perfume", "verite-noir-perfume", "verite-onyx-perfume", "verite-aurum-perfume", "verite-embre-perfume"]], "count": 5, "page": 1})}, lang))
    if "product" in which:
        print(page("templates/product.jinja", "product", {"product": by["verite-onyx-perfume"]}, lang))
    if "cart" in which:
        print(page("templates/cart.jinja", "cart", {"cart": wrap({"products_count": 1, "total_value": 475, "gift_card_details": {}, "totals": []})}, lang))
    if "404" in which:
        print(page("templates/404_not_found.jinja", "404", {}, lang))
