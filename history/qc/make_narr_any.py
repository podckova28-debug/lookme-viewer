# Narration + timeline for any applique episode (same timing as Lenin/Bruce make_narr.py).
# Run from scratchpad/tts:  venv/bin/python make_narr_any.py <episode dir> <audio prefix, e.g. cl> <speed> <work dir> [--dry]
import os, sys, subprocess, json, numpy as np, soundfile as sf
D, PRE, SPEED, WORK = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]; DRY = "--dry" in sys.argv
sys.path.insert(0, D); from shots import SHOTS
SR = 24000; GAP_LINE, GAP_PART, TAIL = 0.22, 0.5, 1.5
PICK = {}
if os.path.exists(f"{D}/vo/picks.txt"):
    for l in open(f"{D}/vo/picks.txt"):
        if l.strip(): p, i, s = l.split(); PICK[(int(p[1:]), int(i))] = s
CUE = {(p, l): k for k, (p, l, *_) in enumerate(SHOTS, 1)}
audio, t, cuts = [], 0.0, []
for p in sorted({p for p, *_ in SHOTS}):
    n = len([l for l in open(f"{D}/vo/p{p}.txt") if l.strip()])
    for i in range(n):
        f = f"health_out/{PRE}_p{p}/l{i:02d}_s{PICK.get((p, i), '0')}.wav"
        if (p, i) in CUE: cuts.append((t, CUE[(p, i)]))
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        audio.append(w); t += len(w) / SR
        g = GAP_LINE if i < n - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
print(len(cuts), "cuts", round(t / SPEED, 2), "s")
if DRY: sys.exit()
os.makedirs(WORK, exist_ok=True)
sf.write(f"{WORK}/narr_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narr_raw.wav", "-af", f"atempo={SPEED},aresample=48000", f"{WORK}/narr.wav"], check=True)
json.dump({"total": t / SPEED, "cuts": [(a / SPEED, k) for a, k in cuts]}, open(f"{WORK}/timeline.json", "w"))
