# "Applique" renderer for the new-format channel (technique from the «Дело закрыто» videos, branch claude/hopeful-ride-rshyq5):
# every picture becomes a paper cut-out (white border, torn edge, soft shadow) on cream paper; the handwritten note + arrow
# become a separate small cut-out; pieces pop onto the paper with a slight overshoot, sway gently, camera drifts (Ken Burns),
# punchlines get a slapped crimson stamp. Free, local (numpy + scipy + PIL), writes <work>/style/video_style.mp4 + sfx.json.
# v2 (user 16.12: "не на каждом кадре подписи стрелочкой, жонглировать эффектами"): every cut gets one of several entrances,
# never the same twice in a row: pop (whole card), build (2-4 paper pieces land one after another), slide (card is laid in
# from the side and taped down), focus (pop + camera pushes in on the main detail). Handwritten notes are laid only on the
# first cut of a part and on about every third cut; the rest stay off the paper. MODE=v1 env var restores the old look.
# Usage: python applique_render.py <episode_dir> <work_dir> [t_start t_end]
import sys, os, json, math, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd

EP, WORK = sys.argv[1], sys.argv[2]
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
T1 = float(sys.argv[4]) if len(sys.argv) > 4 else None
sys.path.insert(0, EP)
import shots
STAMPS = getattr(shots, "STAMPS", {}); REUSE = getattr(shots, "REUSE", {})
DROP_NOTES = getattr(shots, "DROP_NOTES", {}); FORCE_NOTES = getattr(shots, "FORCE_NOTES", set())   # pic -> "all" or list of note-slip indices (top-to-bottom) not to lay on the paper
                                                 # (user 15.12: a handwritten date that repeats a date already drawn in the picture)
PARTS = [p for p, *_ in shots.SHOTS]
W, H, FPS = 1920, 1080, 30
FONT = "/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf"
CREAM = (244, 234, 212); CRIMSON = (178, 24, 30)
CREAM = tuple(getattr(shots, "PAPER_COLOR", CREAM))   # per-episode paper colour (one for the whole video)
tl = json.load(open(f"{WORK}/timeline.json")); cuts, TOTAL = tl["cuts"], tl["total"]
T1 = min(T1 or TOTAL, TOTAL)
V2 = os.environ.get("MODE", "v2") != "v1"

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def pop(x):
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2 if x < 1 else 1.0

def paper():
    rng = np.random.default_rng(7)
    base = np.ones((H, W, 3), np.float32) * np.array(CREAM, np.float32)
    noise = np.array(Image.fromarray(rng.normal(0, 6, (H // 4, W // 4)).astype(np.float32)).resize((W, H), Image.BICUBIC))
    base += (noise + rng.normal(0, 3, (H, W)).astype(np.float32))[..., None]
    yy, xx = np.mgrid[0:H, 0:W]
    base *= (1 - 0.10 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2))[..., None]
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
PAPER = paper()

def torn(mask, seed, step=7, depth=8):
    """bite random teeth out of the outer edge of a binary mask"""
    rng = np.random.default_rng(seed)
    edge = mask & ~nd.binary_erosion(mask, iterations=depth)
    teeth = np.zeros_like(mask)
    ys, xs = np.nonzero(edge)
    if len(xs):
        sel = rng.random(len(xs)) < 1.0 / (step * 3)
        for y, x in zip(ys[sel], xs[sel]):
            r = rng.integers(2, depth + 1); teeth[max(0, y - r):y + r, max(0, x - r):x + r] = True
    return mask & ~(teeth & edge)

def cutout(rgb, mask, seed, border=11):
    """paper cut-out: picture inside mask, white border around it, torn edge, as RGBA"""
    outer = nd.binary_dilation(mask, iterations=border)
    outer = torn(outer, seed)
    a = np.zeros(mask.shape + (4,), np.uint8)
    a[..., :3] = 252; a[..., 3] = outer * 255
    a[mask, :3] = rgb[mask]
    ys, xs = np.nonzero(outer)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return Image.fromarray(a[y0:y1, x0:x1], "RGBA"), (x0, y0)

def shadow_of(card, blur=10, alpha=110):
    m = card.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0))
    blk = Image.new("RGBA", card.size, (0, 0, 0, 255)); blk.putalpha(m)
    sh.alpha_composite(blk, (30, 30)); return sh.filter(ImageFilter.GaussianBlur(blur))

SCALE = 0.84
cache = {}
def prep(k):
    if k in cache: return cache[k]
    im = Image.open(f"{EP}/frames/f{k:03d}.png").convert("RGBA")
    bg = Image.new("RGBA", (im.width + 80, im.height + 80), "white"); bg.alpha_composite(im, (40, 40)); im = bg.convert("RGB")   # margin: art that touches the edge keeps its paper border
    s = min(W * SCALE / im.width, H * SCALE / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    rgb = np.asarray(im)
    ink = rgb.min(2) < 238
    ink = nd.binary_closing(ink, iterations=3)
    lab, n = nd.label(nd.binary_dilation(ink, iterations=2))
    areas = nd.sum(np.ones_like(lab), lab, range(1, n + 1))
    big = [i + 1 for i, a in enumerate(areas) if a > 0.02 * ink.size]
    scene = np.isin(lab, big); scene = nd.binary_fill_holes(scene)
    small = (lab > 0) & ~scene
    pieces = []
    if scene.any():
        c, (x0, y0) = cutout(rgb, scene & ink | nd.binary_fill_holes(scene), seed=k)
        pieces.append(("scene", c, x0, y0))
    parts = []
    if scene.any():   # split the scene into separate objects (thin gaps between them) for the "build" entrance
        sm = scene & ink
        plab, pn = nd.label(nd.binary_dilation(sm, iterations=1))
        if pn > 1:
            pareas = nd.sum(np.ones_like(plab), plab, range(1, pn + 1))
            order = list(np.argsort(-pareas))
            groups = [plab == (order[0] + 1)]
            for i in order[1:]:
                if pareas[i] < 0.004 * sm.size or len(groups) >= 6:      # small bits join the nearest big piece
                    cy_, cx_ = nd.center_of_mass(plab == i + 1)
                    dists = [np.hypot(*(np.array(nd.center_of_mass(g)) - (cy_, cx_))) for g in groups]
                    groups[int(np.argmin(dists))] |= plab == i + 1
                else:
                    groups.append(plab == i + 1)
            if len(groups) >= 2:
                for gi, g in enumerate(groups):
                    gm = nd.binary_fill_holes(g) & scene
                    c2, (x2, y2) = cutout(rgb, gm, seed=k * 7 + gi, border=9)
                    parts.append((c2, x2, y2))
    if scene.any() and len(parts) < 2:   # one connected scene: cut it into 2-3 vertical paper strips along the emptiest columns
        sm = scene & ink
        prof = nd.uniform_filter1d(sm.sum(0).astype(float), 41)
        xs_ = np.nonzero(scene.any(0))[0]; xa, xb = xs_.min(), xs_.max(); span = xb - xa
        seams = []
        for frac in ((0.36, 0.64) if span > im.width * 0.55 else (0.5,)):
            lo, hi = int(xa + span * (frac - 0.13)), int(xa + span * (frac + 0.13))
            seams.append(lo + int(np.argmin(prof[lo:hi])))
        # carve each seam as the cheapest top-to-bottom path through empty paper (scissors go around objects, not through faces)
        energy = nd.gaussian_filter(sm.astype(float), 3) * 50 + 0.02
        dense = nd.binary_dilation(sm, iterations=6); energy[dense] += 5
        paths = []; sm_d = nd.binary_dilation(sm, iterations=2)
        yrows = np.nonzero(scene.any(1))[0]; yb_, ya_ = yrows.min(), yrows.max()
        for sx in seams:
            lo, hi = max(1, sx - int(span * 0.16)), min(im.width - 2, sx + int(span * 0.16))
            band = energy[:, lo:hi]; Hh, Ww = band.shape
            cost = band.copy(); back = np.zeros((Hh, Ww), np.int8)
            for y in range(1, Hh):
                prev = cost[y - 1]
                l = np.r_[np.inf, prev[:-1]]; r = np.r_[prev[1:], np.inf]
                st_ = np.vstack([l, prev, r]); a = st_.argmin(0)
                cost[y] += st_[a, np.arange(Ww)]; back[y] = a - 1
            x = int(cost[-1].argmin()); path = np.zeros(Hh, int)
            for y in range(Hh - 1, -1, -1):
                path[y] = x + lo; x = min(max(0, x + int(back[y, x])), Ww - 1)
            hit = sm_d[np.arange(Hh), path]                          # rows where the scissors would cut through a drawing
            if hit.sum() <= max(4, 0.012 * (ya_ - yb_)): paths.append(path)
        cols = np.arange(im.width)[None, :]
        bounds = [np.zeros(im.height, int)] + paths + [np.full(im.height, im.width)]
        for gi in range(len(bounds) - 1):
            colmask = (cols >= bounds[gi][:, None] + (2 if gi else 0)) & (cols < bounds[gi + 1][:, None] - (2 if gi < len(bounds) - 2 else 0))
            gm = scene & colmask
            if gm.sum() < 500: continue
            c2, (x2, y2) = cutout(rgb, gm, seed=k * 7 + gi, border=6)
            parts.append((c2, x2, y2))
        if len(parts) < 2: parts = []
    yy, xx = np.nonzero(scene & ink)
    focus = (float(np.median(xx)), float(np.percentile(yy, 35))) if len(xx) else (im.width / 2, im.height / 2)
    if small.any():   # handwritten note + arrow: group nearby bits into one paper slip each
        glab, gn = nd.label(nd.binary_dilation(small, iterations=22))
        for g in range(1, gn + 1):
            m = (glab == g) & small
            if m.sum() < 150: continue
            c, (x0, y0) = cutout(rgb, nd.binary_dilation(m, iterations=1), seed=k * 31 + g, border=14)
            pieces.append(("note", c, x0, y0))
    dn = DROP_NOTES.get(k)
    if dn:
        notes = sorted([p for p in pieces if p[0] == "note"], key=lambda p: p[3])
        drop = notes if dn == "all" else [notes[i] for i in dn if i < len(notes)]
        pieces = [p for p in pieces if not any(p is d for d in drop)]
    ox, oy = (W - im.width) // 2, (H - im.height) // 2
    rng = random.Random(k)
    out = []
    for i, (kind, c, x0, y0) in enumerate(pieces):
        rot = rng.uniform(-1.6, 1.6) if kind == "scene" else rng.uniform(-4, 4)
        out.append(dict(kind=kind, img=c, sh=shadow_of(c), x=ox + x0, y=oy + y0, rot=rot, ph=rng.uniform(0, 6.28), delay=0 if kind == "scene" else 0.32 + 0.12 * i))
    pl = []
    if parts:   # the biggest piece is the base, the rest land on it from left to right
        b = max(range(len(parts)), key=lambda i: parts[i][0].width * parts[i][0].height)
        parts = [parts[b]] + sorted([q for i, q in enumerate(parts) if i != b], key=lambda q: q[1] + q[0].width / 2)
    for gi, (c2, x2, y2) in enumerate(parts):
        pl.append(dict(kind="scene", img=c2, sh=shadow_of(c2), x=ox + x2, y=oy + y2, rot=rng.uniform(-2.5, 2.5), ph=rng.uniform(0, 6.28), delay=0.26 * gi))
    if len(xx): bb = (ox + xx.min(), oy + yy.min(), ox + xx.max(), oy + yy.max())
    else: bb = (0, 0, W, H)
    res = dict(whole=out, parts=pl, focus=(ox + focus[0], oy + focus[1]), bbox=bb)
    cache.clear(); cache[k] = res
    return res

def place(base, pc, t_local, t_abs, enter, anim="pop", sdir=1):
    c = pc["img"]; kind = pc["kind"]
    dur = (0.55 if anim == "slide" else 0.38) if kind == "scene" else 0.28
    u = 1.0 if not enter else (t_local - pc["delay"]) / dur
    if u <= 0: return
    p = pop(u)
    sc = (1.06 - 0.06 * p) if kind == "scene" else (0.55 + 0.45 * p)
    if anim == "slide" and kind == "scene": sc = 1.0
    rot = pc["rot"] + (4 * (1 - ease(u)) if kind == "scene" else 10 * (1 - ease(u)))
    if anim == "slide" and kind == "scene": rot = pc["rot"] + sdir * 2.5 * (1 - ease(u))
    sx = sdir * W * 0.75 * (1 - ease(u)) ** 2 if (anim == "slide" and kind == "scene") else 0
    rot += (0.35 if kind == "scene" else 1.0) * math.sin(t_abs * 1.4 + pc["ph"])          # idle sway
    dy = (40 * (1 - ease(u)) if (kind == "scene" and anim != "slide") else 0) + (2.5 * math.sin(t_abs * 2.1 + pc["ph"]) if kind == "note" else 0)
    al = min(1.0, max(0.0, u * 3))
    cw, ch = c.size; cx, cy = pc["x"] + cw / 2 + sx, pc["y"] + ch / 2
    img = c.resize((max(1, int(cw * sc)), max(1, int(ch * sc))), Image.BILINEAR) if abs(sc - 1) > 1e-3 else c
    img = img.rotate(rot, expand=True, resample=Image.BILINEAR)
    sh = pc["sh"].resize((max(1, int(pc["sh"].width * sc)), max(1, int(pc["sh"].height * sc))), Image.BILINEAR).rotate(rot, expand=True, resample=Image.BILINEAR)
    lift = 1 + 1.4 * (1 - ease(u))                                                            # shadow longer while in the air
    if al < 1:
        img.putalpha(img.split()[3].point(lambda v: int(v * al))); sh.putalpha(sh.split()[3].point(lambda v: int(v * al)))
    base.alpha_composite(sh, (int(cx - sh.width / 2 + 12 * lift), int(cy + dy - sh.height / 2 + 16 * lift)))
    base.alpha_composite(img, (int(cx - img.width / 2), int(cy + dy - img.height / 2)))

_st = {}
def stamp(text):
    if text in _st: return _st[text]
    f = ImageFont.truetype(FONT, 170); tmp = ImageDraw.Draw(Image.new("RGB", (10, 10))); sw = int(tmp.textlength(text, font=f))
    st = Image.new("RGBA", (sw + 120, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
    d.rectangle((8, 8, sw + 112, 242), outline=CRIMSON + (255,), width=14); d.text((60, 22), text, font=f, fill=CRIMSON + (255,))
    st = st.rotate(-8, expand=True, resample=Image.BICUBIC); _st[text] = st; return st

os.makedirs(f"{WORK}/style", exist_ok=True)
out = f"{WORK}/style/video_style.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
sfx = []; nf = int(round((T1 - T0) * FPS)); seg = 0; done = set()
TAPE = Image.new("RGBA", (150, 42), (236, 226, 190, 190))
def effect_plan():
    """one entrance per cut; never the same twice in a row; notes only on part openers and about every third cut"""
    plan, last, rng = {}, None, random.Random(11)
    for i, (st, k) in enumerate(cuts):
        en = cuts[i + 1][0] if i + 1 < len(cuts) else TOTAL
        opener = i == 0 or PARTS[k - 1] != PARTS[cuts[i - 1][1] - 1]
        choices = ["pop", "build", "slide", "focus"] if en - st >= 1.6 else ["pop", "slide"]
        choices = [c for c in choices if c != last] or ["pop"]
        e = rng.choice(choices); last = e
        plan[i] = dict(effect=e, notes=opener or (i % 3 == 1), sdir=rng.choice([-1, 1]))
    return plan
PLAN = effect_plan(); ACT = {}; CAM = {}; SPOS = {}
# a note needs time to be read: a short cut that shows one borrows time from a long neighbour (user 16.12: the "iPod" note flashed by);
# where no neighbour can spare it, an optional note is left off. The timeline actually used is saved for the cut-match check.
MIN_NOTE = 1.7
cuts = [list(c) for c in cuts]
def _dur(i): return (cuts[i + 1][0] if i + 1 < len(cuts) else TOTAL) - cuts[i][0]
def _pic(i): return REUSE.get(cuts[i][1], cuts[i][1])
for i in range(len(cuts)):
    if DROP_NOTES.get(_pic(i)) == "all" or not (PLAN[i]["notes"] or _pic(i) in FORCE_NOTES) or _dur(i) >= MIN_NOTE: continue
    need = MIN_NOTE - _dur(i)
    if i + 1 < len(cuts):
        g = max(0.0, min(need, _dur(i + 1) - 1.8)); cuts[i + 1][0] += g; need -= g
    if need > 0 and i > 0:
        g = max(0.0, min(need, _dur(i - 1) - 1.8)); cuts[i][0] -= g; need -= g
    if _dur(i) < 1.3 and _pic(i) not in FORCE_NOTES: PLAN[i]["notes"] = False
os.makedirs(f"{WORK}/style", exist_ok=True)
json.dump(dict(total=TOTAL, cuts=cuts), open(f"{WORK}/style/timeline_used.json", "w"))
for fi in range(nf):
    t = T0 + fi / FPS
    while seg + 1 < len(cuts) and cuts[seg + 1][0] <= t: seg += 1
    st0, k = cuts[seg]; en = cuts[seg + 1][0] if seg + 1 < len(cuts) else TOTAL
    pic = REUSE.get(k, k); lt = t - st0; d = en - st0
    enter = seg == 0 or REUSE.get(cuts[seg - 1][1], cuts[seg - 1][1]) != pic
    P = prep(pic); pl = PLAN[seg] if V2 else dict(effect="pop", notes=True, sdir=1)
    eff = pl["effect"]
    if eff == "build" and not P["parts"]:      # no clean cut through empty paper -> another entrance, not the same as the neighbours
        nb = {ACT.get(seg - 1), PLAN.get(seg + 1, {}).get("effect")}
        eff = next(e for e in ("focus", "slide", "pop") if e not in nb)
    if d >= 6 and len(P["parts"]) >= 3: eff = "build"     # a long shot: its pieces arrive one by one across the narration
    ACT[seg] = eff
    gap = min(1.1, 0.5 * d / max(1, len(P["parts"]))) if (eff == "build" and d >= 6) else 0.26
    scene_pcs = [dict(x, delay=gap * j) for j, x in enumerate(P["parts"])] if eff == "build" else [x for x in P["whole"] if x["kind"] == "scene"]
    note_pcs = [x for x in P["whole"] if x["kind"] == "note"] if (pl["notes"] or pic in FORCE_NOTES) else []
    if eff == "build":   # notes land after the last piece
        nd0 = gap * len(scene_pcs) + 0.2
        note_pcs = [dict(x, delay=nd0 + 0.12 * j) for j, x in enumerate(note_pcs)]
    if eff == "slide":
        note_pcs = [dict(x, delay=x["delay"] + 0.35) for x in note_pcs]
    if d < 2.4 and eff != "build":   # short cut: the note comes almost with the picture, so it stays readable
        note_pcs = [dict(x, delay=min(x["delay"], (0.45 if eff == "slide" else 0.12) + 0.08 * j)) for j, x in enumerate(note_pcs)]
    if seg not in done:
        done.add(seg)
        if enter:
            if eff == "build":
                for j in range(len(scene_pcs)): sfx.append((st0 + gap * j, "papers.mp3", -22 - min(6, 2 * j)))
            else:
                sfx.append((st0, "papers.mp3", -20))
            for pc in note_pcs: sfx.append((st0 + pc["delay"], "quill.mp3", -26))
        if seg > 0 and PARTS[k - 1] != PARTS[cuts[seg - 1][1] - 1]: sfx.append((max(0, st0 - 0.15), "whoosh.mp3", -18))
    frame = PAPER.copy()
    for pc in scene_pcs: place(frame, pc, lt, t, enter, anim="slide" if eff == "slide" else "pop", sdir=pl["sdir"])
    if eff == "slide" and enter and lt > 0.5:   # two strips of tape press the card down
        sc0 = scene_pcs[0]; a = ease((lt - 0.5) / 0.15)
        for tx, rot_t in ((sc0["x"] + 30, -28), (sc0["x"] + sc0["img"].width - 150, 26)):
            tp = TAPE.rotate(rot_t, expand=True, resample=Image.BICUBIC); tp.putalpha(tp.split()[3].point(lambda v: int(v * a)))
            frame.alpha_composite(tp, (int(tx), int(sc0["y"] - 18)))
    elif eff == "slide" and not enter:
        sc0 = scene_pcs[0]
        for tx, rot_t in ((sc0["x"] + 30, -28), (sc0["x"] + sc0["img"].width - 150, 26)):
            frame.alpha_composite(TAPE.rotate(rot_t, expand=True, resample=Image.BICUBIC), (int(tx), int(sc0["y"] - 18)))
    for pc in note_pcs: place(frame, pc, lt, t, enter)
    # camera: focus = slow push in on the main detail, never so far that the scene's drawing leaves the frame;
    # otherwise gentle Ken Burns. A cut that keeps the same picture continues from where the camera stopped (no jumps).
    x0b, y0b, x1b, y1b = P["bbox"]
    zmax = max(1.0, min(1.10, W / max(1, x1b - x0b + 60), H / max(1, y1b - y0b + 60)))
    if not enter and seg - 1 in CAM:
        z0, fx0, fy0 = CAM[seg - 1]; z, fx, fy = z0, fx0, fy0
    elif eff == "focus":
        z = 1.0 + (zmax - 1.0) * ease(max(0.0, lt - 0.45) / max(d - 0.45, 0.5)); fx, fy = P["focus"]
    else:
        z = 1.0 + min(0.04, zmax - 1.0) * (ease(lt / max(d, 0.5)) if seg % 2 == 0 else 1 - ease(lt / max(d, 0.5))); fx, fy = W / 2, H / 2
    CAM[seg] = (z, fx, fy)
    cw, ch = W / z, H / z
    bx = min(max(fx - cw / 2, 0), W - cw); by = min(max(fy - ch / 2, 0), H - ch)
    if cw >= x1b - x0b: bx = min(max(bx, x1b + 30 - cw), x0b - 30)       # keep the whole drawing inside the crop
    if ch >= y1b - y0b: by = min(max(by, y1b + 30 - ch), y0b - 30)
    bx = min(max(bx, 0), W - cw); by = min(max(by, 0), H - ch)
    frame = frame.convert("RGB").resize((W, H), Image.BICUBIC, box=(bx, by, bx + cw, by + ch))
    if k in STAMPS and lt > 0.55:
        u = ease((lt - 0.55) / 0.18); s = stamp(STAMPS[k]); sc = 1.3 - 0.3 * u
        s2 = s.resize((int(s.width * sc), int(s.height * sc)), Image.BICUBIC); s2.putalpha(s2.split()[3].point(lambda v: int(v * 0.92 * u)))
        if (k, "pos") not in SPOS:   # put the stamp where it covers the least of the drawing
            occ = Image.new("L", (W, H), 0)
            for pc in P["whole"]: occ.paste(pc["img"].split()[3], (int(pc["x"]), int(pc["y"])), pc["img"].split()[3])
            occ = np.asarray(occ) > 0; best = None
            for scl in (1.0, 0.8, 0.62):
                sw_, sh_ = int(s.width * scl), int(s.height * scl)
                for cx in np.linspace(0.1, 0.9, 17):
                    for cy in np.linspace(0.1, 0.9, 13):
                        x0_, y0_ = int(W * cx - sw_ / 2), int(H * cy - sh_ / 2)
                        if x0_ < 15 or y0_ < 15 or x0_ + sw_ > W - 15 or y0_ + sh_ > H - 15: continue
                        c_ = occ[y0_:y0_ + sh_, x0_:x0_ + sw_].mean() + 0.04 * abs(cx - 0.7) + 0.03 * abs(cy - 0.6) + 0.02 * (1 - scl)
                        if best is None or c_ < best[0]: best = (c_, cx, cy, scl)
                if best and best[0] < 0.08: break
            SPOS[(k, "pos")] = best[1:] if best else (0.73, 0.66, 1.0)
        scx, scy, scl = SPOS[(k, "pos")]
        s2 = s2.resize((max(1, int(s2.width * scl)), max(1, int(s2.height * scl))), Image.BICUBIC)
        frame.paste(s2, (int(W * scx - s2.width / 2), int(H * scy - s2.height / 2)), s2)   # drawn on screen, after the camera, so it is never cropped
        if (k, "st") not in done: done.add((k, "st")); sfx.append((st0 + 0.55, "stamp.mp3", -12))
    enc.stdin.write(frame.tobytes())
    if fi % 300 == 0: print("frame", fi, "/", nf, flush=True)
enc.stdin.close(); enc.wait()
json.dump([s for s in sfx if T0 <= s[0] <= T1], open(f"{WORK}/style/sfx.json", "w"))
print("APPLIQUE DONE", out, flush=True)
