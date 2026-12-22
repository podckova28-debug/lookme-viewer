# Short cover 1080x1920: frame v1 full-bleed, two-line hook inside the central 3:4 grid crop (y 240..1680)
from PIL import Image, ImageDraw, ImageFont, ImageOps
import numpy as np, os
H_ = os.path.dirname(os.path.abspath(__file__)); F = "/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf"
im = ImageOps.fit(Image.open(f"{H_}/vframes/v1.jpg").convert("RGB"), (1080, 1920), Image.LANCZOS)
band = np.zeros((1920, 1080), np.uint8)
for y in range(1100, 1640): band[y] = int(150 * min(1, (y - 1100) / 120, (1640 - y) / 120))
ov = Image.new("RGBA", im.size, (0, 0, 0, 255)); ov.putalpha(Image.fromarray(band)); im = Image.alpha_composite(im.convert("RGBA"), ov)
d = ImageDraw.Draw(im)
def line(t, y, size, col):
    f = ImageFont.truetype(F, size)
    while d.textlength(t, font=f) > 1000: size -= 6; f = ImageFont.truetype(F, size)
    d.text(((1080 - d.textlength(t, font=f)) / 2, y), t, font=f, fill=col, stroke_width=10, stroke_fill="black")
line("THE MOST FEARED PIRATE", 1180, 150, "white")
line("NEVER KILLED?", 1340, 260, (255, 214, 60))
im.convert("RGB").save(f"{H_}/upload/cover_short.jpg", quality=92)
