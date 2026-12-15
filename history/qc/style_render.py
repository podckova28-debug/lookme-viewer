# House style renderer for the new-format channel (free, local): paper texture, ink draw-on reveal,
# hand-drawn line boil, slow camera drift (drawing never cropped), red rubber-stamp punchlines, SFX track.
# Usage (venv with numpy, scipy, PIL):
#   python style_render.py <episode_dir> <work_dir> [t_start t_end]
# Needs <work_dir>/timeline.json and narr.wav from make_video.py, frames in <episode_dir>/frames/fNNN.png,
# optional STAMPS = {frame: "TEXT"} in <episode_dir>/shots.py.
import sys, os, json, math, subprocess, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import map_coordinates, gaussian_filter

EP, WORK = sys.argv[1], sys.argv[2]
T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
T1 = float(sys.argv[4]) if len(sys.argv) > 4 else None
sys.path.insert(0, EP)
import shots
STAMPS = getattr(shots, "STAMPS", {})
REUSE = getattr(shots, "REUSE", {})
PARTS = [p for p, *_ in shots.SHOTS]
W, H, FPS = 1920, 1080, 30
FONT = "/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf"
SFX = "/home/user/lookme-viewer/history/sfx"
rng = np.random.default_rng(7)

tl = json.load(open(f"{WORK}/timeline.json"))
cuts, TOTAL = tl["cuts"], tl["total"]
T1 = min(T1 or TOTAL, TOTAL)

# ---------- paper ----------
def make_paper():
    base = np.ones((H, W, 3), np.float32) * np.array([0.972, 0.949, 0.902], np.float32)   # warm cream
    g = gaussian_filter(rng.standard_normal((H, W)).astype(np.float32), 1.2) * 0.018      # fine grain
    b = gaussian_filter(rng.standard_normal((H // 8, W // 8)).astype(np.float32), 6)       # soft blotches
    b = np.asarray(Image.fromarray(b).resize((W, H), Image.BICUBIC)) * 0.05
    f = np.zeros((H, W), np.float32)                                                       # faint fibres
    for _ in range(900):
        x, y, a, l = rng.integers(0, W), rng.integers(0, H), rng.uniform(0, math.pi), rng.integers(8, 40)
        xs = (x + np.cos(a) * np.arange(l)).astype(int).clip(0, W - 1); ys = (y + np.sin(a) * np.arange(l)).astype(int).clip(0, H - 1)
        f[ys, xs] -= 0.025
    f = gaussian_filter(f, 0.6)
    return np.clip(base + (g + b + f)[..., None], 0, 1)
PAPER = make_paper()

# ---------- drawing prep (cached per picture) ----------
SCALE = 0.90   # drawing size on the canvas, leaves margin for the camera drift
cache = {}
def prep(k):
    if k in cache: return cache[k]
    im = Image.open(f"{EP}/frames/f{k:03d}.png").convert("RGBA")
    bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
    s = min(W * SCALE / im.width, H * SCALE / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a = np.ones((H, W, 3), np.float32); x0, y0 = (W - im.width) // 2, (H - im.height) // 2
    a[y0:y0 + im.height, x0:x0 + im.width] = np.asarray(im, np.float32) / 255
    ink = 1 - a.mean(2)                                          # 0 = paper, 1 = black ink
    # reveal order: dark lines first, then washes; plus a soft left-to-right sweep with noise
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sweep = (xx / W) * 0.75 + (yy / H) * 0.25
    nz = gaussian_filter(rng.standard_normal((H // 4, W // 4)).astype(np.float32), 3)
    nz = np.asarray(Image.fromarray(nz).resize((W, H), Image.BICUBIC))
    key = 0.55 * np.clip(1 - ink * 1.6, 0, 1) + 0.40 * sweep + 0.05 * nz
    # line boil: three slightly displaced versions
    boils = []
    for j in range(3):
        dx = gaussian_filter(rng.standard_normal((H // 16, W // 16)).astype(np.float32), 2)
        dy = gaussian_filter(rng.standard_normal((H // 16, W // 16)).astype(np.float32), 2)
        dx = np.asarray(Image.fromarray(dx).resize((W, H), Image.BICUBIC)) * 3.0
        dy = np.asarray(Image.fromarray(dy).resize((W, H), Image.BICUBIC)) * 3.0
        v = np.stack([map_coordinates(a[..., c], [yy + dy, xx + dx], order=1, mode="nearest") for c in range(3)], -1)
        boils.append(v)
    cache.clear(); cache[k] = (boils, key)
    return cache[k]

# ---------- stamp ----------
def stamp_img(text):
    f = ImageFont.truetype(FONT, 150)
    tw, th = f.getbbox(text)[2] + 60, 210
    im = Image.new("L", (tw, th), 0); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, tw - 6, th - 6), 18, outline=255, width=12)
    d.text((30, 20), text, font=f, fill=255)
    m = np.asarray(im, np.float32) / 255
    grit = (gaussian_filter(rng.random(m.shape).astype(np.float32), 1.0) > 0.42).astype(np.float32)   # worn rubber texture
    m = m * (0.55 + 0.45 * grit)
    im = Image.fromarray((m * 255).astype(np.uint8)).rotate(-6, expand=True, resample=Image.BICUBIC)
    return np.asarray(im, np.float32) / 255
RED = np.array([0.78, 0.10, 0.13], np.float32)

def ease(u): return u * u * (3 - 2 * u)

# ---------- render ----------
os.makedirs(f"{WORK}/style", exist_ok=True)
out = f"{WORK}/style/video_style.mp4"
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
sfx = []   # (time, file, volume_db)
nf = int(round((T1 - T0) * FPS))
seg = 0
prev_pic, prev_part = None, None
stamp_cache = {}
for fi in range(nf):
    t = T0 + fi / FPS
    while seg + 1 < len(cuts) and cuts[seg + 1][0] <= t: seg += 1
    st, k = cuts[seg]; en = cuts[seg + 1][0] if seg + 1 < len(cuts) else TOTAL
    pic = REUSE.get(k, k); part = PARTS[k - 1]
    boils, key = prep(pic)
    lt = t - st; d = en - st
    if fi == 0 or (lt < 1 / FPS and pic != prev_pic):
        if pic != prev_pic: sfx.append((st, "quill.mp3", -24))
        if prev_part is not None and part != prev_part: sfx.append((max(0, st - 0.15), "whoosh.mp3", -16))
    prev_pic, prev_part = pic, part
    # reveal (only for a new picture)
    first_of_pic = (seg == 0) or (REUSE.get(cuts[seg - 1][1], cuts[seg - 1][1]) != pic)
    R = min(0.75, d * 0.35)
    p = 1.0 if (not first_of_pic or lt >= R) else ease(lt / R)
    a = boils[int(t * 8) % 3]
    if p < 1:
        alpha = np.clip((p * 1.25 - key) / 0.12, 0, 1)[..., None]
        a = 1 - alpha * (1 - a)
    img = PAPER * a                                   # multiply ink onto paper
    # stamp punchline
    if k in STAMPS:
        s0 = 0.18
        if lt >= s0:
            if k not in stamp_cache: stamp_cache[k] = stamp_img(STAMPS[k]); sfx.append((st + s0, "stamp.mp3", -12))
            m = stamp_cache[k]; u = min(1, (lt - s0) / 0.12); sc = 1.5 - 0.5 * ease(u)
            mm = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((max(1, int(m.shape[1] * sc)), max(1, int(m.shape[0] * sc))), Image.BICUBIC), np.float32) / 255
            mh, mw = mm.shape; cx, cy = int(W * 0.74), int(H * 0.64)
            x0, y0 = cx - mw // 2, cy - mh // 2; xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + mw), min(H, y0 + mh)
            sub = mm[ya - y0:yb - y0, xa - x0:xb - x0][..., None] * 0.88 * min(1, u * 2)
            img[ya:yb, xa:xb] = img[ya:yb, xa:xb] * (1 - sub) + RED * sub * img[ya:yb, xa:xb].mean(2, keepdims=True) ** 0.3
    # camera drift: slow push / pull alternating per shot, never cropping the 90% drawing
    u = ease(min(1, lt / max(d, 0.5)))
    z = 1.0 + 0.03 * (u if seg % 2 == 0 else 1 - u)
    ox = (0.008 if seg % 3 == 0 else -0.008) * W * u
    fr = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    cw, ch = W / z, H / z; x0 = (W - cw) / 2 + ox; y0 = (H - ch) / 2
    fr = fr.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)
    enc.stdin.write(fr.tobytes())
    if fi % 300 == 0: print("frame", fi, "/", nf, flush=True)
enc.stdin.close(); enc.wait()
json.dump([s for s in sfx if T0 <= s[0] <= T1], open(f"{WORK}/style/sfx.json", "w"))
print("STYLE DONE", out, len(sfx), "sfx", flush=True)
