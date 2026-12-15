#!/usr/bin/env python3
"""Render social cards (1080x1350 PNG) from a JSON spec. Needs Pillow.

  make_cards.py cards.json OUTDIR
Styles: stat (big number), headline (big text), list (title + bullet items).
"""
import json, sys, pathlib
from PIL import Image, ImageDraw, ImageFont

W, H, PAD = 1080, 1350, 90
FONTS = ["C:/Windows/Fonts/segoeuib.ttf", "C:/Windows/Fonts/arialbd.ttf",
         "/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]


def font(size):
    for f in FONTS:
        try: return ImageFont.truetype(f, size)
        except OSError: continue
    return ImageFont.load_default()


def wrap(d, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    return lines + ([cur] if cur else [])


def draw_block(d, text, f, y, fill, width=W - 2 * PAD, gap=1.2):
    for ln in wrap(d, text, f, width):
        d.text((PAD, y), ln, font=f, fill=fill)
        y += int(f.size * gap)
    return y


def card(brand, c):
    im = Image.new("RGB", (W, H), brand["bg"])
    d = ImageDraw.Draw(im)
    d.rectangle([PAD, PAD, PAD + 120, PAD + 12], fill=brand["accent"])
    style = c.get("style", "headline")
    if style == "stat":
        y = draw_block(d, c["title"], font(220), 380, brand["accent"], gap=1.05)
        draw_block(d, c.get("subtitle", ""), font(64), y + 40, brand["fg"])
    elif style == "list":
        y = draw_block(d, c["title"], font(80), 250, brand["accent"])
        y += 50
        for it in c.get("items", []):
            d.ellipse([PAD, y + 18, PAD + 22, y + 40], fill=brand["accent"])
            f = font(54)
            for ln in wrap(d, it, f, W - 2 * PAD - 60):
                d.text((PAD + 60, y), ln, font=f, fill=brand["fg"]); y += 68
            y += 28
    else:
        y = draw_block(d, c["title"], font(96), 300, brand["fg"])
        draw_block(d, c.get("subtitle", ""), font(54), y + 40, brand["accent"])
    d.text((PAD, H - PAD - 50), brand.get("name", ""), font=font(44), fill=brand["fg"])
    return im


def main(a):
    if len(a) < 2: print(__doc__); return 2
    spec = json.loads(pathlib.Path(a[0]).read_text(encoding="utf-8"))
    out = pathlib.Path(a[1]); out.mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(spec["cards"], 1):
        p = out / f"card-{i}.png"; card(spec["brand"], c).save(p); print("wrote", p)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
