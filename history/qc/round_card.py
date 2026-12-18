# Rounded organic cut-out for thumbnails (like the last Napoleon): white outside a wavy superellipse.
# Usage: python round_card.py <in.png> <out.png>
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im)
a = np.asarray(bg.convert("RGB")).astype(np.float32); h, w = a.shape[:2]
yy, xx = np.mgrid[0:h, 0:w]; u = (xx - w / 2) / (w / 2); v = (yy - h / 2) / (h / 2); ang = np.arctan2(v, u)
rng = np.random.default_rng(7); r = np.zeros_like(ang)
for k, amp in [(5, .035), (9, .025), (14, .015), (23, .008)]: r += amp * np.sin(k * ang + rng.uniform(0, 6.28))
d = (np.abs(u / .985) ** 2.6 + np.abs(v / .97) ** 2.6) ** (1 / 2.6)
m = nd.binary_opening(d < (1 + r - .02), iterations=2); a[~m] = 255
Image.fromarray(a.astype(np.uint8)).save(sys.argv[2])
