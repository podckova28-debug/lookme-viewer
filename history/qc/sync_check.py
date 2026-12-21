# Usage (needs faster-whisper, e.g. the tts venv): python sync_check.py <episode dir> <final mp4>. Gate G5b in PIPELINE_COMIC.md.
# Audio/video sync check: whisper word timestamps of the final video vs the cut times in timeline.json.
import sys, json, re, subprocess, difflib, numpy as np
from faster_whisper import WhisperModel
ep, video = sys.argv[1], sys.argv[2]
sys.path.insert(0, ep); import shots
S = shots.S
t = json.load(open(f"{ep}/timeline.json")); cuts = t["cuts"]
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "quiet", "-i", video, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(a, language="en", word_timestamps=True, beam_size=5)
W = [(re.sub(r"[^a-z0-9]", "", w.word.lower()), w.start, w.end) for s in segs for w in s.words]
W = [w for w in W if w[0]]
# script words in order, with (part, line, word index)
num = {"0":"zero","1":"one"}
parts = sorted({s[0] for s in S}); ref = []
for p in parts:
    for li, line in enumerate(l.strip() for l in open(f"{ep}/vo/{p}.txt") if l.strip()):
        for wi, w in enumerate(line.split()):
            ref.append((re.sub(r"[^a-z0-9]", "", w.lower()), p, li, wi, len(line.split())))
sm = difflib.SequenceMatcher(None, [r[0] for r in ref], [w[0] for w in W], autojunk=False)
pos = {}
for b in sm.get_matching_blocks():
    for k in range(b.size): pos[b.a + k] = W[b.b + k][1]
def word_time(p, li, wi):
    idx = [i for i, r in enumerate(ref) if r[1] == p and r[2] == li]
    tgt = idx[0] + wi
    for d in range(0, 6):   # nearest matched word, corrected by ~0.35 s per word
        for j in (tgt + d, tgt - d):
            if j in pos and idx[0] <= j <= idx[-1]: return pos[j] - (j - tgt) * 0.35
    return None
bad, offs = [], []
for st, key in cuts:
    if not key.isdigit(): continue
    k = int(key); p, li, frac, desc = S[k - 1]
    nwords = len(open(f"{ep}/vo/{p}.txt").read().strip().split("\n")[li].split())
    wi = round(frac * nwords)
    wt = word_time(p, li, wi)
    if wt is None: bad.append((k, p, li, "line not found in audio")); continue
    off = st - wt; offs.append(off)
    if off > 0.6 or off < -1.0: bad.append((k, p, li, f"cut at {st:.2f}s, words start at {wt:.2f}s, offset {off:+.2f}s"))
print(f"matched {len(pos)}/{len(ref)} script words; cuts checked {len(offs)}; offset median {np.median(offs):+.2f}s, min {min(offs):+.2f}, max {max(offs):+.2f}")
print("audio length", round(len(a) / 16000, 2), "timeline", round(t["total"], 2))
for b in bad: print("CHECK", b)
