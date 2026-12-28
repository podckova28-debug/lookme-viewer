# Chocolate edit (new style, adapted from vodka_motion.py). Extra: the BITTER -> SWEET dial is one drawn frame (DIAL_FRAME)
# with a needle drawn in code that swings to a new value each time the gag returns.
# Effects in code (free): handwritten notes and arrows are "written" on screen (textmask.py), pop-in with overshoot,
# slow push-in / pull-out, whip-pan at chapter starts. AI image-to-video clips (Grok Lite) for selected frames.
# Content always sits inside 92% of the canvas, so nothing is cropped.
# Run from the scratchpad (needs choc_video/timeline.json + narration.wav from choc_timeline.py, clips in cmotion/cNN.mp4):
#   python3 choc_motion.py  -> choc_video/choc_motion.mp4   (then mix_music.py as usual)
import json, os, subprocess, math, sys, glob
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, "/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate"); sys.path.insert(1, "/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/vodka")
from shots import SHOTS, REUSE
from textmask import find_notes_ocr
OCRF = '/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/frames/ocr.json'
OCR = {int(k): v for k, v in json.load(open(OCRF)).items()} if os.path.exists(OCRF) else {}

W, H, FPS = 1920, 1080, 30
FR = "/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/frames"
CLIPDIR = "cmotion"
CLIPS = {int(os.path.basename(p)[1:-4]): p for p in glob.glob(f"{CLIPDIR}/c*.mp4")}
T = json.load(open("choc_video/timeline.json"))
tl, total, parts = T["timeline"], T["total"], T["parts"]
END = float(os.environ.get("END", total))
segs = [(a, (tl[i + 1][0] if i + 1 < len(tl) else total), f) for i, (a, f) in enumerate(tl)]
segs = [(a, min(b, END), f) for a, b, f in segs if a < END]
PART_START = {min(range(len(tl)), key=lambda i: abs(tl[i][0] - p)) for p in parts[1:]}
DIAL_PIVOT = json.load(open('/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/dial_pivot.json')) if os.path.exists('/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/dial_pivot.json') else (672, 660, 430)
WHIP_N = 6          # frames
POP_T = 0.35

def has_text(k):
    p, l, d, n = SHOTS[REUSE.get(k, k) - 1]
    return bool(n and n.strip())

# frames where the note mask also caught eyes/hats, scoreboards or printed text on objects (QA 15.12): no writing effect
NO_WRITE = set(json.load(open('/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/no_write.json'))) if os.path.exists('/tmp/claude-0/s/070192011636/scratchpad/fd/drinks/chocolate/no_write.json') else set()

DIAL_FRAME = 17
DIALS = {k: v for k, v in [(17, 0.03)] + [(k, val) for k, val in getattr(__import__("shots"), "DIAL_VALUES", {}).items()]}

SEG_DUR = {}
def effect(i, f):
    if f in DIALS: return "dial"
    if f in CLIPS: return "clip"
    if SEG_DUR.get(i, 9) < 1.1: return "pop"     # too short to watch a note being written: show it at once
    if f in CLIPS: return "clip"
    if f in NO_WRITE: return "pop"
    return "write" if has_text(f) else ("pop" if i % 2 else "push")

WRITE_START, WRITE_T = 0.12, 0.7     # handwritten notes and arrows are "written" left to right

def base_size(img):
    r = min(W * 0.92 / img.width, H * 0.92 / img.height); return int(img.width * r), int(img.height * r)

def nd_dilate(m):
    from scipy import ndimage as nd
    return nd.binary_dilation(m, iterations=4)

def canvas(img):
    c = Image.new("RGB", (W, H), "white")
    im = img.resize(base_size(img), Image.LANCZOS)   # (thumbnail() never enlarges: frames are 1344 px wide)
    c.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return c

def ease_back(t):
    s = 1.70158; t -= 1; return t * t * ((s + 1) * t + s) + 1

def ease_io(t): return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, t)))

def zoom(im, z):
    if abs(z - 1) < 1e-4: return im
    sw, sh = int(W * z), int(H * z)
    r = im.resize((sw, sh), Image.BICUBIC)
    if z >= 1:
        x0, y0 = (sw - W) // 2, (sh - H) // 2; return r.crop((x0, y0, x0 + W, y0 + H))
    c = Image.new("RGB", (W, H), "white"); c.paste(r, ((W - sw) // 2, (H - sh) // 2)); return c

def clip_frames(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                          f"scale={int(W*0.92)}:{int(H*0.92)}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:white,fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = [Image.frombytes("RGB", (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw), W * H * 3)]
    return [fr[min(i, len(fr) - 1)] for i in range(n)]   # play once, hold last frame

def still_frames(i, f0, n, kind):
    f = REUSE.get(f0, f0)                      # finale callbacks show an earlier frame
    base = canvas(Image.open(f"{FR}/f{f:02d}.png").convert("RGB"))
    direction = 1 if i % 2 == 0 else -1
    if kind == "write":
        A = np.asarray(base).copy()
        src = Image.open(f"{FR}/f{f:02d}.png").convert("RGB")
        tw, th = base_size(src); ox, oy = (W - tw) // 2, (H - th) // 2; sx = tw / src.width
        notes = []
        for m, (x0, y0, x1, y1) in find_notes_ocr(src, OCR.get(f, []), SHOTS[f - 1][3]):
            mm = np.zeros((H, W), bool)
            mm[oy:oy + th, ox:ox + tw] = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((tw, th), Image.NEAREST)) > 127
            mm = nd_dilate(mm)
            notes.append((mm, (ox + int(x0 * sx) - 3, oy + int(y0 * sx) - 3, ox + int(x1 * sx) + 3, oy + int(y1 * sx) + 3)))
        notes.sort(key=lambda b: (b[1][0], b[1][1]))
        if not notes: kind = "pop"
        else:
            blank = A.copy()
            for m, (x0, y0, x1, y1) in notes:
                sl = A[y0:y1, x0:x1]; mm = m[y0:y1, x0:x1]
                paper = np.median(sl[~mm], axis=0) if (~mm).any() else np.array([255, 255, 255])
                blank[m] = paper.astype(np.uint8)
            lens = [b[2] - b[0] for _, b in notes]; tot = float(sum(lens))
    for j in range(n):
        t = j / FPS
        z = 1 + 0.035 * (j / max(1, n) if direction > 0 else 1 - j / max(1, n))
        if kind == "pop": z *= 0.82 + 0.18 * ease_back(min(1, t / POP_T))
        ws, wt = min(WRITE_START, 0.06 * n / FPS), min(WRITE_T, 0.35 * n / FPS)   # finished by ~40% of the shot
        if kind == "write" and t < ws + wt:
            q = max(0.0, (t - ws) / wt) * tot      # pen distance travelled
            fr = blank.copy()
            for (m, (x0, y0, x1, y1)), L in zip(notes, lens):
                if q <= 0: break
                cx = x0 + int(min(q, L)); q -= L
                sub = m[y0:y1, x0:cx]
                fr[y0:y1, x0:cx][sub] = A[y0:y1, x0:cx][sub]
            im = Image.fromarray(fr)
        else:
            im = base
        yield zoom(im, z)

_last_dial = [0.0]
def dial_frames(i, f, n):
    """The same drawn dial every time; the needle swings from the last value to the new one with an overshoot."""
    from PIL import ImageDraw
    src = Image.open(f"{FR}/f{DIAL_FRAME:02d}.png").convert("RGB")
    tw, th = base_size(src); ox, oy = (W - tw) // 2, (H - th) // 2; s = tw / src.width
    px, py, L = ox + DIAL_PIVOT[0] * s, oy + DIAL_PIVOT[1] * s, DIAL_PIVOT[2] * s
    base = canvas(src); a0, a1 = _last_dial[0], DIALS[f]; _last_dial[0] = a1
    for j in range(n):
        t = j / FPS
        u = 0 if t < 0.3 else min(1.0, (t - 0.3) / 0.9)
        v = a0 + (a1 - a0) * ease_back(u) if u < 1 else a1
        ang = math.radians(162 - 144 * max(-0.03, min(1.03, v)))   # 0 -> left end of the scale (BITTER), 1 -> right end (SWEET), above the words
        im = base.copy(); d = ImageDraw.Draw(im)
        tx, ty = px + L * math.cos(ang), py - L * math.sin(ang)
        bx, by = px - 0.12 * L * math.cos(ang), py + 0.12 * L * math.sin(ang)
        d.line([(bx + 3, by + 4), (tx + 3, ty + 4)], fill=(205, 195, 180), width=int(18 * s))   # soft shadow
        d.line([(bx, by), (tx, ty)], fill=(120, 30, 25), width=int(15 * s))
        d.polygon([(tx, ty), (tx - 40 * s * math.cos(ang - 0.3), ty + 40 * s * math.sin(ang - 0.35)),
                   (tx - 40 * s * math.cos(ang + 0.3), ty + 40 * s * math.sin(ang + 0.35))], fill=(120, 30, 25))
        r = 20 * s; d.ellipse([px - r, py - r, px + r, py + r], fill=(176, 132, 52), outline=(90, 60, 20), width=3)
        yield zoom(im, 1 + 0.02 * j / max(1, n))

def whip(a, b, n):
    res = []
    for j in range(n):
        t = (j + 1) / (n + 1); off = int(W * ease_io(t))
        c = Image.new("RGB", (W, H), "white"); c.paste(a, (-off, 0)); c.paste(b, (W - off, 0))
        res.append(c.filter(ImageFilter.GaussianBlur(radius=10 * math.sin(math.pi * t))))
    return res

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", "choc_video/narration.wav", "-t", f"{END:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", os.environ.get("OUTMP4", "choc_video/choc_motion.mp4")], stdin=subprocess.PIPE)
held, written = [], 0                      # held = tail of previous shot (kept for a whip)
cum = 0.0
SEG_DUR.update({i: b - a for i, (a, b, f) in enumerate(segs)})
for i, (a, b, f) in enumerate(segs):
    cum_target = round(b * FPS); n = max(1, cum_target - round(a * FPS))
    kind = effect(i, f)
    gen = (iter(clip_frames(CLIPS[f], n)) if kind == "clip" else dial_frames(i, f, n) if kind == "dial"
           else still_frames(i, f, n, kind))
    first = [next(gen) for _ in range(min(WHIP_N + 1, n))]
    if i in PART_START and held and len(held) >= WHIP_N and n > 2 * WHIP_N:
        w = whip(held[-WHIP_N - 1] if len(held) > WHIP_N else held[0], first[WHIP_N], WHIP_N)
        held[-WHIP_N:] = w
    for im in held: p.stdin.write(im.tobytes())
    held = []
    buf = first + list(gen)
    for im in buf[:-WHIP_N - 1]: p.stdin.write(im.tobytes())
    held = buf[-WHIP_N - 1:] if len(buf) > WHIP_N + 1 else buf
    if len(buf) <= WHIP_N + 1: held = buf
    print("shot", i, f, kind, n, flush=True)
for im in held: p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("MOTION DONE")
