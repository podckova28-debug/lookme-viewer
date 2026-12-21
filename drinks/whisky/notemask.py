# Stricter note mask for whisky (notes sit close to dense drawings): only pure-black marker ink,
# only inside / right next to the OCR boxes of the shot's own note, plus thin black strokes (arrow,
# underline) that start next to the note and stay small. Drawing outlines (brown ink) are left alone.
import re, numpy as np
from scipy import ndimage as nd

def _words(s): return set(w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) >= 2 or w.isdigit())

def note_boxes(ocr, note, w, h):
    nw = _words(note or ""); boxes = []
    for t, c, x0, y0, x1, y1 in ocr:
        tw = _words(t)
        if c < 0.25 or not tw: continue
        if nw and not (tw & nw) and not any(x in n or n in x for x in tw for n in nw if len(x) >= 3 and len(n) >= 3): continue
        boxes.append([x0, y0, x1, y1])
    for t, c, x0, y0, x1, y1 in ocr:      # neighbours on the same line ("a", "1", "~", "+")
        if [x0, y0, x1, y1] in boxes or c < 0.05: continue
        for bx0, by0, bx1, by1 in list(boxes):
            hh = by1 - by0
            if min(y1, by1) - max(y0, by0) > 0.4 * min(hh, y1 - y0) and (bx0 - x1 < 1.2 * hh and x0 - bx1 < 1.2 * hh):
                boxes.append([x0, y0, x1, y1]); break
    return boxes

def find_notes_strict(img, ocr, note):
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    g = a.mean(2); sat = a.max(2) - a.min(2); h, w = g.shape
    black = (g < 95) & (sat < 40)
    boxes = note_boxes(ocr, note, w, h)
    if not boxes: return []
    lab, n = nd.label(nd.binary_dilation(black, iterations=1))
    sizes = nd.sum(np.ones_like(g), lab, index=np.arange(n + 1))
    objs = nd.find_objects(lab)
    m = np.zeros((h, w), bool)
    for x0, y0, x1, y1 in boxes:
        pad = 4
        m[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad] |= black[max(0, y0 - pad):y1 + pad, max(0, x0 - pad):x1 + pad]
    # whole strokes touched by the box mask, if they are thin and not huge (arrow / underline / letter tails)
    hmax = max(y1 - y0 for x0, y0, x1, y1 in boxes)
    for i in np.unique(lab[m]):
        if i == 0: continue
        sl = objs[i - 1]; bh = sl[0].stop - sl[0].start; bw = sl[1].stop - sl[1].start
        comp = lab[sl] == i
        fill = comp.sum() / max(1, bh * bw)
        if sizes[i] < 0.006 * w * h and max(bh, bw) < 6 * hmax and fill < 0.35:
            m[sl] |= comp & black[sl]
    # arrows that start a little away from the text: thin black strokes whose bbox nearly touches a box
    for i, sl in enumerate(objs, 1):
        if sl is None or sizes[i] > 0.006 * w * h: continue
        bh = sl[0].stop - sl[0].start; bw = sl[1].stop - sl[1].start
        comp = lab[sl] == i; fill = comp.sum() / max(1, bh * bw)
        if max(bh, bw) < 1.5 * hmax or fill > 0.3: continue
        for x0, y0, x1, y1 in boxes:
            gap = 0.8 * (y1 - y0)
            if sl[1].start < x1 + gap and x0 - gap < sl[1].stop and sl[0].start < y1 + gap and y0 - gap < sl[0].stop:
                m[sl] |= comp & black[sl]; break
    ys, xs = np.nonzero(m)
    return [(m, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))] if len(xs) else []

def find_notes_text(img, ocr, note):
    """Strictest: only black marker strokes that lie entirely inside an OCR box of the note
    (box grown by 25% of its height). Anything that crosses the box edge — drawing outlines,
    hats, roofs, arrows — is left visible from the start."""
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    g = a.mean(2); sat = a.max(2) - a.min(2); h, w = g.shape
    black = (g < 110) & (sat < 45)
    boxes = note_boxes(ocr, note, w, h)
    if not boxes: return []
    lab, n = nd.label(nd.binary_dilation(black, iterations=1))
    objs = nd.find_objects(lab)
    m = np.zeros((h, w), bool)
    for x0, y0, x1, y1 in boxes:
        e = int(0.25 * (y1 - y0))
        X0, Y0, X1, Y1 = max(0, x0 - e), max(0, y0 - e), min(w, x1 + e), min(h, y1 + e)
        for i in np.unique(lab[Y0:Y1, X0:X1]):
            if i == 0: continue
            sl = objs[i - 1]
            if sl[0].start >= Y0 and sl[0].stop <= Y1 and sl[1].start >= X0 and sl[1].stop <= X1:
                m[sl] |= (lab[sl] == i) & black[sl]
    ys, xs = np.nonzero(m)
    return [(m, (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))] if len(xs) else []
