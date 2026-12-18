# Automatic, deterministic checks for a Joan-style or old-format comic episode (history/<hero>/ with shots.py, splits.py, frames/).
# Everything a script can measure is checked here, so the AI reviewers only judge what needs eyes.
# Exit code 1 = at least one FAIL: nothing may be delivered.
#
#   python3 auto_qc.py <episode dir> --stage frames [--fix]      after frames are downloaded
#   python3 auto_qc.py <episode dir> --stage video --video <mp4> --timeline <timeline.json>
#
# --fix repairs what can be repaired without a model: blue/coloured note ink -> black (blackink.py).
import sys, os, json, argparse, importlib.util, subprocess, itertools
import numpy as np
from PIL import Image, ImageFilter, ImageStat

ap = argparse.ArgumentParser()
ap.add_argument("ep"); ap.add_argument("--stage", choices=["frames", "video"], required=True)
ap.add_argument("--fix", action="store_true"); ap.add_argument("--video"); ap.add_argument("--timeline")
a = ap.parse_args()
EP = os.path.abspath(a.ep); FR = os.path.join(EP, "frames")
sys.path.insert(0, EP)
def load(name):
    p = os.path.join(EP, name + ".py")
    if not os.path.exists(p): return None
    s = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sh = load("shots"); sp = load("splits")
# Joan/stickman episodes define SHOTS (+ splits.py); old-format comic episodes (genghis, blackbeard) define S = (part, line, frac, desc)
COMIC = not hasattr(sh, "SHOTS")
SH = sh.S if COMIC else sh.SHOTS; SPL = sp.S if (sp and not COMIC) else {}
fails, warns = [], []

def frame_names():
    out = []
    for k in range(1, len(SH) + 1):
        if k in SPL and SPL[k][2]: out.append(f"f{k:03d}b")
        out.append(f"f{k:03d}")
        if k in SPL and not SPL[k][2]: out.append(f"f{k:03d}b")
    return out

# ---------------- frames ----------------
def blue_ink(im):
    """pixels of saturated blue ink surrounded by white paper = a coloured note (Joan notes are black)"""
    x = np.asarray(im).astype(np.float32); r, g, b = x[..., 0], x[..., 1], x[..., 2]
    white = (x.min(-1) > 235).astype(np.uint8) * 255
    wf = np.asarray(Image.fromarray(white).filter(ImageFilter.BoxBlur(34))).astype(np.float32) / 255
    return int(((b - r > 28) & (b - g > 8) & (wf > 0.5)).sum())

def ahash(im, n=16):
    g = np.asarray(im.convert("L").resize((n, n), Image.BILINEAR), np.float32); return (g > g.mean()).flatten()

if a.stage == "frames":
    names = frame_names(); hashes = {}
    for n in names:
        f = os.path.join(FR, n + ".png")
        if not os.path.exists(f): fails.append(f"{n}: missing"); continue
        im = Image.open(f).convert("RGB")
        if im.size != (1344, 752): warns.append(f"{n}: size {im.size}")
        L = im.convert("L"); w, h = L.size
        if ImageStat.Stat(L).stddev[0] < 8: fails.append(f"{n}: blank / empty picture -> regenerate"); continue
        if COMIC: hashes[n] = ahash(im); continue   # full-bleed comic frames: no white-paper / note-ink checks
        # a vignette/dark background darkens the corners; a drawing that merely touches one edge does not darken 3-4 corners
        corners = [ImageStat.Stat(L.crop(b)).mean[0] for b in [(0, 0, 48, 48), (w - 48, 0, w, 48), (0, h - 48, 48, h), (w - 48, h - 48, w, h)]]
        dark = sum(c < 225 for c in corners)
        if dark >= 3: fails.append(f"{n}: dark/grey background or vignette (corners {[round(c) for c in corners]}) -> regenerate on white")
        elif dark == 2: warns.append(f"{n}: two dark corners {[round(c) for c in corners]} - check the background")
        bi = blue_ink(im)
        if bi > 300:
            if a.fix:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from blackink import fix as bk
                bk(f, f); Image.open(f).convert("RGB").save(os.path.join(FR, "jpg", n + ".jpg"), quality=92); warns.append(f"{n}: blue note ink recoloured to black")
            else: fails.append(f"{n}: coloured (blue) note ink ({bi} px) -> run with --fix")
        hashes[n] = ahash(im)
    # distant repeats: two near-identical pictures that are not neighbours (user: no distant repeated frames)
    idx = {n: i for i, n in enumerate(names)}
    for x, y in itertools.combinations(hashes, 2):
        if abs(idx[x] - idx[y]) > 2 and (hashes[x] != hashes[y]).mean() < 0.06:
            fails.append(f"{x} and {y}: near-identical pictures far apart in the video")

# ---------------- video ----------------
if a.stage == "video":
    t = json.load(open(a.timeline)); cuts = t["cuts"] + [[t["total"], None]]
    whole = {}   # cut keys that are a whole narration line (may be short: 'He works.')
    for i in range(len(cuts) - 1):
        st, k = cuts[i]; d = cuts[i + 1][0] - st
        if str(k).startswith("card"): split_part = False
        elif COMIC:   # a mid-line frame (frac>0), or the frame whose line is split by the next cut
            nk = cuts[i + 1][1]
            split_part = SH[int(k) - 1][2] > 0 or (nk is not None and not str(nk).startswith("card") and SH[int(nk) - 1][2] > 0)
        else: split_part = str(k).endswith("b") or (int(str(k).rstrip("b")) in SPL and any(str(c[1]) == f"{int(str(k).rstrip('b'))}b" for c in cuts))
        if d < 0.5: fails.append(f"cut {i} ({k}): {d:.2f}s - flashes for a split second")
        elif split_part and d < 1.4: fails.append(f"cut {i} ({k}): part of a split line lasts {d:.2f}s (<1.4s) - drop that split")
    def probe(entries, f): return subprocess.run(["ffprobe", "-v", "error", "-show_entries", entries, "-of", "json", f], capture_output=True, text=True).stdout
    info = json.loads(probe("format=duration,size:stream=codec_type,width,height", a.video))
    size = int(info["format"]["size"]); dur = float(info["format"]["duration"])
    vs = [s for s in info["streams"] if s["codec_type"] == "video"]; au = [s for s in info["streams"] if s["codec_type"] == "audio"]
    if size > 50e6: fails.append(f"video {size/1e6:.1f} MB > 50 MB")
    if not vs or (vs[0]["width"], vs[0]["height"]) != (1920, 1080): fails.append("video is not 1920x1080")
    if not au: fails.append("no audio track")
    if abs(dur - t["total"]) > 1.0: fails.append(f"video {dur:.1f}s vs timeline {t['total']:.1f}s")
    # every cut shows its own frame (catches wrong order, stale segments, black frames)
    for i in range(len(cuts) - 1):
        st, k = cuts[i]; m = (st + cuts[i + 1][0]) / 2
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{m:.3f}", "-i", a.video, "-frames:v", "1", "-vf", "scale=480:270",
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
        if len(raw) != 480 * 270 * 3: fails.append(f"cut {i}: could not read frame"); continue
        v = np.frombuffer(raw, np.uint8).reshape(270, 480, 3).astype(float)
        if str(k).startswith("card"): continue   # chapter title cards are built from a frame + title text
        n = f"f{int(str(k)[:-1]):03d}b" if str(k).endswith("b") else f"f{int(k):03d}"
        im = Image.open(os.path.join(FR, n + ".png")).convert("RGB")
        if COMIC:   # full-bleed: cover + centre crop (captions add a little difference)
            sc = max(1920 / im.width, 1080 / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)))
            can = im.crop(((im.width - 1920) // 2, (im.height - 1080) // 2, (im.width - 1920) // 2 + 1920, (im.height - 1080) // 2 + 1080))
        else:
            sc = min(1920 / im.width, 1080 / im.height)
            im = im.resize((round(im.width * sc), round(im.height * sc))); can = Image.new("RGB", (1920, 1080), "white")
            can.paste(im, ((1920 - im.width) // 2, (1080 - im.height) // 2))
        if COMIC:   # camera moves (make_video MOTION): mid-shot zoom is 1.0-1.06 around the centre -> best of a few zooms
            diff = min(np.abs(v - np.asarray(can.crop((int(960 - 960 / z), int(540 - 540 / z), int(960 + 960 / z), int(540 + 540 / z))).resize((480, 270))).astype(float)).mean()
                       for z in (1.0, 1.02, 1.03, 1.045, 1.06))
        else:
            diff = np.abs(v - np.asarray(can.resize((480, 270))).astype(float)).mean()
        capd = load("captions"); has_cap = bool(capd) and str(k).isdigit() and int(k) in capd.CAP
        if diff > (22 if (COMIC and has_cap) else 18 if COMIC else 12):   # a burned-in caption adds ~2-4
            fails.append(f"cut {i} ({k}) at {m:.1f}s does not match {n}.png (diff {diff:.1f})")

for w in warns: print("WARN", w)
for f in fails: print("FAIL", f)
print(f"{'PASS' if not fails else 'FAIL'}: {len(fails)} fails, {len(warns)} warnings")
sys.exit(1 if fails else 0)
