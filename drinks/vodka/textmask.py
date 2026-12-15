# Finds handwritten notes/arrows on a frame: dark, grey ink strokes that sit on plain white paper.
# Returns a list of (mask HxW bool, bbox) blobs, used to "write" them on screen.
import numpy as np
from PIL import Image
from scipy import ndimage as nd

def find_notes(img):
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    g = a.mean(2); sat = a.max(2) - a.min(2)
    ink = (g < 150) & (sat < 45)
    white = (g > 205) & (sat < 30)
    h, w = g.shape
    d = nd.binary_dilation(ink, iterations=max(5, w // 180))
    d = nd.binary_dilation(d, structure=np.ones((1, max(9, w // 60)), bool))   # join letters/words on a line
    lab, n = nd.label(d)
    out = []
    for i, sl in enumerate(nd.find_objects(lab), 1):
        if sl is None: continue
        reg = lab[sl] == i
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        bh, bw = y1 - y0, x1 - x0
        if bh * bw < (w * h) * 0.0006 or bh > h * 0.35 or bw > w * 0.6: continue
        area = reg.sum()
        whitefrac = white[sl][reg].sum() / area           # paper around the strokes
        inkfrac = ink[sl][reg].sum() / area
        colour = ((sat[sl] > 60) & reg).sum() / area      # coloured paint inside -> it's a drawing
        if whitefrac > 0.55 and colour < 0.015 and 0.02 < inkfrac < 0.4:
            m = np.zeros((h, w), bool); m[sl] = reg & nd.binary_dilation(ink[sl], iterations=2)
            out.append((m, (x0, y0, x1, y1)))
    return out
