# Rasputin-style title: heavy slab-serif (Alfa Slab One, squeezed horizontally) black with white outline,
# years below, black circle emblem with a white arrow and a white ring.
from PIL import Image, ImageDraw, ImageFont
import sys
F = "/home/user/lookme-viewer/history/fonts/AlfaSlabOne-Regular.ttf"
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB").resize((1920, 1080), Image.LANCZOS)
W, H = im.size
def layer(text, size, stroke, squeeze):
    f = ImageFont.truetype(F, size); d = ImageDraw.Draw(Image.new("L", (1, 1)))
    b = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    L = Image.new("RGBA", (b[2] - b[0] + 4, b[3] - b[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(L).text((2 - b[0], 2 - b[1]), text, font=f, fill="black", stroke_width=stroke, stroke_fill="white")
    return L.resize((int(L.width * squeeze), L.height), Image.LANCZOS)
T = layer("BLACKBEARD", 300, 12, .78)
T = T.resize((int(W * .50), int(T.height * W * .50 / T.width)), Image.LANCZOS)
Y = layer("1680 – 1718", 200, 10, .80)
Y = Y.resize((int(Y.width * T.height * .68 / Y.height), int(T.height * .68)), Image.LANCZOS)
# Rasputin layout: big round emblem to the RIGHT of the name (as tall as the letters), years right-aligned under the name
x1 = int(W * .985); ty = int(H * .07)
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
def cr(d):   # white flintlock pistol: long slim barrel, lock with hammer, curved grip with round butt
    P = lambda u, v: ((cx + (u + .06) * r) * S, (cy + (v - .10) * r) * S)
    d.polygon([P(-.26, -.24), P(.66, -.20), P(.66, -.08), P(-.26, -.04)], fill=255)                  # tapered barrel
    d.polygon([P(.60, -.25), P(.70, -.25), P(.70, -.03), P(.60, -.03)], fill=255)                     # muzzle ring
    d.polygon([P(-.48, -.28), P(-.22, -.26), P(-.20, .04), P(-.40, .10)], fill=255)                   # lock plate
    d.polygon([P(-.48, -.20), P(-.28, .00), P(-.50, .46), P(-.70, .40), P(-.62, .14)], fill=255)      # grip
    x0, y0 = P(-.62, .44); rr = .14 * r * S
    d.ellipse([x0 - rr, y0 - rr, x0 + rr, y0 + rr], fill=255)                                         # round butt
    d.polygon([P(-.44, -.28), P(-.40, -.48), P(-.28, -.46), P(-.32, -.28)], fill=255)                 # hammer
    d.polygon([P(-.16, .02), P(-.06, .02), P(-.12, .24)], fill=255)                                   # trigger
cross = mask(cr)
im.paste((255, 255, 255), mask=white); im.paste((0, 0, 0), mask=black); im.paste((255, 255, 255), mask=cross)
im.save(out.replace('.jpg', '.png'))
im.resize((1280, 720), Image.LANCZOS).save(out, quality=92)
