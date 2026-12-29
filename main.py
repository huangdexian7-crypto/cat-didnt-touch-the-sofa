#!/usr/bin/env python3
"""Generate cat.png: a cat sitting beside a sofa, paws NOT touching it.

One command:  python3 main.py
Output:       cat.png (1024x1024) in the current directory.
Requires:     Pillow  (pip install pillow)
"""
from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (245, 238, 225))  # warm wall
d = ImageDraw.Draw(img)

# floor
d.rectangle([0, 760, W, H], fill=(210, 180, 145))
d.line([0, 760, W, 760], fill=(180, 150, 115), width=4)

# --- sofa (right side) ---
sofa = (90, 120, 160)
sofa_dark = (70, 95, 130)
d.rounded_rectangle([520, 430, 960, 700], radius=40, fill=sofa)        # back
d.rounded_rectangle([500, 560, 980, 760], radius=36, fill=sofa_dark)   # seat base
d.rounded_rectangle([490, 520, 580, 730], radius=36, fill=sofa)        # left arm
d.rounded_rectangle([900, 520, 990, 730], radius=36, fill=sofa)        # right arm
d.rounded_rectangle([600, 470, 760, 640], radius=28, fill=(110, 140, 180))  # cushion
d.rounded_rectangle([770, 470, 890, 640], radius=28, fill=(110, 140, 180))  # cushion
for x in (540, 930):  # legs
    d.rectangle([x, 760, x + 24, 810], fill=(90, 65, 45))

# scratch marks on sofa arm (somebody did it -- not this cat, obviously)
for i in range(3):
    d.line([515 + i * 16, 560, 505 + i * 16, 640], fill=(240, 240, 240), width=5)

# --- cat sitting on the floor, well away from the sofa (gap >= 90px) ---
cat = (240, 160, 80)
cat_dark = (210, 130, 55)
cx, cy = 300, 700
d.ellipse([cx - 110, cy - 60, cx + 110, cy + 130], fill=cat)           # body
d.ellipse([cx - 85, cy - 215, cx + 85, cy - 45], fill=cat)             # head
d.polygon([(cx - 80, cy - 175), (cx - 55, cy - 260), (cx - 15, cy - 200)], fill=cat)   # ear L
d.polygon([(cx + 80, cy - 175), (cx + 55, cy - 260), (cx + 15, cy - 200)], fill=cat)   # ear R
d.polygon([(cx - 66, cy - 185), (cx - 52, cy - 235), (cx - 28, cy - 198)], fill=(250, 200, 200))
d.polygon([(cx + 66, cy - 185), (cx + 52, cy - 235), (cx + 28, cy - 198)], fill=(250, 200, 200))
# stripes
for i, dx in enumerate((-60, -25, 10, 45)):
    d.arc([cx + dx, cy - 40, cx + dx + 55, cy + 90], start=300, end=60, fill=cat_dark, width=8)
# front paws planted on the floor, nowhere near the sofa
d.ellipse([cx - 70, cy + 105, cx - 10, cy + 150], fill=cat_dark)
d.ellipse([cx + 15, cy + 105, cx + 75, cy + 150], fill=cat_dark)
# tail curled around the far side
d.arc([cx - 185, cy - 10, cx - 40, cy + 150], start=90, end=300, fill=cat_dark, width=26)
# innocent face: eyes looking away from the sofa
for ex in (cx - 38, cx + 38):
    d.ellipse([ex - 13, cy - 150, ex + 13, cy - 118], fill=(40, 35, 30))
    d.ellipse([ex - 16, cy - 146, ex - 6, cy - 134], fill=(255, 255, 255))  # glancing left
d.polygon([(cx - 9, cy - 108), (cx + 9, cy - 108), (cx, cy - 94)], fill=(235, 120, 140))  # nose
d.arc([cx - 26, cy - 112, cx, cy - 82], start=20, end=140, fill=(120, 70, 40), width=4)
d.arc([cx, cy - 112, cx + 26, cy - 82], start=40, end=160, fill=(120, 70, 40), width=4)
for s in (-1, 1):  # whiskers
    for i, dy in enumerate((-8, 4, 16)):
        d.line([cx + s * 30, cy - 100 + dy, cx + s * 105, cy - 112 + dy * 2],
               fill=(150, 130, 110), width=3)
# halo of innocence
d.ellipse([cx - 55, cy - 300, cx + 55, cy - 268], outline=(250, 205, 60), width=10)

img.save("cat.png")
print("wrote cat.png", img.size)
