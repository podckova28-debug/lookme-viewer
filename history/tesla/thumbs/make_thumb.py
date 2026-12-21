# Rasputin-style title: bracketed slab-serif like Rasputin's (Bitter Black by default; FONT/WGHT/SQ env) black with white outline,
# years below, black circle emblem with a white arrow and a white ring.
from PIL import Image, ImageDraw, ImageFont
import sys
import os
FD = "/home/user/lookme-viewer/history/fonts/"
F = FD + os.environ.get("FONT", "Bitter[wght].ttf")
WT = int(os.environ.get("WGHT", "900"))
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB").resize((1920, 1080), Image.LANCZOS)
W, H = im.size
def layer(text, size, stroke, squeeze, wt=WT):
    f = ImageFont.truetype(F, size)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    b = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    L = Image.new("RGBA", (b[2] - b[0] + 4, b[3] - b[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((2 - b[0], 2 - b[1]), text, font=f, fill="black", stroke_width=stroke, stroke_fill="white")
    return L.resize((int(L.width * squeeze), L.height), Image.LANCZOS)
T = layer("TESLA", 300, 12, float(os.environ.get("SQ", ".90")))
T = T.resize((int(T.width * H * .17 / T.height), int(H * .17)), Image.LANCZOS)
Y = layer("1856 – 1943", 200, 10, .92, int(os.environ.get("YWGHT", "800")))
Y = Y.resize((int(Y.width * T.height * .62 / Y.height), int(T.height * .62)), Image.LANCZOS)
# Rasputin layout: big round emblem to the RIGHT of the name (as tall as the letters), years right-aligned under the name
x1 = int(W * .985); ty = int(H * .24)
r = int(T.height * .50); cx = x1 - r - 9; cy = ty + T.height // 2
tx = cx - r - 9 - int(W * .008) - T.width
im.paste(T, (tx, ty), T)
yy = ty + T.height + int(H * .02); im.paste(Y, (tx + T.width - Y.width, yy), Y)
S = 4
def mask(fn):
    m = Image.new("L", (W * S, H * S), 0); fn(ImageDraw.Draw(m)); return m.resize((W, H), Image.LANCZOS)
white = mask(lambda d: d.ellipse([(cx - r - 9) * S, (cy - r - 9) * S, (cx + r + 9) * S, (cy + r + 9) * S], fill=255))
black = mask(lambda d: d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=255))
t = r * .12
def cr(d):   # white lightning bolt
    P = lambda u, v: ((cx + u * r) * S, (cy + v * r) * S)
    d.polygon([P(.12, -.70), P(-.38, .08), P(-.04, .08), P(-.16, .70), P(.38, -.12), P(.04, -.12)], fill=255)
cross = mask(cr)
im.paste((255, 255, 255), mask=white); im.paste((0, 0, 0), mask=black); im.paste((255, 255, 255), mask=cross)
im.save(out.replace('.jpg', '.png'))
im.resize((1280, 720), Image.LANCZOS).save(out, quality=92)
