import sys, numpy as np
from PIL import Image, ImageFilter
def fix(src, dst):
    im = Image.open(src).convert("RGB"); a = np.asarray(im).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    white = ((a.min(-1) > 235)).astype(np.uint8) * 255
    wf = np.asarray(Image.fromarray(white).filter(ImageFilter.BoxBlur(34))).astype(np.float32) / 255
    blue = (b - r > 28) & (b - g > 8) & (wf > 0.5)
    L = 0.3 * r + 0.59 * g + 0.11 * b
    t = np.clip((255 - L) / 255, 0, 1)          # ink coverage
    newv = 255 - t * 255 * 1.15                  # dark ink
    out = a.copy()
    for c in range(3): out[..., c] = np.where(blue, np.clip(newv - 20 * t, 0, 255), a[..., c])
    Image.fromarray(out.astype(np.uint8)).save(dst)
    return int(blue.sum())
if __name__ == "__main__":
    print(fix(sys.argv[1], sys.argv[2]))
