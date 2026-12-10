#!/usr/bin/env python3
"""VÉRITÉ bottle-free designs (type + procedural texture), identity lock 2026-12-07.

Used when no official high-resolution bottle photo exists: nothing here draws or generates a
bottle or a label. All text is the approved copy, set in Cormorant Garamond (Latin) / Amiri (Arabic).
Textures are computed natively at the output size (no upscaling).

Fonts: set VERITE_FONTS, or run render.py once (it unpacks them to /tmp/verite_fonts).
Usage: python3 type_cards.py <out_dir> [signature|set|ember|noir|pair|noirclose ...]
Scenes: signature = inkless engraved line on ivory paper · set = five names on light marble
        ember = glow under ash · noir = amber horizon on black · pair = paper / ash diptych
        noirclose = slow close-up on the real label photo (campaign-20261207/noir-label-closeup-b.jpg)
"""
import os, sys, subprocess, tempfile, wave
import numpy as np, cv2
from PIL import Image
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
FONTS = os.environ.get('VERITE_FONTS', '/tmp/verite_fonts')
AM = f'{FONTS}/fontsource-amiri-5.0.13/package/files'
CO = f'{FONTS}/fontsource-cormorant-garamond-5.0.13/package/files'
FPS, SR = 30, 44100
IVORY, INK, GOLD, BONE = '#f1e8d8', '#17120d', '#c9a46a', '#efe6d6'
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
F = np.float32

# ---------- type ----------
_pw = _br = None
def text(w, h, items):
    """items: (string, 'ar'|'lat', size, y-centre fraction, colour[, letter-spacing em]) -> HxWx4 float"""
    global _pw, _br
    if _br is None:
        _pw = sync_playwright().start(); _br = _pw.chromium.launch()
    d = ''
    for it in items:
        s, f, size, y, col = it[:5]
        ls = it[5] if len(it) > 5 else (0 if f == 'ar' else .16)
        d += (f'<div style="position:absolute;top:{y*h:.1f}px;left:0;width:{w}px;text-align:center;transform:translateY(-50%);'
              f'font-family:{"Amiri" if f=="ar" else "Corm"};font-weight:{400 if f=="ar" else 500};font-size:{size}px;line-height:1.5;white-space:nowrap;'
              f'letter-spacing:{ls}em;{"" if f=="ar" else f"padding-left:{ls}em;box-sizing:border-box;"}direction:{"rtl" if f=="ar" else "ltr"};color:{col}">{s}</div>')
    html = f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:Amiri;src:url(file://{AM}/amiri-arabic-400-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:500;src:url(file://{CO}/cormorant-garamond-latin-500-normal.woff2)}}
html,body{{margin:0;background:transparent}}</style>{d}"""
    p = tempfile.mktemp('.html'); open(p, 'w').write(html)
    pg = _br.new_page(viewport=dict(width=w, height=h)); pg.goto('file://' + p)
    pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(250)
    ok = pg.evaluate("[...document.fonts].filter(f=>f.status=='error').length")
    assert ok == 0, 'font failed'
    pg.screenshot(path=p + '.png', omit_background=True); pg.close()
    return np.asarray(Image.open(p + '.png').convert('RGBA'), F) / 255

def over(f, t, a=1.):
    if a <= 0: return f
    m = t[..., 3:] * F(a)
    return f * (1 - m) + t[..., :3] * m

# ---------- texture ----------
def noise(w, h, cell, seed, oct=5, gain=.5, ax=1.):
    r = np.random.default_rng(seed); o = np.zeros((h, w), F); amp = 1.; tot = 0
    for _ in range(oct):
        g = r.standard_normal((max(3, int(h / cell) + 3), max(3, int(w / (cell * ax)) + 3))).astype(F)
        o += amp * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); tot += amp * amp
        amp *= gain; cell = max(1.2, cell / 2)
    return (o / np.sqrt(tot)).astype(F)

def ss(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def grid(w, h):
    y, x = np.mgrid[0:h, 0:w].astype(F); return x / w, y / h
def C(h): return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], F) / 255
def normals(z, k):
    z = z.astype(F); return -cv2.Sobel(z, cv2.CV_32F, 1, 0, ksize=3) * k, -cv2.Sobel(z, cv2.CV_32F, 0, 1, ksize=3) * k

# SIGNATURE — engraved, inkless line raked by amber light. An abstract flourish, not a real signature.
class Paper:
    def __init__(s, w, h, cy=.36, sc=1.):
        s.w, s.h = w, h
        z = noise(w, h, 3, 1, 2) * .22 + noise(w, h, 90, 2, 3) * .8 + noise(w, h, 3, 5, 2, ax=6) * .16
        P = [(-.385,.03),(-.33,-.04),(-.27,-.16),(-.235,-.20),(-.225,-.15),(-.26,-.02),(-.29,.08),(-.285,.11),(-.26,.08),(-.22,.0),(-.185,-.045),
             (-.175,-.02),(-.185,.02),(-.165,.025),(-.13,-.02),(-.105,-.045),(-.095,-.02),(-.10,.015),(-.075,.015),(-.04,-.015),(-.01,-.03),(.02,-.02),(.03,.01),(.06,.012),
             (.10,-.005),(.15,-.02),(.22,-.035),(.30,-.06),(.40,-.10),(.44,-.12)]
        pts = []; Q = [P[0]] + P + [P[-1]]
        for i in range(len(P) - 1):
            a, b, c, d = [np.array(q) for q in Q[i:i+4]]
            for t in np.linspace(0, 1, 60, endpoint=False):
                pts.append(.5 * (2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
        p = np.array(pts); kk = np.hanning(91); kk /= kk.sum()
        p = np.c_[[np.convolve(np.pad(p[:, q], 45, mode='edge'), kk, 'valid') for q in (0, 1)]].T
        s.p = np.c_[w * (.5 + p[:, 0] * .92 * sc), h * cy + w * p[:, 1] * 1.15 * sc]
        sp = np.r_[0, np.cumsum(np.hypot(*np.diff(s.p, axis=0).T))]; s.sp = sp / sp[-1]
        pr = np.full((h, w), 2., F); g = np.zeros((h, w), F)
        for i in range(len(s.p) - 1):
            v = np.hypot(*(s.p[i+1] - s.p[i])); th = int(round(np.clip(8 - v * .5, 3.4, 6.5) * w / 1080))
            a, b = [tuple(int(q * 16) for q in s.p[j]) for j in (i, i+1)]
            cv2.line(g, a, b, 1., th, cv2.LINE_AA, 4)
            x0, y0 = np.int32(s.p[i]) - 16; x0 = max(x0, 0); y0 = max(y0, 0)
            sub = pr[y0:y0+36, x0:x0+36]; sub[:] = np.minimum(sub, s.sp[i])
        s.g = cv2.GaussianBlur(g, (0, 0), 2.0 * w / 1080); s.pr = cv2.GaussianBlur(pr, (0, 0), 3)
        s.z = z; s.nx, s.ny = normals(z, .050); s.gx, s.gy = normals(-s.g, .30)
        s.x, s.y = grid(w, h)
    def frame(s, prog=1., lx=.0, amb=.0):
        m = ss(prog + .012, prog - .004, s.pr) if prog < 1 else 1.
        nx, ny = s.nx + s.gx * m, s.ny + s.gy * m
        d = np.hypot(s.x - lx, (s.y - .36) * s.h / s.w * .62)
        fall = np.exp(-(d / .78) ** 2) * 1.02 + .10 + amb
        sh = np.clip(.84 - nx * .95 - ny * .50 - s.g * m * .16, 0, 2.2)
        spec = np.clip(-s.gx * m - .22, 0, 2) * .55
        f = C('#f2e8d6') * (sh * fall)[..., None] * np.array([1.0, .955, .87], F)
        f += (spec * fall)[..., None] * np.array([1., .72, .36], F) * .9
        if 0 < prog < 1:
            q = s.p[min(len(s.p) - 1, np.searchsorted(s.sp, prog))]
            r2 = ((s.x * s.w - q[0]) ** 2 + (s.y * s.h - q[1]) ** 2) / (s.w / 1080) ** 2
            f += (np.exp(-r2 / 90) * .9 + np.exp(-r2 / 5200) * .13)[..., None] * np.array([1., .74, .38], F)
        return f

# SET — light marble, faint grey veins, warm window light.
class Marble:
    def __init__(s, w, h):
        x, y = grid(w, h); u = w / 1080
        a = h / w
        warp = noise(w, h, 620 * u, 11, 2, .5) * .13 + noise(w, h, 130 * u, 12, 5, .5) * .016
        warp2 = noise(w, h, 420 * u, 15, 2, .5) * .10 + noise(w, h, 90 * u, 16, 5, .5) * .012
        fade = ss(-.8, 1.0, noise(w, h, 260 * u, 17, 3))
        q1, q2 = x * .80 + y * a * .60 + warp, x * .80 - y * a * .42 + warp2
        v1 = v2 = v3 = np.zeros((h, w), F)
        for c0, k, o in ((.10, .006, .8), (.38, .003, .6), (.86, .008, .9), (1.02, .003, .5), (1.28, .005, .8), (1.62, .004, .6)):
            v1 = v1 + o * (np.exp(-np.abs(q1 - c0) / k) + .30 * np.exp(-np.abs(q1 - c0) / (k * 7))) * (.15 + .85 * fade)
        for c0, k, o in ((.55, .0025, .6), (.02, .002, .5), (-.30, .003, .5)):
            v2 = v2 + o * np.exp(-np.abs(q2 - c0) / k) * (1 - fade)
        cloud = ss(-1.5, 1.8, noise(w, h, 420 * u, 13, 5))
        b = .955 - .06 * (1 - cloud) - .17 * v1 - .13 * v2 + noise(w, h, 2, 14, 1) * .006
        s.b = b[..., None] * np.array([1., .985, .955], F); s.x, s.y = x, y
    def frame(s, t=.5):
        p = s.x * .9 + s.y * .55 - (.15 + .35 * t)
        band = ss(-.18, .12, p) * (1 - ss(.42, .78, p)) * (1 - .22 * np.exp(-((p - .22) / .03) ** 2))
        l = .80 + .22 * cv2.GaussianBlur(band.astype(F), (0, 0), 14)
        c = np.array([1., .955, .88], F) * band[..., None] + np.array([.94, .955, .97], F) * (1 - band[..., None])
        return s.b * l[..., None] * c

# EMBER — ash, one breath, glow beneath. No flame.
class Ash:
    def __init__(s, w, h, cy=.60):
        x, y = grid(w, h); u = w / 1080; s.w, s.h, s.x, s.y, s.cy = w, h, x, y, cy
        z = noise(w, h, 150 * u, 21, 7, .58) + .35 * noise(w, h, 14 * u, 22, 3)
        nx, ny = normals(z, .30); s.ash = np.clip(.42 + nx * .55 + ny * .55 + .05 * z, .03, 1.2)
        # coals glowing through the ash: shaded by the ash relief plus a few hot grains (no flame shapes)
        r = np.random.default_rng(4)
        lump = ss(-1.1, 1.3, noise(w, h, 80 * u, 24, 3, .5))
        grain = ss(1.15, 2.2, noise(w, h, 9 * u, 25, 2)) * ss(-.2, 1., noise(w, h, 70 * u, 29, 3))
        s.hot = np.clip(s.ash * 1.15 * (.30 + .70 * lump) + .95 * cv2.GaussianBlur(grain, (0, 0), 1.2 * u), 0, 1.4).astype(F)
        s.cover = ss(-.15, 1.25, noise(w, h, 46 * u, 28, 6, .6))
        s.wob = noise(w, h, 130 * u, 26, 5, .55) * .085 + noise(w, h, 20 * u, 27, 3) * .02
        s.fl = [(r.uniform(.2, .8), r.uniform(-.12, .10), r.uniform(0, .35), r.uniform(.25, 1.1), r.uniform(1.2, 4.5), r.uniform(-.6, .6)) for _ in range(130)]
    def frame(s, open_=1., heat=1., amb=.16, tf=None):
        asp = s.h / s.w
        r = np.hypot((s.x - .5) * .92, (s.y - s.cy) * asp * 1.18) + s.wob
        R = .33 * open_
        hole = ss(R + .05, R - .22, r) * (1 - .55 * s.cover) if open_ > 0 else np.zeros_like(r)
        rim = np.zeros_like(r)
        light = np.exp(-(r / .55) ** 2)
        base = s.ash[..., None] * np.array([.62, .58, .54], F) * (amb * (1.25 - .9 * np.abs(s.y - .5) * 2).clip(.05)[..., None])
        base = base + s.ash[..., None] * np.array([1., .56, .22], F) * (np.exp(-(r / .40) ** 2) * .62 * heat * min(1, open_ * 1.3))[..., None]
        T = np.clip(s.hot * heat * (.25 + 1.0 * np.exp(-(r / .24) ** 2)), 0, 1.6)
        bed = np.stack([T * 1.02, T ** 1.25 * .60, T ** 1.7 * .26], -1)
        f = base * (1 - hole[..., None]) + bed * hole[..., None]
        f += (rim * .07 * heat)[..., None] * np.array([1., .45, .12], F)
        g = cv2.resize(f, (s.w // 8, s.h // 8), interpolation=cv2.INTER_AREA)
        g = cv2.resize(cv2.GaussianBlur(g, (0, 0), 9), (s.w, s.h)) * hole.max()
        f = f + .42 * g * np.array([1., .95, .8], F)
        if tf is not None and 0 < tf < 2.4:     # ash flakes lifted by the breath
            for x0, y0, dl, sp, sz, sw in s.fl:
                a = tf - dl
                if a <= 0 or a > 2: continue
                k = 1 - np.exp(-a * 2.2)
                X = (x0 + (x0 - .5) * 1.1 * sp * k + .03 * np.sin(a * 3 + sw * 9) + sw * .12 * k) * s.w
                Y = (s.cy + y0 - sp * .42 * k + .05 * a * a) * s.h
                al = min(1, a * 6) * max(0, 1 - a / 2) * .55
                if 4 < X < s.w - 4 and 4 < Y < s.h - 4:
                    c = np.array([.62, .50, .40]) if sw < .25 else np.array([1., .55, .2])
                    cv2.circle(f, (int(X), int(Y)), int(sz), tuple(float(q) for q in c * al), -1, cv2.LINE_AA)
        return f

# NOIR — one amber horizon on deep black.
class Horizon:
    def __init__(s, w, h):
        x, y = grid(w, h); Rr = 1.9; d = np.hypot(x - .5, (y - .60) * h / w - Rr) - Rr
        s.d = d; s.x = x; s.st = noise(w, h, 2, 31, 1)
    def frame(s, lx=.5, k=1.):
        a = np.exp(-((s.x - lx) / .30) ** 2)
        out = s.d > 0
        l = np.exp(-np.abs(s.d) / .0022) * 1.1 + np.where(out, np.exp(-np.maximum(s.d, 0) / .035) * .42 + np.exp(-np.maximum(s.d, 0) / .16) * .16, np.exp(np.minimum(s.d, 0) / .012) * .18)
        f = (l * a * k)[..., None] * np.array([1., .66, .30], F)
        f += (np.exp(-np.abs(s.d) / .0016) * np.exp(-((s.x - lx) / .10) ** 2) * k)[..., None] * np.array([1., .9, .7], F)
        return f + np.array([.012, .011, .011], F)

# ---------- finish ----------
_rng = np.random.default_rng(9)
_grain = [_rng.normal(0, 1, (2000, 1200)).astype(F) for _ in range(6)]
def finish(f, i=0, g=.014, vig=.25):
    f = f.astype(F); h, w = f.shape[:2]
    if vig:
        y, x = np.ogrid[-1:1:h*1j, -1:1:w*1j]
        f = f * (1 - vig * np.clip(x*x*.55 + y*y*.75 - .25, 0, 1)).astype(F)[..., None]
    f = f + _grain[i % 6][:h, :w, None] * g
    return (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)

def still(f, name, **k):
    Image.fromarray(finish(f, **k)).save(f'{OUT}/{name}.jpg', quality=95, subsampling=0); print(name, flush=True)

def zoom(f, z, rot=0):
    f = f.astype(F); h, w = f.shape[:2]
    return cv2.warpAffine(f, cv2.getRotationMatrix2D((w/2, h/2), rot, z), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

def env(t, a, b, up=.6, dn=.4):  # fade in from a, out by b
    return float(ss(a, a + up, t) * (1 - ss(b - dn, b, t)))

def video(name, dur, fn, snd):
    wav = tempfile.mktemp('.wav'); s = snd(np.arange(int(dur * SR)) / SR)
    s = s * np.clip(np.minimum(np.arange(len(s)), np.arange(len(s))[::-1]) / (SR * .05), 0, 1)
    with wave.open(wav, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(s, -1, 1) * 32000).astype('<i2').tobytes())
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', wav,
        '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '17M', '-minrate', '17M', '-maxrate', '17M', '-bufsize', '17M', '-x264-params', 'nal-hrd=cbr',
        '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{OUT}/{name}.mp4'], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        ff.stdin.write(finish(fn(i / FPS).astype(F), i).tobytes())
    ff.stdin.close(); ff.wait(); print(name, flush=True)

# ---------- sound (synthesised; no music) ----------
def tone(t, t0, f=55, L=3., a=.25):
    u = np.clip(t - t0, 0, None); return a * (np.sin(2*np.pi*f*u) + .35*np.sin(4*np.pi*f*u)) * np.exp(-u / L) * ss(0, .06, u)
def hiss(t, lo, hi, seed):
    x = np.fft.rfft(np.random.default_rng(seed).standard_normal(len(t))); fr = np.fft.rfftfreq(len(t), 1 / SR)
    x[(fr < lo) | (fr > hi)] = 0; y = np.fft.irfft(x, len(t)); return y / np.abs(y).max()

END = lambda: text(1080, 1920, [('VÉRITÉ', 'lat', 112, .475, GOLD, .2), ('verite-sa.com', 'lat', 38, .55, '#b9ab92', .12)])
def to_end(f, t, a, E):
    k = float(ss(a - .15, a + .25, t))
    return over(f * (1 - k), E, float(ss(a + .15, a + .5, t)))

# ---------- scenes ----------
def signature():
    def lay(h, y): return [('SIGNATURE.', 'lat', 92, y, INK, .12), ('يُكتب على الجلد، لا على الورق.', 'ar', 66, y + 110 / h, INK)]
    f = Paper(1080, 1350, .34).frame(1, .10, .16); still(over(f, text(1080, 1350, lay(1350, .68))), 'signature-ig-1080x1350')
    P = Paper(1080, 1920, .38); still(over(P.frame(1, .10, .16), text(1080, 1920, lay(1920, .62))), 'signature-story-1080x1920')
    T1 = text(1080, 1920, lay(1920, .62)); E = END()
    def fn(t):
        pr = .05 + .95 * float(ss(-.5, 2.9, t)); lx = -.05 + .30 * float(ss(0, 6, t)); amb = .16 * float(ss(1.8, 3.6, t))
        f = zoom(P.frame(min(pr, 1) if t < 3 else 1., lx, amb), 1.10 - .10 * float(ss(0, 6, t)))
        return to_end(over(f, T1, float(ss(3., 3.7, t))), t, 6., E)
    video('signature-tiktok-7s', 7, fn, lambda t: hiss(t, 1800, 6500, 1) * .16 * (1 - ss(2.6, 3., t)) * (.45 + .55 * np.abs(np.sin(t * 7.3) * np.sin(t * 3.1))) + tone(t, 1.5) + tone(t, 3.))

NAMES = ['SIGNATURE', 'EMBER', 'ONYX', 'AURUM', 'NOIR']
def five():
    for h, nm in ((1350, 'set-ig-1080x1350'), (1920, 'set-story-1080x1920')):
        y0, dy = (.17, .098) if h == 1350 else (.235, .075)
        it = [(n, 'lat', 84, y0 + i * dy, INK, .22) for i, n in enumerate(NAMES)]
        yb = y0 + 5 * dy + (.035 if h == 1350 else .03)
        it += [('خمسة عطور. اختر الذي يشبهك.', 'ar', 62, yb, INK), ('عيّنة مع كل طلب', 'ar', 42, yb + 95 / h, '#4a4036')]
        still(over(Marble(1080, h).frame(.5), text(1080, h, it)), nm, vig=.08)
    M = Marble(1080, 1920); E = text(1080, 1920, [('VÉRITÉ', 'lat', 112, .475, INK, .2), ('verite-sa.com', 'lat', 38, .55, '#4a4036', .12)])
    L = [text(1080, 1920, [(n, 'lat', 92, .265 + i * .082, INK, .22)]) for i, n in enumerate(NAMES)]
    Q = text(1080, 1920, [('اختر الذي يشبهك.', 'ar', 74, .71, INK)])
    def fn(t):
        f = zoom(M.frame(t / 7), 1.0 + .03 * t / 7); o = 1 - float(ss(5.85, 6.2, t))
        for i, l in enumerate(L): f = over(f, l, float(ss(.15 + i * .75, .75 + i * .75, t)) * o)
        return over(over(f, Q, float(ss(4., 4.7, t)) * o), E, float(ss(6.15, 6.5, t)))
    video('set-tiktok-7s', 7, fn, lambda t: sum(tone(t, .15 + i * .75, 98, .9, .13) for i in range(5)) + tone(t, 4., 65, 3, .22))

def ember():
    def lay(h, y): return [('EMBER.', 'lat', 104, y, BONE, .16), ('دفءٌ لا يُعلن عن نفسه.', 'ar', 68, y + 120 / h, BONE)]
    for h, nm, cy, y in ((1350, 'ember-ig-1080x1350', .70, .20), (1920, 'ember-story-1080x1920', .66, .24)):
        still(over(Ash(1080, h, cy).frame(1., 1., .13), text(1080, h, lay(h, y))), nm)
    A = Ash(1080, 1920, .60); T1 = text(1080, 1920, lay(1920, .235)); E = END()
    def fn(t):
        o = float(ss(.35, 1.1, t)) ** .8; br = 1 + .10 * np.sin(t * 2.4)
        heat = (1.15 - .40 * float(ss(1.6, 3.2, t))) * br
        f = zoom(A.frame(o, heat, .62 - .50 * float(ss(.5, 2.2, t)), t - .35), 1.02 + .08 * float(ss(0, 6, t)))
        return to_end(over(f, T1, float(ss(2.4, 3.3, t))), t, 6., E)
    r = np.random.default_rng(3); ck = [(r.uniform(.8, 6), r.uniform(.05, .22)) for _ in range(38)]
    def snd(t):
        s = hiss(t, 250, 1800, 5) * .30 * np.exp(-((t - .6) / .28) ** 2) + tone(t, 1.0, 49) + tone(t, 3., 49)
        n = hiss(t, 1500, 8000, 6)
        for a, g in ck: s = s + n * g * 2 * np.where(t > a, np.exp(-(t - a) * 260), 0)
        return s
    video('ember-tiktok-7s', 7, fn, snd)

def noir():
    for h, nm in ((1350, 'noir-horizon-ig-1080x1350'), (1920, 'noir-horizon-story-1080x1920')):
        still(over(Horizon(1080, h).frame(.5, .95), text(1080, h, [('NOIR', 'lat', 118, .36, BONE, .26), ('أينما كنت.', 'ar', 74, .36 + 135 / h, BONE)])), nm)

def pair():
    for h, nm in ((1350, 'pair-ig-1080x1350'), (1920, 'pair-story-1080x1920')):
        H2 = h // 2; a = Paper(1080, H2, .50, .62).frame(1, .12, .14); b = Ash(1080, h - H2, .44).frame(.62, .95, .14)
        f = np.vstack([a, b]); f[H2-1:H2+1] = C(GOLD) * .8
        yl = .42 if h == 1350 else .43
        still(over(f, text(1080, h, [('SIGNATURE', 'lat', 66, yl, INK, .22), ('EMBER', 'lat', 66, .855 if h == 1350 else .82, BONE, .22),
              ('والاثنان الآخران، <span style="font-family:Corm;font-size:.86em">SIGNATURE</span> و<span style="font-family:Corm;font-size:.86em">EMBER</span>، في المتجر.', 'ar', 50, (.93 if h == 1350 else .875), BONE)])), nm)

def noirclose():
    src = np.asarray(Image.open(f'{REPO}/src/media/retail/campaign-20261207/noir-label-closeup-b.jpg').convert('RGB'))
    sm = cv2.resize(src, (2304, 4128), interpolation=cv2.INTER_AREA); k = .75
    E = text(1080, 1920, [('NOIR', 'lat', 140, .40, BONE, .26), ('عيّنة مع كل طلب', 'ar', 62, .49, BONE), ('الضمان الذهبي', 'ar', 62, .535, GOLD), ('verite-sa.com', 'lat', 40, .605, '#b9ab92', .12)])
    x, y = grid(1080, 1920)
    def shot(cx, cy, cw, rot):  # cw: crop width in source px (always >= 1080*1.2, so it only scales down)
        s = 1080 / (cw * k)
        M = cv2.getRotationMatrix2D((cx * k, cy * k), rot, s); M[:, 2] += np.array([540, 960]) - np.array([cx * k, cy * k])
        return cv2.warpAffine(sm, M, (1080, 1920), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(F) / 255
    def fn(t):
        u = float(ss(-1.2, 8.2, t)) ; e = t / 8
        f = shot(1290 - 60 * u, 3500 - 30 * u, 1760 + 640 * u, 17 - 3 * u)
        lum = f.mean(-1, keepdims=True); f = (f * .72 + lum * .28) ** 1.35
        # hook (0-1.5 s): a thin blade of amber crosses the dark label; then a wide slow light
        a = np.exp(-((x + y * .35 - (-.02 + 1.5 * t / 1.5)) / .085) ** 2) * (1 - ss(1.3, 1.7, t))
        c = -.30 + 1.05 * float(ss(1.2, 7.5, t))
        b = np.exp(-((x + y * .18 - c - .12) / .34) ** 2) * float(ss(1.1, 2.4, t))
        l = (.035 + 1.1 * a + 1.02 * b)[..., None]
        f = f * l * np.array([1., .86, .68], F) * (ss(.20, .33, y) * (1 - ss(.66, .73, y)))[..., None]
        o = float(ss(7.3, 8.0, t))
        return over(f * (1 - o), E, float(ss(8.0, 8.7, t)))
    still(fn(5.2).astype(F), 'noir-slowclose-cover-1080x1920')
    video('noir-slowclose-11s', 11, fn, lambda t: tone(t, .2, 110, .8, .16) + tone(t, 1.5, 49, 4, .28) + tone(t, 4.8, 49, 4, .24) + tone(t, 8., 41, 3, .22) + hiss(t, 80, 400, 8) * .025)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    S = dict(signature=signature, set=five, ember=ember, noir=noir, pair=pair, noirclose=noirclose)
    for n in sys.argv[2:] or S: S[n]()
    if _br: _br.close(); _pw.stop()
