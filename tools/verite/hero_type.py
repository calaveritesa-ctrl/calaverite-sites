#!/usr/bin/env python3
"""VÉRITÉ — «الضمان الذهبي» typography on Sultan's approved shadow photo (identity lock 2026-12-07).

Source: assets_src/verite/signature-shadow-hero-1122x1402.png (commit dbe8968), used as-is:
  * 4:5  -> photo downscaled to 1080x1350 (0.963, never enlarged), nothing painted on the photo.
  * 9:16 -> the same 1080x1350 photo, canvas extended above/below with the photo's own wall and
            floor rows (edge-row continuation + matched grain), never by scaling the photo up.
Type only: Amiri (Arabic), Cormorant Garamond (Latin), identity colours. Wording is the approved
copy of approvals/verite-20261216-golden-guarantee-post («الضمان الذهبي» / «ضمان VÉRITÉ الذهبي»).
Usage: python3 hero_type.py <out_dir>
"""
import os, sys, base64, io
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(REPO, 'assets_src/verite/signature-shadow-hero-1122x1402.png')
FONTS = os.environ.get('VERITE_FONTS', '/tmp/verite_fonts')
AM = f'{FONTS}/fontsource-amiri-5.0.13/package/files'
CO = f'{FONTS}/fontsource-cormorant-garamond-5.0.13/package/files'
GOLD, BONE, INK = '#c9a46a', '#efe4cf', '#17120d'
W, H45, H916, TOP = 1080, 1350, 1920, 300


def base_45():
    im = Image.open(SRC).convert('RGB')
    return im.resize((W, H45), Image.LANCZOS)          # 1122x1402 -> 1080x1350 (downscale only)


def extend_916(photo):
    """Continue the photo's own wall (top) and floor (bottom) to 9:16 — no scaling of the photo."""
    a = np.asarray(photo, dtype=np.float32)
    bot = H916 - H45 - TOP
    rng = np.random.default_rng(7)
    # grain measured on a flat wall patch (high-pass std)
    patch = a[20:140, 20:220].mean(2)
    from numpy.lib.stride_tricks import sliding_window_view
    lp = sliding_window_view(np.pad(patch, 2, mode='edge'), (5, 5)).mean((-1, -2))
    g = float((patch - lp).std())

    def block(row, n, fall_to):
        rows = np.repeat(row[None], n, 0)
        f = np.linspace(fall_to, 1.0, n)[:, None, None]  # darker away from the photo (light fall-off)
        return rows * f

    import cv2
    smooth = lambda r: cv2.GaussianBlur(r[None], (0, 0), sigmaX=22, sigmaY=0.1)[0]  # no per-column streaks
    top_row = smooth(a[0:24].mean(0))
    bot_row = smooth(a[-24:].mean(0))
    top = block(top_row, TOP, 0.80)                      # row 0 = far top (darkest)
    bottom = block(bot_row, bot, 0.84)[::-1]             # last row = far bottom (darkest)
    out = np.concatenate([top, a, bottom], 0)
    # grain only on the extensions, luminance-correlated like the photo
    n = rng.normal(0, g, (H916, W, 1)).astype(np.float32)
    mask = np.zeros((H916, 1, 1), np.float32); mask[:TOP] = 1; mask[TOP + H45:] = 1
    out = out + n * mask
    # 40px cross-fade inside each photo edge: the photo's outer rows melt into the continuation
    for seam, sign, src in ((TOP, 1, top[-1]), (TOP + H45 - 1, -1, bottom[0])):
        for i in range(40):
            y = seam + sign * i; t = i / 40
            out[y] = out[y] * t + (src + n[y]) * (1 - t)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


CSS = f"""
@font-face{{font-family:Amiri;src:url(file://{AM}/amiri-arabic-400-normal.woff2)}}
@font-face{{font-family:Amiri;font-weight:700;src:url(file://{AM}/amiri-arabic-700-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:400;src:url(file://{CO}/cormorant-garamond-latin-400-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:500;src:url(file://{CO}/cormorant-garamond-latin-500-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:600;src:url(file://{CO}/cormorant-garamond-latin-600-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;overflow:hidden;position:relative}}
.bg{{position:absolute;left:0;top:0}}
.lat{{font-family:Corm;font-weight:500;text-transform:uppercase}}
.ar{{font-family:Amiri;direction:rtl}}
.rule{{height:1px;background:{GOLD}}}
"""

# --- three typographic proposals (positions in photo coordinates; y0 = photo top) ---

def p1(y0):  # «سكون» — quiet centred stack on the dark wall, upper left, away from sample and shadow
    return f"""
<div style="position:absolute;left:70px;width:400px;top:{y0+212}px;text-align:center">
  <div class="lat" style="font-size:24px;letter-spacing:.42em;color:{BONE};opacity:.92;padding-left:.42em">Vérité</div>
  <div class="rule" style="width:44px;margin:20px auto 18px;opacity:.85"></div>
  <div class="ar" style="font-size:66px;line-height:1.15;color:{BONE}">الضمان الذهبي</div>
</div>"""


def p2(y0, story=False):  # «ختم» — gold seal right-aligned on the dark floor, under the cast shadow
    right = 150 if story else 74
    top = y0 + (1150 if story else 1196)
    return f"""
<div style="position:absolute;right:{right}px;top:{top}px;text-align:right">
  <div class="ar" style="font-size:56px;line-height:1.1;color:{GOLD}">الضمان الذهبي</div>
  <div style="display:flex;justify-content:flex-end;align-items:center;gap:14px;margin-top:12px">
    <div class="lat" style="font-size:22px;letter-spacing:.46em;color:{GOLD};opacity:.95">Vérité</div>
    <div class="rule" style="width:56px;opacity:.7"></div>
  </div>
</div>"""


def p3(y0, story=False):  # «سطر» — one line in ink on the lit floor, lower left
    top = y0 + (1214 if story else 1236)
    return f"""
<div style="position:absolute;left:66px;top:{top}px;direction:rtl;white-space:nowrap;color:{INK}">
  <span class="ar" style="font-size:50px">ضمان</span><span class="lat" style="display:inline-block;font-family:Corm;font-weight:600;font-size:33px;letter-spacing:.22em;padding-left:.22em;margin:0 18px;position:relative;top:-4px;direction:ltr">Vérité</span><span class="ar" style="font-size:50px">الذهبي</span>
</div>"""


def html(bg_uri, h, layer):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS} body{{height:{h}px}}</style></head><body><img class="bg" src="{bg_uri}">{layer}</body></html>'


def main(out):
    os.makedirs(out, exist_ok=True)
    b45 = base_45(); b916 = extend_916(b45)
    u45, u916 = uri(b45), uri(b916)
    jobs = [
        ('golden-hero-a-quiet-ig-1080x1350.jpg', u45, H45, p1(0)),
        ('golden-hero-a-quiet-story-1080x1920.jpg', u916, H916, p1(TOP)),
        ('golden-hero-b-seal-ig-1080x1350.jpg', u45, H45, p2(0)),
        ('golden-hero-b-seal-story-1080x1920.jpg', u916, H916, p2(TOP, True)),
        ('golden-hero-c-line-ig-1080x1350.jpg', u45, H45, p3(0)),
        ('golden-hero-c-line-story-1080x1920.jpg', u916, H916, p3(TOP, True)),
    ]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fn, u, h, layer in jobs:
            pg = br.new_page(viewport={'width': W, 'height': h}, device_scale_factor=1)
            tmp = os.path.join(out, fn + '.html')
            open(tmp, 'w').write(html(u, h, layer))
            pg.goto('file://' + os.path.abspath(tmp)); pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(600); os.remove(tmp)
            pg.screenshot(path=os.path.join(out, fn), type='jpeg', quality=95)
            pg.close(); print(fn)
        br.close()


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'out')
