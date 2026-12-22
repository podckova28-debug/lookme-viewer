# Measles Short #1: vertical 9:16 cut of the episode's own voice-over (Roald Dahl -> most contagious -> Dahl's letter).
# Pictures follow the episode timeline word-for-word; captions are the whisper words in 1-3 word handwritten chunks.
# Run from the ep13 work dir (needs assets/plague/ep13, tools/plague/ep13_timeline_v2.json, out/linewords2.json).
import json, os, sys, subprocess, numpy as np, soundfile as sf, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = sys.argv[1]; WORK = OUT + '_work'; os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30
LINES = ['C01', 'C02', 'L01', 'L02', 'L03', 'L18', 'L19']; GAP = .3
FONT = '/home/user/lookme-viewer/history/fonts/PatrickHand-Regular.ttf'; TITLE = '/home/user/lookme-viewer/history/fonts/BebasNeue-Regular.ttf'
T = json.load(open('tools/plague/ep13_timeline_v2.json')); LW = json.load(open('out/linewords2.json'))
vo = {v['file'].split('/')[-1][:-4]: v for v in T['vo']}
PAPER = (238, 226, 200); INK = (48, 32, 22); RED = (176, 38, 28)
# ---- audio + timing map ----
SR = sf.info(vo['C01']['file']).samplerate; parts = []; t = .25; shots = []; words = []
parts.append(np.zeros(int(.25 * SR)))
for k in LINES:
    v = vo[k]; x, _ = sf.read(v['file']); x = x if x.ndim == 1 else x.mean(1); d = len(x) / SR
    a, b = v['t'], v['t'] + d                      # episode time range of this line
    for s in T['shots']:
        s0, s1 = max(s['t0'], a), min(s['t1'], b)
        if s1 - s0 > .25: shots.append([s['img'], t + s0 - a, t + s1 - a])
    words += [(w[0], t + w[1], t + w[2], k) for w in LW[v['file']]]
    parts += [x, np.zeros(int(GAP * SR))]; t += d + GAP
dur = t + .6; nar = np.concatenate(parts + [np.zeros(int(.6 * SR))])
for i in range(1, len(shots)): shots[i - 1][2] = shots[i][1]           # no gaps between pictures
shots[-1][2] = dur
m = [shots[0]]
for s in shots[1:]:
    if s[0] == m[-1][0]: m[-1][2] = s[2]
    else: m.append(s)
shots = m
sf.write(f'{WORK}/nar.wav', nar, SR)
# ---- captions: the script's spelling, 1-3 words per card ----
txt = {l.split('|')[0]: l.split('|')[2].strip() for l in open('tools/plague/ep13_lines.txt')}
cards = []
for k in LINES:
    ws = [w for w in words if w[3] == k]; orig = txt[k].replace('—', ' ').split()
    import re
    nz = lambda x: re.sub(r'[^a-z0-9]', '', x.lower()); toks = []; j = 0
    for w in ws:                                   # restore the script's case and punctuation word by word
        k2 = j
        while k2 < len(orig) and nz(orig[k2]) != w[0]: k2 += 1
        if k2 < len(orig): toks.append(orig[k2]); j = k2 + 1
        else: toks.append(w[0])
    cur = []
    for (w, a, b, _), o in zip(ws, toks):
        cur.append((o, a, b))
        if len(cur) == 3 or len(' '.join(c[0] for c in cur)) >= 14 or o.endswith(('.', ',', '?', '!', ':')):
            cards.append((cur[0][1], cur[-1][2], ' '.join(c[0] for c in cur))); cur = []
    if cur: cards.append((cur[0][1], cur[-1][2], ' '.join(c[0] for c in cur)))
cards = [(a, (cards[i + 1][0] if i + 1 < len(cards) and cards[i + 1][0] - b < .6 else b + .25), c) for i, (a, b, c) in enumerate(cards)]
ff = {}
def font(p, s):
    if (p, s) not in ff: ff[(p, s)] = ImageFont.truetype(p, s)
    return ff[(p, s)]
def caption(img, text, age, seed):
    d = ImageDraw.Draw(img); size = 132
    while d.textlength(text, font=font(FONT, size)) > W * .88: size -= 6
    f = font(FONT, size); tw = d.textlength(text, font=f); x = (W - tw) / 2; y = 330
    k = 1 + .18 * max(0, 1 - age / .18)                       # small pop on entry
    if k > 1.001:
        f = font(FONT, int(size * k)); tw = d.textlength(text, font=f); x = (W - tw) / 2
    d.text((x, y), text, font=f, fill=INK, anchor='ls')
    r = random.Random(seed); pts = [(x + i * tw / 8, y + 22 + r.uniform(-4, 4)) for i in range(9)]
    d.line(pts, fill=RED, width=9, joint='curve')
# ---- pictures ----
FOCUS = {'c04a': .38, 'c07a': .42, 'c11a': .35, 'c13a': .65, 'c16a': .5, 'c18a': .43, 'c24a': .45, 'c26a': .4, 'c29a': .32,
         'c01a': .55, 'c01b': .5, 'p01': .55, 'p02': .6, 'c02a': .6, 'c06a': .5, 'c06c': .5, 'q02': .35, 'c23a': .5, 'p05': .5}
cache = {}
def pic(name):
    if name not in cache:
        im = Image.open(f'assets/plague/ep13/frames/{name}.jpg').convert('RGB'); ph = PH
        cache[name] = im.resize((int(im.width * ph / im.height), ph), Image.LANCZOS)
    return cache[name]
PH = 1000
mask = Image.new('L', (W, PH), 255); md = ImageDraw.Draw(mask)
for i in range(60): md.line((0, i, W, i), fill=int(255 * i / 60)); md.line((0, PH - 1 - i, W, PH - 1 - i), fill=int(255 * i / 60))
base = Image.new('RGB', (W, H), PAPER); bd = ImageDraw.Draw(base)
tf = font(TITLE, 64); tt = 'THE ENTIRE HISTORY OF MEASLES'
bd.text(((W - bd.textlength(tt, font=tf)) / 2, 1790), tt, font=tf, fill=(120, 90, 60))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', f'{WORK}/nar.wav', '-i', 'assets/plague/music/plague_a.mp3',
                      '-filter_complex', f'[2:a]volume=0.16,afade=t=in:d=1,afade=t=out:st={dur - 1.5:.2f}:d=1.5[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]',
                      '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-t', f'{dur:.2f}', OUT], stdin=subprocess.PIPE)
for n in range(int(dur * FPS)):
    t = n / FPS
    s = next((s for s in shots if s[1] <= t < s[2]), shots[-1]); u = (t - s[1]) / max(.1, s[2] - s[1])
    im = pic(s[0]); span = im.width - W; i = shots.index(s)
    fx = FOCUS.get(s[0], .5) * im.width - W / 2               # keep the subject (the jester's face) in the window
    drift = span * .12 * ((u - .5) if i % 2 == 0 else (.5 - u))
    x0 = int(min(max(fx + drift, 0), span))
    frame = base.copy(); frame.paste(im.crop((x0, 0, x0 + W, PH)), (0, 620), mask)
    c = next((c for c in cards if c[0] <= t < c[1]), None)
    if c: caption(frame, c[2], t - c[0], int(c[0] * 100))
    p.stdin.write(frame.tobytes())
p.stdin.close(); p.wait()
json.dump({'shots': shots, 'cards': cards, 'dur': dur}, open(f'{WORK}/plan.json', 'w'), indent=1)
print('wrote', OUT, round(dur, 1), 's,', len(shots), 'pictures,', len(cards), 'captions')
