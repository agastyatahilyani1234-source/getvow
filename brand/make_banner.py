from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H = 2560, 1440
SX0, SY0, SX1, SY1 = 507, 508, 2053, 931          # area every device shows
GREEN, GREEN2, DEEP = (11, 61, 46), (19, 105, 76), (7, 42, 32)
CREAM, MUTE, LINE = (247, 248, 245), (185, 210, 198), (38, 92, 73)
F = "/usr/share/fonts/opentype/inter/"
def f(name, size): return ImageFont.truetype(F + name, size)

img = Image.new("RGB", (W, H), GREEN)
# soft vertical gradient for depth
grad = Image.linear_gradient("L").resize((W, H))
img = Image.composite(Image.new("RGB", (W, H), DEEP), img, grad.point(lambda v: int(v * 0.55)))
# faint glow behind the right-hand card
glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((1380, 380, 2240, 1060), fill=70)
img.paste(Image.new("RGB", (W, H), GREEN2), (0, 0), glow.filter(ImageFilter.GaussianBlur(160)))
d = ImageDraw.Draw(img)

def shield(cx, cy, s, fill, check):
    pts = [(cx - s, cy - s * 0.9), (cx, cy - s * 1.15), (cx + s, cy - s * 0.9), (cx + s, cy - s * 0.1),
           (cx + s * 0.6, cy + s * 0.75), (cx, cy + s * 1.15), (cx - s * 0.6, cy + s * 0.75), (cx - s, cy - s * 0.1)]
    d.polygon(pts, fill=fill)
    d.line([(cx - s * 0.42, cy + s * 0.02), (cx - s * 0.1, cy + s * 0.36), (cx + s * 0.48, cy - s * 0.34)],
           fill=check, width=int(s * 0.2), joint="curve")

# left column: brand, headline, subline
x = SX0 + 40
shield(x + 34, 584, 30, CREAM, GREEN)
d.text((x + 90, 584), "Vow", font=f("InterDisplay-SemiBold.otf", 58), fill=CREAM, anchor="lm")
d.text((x, 690), "Hold fast to the work", font=f("InterDisplay-SemiBold.otf", 84), fill=CREAM, anchor="lm")
d.text((x, 784), "that matters.", font=f("InterDisplay-SemiBold.otf", 84), fill=CREAM, anchor="lm")
d.text((x, 880), "Distraction blocker for Windows 11", font=f("Inter-Medium.otf", 40), fill=MUTE, anchor="lm")

# right column: the locked list from the website
cx0, cy0, cw, rh = 1490, 566, 510, 84
rows = ["Instagram", "YouTube", "Reddit", "Steam"]
d.rounded_rectangle((cx0, cy0, cx0 + cw, cy0 + rh * len(rows)), 22, fill=CREAM)
for i, name in enumerate(rows):
    y = cy0 + rh * i
    if i:
        d.line([(cx0 + 28, y), (cx0 + cw - 28, y)], fill=(223, 228, 223), width=2)
    d.text((cx0 + 34, y + rh / 2), name, font=f("Inter-Medium.otf", 36), fill=(12, 26, 20), anchor="lm")
    d.rounded_rectangle((cx0 + cw - 186, y + 22, cx0 + cw - 30, y + rh - 22), 20, fill=(233, 240, 234))
    d.text((cx0 + cw - 108, y + rh / 2), "LOCKED", font=f("Inter-SemiBold.otf", 24), fill=GREEN2, anchor="mm")

img.save("/home/claude/banner/vow_banner.png", optimize=True)
prev = img.copy(); pd = ImageDraw.Draw(prev)
pd.rectangle((SX0, SY0, SX1, SY1), outline=(255, 80, 80), width=4)
prev.resize((1280, 720)).save("/home/claude/banner/preview.png")
