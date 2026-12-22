# Bruce Lee short (1080x1920): one surprising fact in ~35 s. New full-bleed vertical frames (vframes/nN.png) and a few
# frames of the long video laid on ochre paper as cut-out cards; handwritten captions on a torn white strip at the top.
# Run from scratchpad/tts with the chatterbox venv:  venv/bin/python make_short.py <work dir>
import os, sys, json, math, subprocess, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); FR = os.path.join(HERE, "..", "frames")
WORK = sys.argv[1]; os.makedirs(WORK + "/f", exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 24000
SPEED, GAP, TAIL = 1.08, 0.12, 0.8
PAPER = (222, 184, 96)
FONT = "/home/user/lookme-viewer/history/fonts/PatrickHand-Regular.ttf"
LINES = [l.strip() for l in open(os.path.join(HERE, "vo", "s0.txt")) if l.strip()]
PICK = {}
if os.path.exists(os.path.join(HERE, "vo", "picks.txt")):
    for l in open(os.path.join(HERE, "vo", "picks.txt")):
        if l.strip(): a, b = l.split(); PICK[int(a)] = b
# per line: list of pictures (split evenly over the line), caption (| = new row, *word* = red)
SHOTS = [
    (["n5"], "1958. Hong Kong.|The *best* in the city"),
    (["n5z"], "He beat|*every one*"),
    (["n1"], "Not in a fight...|in a *CHA-CHA* contest"),
    (["n6"], "Hong Kong|*cha-cha* champion", 0.87),
    (["n2"], "*108* dance steps|in his wallet"),
    (["n3"], "Cha-cha teacher|on the ship to America"),
    (["n7"], "On the street|he kept *losing*"),
    (["n4"], "Dance step = *fight* step", 0.485),
    (["n4b"], "Rhythm. Timing.|*Distance.*", "edge"),
    (["n8"], "One of the *fastest*|fighters ever filmed"),
    (["n1z"], "His first title?|*DANCING*", 0.86),
]

def paper():
    rng = np.random.default_rng(5)
    a = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
    a += rng.normal(0, 6, (H, W, 1)); a += np.asarray(Image.fromarray(rng.normal(0, 30, (H // 8, W // 8)).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] * 0.08 - 1.2
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
PAPERIM = paper()

def card(name):
    """returns (RGB image W x H) for a picture: full-bleed vertical frame or a cut-out card on paper"""
    if name.startswith("n"):
        im = Image.open(os.path.join(HERE, "vframes", name[:2] + ".png")).convert("RGB")
        im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(0.5, 0.5))
        if name.endswith("z"):   # tighter crop: the stand-off / the dancer (ending loops back)
            im = im.crop((90, 300, W - 90, H - 120)).resize((W, H), Image.LANCZOS)
        if name.endswith("b"):   # lower half of the split frame: the fighter
            im = im.crop((245, 780, W - 245, H)).resize((W, H), Image.LANCZOS)   # fighter half; the torn line (y~980) hides under the caption
        return im
    im = Image.open(os.path.join(FR, name + ".png")).convert("RGB")
    g = ImageOps.invert(im.convert("L")).point(lambda v: 255 if v > 18 else 0)
    im = im.crop(g.getbbox())
    s = min(980 / im.width, 1250 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    b = 18; c = Image.new("RGB", (im.width + 2 * b, im.height + 2 * b), "white"); c.paste(im, (b, b))
    base = PAPERIM.copy()
    sh = Image.new("L", (W, H), 0); x, y = (W - c.width) // 2, 560 + (1250 - c.height) // 2
    ImageDraw.Draw(sh).rectangle((x + 10, y + 14, x + c.width + 10, y + c.height + 14), fill=120)
    base.paste((60, 40, 20), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
    base.paste(c.rotate(-1.2, expand=True, fillcolor=PAPER), (x - 8, y - 8))
    return base

def caption(text):
    rows = text.split("|"); f = ImageFont.truetype(FONT, 108)
    strip = Image.new("RGBA", (W, 130 + 128 * len(rows)), (0, 0, 0, 0)); d = ImageDraw.Draw(strip)
    rng = np.random.default_rng(len(text))
    pts = [(30 + i * (W - 60) / 20, 30 + rng.uniform(-8, 8)) for i in range(21)] + [(W - 30 - i * (W - 60) / 20, strip.height - 30 + rng.uniform(-8, 8)) for i in range(21)]
    d.polygon(pts, fill=(252, 250, 244, 255))
    y = 70
    for r in rows:
        parts = r.split("*"); widths = [d.textlength(p, font=f) for p in parts]; x = (W - sum(widths)) / 2
        for k, (p, w) in enumerate(zip(parts, widths)):
            red = k % 2 == 1
            d.text((x, y), p, font=f, fill=(178, 24, 30) if red else (34, 24, 16))
            if red: d.line((x, y + 118, x + w, y + 114), fill=(178, 24, 30), width=7)
            x += w
        y += 128
    return strip

# narration
audio, t, plan = [], 0.0, []
for i, line in enumerate(LINES):
    w, sr = sf.read(f"health_out/bs_s0/l{i:02d}_s{PICK.get(i, '0')}.wav", dtype="float32"); assert sr == SR
    d = len(w) / SR; plan.append((t / SPEED, (t + d + GAP) / SPEED)); audio += [w, np.zeros(int(GAP * SR), np.float32)]; t += d + GAP
audio.append(np.zeros(int(TAIL * SR), np.float32)); t += TAIL
plan[-1] = (plan[-1][0], t / SPEED)
sf.write(WORK + "/narr_raw.wav", np.concatenate(audio), SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", WORK + "/narr_raw.wav", "-af", f"atempo={SPEED},aresample=48000", WORK + "/narr.wav"], check=True)
TOTAL = t / SPEED

# frames
cache = {}
n = 0
for sh, (a, b) in zip(SHOTS, plan):
    pics, cap = sh[0], sh[1]; cy = sh[2] if len(sh) > 2 else None
    capim = caption(cap); cap_y = 40 if cy is None else (-34 if cy == "edge" else int(H * cy - capim.height / 2))
    seg = (b - a) / len(pics)
    for j, p in enumerate(pics):
        if p not in cache: cache[p] = card(p)
        base = cache[p]; s0 = a + j * seg; nf = int(round((s0 + seg) * FPS)) - int(round(s0 * FPS))
        for k in range(nf):
            u = k / max(nf - 1, 1); z = 1.0 + 0.06 * u
            fr = base.resize((int(W * z), int(H * z)), Image.BILINEAR)
            ox, oy = (fr.width - W) // 2, (fr.height - H) // 2; fr = fr.crop((ox, oy, ox + W, oy + H))
            pop = min(1.0, k / 5)   # caption drops in over 5 frames
            fr.paste(capim, (0, int(cap_y - 60 * (1 - pop))), capim)
            fr.save(f"{WORK}/f/{n:05d}.jpg", quality=90); n += 1
print("frames", n, "dur", round(TOTAL, 2))
json.dump({"total": TOTAL, "plan": plan}, open(WORK + "/plan.json", "w"))
MUSIC = os.path.join(HERE, "music", "chacha_kungfu.mp3")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", WORK + "/f/%05d.jpg", "-i", WORK + "/narr.wav", "-stream_loop", "-1", "-i", MUSIC,
    "-filter_complex", f"[2:a]volume=-25dB,afade=t=out:st={TOTAL-1.2:.2f}:d=1.2[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-2:LRA=11,aresample=48000[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{TOTAL:.2f}", "-c:v", "libx264", "-crf", "20", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", WORK + "/short.mp4"], check=True)
print("SHORT DONE")
