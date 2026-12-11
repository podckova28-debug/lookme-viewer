# G4: whisper-QA of every narration line. Usage (from scratchpad/tts, whisper venv): python whisper_qa.py [seed]
import os, re, sys, glob, difflib, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
VO = os.path.dirname(os.path.abspath(__file__)); seed = sys.argv[1] if len(sys.argv) > 1 else "0"
m = WhisperModel("small", device="cpu", compute_type="int8")
norm = lambda s: re.sub(r"[^a-z ]", " ", s.lower().replace("-", " ")).split()
bad = []
for p in range(9):
    L = [l.strip() for l in open(f"{VO}/p{p}.txt") if l.strip()]
    for i, t in enumerate(L):
        f = f"health_out/n2_p{p}/l{i:02d}_s{seed}.wav"
        if not os.path.exists(f): bad.append((p, i, "missing", 0, "")); continue
        w, sr = sf.read(f, dtype="float32"); dur = len(w) / sr
        segs, _ = m.transcribe(f, language="en", beam_size=1)
        h = " ".join(s.text for s in segs)
        a, b = norm(t), norm(h); r = difflib.SequenceMatcher(None, a, b).ratio(); wps = len(a) / max(dur, .1)
        flag = r < 0.8 or wps < 1.5 or wps > 4.3 or len(b) > len(a) + 2
        print(f"p{p} {i:02d} r={r:.2f} wps={wps:.1f} {'BAD' if flag else 'ok '} | {h.strip()}", flush=True)
        if flag: bad.append((p, i, round(r, 2), round(wps, 1), h.strip()))
print("FLAGGED", len(bad)); [print(*x) for x in bad]
