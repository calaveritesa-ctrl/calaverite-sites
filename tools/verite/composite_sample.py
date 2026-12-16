"""Golden-guarantee composite: official EMBER lifestyle shot + the real EMBER sample.

Base  : assets_src/verite/ember-lifestyle-1260x2736.png (unchanged bottle, no upscaling)
Insert: EMBER sample from assets_src/verite/samples-row-1536x1024.png, used at <= native scale
Output: 1080x1920 and 1080x1350 (downscale/crop only), no on-image text.

Usage: python3 tools/verite/composite_sample.py <cutout.png> <out_dir>
The cutout is the rembg (isnet-general-use) alpha cut of samples-row crop (670,60,890,1000).
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

BASE = "assets_src/verite/ember-lifestyle-1260x2736.png"
CONTENT = (0, 249, 1260, 2487)          # black screenshot bars removed
SCALE = 0.90                             # sample further back than the bottle -> smaller, never > 1
BASE_X, BASE_Y = 922, 1888               # left edge / floor line of the sample in base coords
SEED = 7


def srgb_to_lab(rgb):
    c = rgb / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def main(cut_path, out_dir):
    rng = np.random.default_rng(SEED)
    base = np.asarray(Image.open(BASE).convert("RGB")).astype(np.float32)
    cut = Image.open(cut_path).convert("RGBA")
    a0 = np.asarray(cut)[..., 3]
    ys0, xs0 = np.where(a0 > 128)
    cut = cut.crop((xs0.min(), ys0.min(), xs0.max() + 1, ys0.max() + 1))
    w, h = cut.size
    nw, nh = round(w * SCALE), round(h * SCALE)
    cut = cut.resize((nw, nh), Image.LANCZOS)
    a = np.asarray(cut).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3] / 255.0

    # tighten alpha 1px and remove beige fringe
    al_img = Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))
    al = np.asarray(al_img.filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32) / 255.0
    lum = rgb.mean(-1)
    edge = (al > 0.02) & (al < 0.98)
    rgb[edge & (lum > 90)] = rgb[edge & (lum > 90)] * 0.25

    # label mask (cream area inside the tube)
    label = (lum > 140) & (al > 0.9)
    ys, xs = np.where(label)
    lab_box = (xs.min(), ys.min(), xs.max(), ys.max())

    # --- grade: match the bottle label cream (ΔE target <= 3) and the scene's warm blacks
    tgt_label = base[1560:1900, 440:840].reshape(-1, 3)
    tgt_label = tgt_label[tgt_label.mean(1) > 150].mean(0)       # blank cream of the bottle label
    src_label = rgb[label].mean(0)
    src_black = np.percentile(rgb[(al > 0.95) & ~label].reshape(-1, 3), 20, axis=0)
    tgt_black = np.array([12.0, 9.0, 7.0])
    gain = (tgt_label - tgt_black) / (src_label - src_black)
    rgb = (rgb - src_black) * gain + tgt_black

    # --- relight: warm key from the right (as on the bottle), falloff to the left
    xx = np.linspace(0, 1, nw)[None, :, None]
    shade = 0.80 + 0.26 * xx ** 1.4
    rgb = rgb * shade
    body = (al > 0.5) & ~label
    rim = np.exp(-((1 - xx) * nw / 6.0) ** 2) * 1.0 + np.exp(-((1 - xx) * nw / 20.0) ** 2) * 0.35
    warm = np.array([255.0, 178.0, 112.0])
    rgb = rgb + body[..., None] * rim * (warm - rgb) * 0.55
    left_spec = np.exp(-((xx * nw - 0.30 * nw) / 5.0) ** 2) * 0.14
    rgb = rgb + body[..., None] * left_spec * (warm - rgb)
    rgb = np.clip(rgb, 0, 255)

    # re-match label after shading so the average stays within ΔE 3
    adj = tgt_label - rgb[label].mean(0)
    rgb[label] = np.clip(rgb[label] + adj * 0.9, 0, 255)

    # match softness/grain of the base photo
    soft = np.asarray(Image.fromarray(rgb.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32)
    rgb = soft + rng.normal(0, 2.2, soft.shape[:2])[..., None]

    out = base.copy()
    x0, y0 = BASE_X, BASE_Y - nh
    H, W = base.shape[:2]

    # --- marble reflection (mirror, faded), under the sample
    refl_h = int(nh * 0.30)
    refl = rgb[::-1][:refl_h]
    ra = al[::-1][:refl_h] * np.linspace(0.45, 0.0, refl_h)[:, None]
    refl = np.asarray(Image.fromarray(np.clip(refl, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)
    ry = BASE_Y + 2
    region = out[ry:ry + refl_h, x0:x0 + nw]
    # the leather case in the foreground occludes the reflection: keep it only on lit marble
    reg_l = region.mean(-1)
    occl = np.clip((reg_l - 45.0) / 30.0, 0, 1)
    occl = np.asarray(Image.fromarray((occl * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
    ra = ra * occl
    out[ry:ry + refl_h, x0:x0 + nw] = region * (1 - ra[..., None]) + refl * ra[..., None]

    # --- contact + cast shadow (light from back-right -> shadow falls front-left, short)
    sh = Image.new("L", (W, H), 0)
    sha = np.zeros((H, W), np.float32)
    cx = x0 + nw / 2
    yy, xg = np.mgrid[0:H, 0:W]
    contact = np.exp(-(((xg - cx) / (nw * 0.62)) ** 2 + ((yy - BASE_Y) / 9.0) ** 2))
    cast = np.exp(-(((xg - (cx - 70) + (yy - BASE_Y) * 0.0) / (nw * 0.75)) ** 2 + ((yy - (BASE_Y + 18)) / 26.0) ** 2))
    sha = np.clip(contact * 0.75 + cast * 0.35, 0, 0.8)
    sha = np.asarray(Image.fromarray((sha * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))).astype(np.float32) / 255
    out = out * (1 - sha[..., None])

    # --- sample itself
    reg = out[y0:y0 + nh, x0:x0 + nw]
    out[y0:y0 + nh, x0:x0 + nw] = reg * (1 - al[..., None]) + rgb * al[..., None]
    out = np.clip(out, 0, 255).astype(np.uint8)

    # ΔE report on the composited image (before resize)
    final_label = out[y0:y0 + nh, x0:x0 + nw][label].astype(np.float32)
    final_label = final_label[final_label.mean(1) > 150].mean(0)
    de = float(np.linalg.norm(srgb_to_lab(final_label) - srgb_to_lab(tgt_label)))
    print("bottle label", tgt_label.round(1), "sample label", final_label.round(1), "dE76", round(de, 2))

    full = Image.fromarray(out).crop(CONTENT)
    full.save(f"{out_dir}/composite-fullres.png")
    # 1080x1920: downscale only (0.858) then 1px trim
    s = 1920 / full.height
    v = full.resize((round(full.width * s), 1920), Image.LANCZOS)
    left = (v.width - 1080) // 2
    v.crop((left, 0, left + 1080, 1920)).save(f"{out_dir}/golden-guarantee-ember-story-1080x1920.jpg", quality=95, subsampling=0)
    # 1080x1350: 1260x1575 window around bottle + sample, downscale 0.857
    top = 700 - CONTENT[1]
    p = full.crop((0, top, 1260, top + 1575)).resize((1080, 1350), Image.LANCZOS)
    p.save(f"{out_dir}/golden-guarantee-ember-ig-1080x1350.jpg", quality=95, subsampling=0)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
