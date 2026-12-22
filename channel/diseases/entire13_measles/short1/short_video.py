# Measles Short #1 "It makes you forget": own script and VO, native 9:16 frames, hook in the first second, loop ending.
import json, os, sys, subprocess, random, numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); VO = '/home/user/lookme-viewer/voices/measles_short1'
OUT = sys.argv[1]; WORK = OUT + '_work'; os.makedirs(WORK, exist_ok=True)
W, H, FPS, GAP = 1080, 1920, 30, .22
FONT = '/home/user/lookme-viewer/history/fonts/PatrickHand-Regular.ttf'
MUSIC = sys.argv[2]
LINES = [l.strip().split('|', 2) for l in open(f'{VO}/lines.txt') if l.strip()]
WD = json.load(open(f'{VO}/fast/words.json'))
# pictures per line; (frame, first spoken word that starts it)
PICS = {'s00': [('v00', None)], 's01': [('v01', None)], 's02': [('v02', None), ('v03', 'Two')], 's03': [('v04', None)],
        's04': [('v05', None)], 's05': [('v05', None)], 's06': [('v06', None), ('v00', 'the')], 's07': [('v07', None)],
        's08': [('v08', None)], 's09': [('v09', None)], 's10': [('v11', None)]}
SR = sf.info(f'{VO}/fast/s00.wav').samplerate; t = 0.0; parts = []; shots = []; cards = []
for k, role, text in LINES:
    x, _ = sf.read(f'{VO}/fast/{k}.wav'); x = x if x.ndim == 1 else x.mean(1); d = len(x) / SR; ws = WD[k]
    for img, anchor in PICS[k]:
        st = t if anchor is None else t + next(w[1] for w in ws if w[0].lower().strip(',.') == anchor.lower()) - .05
        if shots and shots[-1][0] == img: continue
        if shots: shots[-1][2] = st
        shots.append([img, st, None, role])
    toks = text.split()   # caption cards from the script, timed by the heard words (same order)
    import re; nz = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    times = [(w[1], w[2]) for w in ws]
    if len(times) != len(toks):                      # digits heard as one token: spread evenly
        times = [(d * i / len(toks), d * (i + 1) / len(toks)) for i in range(len(toks))]
    cur = []
    for tok, (a, b) in zip(toks, times):
        cur.append((tok, a, b))
        if len(cur) == 3 or len(' '.join(c[0] for c in cur)) >= 13 or tok.endswith(('.', ',', '?', '!')):
            cards.append((t + cur[0][1], t + cur[-1][2], ' '.join(c[0] for c in cur), role)); cur = []
    if cur: cards.append((t + cur[0][1], t + cur[-1][2], ' '.join(c[0] for c in cur), role))
    parts += [x, np.zeros(int(GAP * SR))]; t += d + GAP
dur = t + .15; shots[-1][2] = dur; nar = np.concatenate(parts)[:int(dur * SR)]
cards = [(a, cards[i + 1][0] if i + 1 < len(cards) and cards[i + 1][0] - b < .5 else b + .2, c, r) for i, (a, b, c, r) in enumerate(cards)]
sf.write(f'{WORK}/nar.wav', nar, SR)
ff = {}
def font(s):
    if s not in ff: ff[s] = ImageFont.truetype(FONT, s)
    return ff[s]
def caption(img, text, age, seed, villain):
    d = ImageDraw.Draw(img); size = 128
    while d.textlength(text, font=font(size)) > W * .86: size -= 6
    k = 1 + .2 * max(0, 1 - age / .16); f = font(int(size * k)); tw = d.textlength(text, font=f); x = (W - tw) / 2; y = 225
    pad = 34; d.rounded_rectangle((x - pad, y - size * k - 10, x + tw + pad, y + 46), 26, fill=(244, 234, 210))
    d.text((x, y), text, font=f, fill=(150, 26, 22) if villain else (48, 32, 22), anchor='ls')
    r = random.Random(seed); pts = [(x + i * tw / 8, y + 20 + r.uniform(-4, 4)) for i in range(9)]
    d.line(pts, fill=(176, 38, 28), width=9, joint='curve')
cache = {}
BOX = (300, 1890)                                    # picture lives below the caption band, never under the captions
def pic(name):
    if name not in cache:
        im = Image.open(f'{HERE}/vframes/{name}.jpg').convert('RGB'); ph = BOX[1] - BOX[0]
        cache[name] = im.resize((int(im.width * ph / im.height), ph), Image.LANCZOS)
    return cache[name]
PAPER = (238, 226, 200)
base = Image.new('RGB', (W, H), PAPER)
from PIL import ImageFilter
torn_cache = {}
def torn(size, seed):
    # torn-paper silhouette: every edge is a jagged random walk; a light fibre rim sits just inside the tear
    if (size, seed) in torn_cache: return torn_cache[(size, seed)]
    w, h = size; r = np.random.default_rng(seed); m = 36
    def edge(n, amp):
        v = np.cumsum(r.normal(0, 1.6, n)); v = v - np.linspace(v[0], v[-1], n); v = v / (np.abs(v).max() + 1e-6) * amp
        return v + r.uniform(0, amp * .35, n)                     # fine nibble on top of the slow wander
    top, bot = edge(w, 24) + m, h - m - edge(w, 24); lef, rig = edge(h, 20) + m, w - m - edge(h, 20)
    yy, xx = np.mgrid[0:h, 0:w]
    inside = (yy > top[None, :]) & (yy < bot[None, :]) & (xx > lef[:, None]) & (xx < rig[:, None])
    a = Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
    rim = Image.fromarray((inside * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9))
    torn_cache[(size, seed)] = (a, rim); return a, rim
def sheet(view, seed):
    # picture on a torn sheet: fibre rim, soft drop shadow, slight tilt
    a, rim = torn(view.size, seed)
    out = Image.new('RGBA', view.size, (0, 0, 0, 0)); fibre = Image.new('RGBA', view.size, (250, 244, 228, 255))
    out.paste(fibre, (0, 0), a); out.paste(view, (0, 0), rim)
    ang = (np.random.default_rng(seed + 7).uniform(-1.2, 1.2)); out = out.rotate(ang, Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', out.size, (60, 40, 20, 0)); sh.putalpha(out.getchannel('A').point(lambda v: int(v * .35)).filter(ImageFilter.GaussianBlur(12)))
    return out, sh
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', f'{WORK}/nar.wav', '-i', MUSIC,
                      '-filter_complex', f'[2:a]volume=0.15,afade=t=in:d=0.5,afade=t=out:st={dur - 1:.2f}:d=1[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
                      '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', f'{dur:.2f}', OUT], stdin=subprocess.PIPE)
for n in range(int(dur * FPS)):
    t = n / FPS; i, s = next((i, s) for i, s in enumerate(shots) if s[1] <= t < s[2] or i == len(shots) - 1)
    u = min(1, (t - s[1]) / max(.1, s[2] - s[1])); im = pic(s[0])
    z = 1 + .03 * (u if i % 2 == 0 else 1 - u)                     # gentle push in / pull out: nothing important leaves the frame
    cw, ch = int(im.width / z), int(im.height / z); cx, cy = (im.width - cw) // 2, (im.height - ch) // 2
    view = im.crop((cx, cy, cx + cw, cy + ch)).resize(im.size, Image.BILINEAR)
    sht, sh = sheet(view, 100 + i)
    ox, oy = (W - sht.width) // 2, BOX[0] - (sht.height - im.height) // 2
    frame = base.copy(); frame.paste(sh, (ox + 8, oy + 14), sh); frame.paste(sht, (ox, oy), sht)
    c = next((c for c in cards if c[0] <= t < c[1]), None)
    if c: caption(frame, c[2], t - c[0], int(c[0] * 100), c[3] == 'MEASLES')
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait()
json.dump({'shots': shots, 'cards': cards, 'dur': dur}, open(f'{WORK}/plan.json', 'w'), indent=1)
print('wrote', OUT, round(dur, 1), 's', len(shots), 'pictures', len(cards), 'cards')
