#!/usr/bin/env python3
"""Builds every image in images/ from the six project renders and the unit plans in the developer's brochure.
Usage: python3 scripts/make_images.py <renders_dir> <brochure.pdf>   (renders_dir holds r1..r6 .webp, in the order listed in README)
Also draws the placeholder wordmark logo, favicons and the 1200x630 share image."""
import os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IM = os.path.join(ROOT, "images"); os.makedirs(IM + "/logo", exist_ok=True)
SRC, PDF = sys.argv[1], sys.argv[2]
N = "canary-greens-charholi"
R = {k: Image.open(os.path.join(SRC, f"r{i}.webp")).convert("RGB") for i, k in enumerate(["entrance", "tower", "frontage", "wide", "podium", "garden"], 1)}


def save(im, name, w, q=80):
    h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(f"{IM}/{name}-{w}.webp", quality=q, method=6)


def crop_ratio(im, ratio, cx=.5, cy=.5):
    w, h = im.size
    if w / h > ratio:
        nw = round(h * ratio); x = round((w - nw) * cx); return im.crop((x, 0, x + nw, h))
    nh = round(w / ratio); y = round((h - nh) * cy); return im.crop((0, y, w, y + nh))


# hero slides, 7:3
for n, (k, cx, cy) in enumerate([("entrance", .5, .62), ("wide", .5, .42), ("podium", .5, .5)], 1):
    c = crop_ratio(R[k], 7 / 3, cx, cy)
    for w in (800, 1400): save(c, f"hero-slide-{n}-{N}", w, 78)
# banners 1400x597 for guide heroes and cards
BAN = {"entrance": (.5, .55), "tower": (.5, .35), "frontage": (.5, .55), "wide": (.5, .45), "podium": (.5, .5), "garden": (.5, .5)}
for k, (cx, cy) in BAN.items():
    c = crop_ratio(R[k], 1400 / 597, cx, cy)
    for w in (640, 960, 1400): save(c, f"bn-{k}-{N}", w, 76)
# gallery (native ratio) 960 + 1400
for k in R:
    for w in (960, 1360): save(R[k], f"gal-{k}-{N}", w, 78)
# og image 1200x630 with band
og = crop_ratio(R["entrance"], 1200 / 630, .5, .6).resize((1200, 630), Image.LANCZOS)
band = Image.new("RGBA", (1200, 630), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
for y in range(330, 630):
    d.line([(0, y), (1200, y)], fill=(8, 36, 24, int(215 * (y - 330) / 300)))
og = Image.alpha_composite(og.convert("RGBA"), band).convert("RGB"); d = ImageDraw.Draw(og)
F = "/usr/share/fonts/opentype/inter/"
d.text((60, 470), "Canary Greens Charholi", font=ImageFont.truetype(F + "Inter-ExtraBold.otf", 64), fill="#ffffff")
d.text((60, 552), "2 & 3 BHK homes by Aakar Realties, Charholi, Pune", font=ImageFont.truetype(F + "Inter-SemiBold.otf", 32), fill="#d9efe0")
og.save(IM + "/og-image.jpg", quality=84, optimize=True)
# unit plans cropped from the brochure pages 9-12
PLANS = {9: "plan-2bhk-785", 10: "plan-2bhk-701", 11: "plan-3bhk-1023", 12: "plan-3bhk-916"}
tmp = tempfile.mkdtemp()
for pg, nm in PLANS.items():
    subprocess.run(["pdftoppm", "-r", "220", "-f", str(pg), "-l", str(pg), "-png", PDF, f"{tmp}/p"], check=True)
    f = [x for x in os.listdir(tmp) if x.startswith("p-") and x.endswith(".png") and int(x[2:-4]) == pg][0]
    im = Image.open(f"{tmp}/{f}").convert("RGB"); s = 2.2
    c = im.crop((int(40 * s), int(165 * s), int(782 * s), int(905 * s)))
    for w in (800, 1400, 2000): save(c, f"{nm}-{N}", w, 80)
# wordmark logo (placeholder, original artwork) on transparent background
def logo(color, path, h=120):
    W = 760; im = Image.new("RGBA", (W, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cx, cy = 52, h // 2
    for ang, dx, dy in [(0, 0, -22), (90, 22, 0), (180, 0, 22), (270, -22, 0)]:
        d.ellipse([cx + dx - 14, cy + dy - 14, cx + dx + 14, cy + dy + 14], fill=color)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255, 255))
    f1 = ImageFont.truetype(F + "Inter-ExtraBold.otf", 62); f2 = ImageFont.truetype(F + "Inter-SemiBold.otf", 22)
    d.text((100, 14), "CANARY GREENS", font=f1, fill=color)
    d.text((104, 86), "CHARHOLI  ·  PUNE", font=f2, fill=color)
    im = im.crop(im.getbbox()); return im
lg = logo((22, 92, 60, 255), None)
lg.save(IM + "/logo/canary-greens-logo.webp", quality=92)
lg.resize((321, round(321 * lg.height / lg.width)), Image.LANCZOS).save(IM + "/logo/canary-greens-logo-sm.webp", quality=92)
wl = logo((255, 255, 255, 255), None); wl.resize((321, round(321 * wl.height / wl.width)), Image.LANCZOS).save(IM + "/logo/canary-greens-logo-white-sm.webp", quality=92)
# favicons: green rounded tile with the four-leaf mark
def tile(sz):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, sz - 1, sz - 1], radius=sz // 5, fill=(22, 92, 60, 255))
    c = sz / 2; r = sz * .17; o = sz * .17
    for dx, dy in [(0, -o), (o, 0), (0, o), (-o, 0)]:
        d.ellipse([c + dx - r, c + dy - r, c + dx + r, c + dy + r], fill=(255, 255, 255, 255))
    d.ellipse([c - r * .5, c - r * .5, c + r * .5, c + r * .5], fill=(22, 92, 60, 255))
    return im
for sz, nm in [(16, "favicon-16x16.png"), (32, "favicon-32x32.png"), (48, "favicon-48x48.png"), (96, "favicon-96x96.png"), (180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    tile(sz * 4).resize((sz, sz), Image.LANCZOS).save(f"{ROOT}/{nm}")
tile(256).save(ROOT + "/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
print("images done")
