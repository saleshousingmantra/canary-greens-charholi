# -*- coding: utf-8 -*-
"""Writes a 1200x630 share card per guide to images/blog/<slug>-og.jpg (original artwork: logo, title, key figure). Needs Pillow + Inter."""
import os, re, sys, html
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "images", "blog"); os.makedirs(OUT, exist_ok=True)
F = "/usr/share/fonts/opentype/inter/"
bold = lambda s: ImageFont.truetype(F + "Inter-ExtraBold.otf", s)
med = lambda s: ImageFont.truetype(F + "Inter-SemiBold.otf", s)
logo = Image.open(os.path.join(ROOT, "images/logo/canary-greens-logo.webp")).convert("RGBA")
tint = Image.new("RGBA", logo.size, (22, 92, 60, 255)); tint.putalpha(logo.getchannel("A")); logo = tint.resize((320, round(320 * logo.height / logo.width)))
FIG = {"price-list": "₹59.66 · 66.76 · 77.86 · 86.95 Lakh*", "overview": "6 acres · 5 towers · 30+ amenities", "floor-plans": "701 · 785 · 916 · 1,023 sq ft carpet", "amenities": "30+ lifestyle amenities",
       "2-bhk": "2 BHK · 701 and 785 sq ft", "3-bhk": "3 BHK · 916 and 1,023 sq ft", "under-70": "2 BHK from ₹59.66 Lakh*", "under-80": "From ₹59.66 Lakh*", "under-1-crore": "₹59.66 to ₹86.95 Lakh*", "calculator": "EMI · total cost · per sq ft", "schools": "Radcliffe International School · 2 min", "hospitals": "KK Care Hospital · 9 min", "connectivity": "Airport 35 min · Bhosari MIDC 32 min"}
def fig(g):
    s = g["slug"]
    for k, v in FIG.items():
        if k in s: return v
    return "Charholi (Chovisawadi), Pune"
def wrap(d, t, f, w):
    out, cur = [], ""
    for wd in t.split():
        x = (cur + " " + wd).strip()
        if d.textlength(x, font=f) > w and cur: out.append(cur); cur = wd
        else: cur = x
    return out + [cur]
n = 0
for g in C.GUIDES + C.KW_PAGES:
    im = Image.new("RGB", (1200, 630), "#f4faf6"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 18, 630], fill="#278252"); d.rectangle([0, 580, 1200, 630], fill="#dcefe3")
    im.paste(logo, (70, 56), logo)
    t = html.unescape(re.sub(r"<[^>]+>", "", g["h1"]))
    lines = wrap(d, t, bold(54), 1060)[:4]
    y = 190
    for l in lines: d.text((70, y), l, font=bold(54), fill="#10301f"); y += 68
    d.text((70, y + 14), fig(g), font=med(32), fill="#1f6b45")
    d.text((70, 592), "canarygreenscharholi.com", font=med(24), fill="#4f4a3d")
    d.text((1130, 592), g.get("tag", ""), font=med(24), fill="#4f4a3d", anchor="ra")
    im.save(os.path.join(OUT, g["slug"] + "-og.jpg"), quality=84, optimize=True); n += 1
print("cards:", n)
