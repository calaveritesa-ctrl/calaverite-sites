#!/usr/bin/env python3
"""VÉRITÉ weekly social designs renderer.
Usage: python3 render.py <bottles_dir> <out_dir>
bottles_dir must contain official product photos named signature|aurum|noir|onyx|amber (.png/.jpg/.webp)
and optionally row.png (the five-bottle lineup). Backgrounds are removed with rembg, then composed into
new layouts (HTML + Playwright) and the AURUM video is encoded with ffmpeg.
"""
import sys, os, glob, json, subprocess, math, base64, io
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.environ.get('VERITE_FONTS', '/tmp/verite_fonts')
if not os.path.isdir(f'{FONTS}/fontsource-amiri-5.0.13'):
    os.makedirs(FONTS, exist_ok=True)
    for pkg in ['@fontsource/amiri@5.0.13', '@fontsource/cormorant-garamond@5.0.13']:
        subprocess.run(f'cd {FONTS} && npm pack {pkg} >/dev/null 2>&1', shell=True)
    for t in glob.glob(f'{FONTS}/*.tgz'):
        subprocess.run(['tar', 'xzf', t, '--one-top-level', '-C', FONTS], cwd=FONTS)
AMIRI = f'{FONTS}/fontsource-amiri-5.0.13/package/files'
CORM = f'{FONTS}/fontsource-cormorant-garamond-5.0.13/package/files'

def find(d, name):
    for ext in ('png', 'jpg', 'jpeg', 'webp'):
        p = os.path.join(d, f'{name}.{ext}')
        if os.path.exists(p):
            return p
    return None

def cutout(src, dst):
    from rembg import remove, new_session
    s = cutout.s = getattr(cutout, 's', None) or new_session('u2net')
    im = Image.open(src).convert('RGB')
    o = remove(im, session=s, alpha_matting=True, alpha_matting_foreground_threshold=240,
               alpha_matting_background_threshold=20, alpha_matting_erode_size=6)
    a = o.split()[-1].point(lambda v: 0 if v < 12 else v)
    o.putalpha(a)
    o = o.crop(o.getbbox())
    o.save(dst)
    return dst

def uri(p):
    mime = 'image/png' if p.endswith('.png') else 'image/jpeg'
    return f'data:{mime};base64,' + base64.b64encode(open(p, 'rb').read()).decode()

CSS_FONTS = f"""
@font-face{{font-family:Amiri;src:url(file://{AMIRI}/amiri-arabic-400-normal.woff2)}}
@font-face{{font-family:Amiri;font-weight:700;src:url(file://{AMIRI}/amiri-arabic-700-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:300;src:url(file://{CORM}/cormorant-garamond-latin-300-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:400;src:url(file://{CORM}/cormorant-garamond-latin-400-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:400;font-style:italic;src:url(file://{CORM}/cormorant-garamond-latin-400-italic.woff2)}}
@font-face{{font-family:Corm;font-weight:500;src:url(file://{CORM}/cormorant-garamond-latin-500-normal.woff2)}}
"""

PAL = {
    'signature': dict(bg1='#2a1a10', bg2='#0c0806', glow='rgba(201,154,92,.30)', gold='#c9a46a', motif='pen'),
    'noir': dict(bg1='#141a26', bg2='#05070b', glow='rgba(150,170,210,.18)', gold='#bfa77a', motif='city'),
    'aurum': dict(bg1='#3a250e', bg2='#0d0905', glow='rgba(230,170,80,.38)', gold='#d8b46a', motif='sun'),
    'set': dict(bg1='#1c1612', bg2='#070605', glow='rgba(201,164,106,.22)', gold='#c9a46a', motif='none'),
}

def motif_svg(kind, w, h, gold):
    if kind == 'pen':  # a single calligraphic flourish behind the bottle
        return f'''<svg class="motif" viewBox="0 0 1000 1000" preserveAspectRatio="none"><path d="M80 640 C 260 420, 420 860, 560 600 S 860 380, 930 520"
        fill="none" stroke="{gold}" stroke-width="2.2" stroke-linecap="round" opacity=".55"/><path d="M120 700 C 300 520, 460 900, 600 650 S 880 470, 940 590"
        fill="none" stroke="{gold}" stroke-width="1" opacity=".25"/></svg>'''
    if kind == 'city':  # soft out-of-focus night lights
        import random
        random.seed(5)
        dots = ''.join(f'<circle cx="{random.randint(0,1000)}" cy="{random.randint(560,900)}" r="{random.randint(8,26)}" fill="{random.choice(["#d9c18f","#9fb3d9","#e8d7b0"])}" opacity="{random.uniform(.06,.22):.2f}"/>' for _ in range(46))
        return f'<svg class="motif blur" viewBox="0 0 1000 1000" preserveAspectRatio="none">{dots}</svg>'
    if kind == 'sun':
        return f'<svg class="motif" viewBox="0 0 1000 1000" preserveAspectRatio="none"><circle cx="500" cy="430" r="300" fill="none" stroke="{gold}" stroke-width="1.4" opacity=".4"/><circle cx="500" cy="430" r="360" fill="none" stroke="{gold}" stroke-width=".8" opacity=".2"/></svg>'
    return ''

def page(w, h, p, bottle_uri, numeral, name, ar, en, extra_css='', bottle_h=0.56, row=False):
    gold = p['gold']
    bw = 'auto'
    img_css = f'height:{int(h*bottle_h)}px' if not row else f'width:{int(w*0.86)}px'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS_FONTS}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(ellipse at 50% 42%, {p['bg1']} 0%, {p['bg2']} 72%);color:#efe6d6;position:relative}}
.glow{{position:absolute;left:50%;top:44%;width:{int(w*1.1)}px;height:{int(w*1.1)}px;transform:translate(-50%,-50%);background:radial-gradient(circle, {p['glow']} 0%, rgba(0,0,0,0) 62%)}}
.frame{{position:absolute;inset:{int(w*0.045)}px;border:1px solid {gold};opacity:.38}}
.motif{{position:absolute;inset:0;width:100%;height:100%}} .blur{{filter:blur(6px)}}
.top{{position:absolute;top:{int(h*0.075)}px;width:100%;text-align:center;font-family:Corm;font-weight:500;letter-spacing:{int(w*0.012)}px;font-size:{int(w*0.03)}px;color:{gold}}}
.num{{position:absolute;top:{int(h*0.105)}px;width:100%;text-align:center;font-family:Corm;font-weight:300;font-size:{int(w*0.16)}px;line-height:1;color:{gold};opacity:.9}}
.bottle{{position:absolute;left:50%;bottom:{int(h*0.25)}px;transform:translateX(-50%);{img_css};filter:drop-shadow(0 {int(h*0.02)}px {int(h*0.025)}px rgba(0,0,0,.65))}}
.refl{{position:absolute;left:50%;top:{int(h*0.75)}px;transform:translateX(-50%) scaleY(-1);{img_css};opacity:.10;-webkit-mask-image:linear-gradient(to top, rgba(0,0,0,.9), transparent 35%)}}
.floor{{position:absolute;left:0;right:0;top:{int(h*0.75)}px;height:1px;background:linear-gradient(90deg,transparent, {gold}, transparent);opacity:.35}}
.ar{{position:absolute;bottom:{int(h*0.125)}px;width:100%;text-align:center;font-family:Amiri;font-size:{int(w*0.058)}px;direction:rtl;color:#f3ead9}}
.en{{position:absolute;bottom:{int(h*0.088)}px;width:100%;text-align:center;font-family:Corm;font-style:italic;font-size:{int(w*0.03)}px;color:#cdbfa6;letter-spacing:1px}}
.name{{position:absolute;bottom:{int(h*0.19)}px;width:100%;text-align:center;font-family:Corm;font-weight:500;letter-spacing:{int(w*0.01)}px;font-size:{int(w*0.032)}px;color:{gold}}}
.url{{position:absolute;bottom:{int(h*0.06)}px;width:100%;text-align:center;font-family:Corm;font-size:{int(w*0.022)}px;letter-spacing:3px;color:#9d927f}}
{extra_css}</style></head><body>
<div class="glow"></div>{motif_svg(p['motif'], w, h, gold)}<div class="frame"></div>
<div class="top">VÉRITÉ</div>{f'<div class="num">{numeral}</div>' if numeral else ''}
<img class="refl" src="{bottle_uri}"><div class="floor"></div><img class="bottle" src="{bottle_uri}">
<div class="name">{name}</div><div class="ar">{ar}</div><div class="en">{en}</div><div class="url">verite-sa.com</div>
</body></html>"""

def shoot(html, w, h, out, pw):
    tmp = out + '.html'
    open(tmp, 'w').write(html)
    b = pw.chromium.launch()
    pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.goto('file://' + tmp)
    pg.wait_for_timeout(500)
    pg.screenshot(path=out, type='jpeg', quality=93) if out.endswith('.jpg') else pg.screenshot(path=out)
    b.close()
    os.remove(tmp)

def main(bdir, outdir):
    bdir, outdir = os.path.abspath(bdir), os.path.abspath(outdir)
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    cut = os.path.join(bdir, 'cut')
    os.makedirs(cut, exist_ok=True)
    B = {}
    for n in ['signature', 'aurum', 'noir', 'onyx', 'amber', 'row']:
        s = find(bdir, n)
        if s:
            d = os.path.join(cut, n + '.png')
            if not os.path.exists(d):
                cutout(s, d) if n != 'row' else Image.open(s).save(d)
            B[n] = d
    posts = [
        ('01-ig-signature-03', 1080, 1350, 'signature', '03', 'SIGNATURE', 'توقيع بلا حبر.', 'A signature, without ink.'),
        ('02-snap-signature-03', 1080, 1920, 'signature', '03', 'SIGNATURE', 'توقيع بلا حبر.', 'A signature, without ink.'),
        ('04-ig-noir-05', 1080, 1350, 'noir', '05', 'NOIR', 'للمساء حين يطول.', 'For the long evening.'),
        ('05-snap-noir-05', 1080, 1920, 'noir', '05', 'NOIR', 'للمساء حين يطول.', 'For the long evening.'),
    ]
    made = []
    with sync_playwright() as pw:
        for fn, w, h, key, num, name, ar, en in posts:
            if key not in B:
                print('missing bottle', key); continue
            out = os.path.join(outdir, fn + '.jpg')
            shoot(page(w, h, PAL[key], uri(B[key]), num, name, ar, en), w, h, out, pw)
            made.append(out)
        # five numbers
        if 'row' in B:
            for fn, w, h in [('06-ig-five-numbers', 1080, 1350), ('07-snap-five-numbers', 1080, 1920)]:
                css = f".bottle{{bottom:{int(h*0.30)}px}} .refl{{top:{int(h*0.70)}px}} .floor{{top:{int(h*0.70)}px}}"
                html = page(w, h, PAL['set'], uri(B['row']), '', '01 · 02 · 03 · 04 · 05', 'الأرقام الخمسة.',
                            '50 مل لكل رقم، بحجم الكف كما هو.' if h == 1350 else '50 مل لكل رقم.', css, row=True)
                html = html.replace('<div class="en">50', '<div class="en" style="font-family:Amiri;font-style:normal;direction:rtl">50')
                out = os.path.join(outdir, fn + '.jpg')
                shoot(html, w, h, out, pw)
                made.append(out)
        # AURUM poster frame (also used as the video base)
        if 'aurum' in B:
            out = os.path.join(outdir, '03-tiktok-aurum-04-cover.jpg')
            shoot(page(1080, 1920, PAL['aurum'], uri(B['aurum']), '04', 'AURUM', 'ضوء العصر، في زجاجة.', 'Gold, quietly.'), 1080, 1920, out, pw)
            made.append(out)
    print(json.dumps(made, ensure_ascii=False))

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
