# Blackbeard episode edit (copied from genghis): narration lines -> timeline, storyboard frames cut at (part, line, frac),
# chapter cards before c01..c11, sound effects on key shots. Static frames, hard cuts, no zoom.
# Run from scratchpad/tts/cb (narration wavs in health_out/rasp_cNN/lNN_s0.wav).
# Output: work dir with narration_sfx.wav + video_silent.mp4; then mix_music.py adds the music bed.
import os, sys, glob, json, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageFilter
H = "/home/user/lookme-viewer/history"
sys.path.insert(0, H); sys.path.insert(0, H + "/blackbeard")
from shots import S
import chapter_card
from chapter_card import card, draw_text, _cover, best_spot
from captions import CAP
from captions import POS
if os.environ.get('FONT'): chapter_card.FONT = H + '/fonts/' + os.environ['FONT']

SR = 24000
FR = H + "/blackbeard/frames"
WORK = os.environ.get("WORK", "health_out/bb_video")
os.makedirs(WORK + "/img", exist_ok=True)
SPEED = float(os.environ.get("SPEED", "1.1"))
GAP_LINE, GAP_PART, CARD = 0.22, 0.4, 1.7      # seconds (CARD = title card hold, narration silent)
PARTS = [f"c{i:02d}" for i in range(10)]
TITLES = {"c01": "The Name", "c02": "The Letter", "c03": "The Republic", "c04": "The Gentleman", "c05": "The Fuses",
          "c06": "The Medicine Chest", "c07": "The Sandbar", "c08": "The Pardon", "c09": "The Sloop"}
SFX = {}
SFX = {} if os.environ.get("NOSFX", "1") == "1" else SFX   # sound effects off by default (user: they sound odd)
CARD_WHOOSH = os.environ.get("NOSFX", "1") != "1"
TAIL = 2.5   # seconds of hold after the last line

def load_sfx(name, peak):
    raw = subprocess.run(["ffmpeg", "-v", "quiet", "-i", (f"{H}/sfx/{name}.mp3" if os.path.exists(f"{H}/sfx/{name}.mp3") else f"{H}/../mythology/sfx/{name}.mp3"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy(); return a / (np.abs(a).max() + 1e-9) * peak

# 1) narration + line start times; cards occupy silent slots before each chapter
audio, t, lines, cards = [], 0.0, {}, []
for p in PARTS:
    if p in TITLES:
        cards.append((t, p)); audio.append(np.zeros(int(CARD * SR), np.float32)); t += CARD
    fs = sorted(glob.glob(f"health_out/bb_{p}/l*_s0.wav"))
    n_txt = len([l for l in open(f"{H}/blackbeard/vo/{p}.txt") if l.strip()])
    assert len(fs) == n_txt, (p, len(fs), n_txt)
    for i, f in enumerate(fs):
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        lines[(p, i)] = (t, len(w) / SR)
        audio.append(w); t += len(w) / SR
        g = GAP_LINE if i < len(fs) - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
narr = np.concatenate(audio); narr *= 0.7 / np.abs(narr).max()
total = len(narr) / SR

# 2) shot cut times
cuts = []
for k, (p, l, frac, desc) in enumerate(S, 1):
    s0, d = lines[(p, l)]
    cuts.append((s0 + frac * d, f"{FR}/f{k:03d}.png", k))
CAP_Y = float(os.environ.get("CAP_Y", "0.13"))
for (tc, p) in cards:
    first = next(k for k, s in enumerate(S, 1) if s[0] == p)
    out = f"{WORK}/img/card_{p}.jpg"; card(f"{FR}/f{first:03d}.png", TITLES[p], out)
    cuts.append((tc, out, f"card_{p}"))
cuts.sort(key=lambda c: c[0])
assert cuts[0][0] < 0.01
# no flashes: drop a mid-line (frac>0) frame if it would leave either neighbouring shot shorter than MIN_PART (pre-speed seconds)
MIN_PART = 1.5 * SPEED
FRAC = {k: s[2] for k, s in enumerate(S, 1)}
changed = True
while changed:
    changed = False
    for k in range(1, len(cuts)):
        tag = cuts[k][2]
        if isinstance(tag, int) and FRAC[tag] > 0:
            nxt = cuts[k + 1][0] if k + 1 < len(cuts) else total
            if cuts[k][0] - cuts[k - 1][0] < MIN_PART or nxt - cuts[k][0] < MIN_PART:
                print("skip split frame", tag, flush=True); del cuts[k]; changed = True; break
short = [(c[2], round(cuts[k + 1][0] - c[0], 2)) for k, c in enumerate(cuts[:-1]) if cuts[k + 1][0] - c[0] < MIN_PART]
print("short shots (line-start, kept):", short, flush=True)

# 3) sound effects under the narration (+ whoosh on every chapter card)
fx = np.zeros_like(narr)
def put(name, at, peak):
    a = load_sfx(name, peak); i = int(at * SR); j = min(len(fx), i + len(a)); fx[i:j] += a[:j - i]
for c in cuts:
    if isinstance(c[2], int) and c[2] in SFX:
        nm, off, pk = SFX[c[2]]; put(nm, c[0] + off, pk)
    elif isinstance(c[2], str) and CARD_WHOOSH:
        put("whoosh", max(0, c[0] - 0.15), .2)
mix = narr + fx
sf.write(f"{WORK}/narration_raw.wav", mix, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narration_raw.wav", "-af", f"atempo={SPEED}", f"{WORK}/narration_sfx.wav"], check=True)
total /= SPEED
cuts = [(a / SPEED, b, c) for a, b, c in cuts]

# 4) frames -> 1920x1080 jpgs (cover + centre crop), concat-demuxer list with durations
def prep(src, tag=None):
    if src.startswith(WORK): return src
    out = f"{WORK}/img/{os.path.basename(src).rsplit('.', 1)[0]}.jpg"
    if not os.path.exists(out):
        im = _cover(src, 1920, 1080)
        if isinstance(tag, int) and tag in CAP:
            cx, cy, sz = POS.get(tag) or best_spot(im, CAP[tag])
            draw_text(im, CAP[tag], sz, cy, maxw=.9, cx=cx)
        im.convert("RGB").save(out, quality=93)
    return out
FPS = 30
with open(f"{WORK}/list.txt", "w") as fh:
    acc = 0
    for k, (st, src, tag) in enumerate(cuts):
        end = cuts[k + 1][0] if k + 1 < len(cuts) else total
        nf = round(end * FPS) - acc; acc += nf
        fh.write(f"file '{os.path.abspath(prep(src, tag))}'\nduration {nf / FPS:.6f}\n")
    fh.write(f"file '{os.path.abspath(prep(cuts[-1][1], cuts[-1][2]))}'\n")
json.dump({"total": total, "cuts": [(round(a, 2), str(c)) for a, b, c in cuts]}, open(f"{WORK}/timeline.json", "w"), indent=0)
if os.environ.get("MOTION", "1") != "1":
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/list.txt",
                    "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-tune", "stillimage",
                    "-t", f"{total:.3f}", f"{WORK}/video_silent.mp4"], check=True)
else:
    # slow camera move on every picture (user: "just a slideshow"): push-in, pull-out, pan left/right, ~6% over the shot.
    # The caption is kept still on top: it is the difference between the frame with and without the caption.
    W_, H_ = 1920, 1080
    def clean(src):
        if src.startswith(WORK): return None
        return _cover(src, W_, H_).convert("RGB")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W_}x{H_}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", f"{WORK}/video_silent.mp4"], stdin=subprocess.PIPE)
    acc = 0; MOVES = ["in", "right", "out", "left"]; mv = 0
    for k, (st, src, tag) in enumerate(cuts):
        end = cuts[k + 1][0] if k + 1 < len(cuts) else total
        nf = round(end * FPS) - acc; acc += nf
        withcap = Image.open(prep(src, tag)).convert("RGB")
        base = clean(src)
        if base is None:                     # chapter card: still
            buf = np.asarray(withcap).tobytes()
            for _ in range(nf): enc.stdin.write(buf)
            continue
        cap = None
        if isinstance(tag, int) and tag in CAP:
            # compare with the clean frame put through the same JPEG step, so only the caption differs (not JPEG noise)
            import io
            bj = io.BytesIO(); base.save(bj, "JPEG", quality=93); bj.seek(0); basej = Image.open(bj).convert("RGB")
            d = np.abs(np.asarray(withcap, np.int16) - np.asarray(basej, np.int16)).max(-1) > 40
            ys, xs = np.nonzero(d)
            if len(ys):   # keep only the caption's own box (largest dense area), drop stray pixels elsewhere
                y0, y1 = np.percentile(ys, 1), np.percentile(ys, 99); x0, x1 = np.percentile(xs, 1), np.percentile(xs, 99)
                box = np.zeros_like(d); box[int(y0) - 12:int(y1) + 12, int(x0) - 12:int(x1) + 12] = True; d = d & box
            if d.any():
                m = Image.fromarray((d * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5))
                cap = (withcap, m)
        kind = MOVES[mv % 4]; mv += 1
        amt = 0.06 if nf > 2 * FPS else 0.035
        for f in range(nf):
            p = f / max(1, nf - 1); p = p * p * (3 - 2 * p)          # ease in/out
            if kind == "in": z, dx = 1 + amt * p, 0
            elif kind == "out": z, dx = 1 + amt * (1 - p), 0
            else: z, dx = 1 + amt, (amt * 0.4) * (2 * p - 1) * (1 if kind == "right" else -1)
            cw, ch = W_ / z, H_ / z
            x0 = (W_ - cw) / 2 + dx * W_; y0 = (H_ - ch) / 2
            fr = base.transform((W_, H_), Image.AFFINE, (cw / W_, 0, x0, 0, ch / H_, y0), resample=Image.BILINEAR)
            if cap: fr.paste(cap[0], (0, 0), cap[1])
            enc.stdin.write(fr.tobytes())
    enc.stdin.close(); enc.wait()
lens = [cuts[k + 1][0] - cuts[k][0] for k in range(len(cuts) - 1)]
print(f"DONE total {total:.1f}s, {len(cuts)} cuts, avg {np.mean(lens):.2f}s, max {max(lens):.2f}s", flush=True)
