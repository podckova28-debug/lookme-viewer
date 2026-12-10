# Why It Sucks to Be Cyclops — montage. White canvas, several stills per narration line (equal split of the line),
# quick white flash between stills, illustrated reason cards (cards/cardN.png, drawn in Higgsfield, with SUCK-O-METER) between blocks.
# Run from superheroes/cyclops. Output: build/video_silent.mp4, build/narr.wav (voice + card whooshes), build/timeline.json
import os, subprocess, json, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
import shots
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D)
SR, FPS, W, H = 24000, 30, 1920, 1080
WORK = "build"; os.makedirs(WORK + "/seg", exist_ok=True)
SPEED = float(os.environ.get("SPEED", "1.15"))
ZOOM = float(os.environ.get("ZOOM", "0.025"))      # very slight push so stills breathe; drawings keep their margins
GAP, CARD, TAIL = 0.16, 2.3, 1.8                  # seconds, before speed-up for GAP; CARD/TAIL are final seconds
CARDS = {5: ("#1", "HE'S THE DEMO VERSION", 3), 13: ("#2", "THERE'S NO OFF BUTTON", 4), 23: ("#3", "HE SEES THE WORLD THROUGH A MAIL SLOT", 5),
         30: ("#4", "DATING HIM IS A CRIME SCENE", 6), 36: ("#5", "THE OTHER GUY", 8), 44: ("#6", "HIS LOVE LIFE IS A SOAP OPERA", 9),
         52: ("#7", "EVEN HOLLYWOOD PICKED LOGAN", 10)}
PUNCH = {3, 10, 12, 17, 18, 19, 20, 21, 32, 35, 39, 42, 43, 47, 50, 51, 54, 59}   # a beat of air after punchlines

def still_path(p):
    if p.startswith("REUSE:"): return p[6:]
    if p.startswith("REUSE_SHOT:"):
        _, l, k = p.split(":"); return f"frames/f{[i for i, s in enumerate(shots.SHOTS) if s[0] == int(l)][int(k)]:03d}.png"
    return None

# ---- audio + timeline: list of events ("img", path) with start times in final seconds
lines = open("vo/lines.txt").read().splitlines(); assert len(lines) == 60
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "../../history/sfx/whoosh.mp3", "-ac", "1", "-ar", str(SR), f"{WORK}/whoosh.wav"], check=True)
whoosh, _ = sf.read(f"{WORK}/whoosh.wav", dtype="float32"); whoosh *= 0.45
audio, ev, t = [], [], 0.0                       # t in raw (pre-speed) seconds
def add(x):
    global t; audio.append(x.astype(np.float32)); t += len(x) / SR
for ln in range(1, 61):
    if ln in CARDS:
        ev.append((t, "img", f"cards/card{CARDS[ln][0][1:]}.png")); n = int(CARD * SPEED * SR); a = np.zeros(n, np.float32)
        a[:min(n, len(whoosh))] += whoosh[:n]; add(a)
    w, sr = sf.read(f"vo/michael/l{ln-1:03d}.wav", dtype="float32"); assert sr == SR
    frames = [(k, p) for k, (l, kk, p, r) in enumerate(shots.SHOTS) if l == ln and k not in shots.SKIP]
    seg = len(w) / SR + GAP + (0.3 if ln in PUNCH else 0)
    for j, (k, p) in enumerate(frames):
        ev.append((t + seg * j / len(frames), "img", still_path(p) or f"frames/f{k:03d}.png"))
    add(w); add(np.zeros(int((seg - len(w) / SR) * SR)))
add(np.zeros(int(TAIL * SPEED * SR)))
sf.write(f"{WORK}/narr_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narr_raw.wav", "-af", f"atempo={SPEED},aresample=48000", f"{WORK}/narr.wav"], check=True)
total = t / SPEED; ev = [(a / SPEED, kind, x) for a, kind, x in ev]
json.dump({"total": total, "events": ev}, open(f"{WORK}/timeline.json", "w"), indent=0)

# ---- rendering
def ff_writer(out):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)

def load_still(path):
    im = Image.open(path).convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
    sc = min(2 * W / im.width, 2 * H / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    src = Image.new("RGB", (2 * W, 2 * H), "white"); src.paste(im, ((2 * W - im.width) // 2, (2 * H - im.height) // 2)); return src

if os.environ.get('DRY'):
    print('total', round(total, 1), 'events', len(ev)); raise SystemExit
acc, segs = 0, []
ONLY = {int(s) for s in os.environ.get("ONLY", "").split(",") if s}
for i, (st, kind, x) in enumerate(ev):
    en = ev[i + 1][0] if i + 1 < len(ev) else total
    n = round(en * FPS) - acc; acc += n
    out = f"{WORK}/seg/s{i:03d}.mp4"; segs.append(out)
    if ONLY and i not in ONLY and os.path.exists(out): continue   # ONLY=4,17 re-renders just those segments
    pr = ff_writer(out); fl = 3
    src = load_still(x)
    for f in range(n):
        u = f / max(1, n - 1); z = 1 + ZOOM * u if i % 2 == 0 else 1 + ZOOM * (1 - u)
        cw, ch = 2 * W / z, 2 * H / z; x0, y0 = (2 * W - cw) / 2, (2 * H - ch) / 2
        fr = src.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        if f < fl: fr = Image.blend(Image.new("RGB", (W, H), "white"), fr, (f + 1) / (fl + 1))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait(); assert pr.returncode == 0
    print("seg", i, kind, os.path.basename(x), round(n / FPS, 2), flush=True)
with open(f"{WORK}/seg/list.txt", "w") as fh:
    fh.writelines(f"file '{os.path.basename(s)}'\n" for s in segs)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/seg/list.txt", "-c", "copy", f"{WORK}/video_silent.mp4"], check=True)
print(f"DONE {total:.1f}s {len(ev)} events", flush=True)
