# Narration + timeline for "The Entire History of Chocolate". Run from the scratchpad dir that holds choc/p0..p8 (Chatterbox output).
# Fast cuts: a line with several frames splits its time evenly between them.
# Same pipeline as rum_video.py, plus a slow push-in / pull-out on every still (motion = retention).
import glob, os, sys, subprocess, json, numpy as np, soundfile as sf
sys.path.insert(0, "/home/user/lookme-viewer/drinks/chocolate")
from shots import SHOTS

SR = 24000
OUT = "/home/user/lookme-viewer/drinks/chocolate"
FR = OUT + "/frames"
WORK = "choc_video"
os.makedirs(WORK, exist_ok=True)
GAP_SENT = 0.22
GAP_PART = 0.5
SPEED = float(os.environ.get("SPEED", "1.0"))
ZOOM = 0.06  # content at 92% of the canvas; max zoom shows 94%, so nothing is cropped

CUES = {p: {} for p in range(9)}
for k, (p, l, d, n) in enumerate(SHOTS, 1):
    CUES[p].setdefault(l, []).append(k)

# 1) narration + timeline (take s0 unless a pick file names another seed)
PICK = {}
if os.path.exists(f"{OUT}/picks.txt"):
    for line in open(f"{OUT}/picks.txt"):
        if line.strip() and not line.startswith("#"):
            p, l, s = line.split(); PICK[(int(p), int(l))] = int(s)
audio, t, timeline, parts = [], 0.0, [], []
for p in range(int(os.environ.get("NPARTS", "9"))):   # NPARTS=1 -> only the intro (for a preview)
    fs = sorted(f for f in glob.glob(f"choc/p{p}/l*.wav") if "_s" not in f)
    parts.append(t)
    for i, f in enumerate(fs):
        s = PICK.get((p, i), 0)
        if s: f = f.replace(".wav", f"_s{s}.wav")
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        ks = CUES[p][i]
        for j, k in enumerate(ks):
            timeline.append((t + j * (len(w) / SR) / len(ks), k))
        audio.append(w); t += len(w) / SR
        g = GAP_SENT if i < len(fs) - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
sf.write(f"{WORK}/narration_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narration_raw.wav", "-af", f"atempo={SPEED}", f"{WORK}/narration.wav"], check=True)
total = t / SPEED
timeline = [(a / SPEED, b) for a, b in timeline]
json.dump({"total": total, "timeline": timeline, "parts": [x / SPEED for x in parts]}, open(f"{WORK}/timeline.json", "w"), indent=1)
print("narration", round(total, 1), "s,", len(timeline), "shots", flush=True)

