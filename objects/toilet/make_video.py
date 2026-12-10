# The Entire History of Stuff — EP1 toilet. White canvas, one picture per narration line (+ a second close-up for the
# 28 longest lines, from the middle of the line), gentle push-in / pull-out (picture at 92 % of canvas, zoom <= 5 %: never cropped),
# short white fade between pictures. Faster pace on user request: atempo 1.08, 0.12 s between lines, 0.3 s between parts.
# Narration: $VO/pN/lNN_s0.wav (vo/tts_batch.py). PNG frames: $PNG/fNNN.png (dl.sh). Music added by drinks/music/mix_music.py.
import glob, os, sys, subprocess, json, numpy as np, soundfile as sf
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from shots import SHOTS, EXTRA, P
S = "/tmp/claude-0/s/674697335403/scratchpad"
VO, PNG, WORK = os.environ.get("VO", S + "/vo"), os.environ.get("PNG", S + "/png"), os.environ.get("WORK", S + "/video")
os.makedirs(WORK + "/seg", exist_ok=True)
SR, FPS, W, H = 24000, 30, 1920, 1080
GAP_LINE, GAP_PART, TAIL = 0.12, 0.3, 1.5
SPEED, ZOOM, FIT = 1.08, 0.05, 0.92
K = 1.25   # source canvas = K x output: enough detail for a 5 % zoom, much faster than 2x
NMAIN = sum(len(P[p]) for p in range(9))
CUE = {(p, l): k for k, (p, l, *_) in enumerate(SHOTS[:NMAIN], 1)}
XTRA = {key: NMAIN + 1 + j for j, (key, *_) in enumerate(EXTRA)}
WHOOSH = f"{D}/../../history/sfx/whoosh.mp3"

audio, t, cuts, parts = [], 0.0, [], []
for p in range(9):
    fs = sorted(glob.glob(f"{VO}/p{p}/l*_s0.wav")); assert len(fs) == len(P[p]), (p, len(fs))
    parts.append(t)
    for i, f in enumerate(fs):
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        cuts.append((t, CUE[(p, i)]))
        if (p, i) in XTRA: cuts.append((t + len(w) / SR * 0.5, XTRA[(p, i)]))
        audio.append(w); t += len(w) / SR
        g = GAP_LINE if i < len(fs) - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
sf.write(f"{WORK}/narr_raw.wav", np.concatenate(audio), SR)
total = t / SPEED; cuts = [(a / SPEED, k) for a, k in cuts]; parts = [a / SPEED for a in parts]
# narration sped up + a quiet whoosh at the start of every part after the cold open
fc = f"[0:a]atempo={SPEED},aresample=48000[v]"; ins = ["-i", f"{WORK}/narr_raw.wav"]; mix = "[v]"
for j, a in enumerate(parts[1:], 1):
    ins += ["-i", WHOOSH]; d = max(0, int((a - 0.35) * 1000))
    fc += f";[{j}:a]aresample=48000,volume=0.25,adelay={d}|{d}[w{j}]"; mix += f"[w{j}]"
fc += f";{mix}amix=inputs={len(parts)}:duration=first:normalize=0[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[a]", "-ac", "1", f"{WORK}/narr.wav"], check=True)
json.dump({"total": total, "cuts": cuts, "parts": parts}, open(f"{WORK}/timeline.json", "w"))

def segment(i, k, n):
    im = Image.open(f"{PNG}/f{k:03d}.png").convert("RGB")
    sc = min(K * W * FIT / im.width, K * H * FIT / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    src = Image.new("RGB", (round(K * W), round(K * H)), "white"); src.paste(im, ((round(K * W) - im.width) // 2, (round(K * H) - im.height) // 2))
    out = f"{WORK}/seg/s{i:03d}.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    fl = min(3, n // 4)
    for f in range(n):
        u = f / max(1, n - 1); u = u * u * (3 - 2 * u) * .35 + u * .65
        z = 1 + ZOOM * u if i % 2 == 0 else 1 + ZOOM * (1 - u)
        cw, ch = K * W / z, K * H / z; x0, y0 = (K * W - cw) / 2, (K * H - ch) / 2
        fr = src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
        if f < fl: fr = Image.blend(Image.new("RGB", (W, H), "white"), fr, (f + 1) / (fl + 1))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait(); assert pr.returncode == 0

acc, jobs = 0, []
with open(f"{WORK}/seg/list.txt", "w") as fh:
    for i, (st, k) in enumerate(cuts):
        en = cuts[i + 1][0] if i + 1 < len(cuts) else total
        n = round(en * FPS) - acc; acc += n
        if not (os.path.exists(f"{WORK}/seg/s{i:03d}.mp4") and os.environ.get("RESUME")): jobs.append((i, k, n))
        fh.write(f"file 's{i:03d}.mp4'\n")
from multiprocessing import Pool
def run(a): segment(*a); print("seg", *a, flush=True)
if __name__ == "__main__":
    with Pool(4) as pool: pool.map(run, jobs, chunksize=1)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/seg/list.txt", "-c", "copy", f"{WORK}/video_silent.mp4"], check=True)
print(f"DONE {total:.1f}s {len(cuts)} cuts, {total/len(cuts):.2f} s per picture", flush=True)
