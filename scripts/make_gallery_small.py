"""Derive 480 and 640 px gallery images from the 1360 px ones (run after make_images.py). Usage: python3 scripts/make_gallery_small.py"""
import glob, os
from PIL import Image
IM = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images")
for src in sorted(glob.glob(IM + "/gal-*-1360.webp")):
    im = Image.open(src)
    for w in (480, 640):
        im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(src.replace("-1360", f"-{w}"), quality=70)
print("gallery small variants done")
