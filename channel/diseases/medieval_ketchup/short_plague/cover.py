"""Short cover 1080x1920: two handwritten lines (key word in caps, red underline) above the bubo frame, like the TB/scurvy covers."""
import random
from PIL import Image, ImageDraw, ImageFont, ImageOps
FONT = "/home/user/lookme-viewer/history/fonts/PatrickHand-Regular.ttf"
W, H = 1080, 1920
can = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(can)
def line(text, y, size, underline):
    f = ImageFont.truetype(FONT, size)
    while d.textlength(text, font=f) > W * 0.9: size -= 6; f = ImageFont.truetype(FONT, size)
    tw = d.textlength(text, font=f); x0 = (W - tw) / 2
    if underline:
        random.seed(3); top, bot = y + size * 1.0, y + size * 1.09
        pts = [(x0 - 14 + (tw + 28) * i / 8, top + random.uniform(-5, 4)) for i in range(9)]
        pts += [(x0 - 14 + (tw + 28) * i / 8, bot + random.uniform(-3, 7)) for i in range(8, -1, -1)]
        d.polygon(pts, fill=(200, 30, 36))
    d.text((x0, y), text, font=f, fill=(40, 34, 30), stroke_width=1, stroke_fill=(40, 34, 30))
line("what dying from the", 150, 120, False)
line("BLACK DEATH felt like", 290, 150, True)
im = Image.open("vframes/s03.png").convert("RGB")
g = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 18 else 0); im = im.crop(g.getbbox())
th = 1300; tw = int(im.width * th / im.height)
if tw > W * 0.92: tw = int(W * 0.92); th = int(im.height * tw / im.width)
can.paste(im.resize((tw, th), Image.LANCZOS), ((W - tw) // 2, H - th - 70))
can.save("upload/cover_short.jpg", quality=93)
