#!/usr/bin/env python3
"""VÉRITÉ — «الضمان الذهبي»: safe-zone version of proposal B (seal).
C (line) was tried in the safe area and dropped: the only free spot falls on the dark floor shadow,
where the ink line loses contrast on a phone.

Same photo, same type system as hero_type.py (imported, not modified). Only the text block is
moved so it satisfies approvals/verite-20261216-golden-guarantee-post.hero_fit_for_posts:
  * 4:5  -> whole text block inside the centred 1:1 square (y 135..1215) so the profile grid never cuts it.
  * 9:16 -> text clear of app UI: below y 250, above y 1520 (bottom 400 px), left of x 930 (right 150 px).
Usage: VERITE_FONTS=<dir> python3 hero_type_safe.py <out_dir>
"""
import os, sys
from playwright.sync_api import sync_playwright
import hero_type as h

GOLD, INK = h.GOLD, h.INK


def b2(y0, story=False):  # «ختم» — gold seal, right floor, raised into the safe area
    right = 176 if story else 74
    top = y0 + (1080 if story else 1088)
    return f"""
<div id="t" style="position:absolute;right:{right}px;top:{top}px;text-align:right">
  <div class="ar" style="font-size:56px;line-height:1.1;color:{GOLD}">الضمان الذهبي</div>
  <div style="display:flex;justify-content:flex-end;align-items:center;gap:14px;margin-top:12px">
    <div class="lat" style="font-size:22px;letter-spacing:.46em;color:{GOLD};opacity:.95">Vérité</div>
    <div class="rule" style="width:56px;opacity:.7"></div>
  </div>
</div>"""


def c2(y0, story=False):  # «سطر» — one ink line on the floor, right side (clear of the sample)
    right = 176 if story else 74
    top = y0 + (1110 if story else 1120)
    return f"""
<div id="t" style="position:absolute;right:{right}px;top:{top}px;direction:rtl;white-space:nowrap;color:{INK}">
  <span class="ar" style="font-size:50px">ضمان</span><span class="lat" style="display:inline-block;font-family:Corm;font-weight:600;font-size:33px;letter-spacing:.22em;padding-left:.22em;margin:0 18px;position:relative;top:-4px;direction:ltr">Vérité</span><span class="ar" style="font-size:50px">الذهبي</span>
</div>"""


def main(out):
    os.makedirs(out, exist_ok=True)
    b45 = h.base_45(); b916 = h.extend_916(b45)
    u45, u916 = h.uri(b45), h.uri(b916)
    jobs = [
        ('golden-hero-b2-seal-safe-ig-1080x1350.jpg', u45, h.H45, b2(0), False),
        ('golden-hero-b2-seal-safe-story-1080x1920.jpg', u916, h.H916, b2(h.TOP, True), True),
    ]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for fn, u, hh, layer, story in jobs:
            pg = br.new_page(viewport={'width': h.W, 'height': hh}, device_scale_factor=1)
            tmp = os.path.join(out, fn + '.html')
            open(tmp, 'w').write(h.html(u, hh, layer))
            pg.goto('file://' + os.path.abspath(tmp)); pg.evaluate('document.fonts.ready')
            pg.wait_for_timeout(600); os.remove(tmp)
            r = pg.evaluate("(()=>{const b=document.getElementById('t').getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]})()")
            ok = (r[1] >= 250 and r[3] <= 1520 and r[2] <= 930) if story else (r[1] >= 135 and r[3] <= 1215)
            if not ok:
                raise SystemExit(f'{fn}: text box {r} outside safe zone')
            pg.screenshot(path=os.path.join(out, fn), type='jpeg', quality=95)
            pg.close(); print(fn, [round(v) for v in r], 'safe')
        br.close()


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'out')
