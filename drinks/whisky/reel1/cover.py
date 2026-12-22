# Reel cover in the hamburger-reel layout: the vertical frame with a big hand-lettered question in the empty top third
from PIL import Image, ImageDraw, ImageFont
F = "/home/user/lookme-viewer/history/fonts/Kalam-Bold.ttf"
im = Image.open("vframes/v5.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
d = ImageDraw.Draw(im)
LINES = [("Doctors", (35, 30, 28), 120), ("PRESCRIBED", (35, 30, 28), 145), ("WHISKEY?!", (196, 32, 38), 170)]
y = 60
for t, c, s in LINES:
    f = ImageFont.truetype(F, s)
    while d.textlength(t, font=f) > 1000: s -= 6; f = ImageFont.truetype(F, s)
    w = d.textlength(t, font=f)
    d.text(((1080 - w) / 2, y), t, font=f, fill=c, stroke_width=3, stroke_fill=c)
    y += int(s * 1.05)
im.save("upload/cover_reel.jpg", quality=92)
print("cover text bottom", y)
