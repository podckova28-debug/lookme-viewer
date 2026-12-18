# Finds handwritten notes/arrows on a frame: dark, grey ink strokes that sit on plain white paper.
# Returns a list of (mask HxW bool, bbox) blobs, used to "write" them on screen.
import numpy as np
from PIL import Image
from scipy import ndimage as nd

def enclosed(ink, blob, sl):
    # eyes, mouths, buttons: strokes inside a closed outline (a face circle) are part of the drawing, not a note
    pad = 60
    y0, y1 = max(0, sl[0].start - pad), sl[0].stop + pad
    x0, x1 = max(0, sl[1].start - pad), sl[1].stop + pad
    own = blob[y0:y1, x0:x1] & ink[y0:y1, x0:x1]
    rest = nd.binary_dilation(ink[y0:y1, x0:x1] & ~nd.binary_dilation(own, iterations=3), iterations=1)
    filled = nd.binary_fill_holes(rest) & ~rest
    return own.any() and filled[own].mean() > 0.5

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
        if whitefrac > 0.55 and colour < 0.015 and 0.02 < inkfrac < 0.4 and not enclosed(ink, lab == i, sl):
            m = np.zeros((h, w), bool); m[sl] = reg & nd.binary_dilation(ink[sl], iterations=2)
            out.append((m, (x0, y0, x1, y1)))
    return out


import re
def _words(s): return set(w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) >= 2 or w.isdigit())

def find_notes_ocr(img, ocr, note):
    """Only the handwritten note of this shot: OCR boxes whose words match the shot's note text,
    plus any note-like blob (arrow, underline) that touches such a box. Eyes, mouths and printed
    text on documents are left alone."""
    nw = _words(note or "")
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    g = a.mean(2); sat = a.max(2) - a.min(2)
    ink = (g < 170) & (sat < 60)
    h, w = g.shape
    boxes = []
    for t, c, x0, y0, x1, y1 in ocr:
        tw = _words(t)
        if c < 0.25 or not tw: continue
        if nw and not (tw & nw) and not any(x in n or n in x for x in tw for n in nw if len(x) >= 3 and len(n) >= 3): continue
        boxes.append((max(0, x0 - 6), max(0, y0 - 6), min(w, x1 + 6), min(h, y1 + 6)))
    if not boxes: return []
    # neighbours on the same line ("a", "1", "~") that OCR read as separate words
    for t, c, x0, y0, x1, y1 in ocr:
        b = (max(0, x0 - 6), max(0, y0 - 6), min(w, x1 + 6), min(h, y1 + 6))
        if b in boxes or c < 0.05: continue
        for bx0, by0, bx1, by1 in list(boxes):
            hh = by1 - by0
            if min(y1, by1) - max(y0, by0) > 0.4 * min(hh, y1 - y0) and (bx0 - x1 < 1.2 * hh and x0 - bx1 < 1.2 * hh):
                boxes.append(b); break
    out = []
    for m, (x0, y0, x1, y1) in find_notes(img):
        if any(x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1 for bx0, by0, bx1, by1 in boxes):
            out.append((m, (x0, y0, x1, y1)))
    for bx0, by0, bx1, by1 in boxes:
        if any(x0 <= bx0 and y0 <= by0 and x1 >= bx1 and y1 >= by1 for _, (x0, y0, x1, y1) in out): continue
        m = np.zeros((h, w), bool); m[by0:by1, bx0:bx1] = ink[by0:by1, bx0:bx1]
        out.append((m, (bx0, by0, bx1, by1)))
    # whole strokes: any small ink stroke (arrow, underline, letter) touched by the mask joins it completely
    lab, _ = nd.label(nd.binary_dilation(ink, iterations=1))
    full = []
    for m, (x0, y0, x1, y1) in out:
        ids = np.unique(lab[m & ink]); ids = ids[ids > 0]
        mm = m.copy()
        for i in ids:
            comp = lab == i
            if comp.sum() < 0.004 * w * h:
                mm |= comp & ink
        ys, xs = np.nonzero(mm)
        full.append((mm, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)) if len(xs) else (m, (x0, y0, x1, y1)))
    return full
