#!/usr/bin/env python3
"""VÉRITÉ NOIR — three label-based compositions (stills + 9:16 cinematic videos).

Built only on the real NOIR label photograph (no generated bottle or label, no upscaling:
every frame samples the source at scale <= 1.0).
Usage: python3 label_noir.py <noir_label_jpg> <out_dir>
Compositions:
  slit   — the label seen through a narrow vertical window in deep black; window opens from a gold hairline.
  pool   — full-bleed label in chiaroscuro; a soft amber light pool drifts from VÉRITÉ down to NOIR.
  macro  — extreme close-up on the NOIR letters; focus pull, slow lateral drift, pull back.
Video: 30 fps, H.264 (-preset veryfast), ~16 Mbps, one file per scene joined with the concat demuxer.
"""
import os, sys, subprocess, math, tempfile
import numpy as np, cv2

FONTS = os.environ.get('VERITE_FONTS', '/tmp/verite_fonts')
CORM = f'{FONTS}/fontsource-cormorant-garamond-5.0.13/package/files'
FPS = 30
GOLD = '#c9a46a'
IVORY = '#efe6d6'

# label landmarks in the 3072x5504 source (fractions)
VERITE = (0.43, 0.20)
NOIR = (0.36, 0.66)


def ease(t):
    t = min(max(t, 0.0), 1.0)
    return t * t * (3 - 2 * t)


def lerp(a, b, t):
    return a + (b - a) * t


class Src:
    def __init__(self, path):
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        self.im = im.astype(np.float32) / 255.0
        self.h, self.w = im.shape[:2]

    def view(self, W, H, cx, cy, scale, blur=0.0):
        """Sample an output WxH view centred on (cx,cy) (fractions). scale = out px per src px, must be <= 1."""
        assert scale <= 1.0001, 'no upscaling'
        cxp, cyp = cx * self.w, cy * self.h
        # keep the view inside the photograph: never mirror or invent label content
        hw, hh = W / 2 / scale, H / 2 / scale
        cxp = min(max(cxp, hw), self.w - hw) if 2 * hw <= self.w else self.w / 2
        cyp = min(max(cyp, hh), self.h - hh) if 2 * hh <= self.h else self.h / 2
        M = np.float32([[scale, 0, W / 2 - cxp * scale], [0, scale, H / 2 - cyp * scale]])
        out = cv2.warpAffine(self.im, M, (W, H), flags=cv2.INTER_AREA if scale < 0.5 else cv2.INTER_LINEAR,
                             borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0))
        if blur > 0.3:
            out = cv2.GaussianBlur(out, (0, 0), blur)
        return out


def grade(img, warmth=1.0):
    """Deep black + amber grade (BGR float)."""
    l = img.mean(axis=2, keepdims=True)
    tint = np.array([0.66, 0.86, 1.0], np.float32)  # B,G,R
    warm = img * (1 - 0.55 * warmth) + l * tint * (0.55 * warmth)
    warm = np.clip((warm - 0.03) / 0.97, 0, 1) ** 1.08
    return warm


def radial(W, H, cx, cy, r, soft=1.0):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - cx * W) / (r * W)) ** 2 + ((y - cy * H) / (r * W)) ** 2)
    return np.clip(1 - d, 0, 1) ** (1.6 * soft)


def vignette(W, H, k=0.55):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.414
    return np.clip(1 - k * d ** 2, 0, 1)[..., None]


_rng = np.random.default_rng(7)


def grain(img, amt=0.018):
    n = _rng.normal(0, amt, img.shape[:2]).astype(np.float32)[..., None]
    return np.clip(img + n, 0, 1)


def overlay_png(html_body, W, H, path, pw):
    html = f"""<html><head><style>
@font-face{{font-family:Corm;font-weight:300;src:url(file://{CORM}/cormorant-garamond-latin-300-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:400;src:url(file://{CORM}/cormorant-garamond-latin-400-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:500;src:url(file://{CORM}/cormorant-garamond-latin-500-normal.woff2)}}
html,body{{margin:0;width:{W}px;height:{H}px;background:transparent;overflow:hidden}}
.c{{position:absolute;left:0;width:100%;text-align:center;font-family:Corm}}
</style></head><body>{html_body}</body></html>"""
    pg = pw.new_page()
    pg.set_viewport_size({'width': W, 'height': H})
    pg.set_content(html)
    pg.wait_for_timeout(300)
    pg.screenshot(path=path, omit_background=True)
    pg.close()
    o = cv2.imread(path, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255.0
    return o


def comp(base, ov, alpha=1.0):
    if ov is None:
        return base
    a = ov[..., 3:4] * alpha
    return base * (1 - a) + ov[..., :3] * a


def to8(img):
    return (np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8)


# ---------------------------------------------------------------- compositions
def slit_frame(src, W, H, t, open_t=1.0):
    """t: 0..1 drift progress; open_t: 0..1 window opening."""
    img = np.zeros((H, W, 3), np.float32) + 0.012
    ww, wh = int(W * 0.56), int(H * 0.60)
    top = int(H * 0.17)
    x0 = (W - ww) // 2
    cy = lerp(0.24, 0.64, ease(t))
    v = grade(src.view(ww, wh, 0.44, cy, scale=0.255 * W / 1080 * (1.0 + 0.03 * t)))
    v *= (0.35 + 0.75 * radial(ww, wh, 0.35, 0.30, 1.4, 0.8))[..., None]
    oh = int(max(2, wh * ease(open_t)))
    yo = top + (wh - oh) // 2
    img[yo:yo + oh, x0:x0 + ww] = v[(wh - oh) // 2:(wh - oh) // 2 + oh]
    # gold hairlines framing the window
    g = np.array([106, 164, 201], np.float32) / 255.0
    lw = max(2, W // 540)
    for y in (yo - int(H * 0.012), yo + oh + int(H * 0.012)):
        img[y:y + lw, x0:x0 + ww] = g
    return img


def slit_text(W, H, pw, tmp):
    top = int(H * 0.17)
    wh = int(H * 0.60)
    return overlay_png(
        f'<div class="c" style="top:{int(H*0.085)}px;font-weight:500;font-size:{int(W*0.026)}px;letter-spacing:{int(W*0.012)}px;color:{GOLD}">VÉRITÉ</div>'
        f'<div class="c" style="top:{top+wh+int(H*0.05)}px;font-weight:300;font-size:{int(W*0.085)}px;letter-spacing:{int(W*0.035)}px;color:{IVORY};padding-left:{int(W*0.035)}px">NOIR</div>',
        W, H, os.path.join(tmp, f'slit-{W}x{H}.png'), pw)


def pool_frame(src, W, H, t, on=1.0):
    cy = lerp(0.42, 0.52, ease(t))
    sc = (W / 1080) * lerp(0.40, 0.45, ease(t))
    v = grade(src.view(W, H, 0.43, cy, scale=sc), warmth=1.1)
    lx, ly = lerp(0.62, 0.42, ease(t)), lerp(0.22, 0.62, ease(t))
    m = radial(W, H, lx, ly, 0.85, 1.0)[..., None]
    v = v * (0.04 + 0.96 * m * ease(on))
    return v * vignette(W, H, 0.7)


def macro_frame(src, W, H, t, focus=1.0, pull=0.0):
    sc = (W / 1080) * lerp(0.98, 0.62, ease(pull))
    cx = lerp(0.30, 0.44, ease(t))
    v = src.view(W, H, cx, NOIR[1] - 0.035, scale=min(sc, 1.0), blur=(1 - ease(focus)) * 22)
    v = grade(v, warmth=1.25)
    m = radial(W, H, 0.45, 0.42, 1.1, 0.7)[..., None]
    v = v * (0.10 + 0.95 * m)
    return v * vignette(W, H, 0.6)


def macro_text(W, H, pw, tmp):
    return overlay_png(
        f'<div class="c" style="top:{int(H*0.07)}px;font-weight:500;font-size:{int(W*0.026)}px;letter-spacing:{int(W*0.012)}px;color:{GOLD}">VÉRITÉ</div>',
        W, H, os.path.join(tmp, f'macro-{W}x{H}.png'), pw)


def endcard_text(W, H, pw, tmp):
    return overlay_png(
        f'<div class="c" style="top:{int(H*0.42)}px;font-weight:300;font-size:{int(W*0.11)}px;letter-spacing:{int(W*0.045)}px;color:{IVORY};padding-left:{int(W*0.045)}px">NOIR</div>'
        f'<div style="position:absolute;top:{int(H*0.42+W*0.17)}px;left:{int(W*0.44)}px;width:{int(W*0.12)}px;height:2px;background:{GOLD}"></div>'
        f'<div class="c" style="top:{int(H*0.42+W*0.21)}px;font-weight:500;font-size:{int(W*0.026)}px;letter-spacing:{int(W*0.012)}px;color:{GOLD};padding-left:{int(W*0.012)}px">VÉRITÉ</div>',
        W, H, os.path.join(tmp, f'end-{W}x{H}.png'), pw)


# ---------------------------------------------------------------- encoding
def encode(frames_fn, n, W, H, out):
    tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                          '-b:v', '16M', '-minrate', '15M', '-maxrate', '20M', '-bufsize', '32M',
                          '-pix_fmt', 'yuv420p', '-r', str(FPS), '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(to8(grain(frames_fn(i / FPS))).tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, out)
    else:
        raise SystemExit('ffmpeg failed: ' + out)


def concat(parts, out):
    lst = out + '.txt'
    open(lst, 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    tmp = out[:-4] + '.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    os.remove(lst)


def main(label, outdir, only=None):
    from playwright.sync_api import sync_playwright
    os.makedirs(outdir, exist_ok=True)
    src = Src(label)
    tmp = tempfile.mkdtemp()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pw = b.new_context(device_scale_factor=1)
        for (W, H, tag) in [(1080, 1350, 'ig-1080x1350'), (1080, 1920, 'story-1080x1920')]:
            ov = slit_text(W, H, pw, tmp)
            cv2.imwrite(f'{outdir}/noir-slit-{tag}.jpg', to8(grain(comp(slit_frame(src, W, H, 0.55), ov), 0.012)), [cv2.IMWRITE_JPEG_QUALITY, 94])
            cv2.imwrite(f'{outdir}/noir-pool-{tag}.jpg', to8(grain(pool_frame(src, W, H, 0.8), 0.012)), [cv2.IMWRITE_JPEG_QUALITY, 94])
            ov = macro_text(W, H, pw, tmp)
            cv2.imwrite(f'{outdir}/noir-macro-{tag}.jpg', to8(grain(comp(macro_frame(src, W, H, 0.5), ov), 0.012)), [cv2.IMWRITE_JPEG_QUALITY, 94])
        if only == 'stills':
            return
        W, H = 1080, 1920
        end = endcard_text(W, H, pw, tmp)
        slit_ov = slit_text(W, H, pw, tmp)
        mac_ov = macro_text(W, H, pw, tmp)
        black = np.zeros((H, W, 3), np.float32) + 0.012

        def endcard(t, d=2.5):
            return comp(black, end, ease(t / 0.8)) * (1 - 0.0 * t)

        # slit: 0-1.2s gold line opens the window (hook), drift to 11s, title fades in 1.5s; end card 2.5s
        def slit(t, D=11.0):
            f = slit_frame(src, W, H, t / D, open_t=t / 1.2)
            return comp(f, slit_ov, ease((t - 1.0) / 1.2))
        # pool: light comes on by 1.0s over VÉRITÉ, drifts down to NOIR
        def pool(t, D=11.0):
            return pool_frame(src, W, H, t / D, on=t / 1.0)
        # macro: focus pull done by 1.3s, lateral drift, pull back from 7s
        def macro(t, D=11.0):
            f = macro_frame(src, W, H, t / D, focus=t / 1.3, pull=(t - 7.0) / 4.0)
            return comp(f, mac_ov, ease((t - 1.5) / 1.0))

        for name, fn in [('slit', slit), ('pool', pool), ('macro', macro)]:
            if only and only != name:
                continue
            a = f'{tmp}/{name}-a.mp4'
            e = f'{tmp}/{name}-end.mp4'
            # crossfade into end card lives inside the end scene file
            last = fn(11.0)

            def endscene(t, last=last):
                k = ease(t / 0.6)
                return last * (1 - k) + endcard(t) * k
            encode(fn, int(11.0 * FPS), W, H, a)
            encode(endscene, int(2.5 * FPS), W, H, e)
            concat([a, e], f'{outdir}/noir-{name}-tiktok-13s.mp4')
        b.close()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
