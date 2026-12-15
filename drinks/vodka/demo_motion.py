# Motion test for the new production style (first ~24 s of the vodka episode).
# Effects done in code (no credits): line "boil" (hand-drawn jitter at 8 fps), pop-in with overshoot for object frames,
# slow push-in, whip-pan transitions with motion blur; AI image-to-video clips (Grok Lite, 5 cr) where available.
# Run from the scratchpad: python3 demo_motion.py  -> vodka_demo.mp4
import json, os, subprocess, random, math, sys
import numpy as np
from PIL import Image, ImageFilter
W, H, FPS = 1920, 1080, 30
FR = "/home/user/lookme-viewer/drinks/vodka/frames"
CLIPS = {int(k): v for k, v in json.load(open("demo_clips.json")).items()} if os.path.exists("demo_clips.json") else {}
tl = json.load(open("vod_video/timeline.json"))["timeline"]
END = 24.0
segs = [(a, (tl[i + 1][0] if i + 1 < len(tl) else END), f) for i, (a, f) in enumerate(tl) if a < END]
segs = [(a, min(b, END), f) for a, b, f in segs]
POP = {3, 7, 8, 9, 14, 15}           # object frames: pop in with overshoot
WHIP = 0.18                          # seconds of whip transition between shots

def canvas(img):
    c = Image.new("RGB", (W, H), "white")
    im = img.copy(); im.thumbnail((int(W * 0.92), int(H * 0.92)), Image.LANCZOS)
    c.paste(im, ((W - im.width) // 2, (H - im.height) // 2)); return c

def ease_back(t):  # overshoot
    s = 1.70158; t -= 1; return t * t * ((s + 1) * t + s) + 1

def clip_frames(path, n):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:white,fps={FPS}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = [Image.frombytes("RGB", (W, H), raw[i:i + W * H * 3]) for i in range(0, len(raw), W * H * 3)]
    # play once, then hold the last frame (never loop: a loop would jump)
    return [fr[min(i, len(fr) - 1)] for i in range(n)]

def still_frames(f, n):
    base = canvas(Image.open(f"{FR}/f{f:02d}.png").convert("RGB"))
    out, rnd = [], random.Random(f)
    jit = (0, 0, 0)
    for i in range(n):
        t = i / FPS
        if i % 4 == 0: jit = (rnd.uniform(-1.2, 1.2), rnd.uniform(-1.2, 1.2), rnd.uniform(-0.18, 0.18))  # boil at ~8 fps
        z = 1 + 0.035 * i / max(1, n)                                                                       # slow push-in
        if f in POP: z *= 0.80 + 0.20 * ease_back(min(1, t / 0.35))
        im = base.rotate(jit[2], resample=Image.BICUBIC, fillcolor="white")
        sw, sh = int(W * z), int(H * z)
        im = im.resize((sw, sh), Image.BICUBIC)
        if z >= 1:
            x0, y0 = (sw - W) // 2 - int(jit[0]), (sh - H) // 2 - int(jit[1]); im = im.crop((x0, y0, x0 + W, y0 + H))
        else:
            c = Image.new("RGB", (W, H), "white"); c.paste(im, ((W - sw) // 2 + int(jit[0]), (H - sh) // 2 + int(jit[1]))); im = c
        out.append(im)
    return out

def whip(a, b, n):
    res = []
    for i in range(n):
        t = (i + 1) / (n + 1); off = int(W * t)
        c = Image.new("RGB", (W, H), "white"); c.paste(a, (-off, 0)); c.paste(b, (W - off, 0))
        res.append(c.filter(ImageFilter.BoxBlur(0)).transform((W, H), Image.AFFINE, (1, 0, 0, 0, 1, 0)).filter(ImageFilter.GaussianBlur(radius=6 * math.sin(math.pi * t))))
    return res

frames = []
for k, (a, b, f) in enumerate(segs):
    n = max(1, round((b - a) * FPS))
    fr = clip_frames(CLIPS[f], n) if f in CLIPS else still_frames(f, n)
    if frames and k > 0:
        m = min(int(WHIP * FPS), n // 3, 6)
        frames[-m:] = whip(frames[-m - 1], fr[m], m) if m else frames[-m:]
    frames += fr
    print("shot", f, "clip" if f in CLIPS else ("pop" if f in POP else "still"), n, flush=True)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "vod_video/narration.wav", "-t", str(END), "demo_voice.wav"], check=True)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-i", "demo_voice.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                      "-c:a", "aac", "-shortest", "vodka_demo.mp4"], stdin=subprocess.PIPE)
for im in frames: p.stdin.write(im.tobytes())
p.stdin.close(); p.wait(); print("DEMO DONE", len(frames) / FPS)
