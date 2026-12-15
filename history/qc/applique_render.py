# "Applique" renderer for the new-format channel (technique from the «Дело закрыто» videos, branch claude/hopeful-ride-rshyq5):
# every picture becomes a paper cut-out (white border, torn edge, soft shadow) on cream paper; the handwritten note + arrow
# become a separate small cut-out; pieces pop onto the paper with a slight overshoot, sway gently, camera drifts (Ken Burns),
# punchlines get a slapped crimson stamp. Free, local (numpy + scipy + PIL), writes <work>/style/video_style.mp4 + sfx.json.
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
DROP_NOTES = getattr(shots, "DROP_NOTES", {})   # pic -> "all" or list of note-slip indices (top-to-bottom) not to lay on the paper
                                                 # (user 15.12: a handwritten date that repeats a date already drawn in the picture)
PARTS = [p for p, *_ in shots.SHOTS]
W, H, FPS = 1920, 1080, 30
FONT = "/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf"
CREAM = (244, 234, 212); CRIMSON = (178, 24, 30)
tl = json.load(open(f"{WORK}/timeline.json")); cuts, TOTAL = tl["cuts"], tl["total"]
T1 = min(T1 or TOTAL, TOTAL)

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
    bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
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
    cache.clear(); cache[k] = out
    return out

def place(base, pc, t_local, t_abs, enter):
    c = pc["img"]; kind = pc["kind"]
    u = 1.0 if not enter else (t_local - pc["delay"]) / (0.38 if kind == "scene" else 0.28)
    if u <= 0: return
    p = pop(u)
    sc = (1.06 - 0.06 * p) if kind == "scene" else (0.55 + 0.45 * p)
    rot = pc["rot"] + (4 * (1 - ease(u)) if kind == "scene" else 10 * (1 - ease(u)))
    rot += (0.35 if kind == "scene" else 1.0) * math.sin(t_abs * 1.4 + pc["ph"])          # idle sway
    dy = (40 * (1 - ease(u)) if kind == "scene" else 0) + (2.5 * math.sin(t_abs * 2.1 + pc["ph"]) if kind == "note" else 0)
    al = min(1.0, max(0.0, u * 3))
    cw, ch = c.size; cx, cy = pc["x"] + cw / 2, pc["y"] + ch / 2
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
for fi in range(nf):
    t = T0 + fi / FPS
    while seg + 1 < len(cuts) and cuts[seg + 1][0] <= t: seg += 1
    st0, k = cuts[seg]; en = cuts[seg + 1][0] if seg + 1 < len(cuts) else TOTAL
    pic = REUSE.get(k, k); lt = t - st0; d = en - st0
    enter = seg == 0 or REUSE.get(cuts[seg - 1][1], cuts[seg - 1][1]) != pic
    pcs = prep(pic)
    if seg not in done:
        done.add(seg)
        if enter:
            sfx.append((st0, "papers.mp3", -20))
            for pc in pcs:
                if pc["kind"] == "note": sfx.append((st0 + pc["delay"], "quill.mp3", -26))
        if seg > 0 and PARTS[k - 1] != PARTS[cuts[seg - 1][1] - 1]: sfx.append((max(0, st0 - 0.15), "whoosh.mp3", -18))
    frame = PAPER.copy()
    for pc in pcs: place(frame, pc, lt, t, enter)
    if k in STAMPS and lt > 0.55:
        u = ease((lt - 0.55) / 0.18); s = stamp(STAMPS[k]); sc = 1.3 - 0.3 * u
        s2 = s.resize((int(s.width * sc), int(s.height * sc)), Image.BICUBIC); s2.putalpha(s2.split()[3].point(lambda v: int(v * 0.92 * u)))
        frame.alpha_composite(s2, (int(W * 0.73 - s2.width / 2), int(H * 0.66 - s2.height / 2)))
        if (k, "st") not in done: done.add((k, "st")); sfx.append((st0 + 0.55, "stamp.mp3", -12))
    # Ken Burns over the whole paper (slow push or pull, alternating)
    z = 1.0 + 0.05 * (ease(lt / max(d, 0.5)) if seg % 2 == 0 else 1 - ease(lt / max(d, 0.5)))
    cw, ch = W / z, H / z
    frame = frame.convert("RGB").resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
    enc.stdin.write(frame.tobytes())
    if fi % 300 == 0: print("frame", fi, "/", nf, flush=True)
enc.stdin.close(); enc.wait()
json.dump([s for s in sfx if T0 <= s[0] <= T1], open(f"{WORK}/style/sfx.json", "w"))
print("APPLIQUE DONE", out, flush=True)
