# Applique-style YouTube thumbnail (same look as the videos): cream paper, the art as a paper cut-out with a white
# torn border and soft shadow, a short title on a torn white paper strip (+ optional red strip for a 2nd word).
# Usage: python thumb_applique.py <art.png on white> <out.jpg> "<BIG WORD>" ["<small red line>"] [--right]
#   art is placed on the left (or right with --right) and may be scaled up; text goes on the other side.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd

W, H = 1280, 720
CREAM = (244, 234, 212)
FONT = "/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
ART, OUT, BIG = args[0], args[1], args[2]
SMALL = args[3] if len(args) > 3 else ""
RIGHT = "--right" in sys.argv
BIGART = "--big" in sys.argv   # one large scene piece; title strip overlaps its edge, taped
BGS = [a.split("=",1)[1] for a in sys.argv[1:] if a.startswith("--bg=")]
_PC = [a.split("=",1)[1] for a in sys.argv[1:] if a.startswith("--paper=")]
if _PC: CREAM = tuple(int(x) for x in _PC[0].split(","))   # per-episode paper colour (Bruce Lee: ochre)
TOP = ([a.split("=",1)[1] for a in sys.argv[1:] if a.startswith("--top=")] or [""])[0]   # optional third line (e.g. dates) on a dark strip above the title
PROPS = [a.split("=",1)[1] for a in sys.argv[1:] if a.startswith("--props=")]   # image with separate objects on white   # scene frames (white bg) laid behind as tilted paper cut-outs

def paper():
    rng = np.random.default_rng(3)
    base = np.ones((H, W, 3), np.float32) * np.array(CREAM, np.float32)
    noise = np.array(Image.fromarray(rng.normal(0, 7, (H // 4, W // 4)).astype(np.float32)).resize((W, H), Image.BICUBIC))
    base += (noise + rng.normal(0, 3, (H, W)).astype(np.float32))[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    base *= (1 - 0.16 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")

def torn(mask, seed, step=6, depth=7):
    rng = np.random.default_rng(seed)
    edge = mask & ~nd.binary_erosion(mask, iterations=depth)
    teeth = np.zeros_like(mask)
    ys, xs = np.nonzero(edge)
    sel = rng.random(len(xs)) < 1.0 / (step * 3)
    for y, x in zip(ys[sel], xs[sel]):
        r = rng.integers(2, depth + 1); teeth[max(0, y - r):y + r, max(0, x - r):x + r] = True
    return mask & ~(teeth & edge)

def cut(rgb, mask, seed, border, fill=252):
    outer = torn(nd.binary_dilation(mask, iterations=border), seed)
    a = np.zeros(mask.shape + (4,), np.uint8); a[..., :3] = fill; a[..., 3] = outer * 255
    a[mask, :3] = rgb[mask]
    ys, xs = np.nonzero(outer)
    return Image.fromarray(a[ys.min():ys.max() + 1, xs.min():xs.max() + 1], "RGBA")

def shadow(card, blur=12, alpha=120, off=14):
    m = card.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", (card.width + 80, card.height + 80), (0, 0, 0, 0))
    blk = Image.new("RGBA", card.size, (0, 0, 0, 255)); blk.putalpha(m)
    sh.alpha_composite(blk, (40 + off, 40 + off)); return sh.filter(ImageFilter.GaussianBlur(blur))

def put(base, card, x, y, rot=0.0):
    if rot:
        card = card.rotate(rot, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(shadow(card), (int(x) - 40, int(y) - 40)); base.alpha_composite(card, (int(x), int(y)))

base = paper()

def scene_card(path, seed, height):
    """big components of a video frame (handwritten notes dropped) as one paper cut-out, slightly faded"""
    im = Image.open(path).convert("RGBA"); b = Image.new("RGBA", im.size, "white"); b.alpha_composite(im)
    rgb = np.asarray(b.convert("RGB"))
    ink = nd.binary_closing(rgb.min(2) < 236, iterations=3)
    lab, n = nd.label(nd.binary_dilation(ink, iterations=2))
    areas = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    big = [i + 1 for i, a in enumerate(areas) if a > 0.02 * ink.size]
    m = nd.binary_fill_holes(np.isin(lab, big))
    faded = (rgb.astype(np.float32) * 0.82 + np.array(CREAM, np.float32) * 0.18).astype(np.uint8)
    c = cut(faded, m, seed, border=12)
    sc = height / c.height
    return c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS)

def tape(base, x, y, rot):
    t = Image.new("RGBA", (120, 34), (236, 226, 190, 185))
    t = t.rotate(rot, resample=Image.BICUBIC, expand=True); base.alpha_composite(t, (int(x), int(y)))

# background scene cards: spread over the whole sheet, behind everything
SPOTS = [(0.50, -0.06, 0.36, 7), (0.70, 0.66, 0.40, -6), (-0.04, 0.62, 0.34, -8)] if not RIGHT else \
        [(0.05, -0.06, 0.36, -7), (-0.02, 0.66, 0.40, 6), (0.70, 0.62, 0.34, 8)]
for i, pth in enumerate(BGS[:3]):
    fx, fy, fh, rot = SPOTS[i]
    c = scene_card(pth, 40 + i, int(H * fh)).rotate(rot, resample=Image.BICUBIC, expand=True)
    x, y = int(W * fx), int(H * fy)
    base.alpha_composite(shadow(c, blur=9, alpha=90, off=8), (x - 40, y - 40)); base.alpha_composite(c, (x, y))
    tape(base, x + c.width // 2 - 60, y - 6, rot * 0.5)
def props_cards(path):
    im = Image.open(path).convert("RGBA"); b = Image.new("RGBA", im.size, "white"); b.alpha_composite(im)
    rgb = np.asarray(b.convert("RGB"))
    ink = nd.binary_closing(rgb.min(2) < 236, iterations=3)
    lab, n = nd.label(nd.binary_dilation(ink, iterations=4))
    areas = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    out = []
    for i in np.argsort(-areas)[:3]:
        m = nd.binary_fill_holes(lab == i + 1)
        out.append(cut(rgb, m, 60 + int(i), border=10))
    return out

if PROPS:
    zl, zr = (30, int(W * 0.38)) if RIGHT else (int(W * 0.63), W - 24)
    cards = props_cards(PROPS[0])
    # tidy scrapbook layout around the title zone: one above, one below, one tucked at the art edge
    spots = [((zl + zr) / 2 - 150, 40, 165, -7), ((zl + zr) / 2 + 40, H - 215, 175, 6), (zl - 40, H - 190, 150, -4)]
    for c, (x, y, h, rot) in zip(cards, spots):
        sc = h / max(c.height, c.width * 0.8); c = c.resize((int(c.width * sc), int(c.height * sc)), Image.LANCZOS)
        c = c.rotate(rot, resample=Image.BICUBIC, expand=True)
        x = min(max(10, int(x)), W - c.width - 10); y = min(max(10, int(y)), H - c.height - 10)
        base.alpha_composite(shadow(c, blur=8, alpha=100, off=7), (x - 40, y - 40)); base.alpha_composite(c, (x, y))
        tape(base, x + c.width // 2 - 60, y - 8, rot * 0.6)

# --- art cut-out: everything that is not white paper becomes one paper piece
im = Image.open(ART).convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
rgb = np.asarray(im)
ink = nd.binary_closing(rgb.min(2) < 236, iterations=4)
lab, n = nd.label(nd.binary_dilation(ink, iterations=3))
areas = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
keep = [i + 1 for i, a in enumerate(areas) if a > 0.004 * ink.size]
if "--main" in sys.argv: keep = [int(np.argmax(areas)) + 1]   # only the scene itself, handwritten notes left off
mask = nd.binary_fill_holes(np.isin(lab, keep))
card = cut(rgb, mask, 5, border=14)
s = min(W * (0.72 if BIGART else 0.60) / card.width, H * (1.0 if BIGART else 0.98) / card.height)
card = card.resize((int(card.width * s), int(card.height * s)), Image.LANCZOS)
ax = W - card.width - 18 if RIGHT else 18
put(base, card, ax, (H - card.height) // 2 + 6, rot=-1.5 if RIGHT else 1.5)

# --- title on a torn white paper strip, optional small line on a red strip
d0 = ImageDraw.Draw(base)
zone_l, zone_r = (30, int(W * 0.38)) if RIGHT else ((int(W * 0.56), W - 20) if BIGART else (int(W * 0.63), W - 24))
zw = zone_r - zone_l

def strip(text, size, fg, bgc, seed, pad=(26, 10)):
    f = ImageFont.truetype(FONT, size)
    b = d0.textbbox((0, 0), text, font=f); tw, th = b[2] - b[0], b[3] - b[1]
    w, h = tw + 2 * pad[0], th + 2 * pad[1] + 8
    m = np.zeros((h + 40, w + 40), bool); m[20:20 + h, 20:20 + w] = True
    rgbm = np.zeros(m.shape + (3,), np.uint8); rgbm[...] = bgc
    c = cut(rgbm, m, seed, border=1, fill=bgc[0] if isinstance(bgc, tuple) else bgc)
    a = np.asarray(c).copy(); a[..., :3][a[..., 3] > 0] = bgc; c = Image.fromarray(a, "RGBA")
    ImageDraw.Draw(c).text(((c.width - tw) // 2 - b[0], (c.height - th) // 2 - b[1]), text, font=f, fill=fg)
    return c

size = 190
while True:
    big = strip(BIG, size, (22, 20, 18), (252, 250, 244), 11)
    if big.width <= zw or size < 70: break
    size -= 6
cy = H // 2 - (40 if SMALL else 0)
bx, by = zone_l + (zw - big.width) // 2, cy - big.height // 2
put(base, big, bx, by, rot=-3)
if BIGART:
    tape(base, bx - 40, by + big.height // 2 - 20, 70)
if SMALL:
    sm_size = 104
    while True:
        sm = strip(SMALL, sm_size, (255, 255, 255), (186, 28, 34), 17, pad=(20, 6))
        if sm.width <= zw * 0.95 or sm_size < 40: break
        sm_size -= 4
    put(base, sm, zone_l + (zw - sm.width) // 2 + 14, cy + big.height // 2 - 6, rot=2.5)
if TOP:
    tp = strip(TOP, 84, (255, 255, 255), (34, 30, 28), 23, pad=(20, 4))
    put(base, tp, zone_l + (zw - tp.width) // 2 - 10, by - tp.height + 18, rot=-1.5)
base.convert("RGB").save(OUT, quality=93)
print("THUMB", OUT)
