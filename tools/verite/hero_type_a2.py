#!/usr/bin/env python3
"""VÉRITÉ — «الضمان الذهبي» A2: proposal A (quiet stack, upper-left wall) + the guarantee details.

Request 16/12 (Sultan, via fire_trigger): keep A's place, style, fonts and colours; add two lines under
«الضمان الذهبي», verbatim:
  1) «عيّنة مع كل عطر، جرّبها قبل أن تفتح العبوة»
  2) «وإن لم يناسبك العطر، أعدها مغلقة خلال ٧ أيام»
Design-review fixes for A (approvals/...golden-guarantee-post.design_review_hero_20261216) applied:
theme colours (#EFE9DF / #F6F2EB), VÉRITÉ 30px opacity 1 tracking .36em, title 74px, soft text shadow
on the type only, 9:16 type scaled 1.15x. Photo untouched (same base_45 / extend_916 as hero_type.py).
Safe zones asserted on the rendered text box: 4:5 inside the centred 1:1 square; 9:16 clear of top 250,
bottom 400, right 150; and the block must stay left of the cast shadow (x <= SHADOW_X).
Usage: VERITE_FONTS=<dir> python3 hero_type_a2.py <out_dir>
"""
import os, sys
from playwright.sync_api import sync_playwright
import hero_type as h

CREAM, IVORY = '#EFE9DF', '#F6F2EB'
SHADOW = 'text-shadow:0 1px 14px rgba(22,21,20,.30)'
L1 = 'عيّنة مع كل عطر، جرّبها قبل أن تفتح العبوة'
L2 = 'وإن لم يناسبك العطر، أعدها مغلقة خلال ٧ أيام'
SHADOW_X = 560  # left edge of the shadow's cap/neck in the upper wall area (4:5 and 9:16 share x)


GOLD = '#B98A4B'


def a2(y0, s=1.0, sub=30, left=50):
    px = lambda v: f'{v * s:.1f}px'
    return f"""
<div id="t" style="position:absolute;left:{left}px;top:{y0 + 140}px;text-align:center;{SHADOW}">
  <div class="lat" style="font-size:{px(30)};letter-spacing:.36em;padding-left:.36em;color:{IVORY}">Vérité</div>
  <div class="rule" style="width:{px(48)};margin:{px(18)} auto {px(14)};background:{GOLD}"></div>
  <div class="ar" style="font-size:{px(74)};line-height:1.15;color:{IVORY}">الضمان الذهبي</div>
  <div class="ar" style="font-size:{sub}px;line-height:1.6;color:{CREAM};text-shadow:0 1px 10px rgba(22,21,20,.45);margin-top:{px(16)};white-space:nowrap">{L1}<br>{L2}</div>
</div>"""


def main(out):
    os.makedirs(out, exist_ok=True)
    b45 = h.base_45(); b916 = h.extend_916(b45)
    jobs = [
        ('golden-hero-a2-details-ig-1080x1350.jpg', h.uri(b45), h.H45, a2(0), False),
        ('golden-hero-a2-details-story-1080x1920.jpg', h.uri(b916), h.H916, a2(h.TOP, 1.15, sub=32, left=44), True),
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
            ok = r[2] <= SHADOW_X and r[0] >= 40
            ok &= (r[1] >= 250 and r[3] <= 1520 and r[2] <= 930) if story else (r[1] >= 135 and r[3] <= 1215)
            print(fn, [round(v) for v in r], 'safe' if ok else 'OUTSIDE')
            if not ok:
                raise SystemExit(1)
            pg.screenshot(path=os.path.join(out, fn), type='jpeg', quality=95)
            pg.close()
        br.close()


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'out')
