"""Render the miio site's background grid as large still images (light and dark), matching assets/main.js:
144px cells, hairline lines, a soft neon + mint wash, and a few pulsing dots where lines cross.
Run: python3 make_grid_bg.py  ->  grid-bg-light.png, grid-bg-dark.png (4096 x 4096) next to this file."""
import os
import random
from PIL import Image, ImageDraw, ImageFilter

W = H = 4096
CELL = 144
OUT = os.path.dirname(os.path.abspath(__file__))


def wash(base, blobs):
    """base colour plus soft radial glows: (cx, cy, rx, ry, rgb, alpha)."""
    img = Image.new("RGB", (W, H), base)
    for cx, cy, rx, ry, rgb, a in blobs:
        layer = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(layer)
        d.ellipse([cx * W - rx * W, cy * H - ry * H, cx * W + rx * W, cy * H + ry * H], fill=int(255 * a))
        layer = layer.filter(ImageFilter.GaussianBlur(int(min(rx, ry) * W * 0.55)))
        img = Image.composite(Image.new("RGB", (W, H), rgb), img, layer)
    return img


def grid(img, line_rgba, dot_rgb):
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    for x in range(0, W + 1, CELL):
        d.line([(x, 0), (x, H)], fill=line_rgba, width=1)
    for y in range(0, H + 1, CELL):
        d.line([(0, y), (W, y)], fill=line_rgba, width=1)
    cols, rows = W // CELL, H // CELL
    # a sparse scatter of dots on the crossings, like the live grid (7 per screen there)
    rnd = random.Random(7)
    picks = rnd.sample([(c, r) for c in range(1, cols) for r in range(1, rows)], 60)
    for i, (c, r) in enumerate(picks):
        x, y = c * CELL, r * CELL
        k = 0.45 + 0.4 * rnd.random()
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=dot_rgb + (int(255 * k * 0.25),))
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=dot_rgb + (int(255 * k),))
    return Image.alpha_composite(img.convert("RGBA"), over).convert("RGB")


light = wash((242, 241, 239), [
    (0.78, 0.22, 0.42, 0.50, (230, 238, 200), 0.85),   # neon wash, top right
    (0.18, 0.78, 0.46, 0.54, (211, 238, 236), 1.0),    # mint wash, bottom left
    (0.52, 0.48, 0.30, 0.36, (205, 230, 226), 0.35),   # soda hint, middle
])
light = grid(light, (13, 40, 58, 26), (3, 147, 141))
light.save(os.path.join(OUT, "grid-bg-light.png"), optimize=True)

dark = wash((6, 20, 31), [
    (0.18, 0.78, 0.46, 0.54, (16, 44, 52), 1.0),       # faint mint glow
    (0.78, 0.22, 0.42, 0.50, (22, 34, 34), 0.8),       # faint neon glow
])
dark = grid(dark, (219, 217, 216, 31), (222, 235, 170))
dark.save(os.path.join(OUT, "grid-bg-dark.png"), optimize=True)
print("saved", W, H)
