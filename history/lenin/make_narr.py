# Builds narration + timeline for the applique renderer (same timing as Jobs/Cleopatra).
# Run from scratchpad/tts:  venv/bin/python <this> <work dir>
import glob, os, sys, subprocess, json, numpy as np, soundfile as sf
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from shots import SHOTS
SR = 24000; WORK = sys.argv[1]; os.makedirs(WORK, exist_ok=True)
GAP_LINE, GAP_PART, TAIL, SPEED = 0.22, 0.5, 1.5, 1.12   # user 21.12: faster pace
PICK = {}
if os.path.exists(f"{D}/vo/picks.txt"):
    for l in open(f"{D}/vo/picks.txt"):
        if l.strip(): p, i, s = l.split(); PICK[(int(p[1:]), int(i))] = s
CUE = {(p, l): k for k, (p, l, *_) in enumerate(SHOTS, 1)}
audio, t, cuts = [], 0.0, []
for p in sorted({p for p, *_ in SHOTS}):
    n = len([l for l in open(f"{D}/vo/p{p}.txt") if l.strip()])
    for i in range(n):
        f = f"health_out/le_p{p}/l{i:02d}_s{PICK.get((p, i), '0')}.wav"
        if (p, i) in CUE: cuts.append((t, CUE[(p, i)]))
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        audio.append(w); t += len(w) / SR
        g = GAP_LINE if i < n - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
sf.write(f"{WORK}/narr_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narr_raw.wav", "-af", f"atempo={SPEED},aresample=48000", f"{WORK}/narr.wav"], check=True)
json.dump({"total": t / SPEED, "cuts": [(a / SPEED, k) for a, k in cuts]}, open(f"{WORK}/timeline.json", "w"))
print(len(cuts), "cuts", round(t / SPEED, 1), "s")
