# Vlad III Dracula in the Food & Drinks (ketchup) format: white canvas, one picture per narration line,
# smooth sub-pixel push-in / pull-out on every still, short white flash between pictures. Music added by mix_music.py.
# Run from scratchpad/tts (narration in health_out/nap_pN/lNN_s0.wav).
import glob, os, sys, subprocess, json, numpy as np, soundfile as sf
from PIL import Image
D = "/home/user/lookme-viewer/history/newton"; sys.path.insert(0, D)
from shots import SHOTS, REUSE
SR, FPS, W, H = 24000, 30, 1920, 1080
WORK = "health_out/nw_video"; os.makedirs(WORK + "/seg", exist_ok=True)
GAP_LINE, GAP_PART, TAIL = 0.22, 0.5, 1.5
ZOOM = float(os.environ.get("ZOOM", "0"))   # user: no zoom, it crops the drawings
SPEED = float(os.environ.get("SPEED", "1.05"))
PARTS = sorted({p for p, *_ in SHOTS})
CUE = {(p, l): k for k, (p, l, *_) in enumerate(SHOTS, 1)}

audio, t, cuts = [], 0.0, []
for p in PARTS:
    fs = sorted(glob.glob(f"health_out/nw_p{p}/l*_s0.wav"))
    for i, f in enumerate(fs):
        if (p, i) in CUE: cuts.append((t, CUE[(p, i)]))
        w, sr = sf.read(f, dtype="float32"); assert sr == SR
        audio.append(w); t += len(w) / SR
        g = GAP_LINE if i < len(fs) - 1 else GAP_PART
        audio.append(np.zeros(int(g * SR), np.float32)); t += g
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
sf.write(f"{WORK}/narr_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/narr_raw.wav", "-af", f"atempo={SPEED},aresample=48000", f"{WORK}/narr.wav"], check=True)
# extra frames inside long lines (splits.py): cut at the anchor word (word timestamps in nw_anchors.json)
try:
    from splits import S as SPL
    ANC = {int(k): v for k, v in json.load(open("health_out/nw_anchors.json")).items()}
except FileNotFoundError:
    SPL, ANC = {}, {}
cuts2 = []
ends = [c[0] for c in cuts[1:]] + [t]
MIN_PART = 1.4 * SPEED   # user: no picture may flash for a split second -> skip a split that leaves a part shorter than ~1.4 s
for (a, k), e in zip(cuts, ends):
    if k in SPL and ANC.get(k) is not None and os.path.exists(f"{D}/frames/f{k:03d}b.png") \
            and ANC[k] - 0.06 >= MIN_PART and e - (a + ANC[k] - 0.06) >= MIN_PART:
        b = a + max(0.3, ANC[k] - 0.06)
        cuts2 += [(a, f"{k}b"), (b, k)] if SPL[k][2] else [(a, k), (b, f"{k}b")]
    else:
        cuts2.append((a, k))
cuts = cuts2
total = t / SPEED; cuts = [(a / SPEED, k) for a, k in cuts]
json.dump({"total": total, "cuts": cuts}, open(f"{WORK}/timeline.json", "w"))

def fname(k):
    return f"f{int(str(k)[:-1]):03d}b" if str(k).endswith("b") else f"f{k:03d}"

def segment(i, k, n, fade=True):
    k = REUSE.get(k, k)   # merged shot: neighbouring line reuses this picture
    # animated version of this still (image-to-video, upscaled): prefer anim_up/, fall back to anim/
    anim = next((f for f in (f"{D}/frames/anim_up/{fname(k)}.mp4", f"{D}/frames/anim/{fname(k)}.mp4") if os.path.exists(f)), None)
    if anim:
        fl = min(4, n // 4) if fade else 0
        # the clip must cover the whole shot (no frozen tail): a shorter clip is slowed down to fit, a longer one is cut
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", anim],
                                   capture_output=True, text=True).stdout)
        slow = max(1.0, n / FPS / (dur - 0.05))
        vf = (f"setpts={slow:.4f}*PTS,scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
              f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:white,fps={FPS},tpad=stop_mode=clone:stop_duration=1")
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", anim, "-vf", vf, "-an", "-frames:v", str(n),
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        # match colour/contrast to the still: per-channel mean and spread of the first frame -> the still's
        st = Image.open(f"{D}/frames/{fname(k)}.png").convert("RGB"); sc = min(W / st.width, H / st.height)
        st = st.resize((round(st.width * sc), round(st.height * sc)), Image.LANCZOS)
        ref = Image.new("RGB", (W, H), "white"); ref.paste(st, ((W - st.width) // 2, (H - st.height) // 2))
        ref = np.asarray(ref, np.float32).reshape(-1, 3)
        out = f"{WORK}/seg/s{i:03d}.mp4"
        pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        g = o = x = None
        for j in range(n):
            b = dec.stdout.read(W * H * 3)
            if len(b) == W * H * 3: x = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32)
            if g is None:
                f0 = x.reshape(-1, 3); g = ref.std(0) / np.maximum(f0.std(0), 1); o = ref.mean(0) - f0.mean(0) * g
            y = np.clip(x * g + o, 0, 255)
            if j < fl: y = 255 + (y - 255) * (j + 1) / (fl + 1)
            pr.stdin.write(y.astype(np.uint8).tobytes())
        dec.stdout.close(); dec.wait()
        pr.stdin.close(); pr.wait(); assert pr.returncode == 0
        return
    im = Image.open(f"{D}/frames/{fname(k)}.png").convert("RGBA"); _bg = Image.new("RGBA", im.size, "white"); _bg.alpha_composite(im); im = _bg.convert("RGB")   # transparent PNGs -> white, never black
    sc = min(2 * W / im.width, 2 * H / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    src = Image.new("RGB", (2 * W, 2 * H), "white"); src.paste(im, ((2 * W - im.width) // 2, (2 * H - im.height) // 2))
    out = f"{WORK}/seg/s{i:03d}.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    fl = min(4, n // 4) if fade else 0
    for f in range(n):
        u = f / max(1, n - 1); u = u * u * (3 - 2 * u) * .35 + u * .65
        z = 1 + ZOOM * u if i % 2 == 0 else 1 + ZOOM * (1 - u)
        cw, ch = 2 * W / z, 2 * H / z; x0, y0 = (2 * W - cw) / 2, (2 * H - ch) / 2
        fr = src.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
        if f < fl: fr = Image.blend(Image.new("RGB", (W, H), "white"), fr, (f + 1) / (fl + 1))
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait(); assert pr.returncode == 0

acc = 0
with open(f"{WORK}/seg/list.txt", "w") as fh:
    for i, (st, k) in enumerate(cuts):
        en = cuts[i + 1][0] if i + 1 < len(cuts) else total
        n = round(en * FPS) - acc; acc += n
        fade = i == 0 or REUSE.get(k, k) != REUSE.get(cuts[i - 1][1], cuts[i - 1][1])   # same picture as the line before: no flash, it just holds
        segment(i, k, n, fade); fh.write(f"file 's{i:03d}.mp4'\n"); print("seg", i, k, round(n / FPS, 1), flush=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{WORK}/seg/list.txt", "-c", "copy", f"{WORK}/video_silent.mp4"], check=True)
print(f"DONE {total:.1f}s {len(cuts)} cuts", flush=True)
