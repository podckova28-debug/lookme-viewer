# Vodka v2 edit: same narration and frames as vodka_video.py, plus motion.
# Effects in code (free): handwritten notes and arrows are "written" on screen (textmask.py), pop-in with overshoot,
# slow push-in / pull-out, whip-pan at chapter starts. AI image-to-video clips (Grok Lite) for selected frames.
# Content always sits inside 92% of the canvas, so nothing is cropped.
# Run from the scratchpad (needs vod_video/timeline.json + narration.wav from vodka_video.py, clips in vmotion/cNN.mp4):
#   python3 vodka_motion.py  -> vod_video/vod_motion.mp4   (then mix_music.py as usual)
import json, os, subprocess, math, sys, glob
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, "/home/user/lookme-viewer/drinks/vodka")
from shots import SHOTS
from textmask import find_notes_ocr
OCR = {int(k): v for k, v in json.load(open('/home/user/lookme-viewer/drinks/vodka/frames/ocr.json')).items()}

W, H, FPS = 1920, 1080, 30
FR = "/home/user/lookme-viewer/drinks/vodka/frames"
CLIPDIR = "vmotion"
CLIPS = {int(os.path.basename(p)[1:-4]): p for p in glob.glob(f"{CLIPDIR}/c*.mp4")}
T = json.load(open("vod_video/timeline.json"))
tl, total, parts = T["timeline"], T["total"], T["parts"]
END = float(os.environ.get("END", total))
segs = [(a, (tl[i + 1][0] if i + 1 < len(tl) else total), f) for i, (a, f) in enumerate(tl)]
segs = [(a, min(b, END), f) for a, b, f in segs if a < END]
PART_START = {min(range(len(tl)), key=lambda i: abs(tl[i][0] - p)) for p in parts[1:]}
WHIP_N = 6          # frames
POP_T = 0.35

def has_text(k):
    p, l, d, n = SHOTS[k - 1]
    return bool(n and n.strip())

# frames where the note mask also caught eyes/hats, scoreboards or printed text on objects (QA 15.12): no writing effect
NO_WRITE = {7, 13, 38, 40, 44, 55, 57, 69, 77, 97, 100, 101, 103, 110, 111, 114, 116, 120, 122, 123, 128, 134, 135, 139, 159, 160, 165}

def effect(i, f):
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

def still_frames(i, f, n, kind):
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
        if kind == "write" and t < WRITE_START + WRITE_T:
            q = max(0.0, (t - WRITE_START) / WRITE_T) * tot      # pen distance travelled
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

def whip(a, b, n):
    res = []
    for j in range(n):
        t = (j + 1) / (n + 1); off = int(W * ease_io(t))
        c = Image.new("RGB", (W, H), "white"); c.paste(a, (-off, 0)); c.paste(b, (W - off, 0))
        res.append(c.filter(ImageFilter.GaussianBlur(radius=10 * math.sin(math.pi * t))))
    return res

p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", "vod_video/narration.wav", "-t", f"{END:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                      "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "vod_video/vod_motion.mp4"], stdin=subprocess.PIPE)
held, written = [], 0                      # held = tail of previous shot (kept for a whip)
cum = 0.0
for i, (a, b, f) in enumerate(segs):
    cum_target = round(b * FPS); n = max(1, cum_target - round(a * FPS))
    kind = effect(i, f)
    gen = iter(clip_frames(CLIPS[f], n)) if kind == "clip" else still_frames(i, f, n, kind)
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
