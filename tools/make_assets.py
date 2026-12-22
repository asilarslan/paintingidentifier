"""One-off: icons, screenshots, QR and og image from /tmp/pi-img (store assets)."""
import os
import segno
from PIL import Image, ImageDraw, ImageFont

SRC = "/tmp/pi-img"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img")

icon = Image.open(f"{SRC}/icon.png").convert("RGB")
for s in (32, 64, 180, 192, 512):
    icon.resize((s, s), Image.LANCZOS).save(f"{OUT}/icon-{s}.png", optimize=True)

for i in (1, 2, 4):
    im = Image.open(f"{SRC}/shot-{i}.jpg").convert("RGB").resize((643, 1393), Image.LANCZOS)
    im.save(f"{OUT}/screen-{i}.webp", quality=82, method=6)

segno.make("https://paintingidentifier.com/get/", error="m").save(f"{OUT}/qr.svg", scale=4, border=2, dark="#1c1917")

# og image 1200x630: warm background, icon, title, two screenshots
og = Image.new("RGB", (1200, 630), "#fff7ed")
d = ImageDraw.Draw(og)
for y in range(630):
    d.line([(0, y), (1200, y)], fill=(255, 247 - y // 30, 237 - y // 12))
og.paste(icon.resize((120, 120), Image.LANCZOS), (70, 90))
try:
    f1 = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 58)
    f2 = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 34)
except OSError:
    f1 = f2 = ImageFont.load_default()
d.text((70, 250), "Painting Identifier", font=f1, fill="#1c1917")
d.text((70, 345), "Snap a painting: artist, date,", font=f2, fill="#44403c")
d.text((70, 392), "medium, style and history.", font=f2, fill="#44403c")
d.text((70, 470), "iPhone & Android", font=f2, fill="#9a3412")
for n, i in enumerate((1, 2)):
    s = Image.open(f"{SRC}/shot-{i}.jpg").convert("RGB").resize((250, 542), Image.LANCZOS)
    m = Image.new("L", s.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, *s.size], 28, fill=255)
    og.paste(s, (650 + n * 270, 60 + n * 30), m)
og.save(f"{OUT}/og.jpg", quality=85)
print("assets ok")
