import json, sys, re, librosa, difflib
sys.path.insert(0, "/home/user/lookme-viewer/drinks/whisky")
from shots import SHOTS
from faster_whisper import WhisperModel
O = sys.argv[1]
a, _ = librosa.load(O, sr=16000)
m = WhisperModel("base.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, beam_size=1, word_timestamps=True)
words = [(w.start, w.word) for s in segs for w in s.words]
print("END:", " ".join(w for t, w in words if t > len(a)/16000 - 9))
T = json.load(open("whi_video/timeline.json"))
# per part start: first spoken word after each part start
L = {p: [l.strip() for l in open(f"/home/user/lookme-viewer/drinks/whisky/vo/p{p}.txt") if l.strip()] for p in range(9)}
bad = 0
seen = set()
for t, k in T["timeline"]:
    p, l, _, _ = SHOTS[k - 1]
    if (p, l) in seen: continue
    seen.add((p, l))
    first = re.sub(r"[^a-z]", "", L[p][l].split()[0].lower())
    near = [re.sub(r"[^a-z]", "", w.lower()) for tt, w in words if t - 0.6 <= tt <= t + 0.9]
    ok = any(difflib.SequenceMatcher(None, first, x).ratio() > 0.6 for x in near)
    if not ok: bad += 1; print("MISS", k, p, l, round(t, 1), first, near)
print("lines checked", len(seen), "missed", bad)
