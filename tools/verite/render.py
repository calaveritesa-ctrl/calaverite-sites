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

# ---------------------------------------------------------------------------
# Cinematic 9:16 video (2026 short-video standard): built on the REAL product
# photo (cutout) with moving amber light, slow push-in, deep-black/amber grade,
# light grain. One file per scene, then ffmpeg concat. Text = approved copy only.
# Usage: python3 render.py --video <bottle_cutout.png> <out.mp4> <beats.json>
# beats.json: {"palette": "aurum", "scenes": [{"dur": 3, "light": [x0, x1],
#   "zoom": [z0, z1], "reveal": [r0, r1], "shadow": [s0, s1], "text": "...",
#   "font": "ar|lat", "end": false}, ...]}
#   light  = horizontal position of the light band (0..1) at scene start/end
#   reveal = bottle visibility (0 dark .. 1 fully lit); shadow = shadow length
# ---------------------------------------------------------------------------
W, H, FPS = 1080, 1920, 30

def _overlay(text, font, pw, w=W, h=H, size=None, y=0.80, color='#efe6d6', sub=None):
    """Render a transparent text layer with Amiri (Arabic) / Cormorant (Latin)."""
    fam = 'Amiri' if font == 'ar' else 'Corm'
    size = size or (64 if font == 'ar' else 58)
    ls = '0' if font == 'ar' else '14px'
    subhtml = f'<div style="font-family:Corm;font-size:30px;letter-spacing:6px;color:#9d927f;margin-top:26px">{sub}</div>' if sub else ''
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS_FONTS}
    html,body{{margin:0;background:transparent;width:{w}px;height:{h}px;overflow:hidden}}
    .t{{position:absolute;top:{int(h*y)}px;width:100%;text-align:center;font-family:{fam};font-weight:400;
       font-size:{size}px;letter-spacing:{ls};color:{color};direction:{'rtl' if font=='ar' else 'ltr'}}}
    </style></head><body><div class="t">{text}{subhtml}</div></body></html>"""
    import tempfile
    from PIL import Image as _I
    f = tempfile.NamedTemporaryFile(suffix='.html', delete=False, mode='w'); f.write(html); f.close()
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.goto('file://' + f.name); pg.wait_for_timeout(400)
    png = f.name + '.png'; pg.screenshot(path=png, omit_background=True); b.close()
    return _I.open(png).convert('RGBA')

def _ease(t):
    return t * t * (3 - 2 * t)

def cine(bottle_png, out_mp4, beats):
    import numpy as np, tempfile
    from playwright.sync_api import sync_playwright
    p = PAL.get(beats.get('palette', 'set'), PAL['set'])
    hexrgb = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], np.float32)
    amber = hexrgb(p['gold'])
    bot = Image.open(bottle_png).convert('RGBA')
    bh = int(H * 0.52); bot = bot.resize((int(bot.width * bh / bot.height), bh), Image.LANCZOS)
    B = np.asarray(bot).astype(np.float32) / 255.0
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    base = np.zeros((H, W, 3), np.float32) + hexrgb(p['bg2']) / 255.0
    vign = np.clip(1.15 - (((xx - W/2) / (W*0.75))**2 + ((yy - H*0.45) / (H*0.62))**2), 0, 1)[..., None]
    floor_y = int(H * 0.72)
    rng = np.random.default_rng(7)
    tmpd = tempfile.mkdtemp()
    parts = []
    with sync_playwright() as pw:
        for si, sc in enumerate(beats['scenes']):
            ov = None
            if sc.get('end'):
                ov = _overlay('VÉRITÉ', 'lat', pw, size=88, y=0.44, color=p['gold'], sub='verite-sa.com')
            elif sc.get('text'):
                ov = _overlay(sc['text'], sc.get('font', 'ar'), pw)
            O = np.asarray(ov).astype(np.float32) / 255.0 if ov is not None else None
            n = int(sc['dur'] * FPS)
            seg = os.path.join(tmpd, f's{si:02d}.mp4')
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                                   '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                                   '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), seg], stdin=subprocess.PIPE)
            for i in range(n):
                t = _ease(i / max(1, n - 1))
                lerp = lambda k, d: d[0] + (d[1] - d[0]) * t if k in sc else None
                lx = lerp('light', sc.get('light', [0.5, 0.5])) or 0.5
                z = lerp('zoom', sc.get('zoom', [1, 1])) or 1.0
                rv = sc.get('reveal', [1, 1]); rv = rv[0] + (rv[1] - rv[0]) * t
                sh = sc.get('shadow', [0.15, 0.15]); sh = sh[0] + (sh[1] - sh[0]) * t
                f = base.copy()
                # soft amber light band (warm side light), moving horizontally
                band = np.exp(-((xx - lx * W) / (W * 0.20))**2) * np.exp(-((yy - H*0.45) / (H*0.40))**2)
                f += band[..., None] * (amber / 255.0) * 0.55
                f *= vign
                if not sc.get('end'):
                    # floor hairline
                    f[floor_y:floor_y+1] += (amber / 255.0) * 0.25 * np.exp(-((xx[0] - W/2) / (W*0.35))**2)[:, None]
                    # bottle (real photo, only uniformly scaled: no warping)
                    zb = bot.resize((int(bot.width * z), int(bot.height * z)), Image.LANCZOS)
                    Z = np.asarray(zb).astype(np.float32) / 255.0
                    x0 = W//2 - zb.width//2; y0 = floor_y - zb.height
                    # cast shadow on the floor (lengthens with `shadow`)
                    sl = int(H * sh); sx0 = max(0, x0 - 20); sx1 = min(W, x0 + zb.width + int(W*0.25*sh))
                    if sl > 2:
                        g = np.linspace(0.55, 0, sl)[:, None, None]
                        f[floor_y:floor_y+sl, sx0:sx1] *= (1 - g * 0.9)
                    # lighting on the bottle: reveal + side light from the band position
                    lit = rv * (0.35 + 0.65 * np.exp(-((np.arange(zb.width) + x0 - lx * W) / (W*0.45))**2))[None, :, None]
                    ys, ye = max(0, y0), min(H, y0 + zb.height); xs, xe = max(0, x0), min(W, x0 + zb.width)
                    Zc = Z[ys-y0:ye-y0, xs-x0:xe-x0]; a = Zc[..., 3:4]
                    f[ys:ye, xs:xe] = f[ys:ye, xs:xe] * (1 - a) + Zc[..., :3] * lit[:, xs-x0:xe-x0] * a
                    # faint reflection
                    rh = min(int(zb.height * 0.30), H - floor_y - 1)
                    R = Z[::-1][:rh]; ra = R[..., 3:4] * np.linspace(0.12, 0, rh)[:, None, None] * rv
                    Rc = R[:, xs-x0:xe-x0]; rac = ra[:, xs-x0:xe-x0]
                    f[floor_y:floor_y+rh, xs:xe] = f[floor_y:floor_y+rh, xs:xe] * (1 - rac) + Rc[..., :3] * rac
                if O is not None:  # text fades in over the first 0.6 s, out over the last 0.3 s
                    al = min(1, i / (0.6 * FPS)) * min(1, (n - i) / (0.3 * FPS) if not sc.get('end') else 1)
                    oa = O[..., 3:4] * al
                    f = f * (1 - oa) + O[..., :3] * oa
                # grade: lift amber in highlights, keep blacks deep; light grain
                f = np.clip(f, 0, 1) ** 1.08
                f += rng.normal(0, 0.012, (H, W, 1)).astype(np.float32)
                ff.stdin.write((np.clip(f, 0, 1) * 255).astype(np.uint8).tobytes())
            ff.stdin.close(); ff.wait()
            parts.append(seg)
    lst = os.path.join(tmpd, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{s}'\n" for s in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-r', str(FPS), '-pix_fmt', 'yuv420p',
                    '-movflags', '+faststart', '-an', out_mp4], check=True)
    return out_mp4

# Approved AURUM script (verite-mkt-20261206-content, names without numbers per Sultan 7 Dec 2026).
AURUM_BEATS = {"palette": "aurum", "scenes": [
    {"dur": 3, "light": [-0.15, 0.30], "reveal": [0.05, 0.35], "zoom": [1.00, 1.02], "shadow": [0.05, 0.08]},
    {"dur": 4, "light": [0.30, 0.42], "reveal": [0.35, 0.75], "zoom": [1.02, 1.08], "shadow": [0.08, 0.12], "text": "AURUM", "font": "lat"},
    {"dur": 4, "light": [0.42, 0.20], "reveal": [0.75, 0.85], "zoom": [1.08, 1.10], "shadow": [0.10, 0.22], "text": "ضوء العصر، في زجاجة."},
    {"dur": 4, "light": [0.50, 0.52], "reveal": [0.90, 0.95], "zoom": [1.00, 1.00], "shadow": [0.15, 0.15], "text": "50 مل · للجنسين"},
    {"dur": 3, "light": [0.52, 0.58], "reveal": [0.95, 0.95], "zoom": [1.00, 1.03], "shadow": [0.15, 0.16], "text": "عيّنة مع كل طلب."},
    {"dur": 2, "light": [0.50, 0.50], "end": True},
]}

if __name__ == '__main__':
    if sys.argv[1] == '--video':
        beats = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else AURUM_BEATS
        print(cine(sys.argv[2], sys.argv[3], beats))
    else:
        main(sys.argv[1], sys.argv[2])
