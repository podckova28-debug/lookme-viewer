"""Plague channel: assemble a scene from still frames + narration into an mp4.

Fast cuts (2-3 s), slow camera moves inside each frame (push / pull / pan), captions and a title card,
synthesized ambience, SFX and a dark drone. Everything is local and free; only the frames and the
voice lines come from generation.

usage: python3 tools/plague/build_scene.py tools/plague/cold_open.json out/plague_cold_open.mp4
"""
import sys, os, json, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS, SR = 1920, 1080, 24, 48000
FONT_SC = os.path.join(ROOT, 'assets/fonts/IMFellEnglishSC.ttf')   # old-print small caps, matches the ink look
FONT_RM = os.path.join(ROOT, 'assets/fonts/IMFellEnglish.ttf')
FONT_CAP = os.path.join(ROOT, 'assets/fonts/Libre_Baskerville.ttf')   # lining numerals for place/time captions
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
base = os.path.join(ROOT, spec['base'])
TOTAL = spec['duration']
N = lambda s: int(round(s * SR))
rng = np.random.default_rng(3)

def ease(u): u = min(max(u, 0), 1); return u * u * (3 - 2 * u)

# ---------------- picture ----------------
_fc = {}
def font(size, lower=False):
    k = (size, lower)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT_RM if lower else FONT_SC, size)
    return _fc[k]

INK, CREAM, GOLD, RED = (50, 32, 20), (242, 232, 208), (184, 146, 84), (176, 38, 28)

def draw_item(it, k):
    """one text/box item -> full-frame RGBA layer. styles:
       ink   - dark ink printed onto a paper surface in the picture (menu panels, book pages, decrees, maps)
       plate - cream letters on a dark museum-label plate with a thin gold rule (captions, labels over scenes)
       stamp - red rubber stamp: red letters in a red frame on a pale patch, slightly rotated
       title - big cream letters with a soft shadow (title card)
       dim   - darkened soft rectangle (to spotlight one part of the picture)"""
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    st = it.get('style', 'plate')
    if st == 'line':   # scheme line: {'pts': [x0, y0, x1, y1], 'width', 'color'}
        d.line(it['pts'], fill=tuple(it.get('color', CREAM)) + (255,), width=it.get('width', 6))
        return L
    if st == 'dot':    # scheme node: filled circle with an outline ring
        x, y, r = it['x'], it['y'], it.get('r', 22) * k; col = tuple(it.get('color', CREAM))
        d.ellipse((x - r - 6, y - r - 6, x + r + 6, y + r + 6), fill=(20, 15, 12, 255)); d.ellipse((x - r, y - r, x + r, y + r), fill=col + (255,))
        return L
    if st == 'dim':
        d.rounded_rectangle(it['rect'], 24, fill=tuple(it.get('fill', (0, 0, 0, 120))))
        return L.filter(ImageFilter.GaussianBlur(10))
    txt = it['text']; low = any(c.islower() for c in txt); size = int(it['size'] * k)
    while it.get('maxw') and size > 20 and font(size, low).getlength(txt) > it['maxw'] * k: size -= 2   # shrink to fit
    f = font(size, low) if not it.get('cap') else _capf(size)
    x, y, anc = it['x'], it['y'], it.get('anchor', 'mm')
    bx = d.textbbox((x, y), txt, font=f, anchor=anc)
    if st == 'ink' and it.get('force_ink'):   # dark ink kept only where explicitly asked; by default all text is light-on-shadow for legibility
        col = tuple(it.get('color', INK)); sw = max(1, size // 34)
        d.text((x, y), txt, font=f, fill=col + (235,), anchor=anc, stroke_width=sw, stroke_fill=col + (235,))
        return L
    if st == 'tag':   # paper label pinned in the picture: dark ink on a cream card with a thin dark border
        px, py = int(size * .45), int(size * .22)
        box = (bx[0] - px, bx[1] - py, bx[2] + px, bx[3] + py)
        S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(S).rectangle((box[0] + 4, box[1] + 6, box[2] + 4, box[3] + 6), fill=(0, 0, 0, 140))
        L = Image.alpha_composite(S.filter(ImageFilter.GaussianBlur(5)), L); d = ImageDraw.Draw(L)
        d.rectangle(box, fill=(236, 224, 198, 255), outline=INK + (255,), width=max(2, size // 22))
        d.text((x, y), txt, font=f, fill=INK + (255,), anchor=anc, stroke_width=max(1, size // 34), stroke_fill=INK + (255,))
        return L
    if st == 'num':    # small dark number inside a scheme node
        d.text((x, y), txt, font=f, fill=tuple(it.get('color', (24, 18, 14))) + (255,), anchor='mm')
        return L
    if st == 'title':
        col = tuple(it.get('color', CREAM)); sw = max(1, size // 40)
        S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(S).text((x + 4, y + 6), txt, font=f, fill=(0, 0, 0, 220), anchor=anc, stroke_width=sw + 4, stroke_fill=(0, 0, 0, 220))
        L = Image.alpha_composite(S.filter(ImageFilter.GaussianBlur(8)), L); d = ImageDraw.Draw(L)
        d.text((x, y), txt, font=f, fill=col + (255,), anchor=anc, stroke_width=sw, stroke_fill=col + (255,))
        return L
    if st == 'stamp':
        px, py = int(size * .35), int(size * .18)
        T = Image.new('RGBA', (bx[2] - bx[0] + 2 * px + 40, bx[3] - bx[1] + 2 * py + 40), (0, 0, 0, 0)); td = ImageDraw.Draw(T)
        r = (20, 20, T.width - 20, T.height - 20)
        td.rectangle(r, fill=(238, 226, 200, 235)); td.rectangle(r, outline=RED + (255,), width=max(4, size // 16))
        td.rectangle((r[0] + size // 9, r[1] + size // 9, r[2] - size // 9, r[3] - size // 9), outline=RED + (255,), width=max(2, size // 40))
        td.text((T.width / 2, T.height / 2), txt, font=f, fill=RED + (255,), anchor='mm', stroke_width=max(1, size // 30), stroke_fill=RED + (255,))
        T = T.rotate(it.get('rot', -6), resample=Image.BICUBIC, expand=True)
        L.alpha_composite(T, (int(x - T.width / 2), int(y - T.height / 2)))
        return L
    # plate (default caption): cream letters on a soft dark shadow, no box
    col = tuple(it.get('color', CREAM)); sw = max(1, size // 40)
    S = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(S)
    sd.text((x + 2, y + 3), txt, font=f, fill=(0, 0, 0, 235), anchor=anc, stroke_width=sw + max(6, size // 5), stroke_fill=(0, 0, 0, 235))
    L = Image.alpha_composite(S.filter(ImageFilter.GaussianBlur(max(6, size // 5))), L); d = ImageDraw.Draw(L)
    d.text((x, y), txt, font=f, fill=col + (255,), anchor=anc, stroke_width=sw + 1, stroke_fill=(20, 14, 10, 255))
    d.text((x, y), txt, font=f, fill=col + (255,), anchor=anc, stroke_width=sw, stroke_fill=col + (255,))
    if it.get('cap'):   # thin gold rule under the caption, like a museum label
        bb = d.textbbox((x, y), txt, font=f, anchor=anc); ry = bb[3] + int(size * .35)
        d.line((bb[0], ry + 2, bb[2], ry + 2), fill=(20, 14, 10, 200), width=4); d.line((bb[0], ry, bb[2], ry), fill=GOLD + (255,), width=3)
    return L

def _capf(size):
    k = ('cap', size)
    if k not in _fc: _fc[k] = ImageFont.truetype(FONT_CAP, size)
    return _fc[k]

def text_layer(items, t):
    lay = None
    for it in items:
        a = min(1, (t - it['t0']) / .35, (it.get('t1', 1e9) - t) / .35)
        if a <= 0: continue
        if lay is None: lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        k = 1 + .25 * (1 - ease(min(1, (t - it['t0']) / .45))) if it.get('pop') else 1
        key = (id(it), round(k, 3))
        L = _lc.get(key)
        if L is None:
            L = draw_item(it, k)
            if k == 1: _lc[key] = L
        if a < 1: L = L.copy(); L.putalpha(L.getchannel('A').point(lambda v: int(v * a)))
        lay = Image.alpha_composite(lay, L)
    return lay
_lc = {}

class Frame:
    cache = {}
    @classmethod
    def get(cls, name):
        if name not in cls.cache:
            im = cv2.imread(os.path.join(base, name + '.jpg'))
            s = 2 * W / im.shape[1]   # work at 2x output width so pushes stay sharp
            cls.cache[name] = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_LANCZOS4)
        return cls.cache[name]

def render_shot(sh, t):
    """camera = rectangle (cx, cy, zoom) interpolated from 'from' to 'to'; coords are 0..1 of the image"""
    im = Frame.get(sh['img']); ih, iw = im.shape[:2]
    u = ease((t - sh['t0']) / (sh['t1'] - sh['t0'])) if sh.get('ease', True) else (t - sh['t0']) / (sh['t1'] - sh['t0'])
    a, b = sh.get('from', [.5, .5, 1.0]), sh.get('to', [.5, .5, 1.06])
    cx, cy, z = [a[i] + (b[i] - a[i]) * u for i in range(3)]
    dt = t - sh['t0']; p = sh.get('punch', 0)
    if p and dt < .4: z *= 1 + p * (1 - ease(dt / .4))
    cw, ch = iw / z, iw / z * H / W
    if ch > ih: ch = ih; cw = ch * W / H
    x0 = min(max(cx * iw - cw / 2, 0), iw - cw); y0 = min(max(cy * ih - ch / 2, 0), ih - ch)
    shake = sh.get('shake', 0)
    if shake: x0 += math.sin(t * 37) * shake; y0 += math.cos(t * 29) * shake
    for h in spec.get('hits', []):
        if 0 <= t - h < .6:
            amp = 22 * math.exp(-(t - h) / .16) * iw / W; x0 += math.sin((t - h) * 90) * amp; y0 += math.cos((t - h) * 73) * amp * .7
    global CAM; CAM = (x0, y0, cw, ch, iw, ih)
    M = np.float32([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA if cw > W else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


_ov={}
def ov_layers(o):
    k=o['name']
    if k not in _ov:
        d=os.path.join(ROOT,spec.get('ovdir','assets/plague/ep12/ov/'))
        A=cv2.imread(d+k+'_arrow.png',cv2.IMREAD_UNCHANGED);T=cv2.imread(d+k+'_text.png',cv2.IMREAD_UNCHANGED)
        sx=W/A.shape[1];A=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA);T=cv2.resize(T,(W,H),interpolation=cv2.INTER_AREA)
        a0=np.array(o['a0'])*sx;a1=np.array(o['a1'])*sx;tc=np.array(o['tc'])*sx
        yy,xx=np.mgrid[0:H,0:W];dist=np.sqrt((xx-a0[0])**2+(yy-a0[1])**2).astype(np.float32)
        _ov[k]=(A,T,dist,float(np.linalg.norm(a1-a0))+40,tc)
    return _ov[k]
def blend(img,L,alpha=1.0):
    a=L[...,3:4].astype(np.float32)/255*alpha
    return (img.astype(np.float32)*(1-a)+L[...,:3].astype(np.float32)*a).astype(np.uint8)
def apply_ov(img,sh,t):
    o=sh['ov'];A,T,dist,L,tc=ov_layers(o);dt=t-sh['t0']
    # text pop: 0.15..0.5 s, scale 0.6 -> 1.08 -> 1.0
    u=(dt-.15)/.35
    if u>0:
        u=min(u,1);sc=.6+.48*ease(min(u/.7,1))-.08*ease(max(0,(u-.7)/.3))
        M=cv2.getRotationMatrix2D((float(tc[0]),float(tc[1])),0,sc)
        Tw=cv2.warpAffine(T,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0)) if sc!=1 else T
        img=blend(img,Tw,min(1,u*2.5))
    # arrow draw: 0.45..0.8 s, revealed outward from its tail
    v=(dt-.45)/.35
    if v>0:
        r=ease(min(v,1))*L;m=np.clip((r-dist)/6,0,1)[...,None]
        Am=A.copy();Am[...,3:4]=(Am[...,3:4].astype(np.float32)*m).astype(np.uint8)
        img=blend(img,Am)
    return img

vig = None
def finish(img, t):
    global vig
    if vig is None:
        yy, xx = np.mgrid[0:H, 0:W]; r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        vig = (1 - .32 * np.clip(r - .55, 0, 1) ** 1.4)[..., None].astype(np.float32)
    f = img.astype(np.float32) * vig
    g = rng.normal(0, 2.2, (H // 2, W // 2, 1)).astype(np.float32); f += cv2.resize(g, (W, H))[..., None]
    return np.clip(f, 0, 255).astype(np.uint8)

_louse = None
def louse_sprite():
    global _louse
    if _louse is None:
        im = cv2.imread(os.path.join(ROOT, spec['louse_png']), cv2.IMREAD_UNCHANGED); im[..., :3] = (im[..., :3] * .62).astype(np.uint8); _louse = im
    return _louse
def edge_pt(side, r, m=130):
    if side == 0: return np.array([-m, r.uniform(220, 860)])
    if side == 1: return np.array([W + m, r.uniform(220, 860)])
    if side == 2: return np.array([r.uniform(260, 1660), -m])
    return np.array([r.uniform(260, 1660), H + m])
def bug_path(kind, p0, p1, c, u, t, ph):
    """position on the path at progress u (0..1) for 3 behaviours"""
    if kind == 0:                                   # arc: quadratic bezier through a control point
        q = (1 - u) ** 2 * p0 + 2 * (1 - u) * u * c + u ** 2 * p1
    elif kind == 1:                                 # zigzag with a short stop in the middle
        uu = u / .45 if u < .45 else (1 if u < .58 else 1 + (u - .58) / .42)
        uu = uu / 2
        d = p1 - p0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        q = p0 + d * uu + n * 70 * math.sin(uu * math.pi * 5)
    else:                                           # quick straight dash with a slight wobble
        d = p1 - p0; n = np.array([-d[1], d[0]]) / (np.linalg.norm(d) + 1e-6)
        q = p0 + d * u + n * 10 * math.sin(t * 9 + ph)
    return q
def lice_layer(img, t):
    for g in spec.get('lice', []):
        if not (g['t0'] <= t < g['t1']): continue
        r = np.random.default_rng(g.get('seed', 1)); sp = louse_sprite()
        n = g.get('n', 3); sides = r.permutation(4); kinds = r.permutation(3)
        for k in range(n):
            span = g['t1'] - g['t0']; st = g['t0'] + k * span * r.uniform(.12, .2); size = int(r.uniform(.85, 1.15) * g.get('size', 70))
            side = int(sides[k % 4]); opp = {0: 1, 1: 0, 2: 3, 3: 2}[side]
            if r.random() < .5: opp = int(sides[(k + 1) % 4]) if int(sides[(k + 1) % 4]) != side else opp
            p0, p1 = edge_pt(side, r), edge_pt(opp, r)
            c = np.array([r.uniform(350, 1570), r.uniform(220, 860)])
            kind = int(kinds[k % 3]); L = np.linalg.norm(p1 - p0) * (1.25 if kind != 2 else 1)
            dur = L / (r.uniform(330, 430) if kind != 2 else r.uniform(600, 760)); dur = min(dur, g['t1'] - st - .05); u = (t - st) / dur; ph = r.uniform(0, 6)
            if not (0 <= u < 1): continue
            q = bug_path(kind, p0, p1, c, u, t, ph); q2 = bug_path(kind, p0, p1, c, min(u + .01, 1), t, ph)
            d = q2 - q
            if np.linalg.norm(d) < .5: d = p1 - p0
            ang = math.degrees(math.atan2(d[1], d[0])) + 90 + 7 * math.sin(t * 24 + ph)
            fly = spec.get('bug_fly'); sx = (1 + .12 * math.sin(t * 90 + ph)) if fly else 1
            if fly: q = q + np.array([6 * math.sin(t * 13 + ph), 8 * math.cos(t * 11 + ph)])
            s_ = cv2.resize(sp, (max(4, int(size * sx)), int(size * sp.shape[0] / sp.shape[1])), interpolation=cv2.INTER_AREA)
            hh, ww = s_.shape[:2]; D = int(math.hypot(hh, ww)) + 2
            M = cv2.getRotationMatrix2D((ww / 2, hh / 2), -ang, 1); M[0, 2] += (D - ww) / 2; M[1, 2] += (D - hh) / 2
            R = cv2.warpAffine(s_, M, (D, D), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
            x0, y0 = int(q[0] - D / 2), int(q[1] - D / 2)
            xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + D, W), min(y0 + D, H)
            if xb <= xa or yb <= ya: continue
            P = R[ya - y0:yb - y0, xa - x0:xb - x0]; a = P[..., 3:4].astype(np.float32) / 255
            sh_ = img[ya + 4:yb + 4, xa + 3:xb + 3] if not fly else np.zeros((0, 0))
            if sh_.shape[:2] == a.shape[:2]: img[ya + 4:yb + 4, xa + 3:xb + 3] = (sh_ * (1 - .35 * a)).astype(np.uint8)
            img[ya:yb, xa:xb] = (img[ya:yb, xa:xb] * (1 - a) + P[..., :3] * a).astype(np.uint8)
    return img

CAM = (0, 0, 1, 1, 1, 1)
def to_screen(nx, ny):
    x0, y0, cw, ch, iw, ih = CAM; return ((nx * iw - x0) * W / cw, (ny * ih - y0) * H / ch, W / cw * iw / 1344)

# ---------------- scheme labels: hand-lettered ink with cream glow, pop in one by one ----------------
LFONT = os.path.join(ROOT, 'assets/fonts/CaveatBrush-Regular.ttf'); _lab = {}
def label_sprite(text, size):
    k = (text, size)
    if k not in _lab:
        f = ImageFont.truetype(LFONT, size * 2); bb = ImageDraw.Draw(Image.new('L', (8, 8))).multiline_textbbox((0, 0), text, font=f, align='center', spacing=4)
        w, h = bb[2] - bb[0] + 60, bb[3] - bb[1] + 60
        L = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(L).multiline_text((30 - bb[0], 30 - bb[1]), text, font=f, fill=(58, 36, 20, 245), align='center', spacing=4)
        L = L.resize((w // 2, h // 2), Image.LANCZOS)
        a = L.split()[3].filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(5))
        g = Image.new('RGBA', L.size, (236, 222, 190, 0)); g.putalpha(a.point(lambda v: int(v * .55)))
        S_ = np.array(Image.alpha_composite(g, L)); _lab[k] = cv2.cvtColor(S_, cv2.COLOR_RGBA2BGRA)
    return _lab[k]
def labels_layer(img, sh, t):
    dt = t - sh['t0']
    for k, lb in enumerate(sh.get('labels', [])):
        u = (dt - .25 - .4 * k) / .45
        if u <= 0: continue
        u = min(u, 1); sc = 1.0
        x, y, z = to_screen(lb['x'], lb['y']); S_ = label_sprite(lb['t'], lb.get('s', 44))
        S_ = cv2.resize(S_, None, fx=sc * z, fy=sc * z, interpolation=cv2.INTER_LINEAR); hh, ww = S_.shape[:2]
        x0, y0 = int(x - ww / 2), int(y - hh / 2); xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + ww, W), min(y0 + hh, H)
        if xb <= xa or yb <= ya: continue
        P = S_[ya - y0:yb - y0, xa - x0:xb - x0]
        cols = np.arange(xa - x0, xb - x0, dtype=np.float32); edge = ease(u) * (ww + 30) - 15
        wipe = np.clip((edge - cols) / 14, 0, 1)[None, :, None]          # pen writes left -> right
        a = P[..., 3:4].astype(np.float32) / 255 * wipe
        img[ya:yb, xa:xb] = (img[ya:yb, xa:xb] * (1 - a) + P[..., :3] * a).astype(np.uint8)
    return img

# ---------------- smoke: soft puffs rising from emitters placed in picture coordinates ----------------
def smoke(img, sh, t):
    em = sh.get('smoke')
    if not em: return img
    L = np.zeros((H // 4, W // 4), np.float32); C = np.zeros((H // 4, W // 4), np.float32)
    for e_i, e in enumerate(em):
        ex, ey, z = to_screen(e[0], e[1]); sc = e[2] if len(e) > 2 else 1.0; dark = e[3] if len(e) > 3 else .0
        for p in range(14):
            life = ((t * .22 + p / 14 + e_i * .37) % 1.0)
            r = np.random.default_rng(e_i * 100 + p + int(t * .22 + p / 14 + e_i * .37) * 7)
            jx, sp = r.uniform(-1, 1), r.uniform(.8, 1.2)
            x = ex + (jx * 14 + 60 * life * math.sin(p) + 90 * life) * sc * z; y = ey - 330 * life * sp * sc * z
            rad = (22 + 115 * life) * sc * z; a = math.sin(math.pi * min(1, life * 1.3)) * (1 - life) ** .7 * 1.1
            cv2.circle(L, (int(x / 4), int(y / 4)), max(1, int(rad / 4)), float(a), -1, cv2.LINE_AA)
            cv2.circle(C, (int(x / 4), int(y / 4)), max(1, int(rad / 4)), float(a * dark), -1, cv2.LINE_AA)
    L = cv2.GaussianBlur(L, (0, 0), 4); C = cv2.GaussianBlur(C, (0, 0), 4)
    A = np.clip(cv2.resize(L, (W, H)) * 1.3, 0, .85)[..., None]; D = np.clip(cv2.resize(C, (W, H)) / (cv2.resize(L, (W, H)) + 1e-4), 0, 1)[..., None]
    col = np.array([214, 222, 228], np.float32) * (1 - D) + np.array([70, 74, 80], np.float32) * D
    return (img.astype(np.float32) * (1 - A * .8) + col * A * .8).astype(np.uint8)

# ---------------- atmosphere overlays ----------------
_P = {}
def _parts(kind, n, seed):
    if kind not in _P:
        r = np.random.default_rng(seed); _P[kind] = r.random((n, 6)).astype(np.float32)
    return _P[kind]
_frost = None
def frost_layer():
    global _frost
    if _frost is None:
        r = np.random.default_rng(42); C = np.zeros((H, W), np.float32)
        def branch(x, y, ang, ln, depth, w):
            if depth == 0 or ln < 4: return
            x2, y2 = x + math.cos(ang) * ln, y + math.sin(ang) * ln
            cv2.line(C, (int(x), int(y)), (int(x2), int(y2)), float(.5 + .1 * depth), w, cv2.LINE_AA)
            for sgn in (-1, 1):
                if r.random() < .8: branch(x + (x2 - x) * r.uniform(.3, .8), y + (y2 - y) * r.uniform(.3, .8), ang + sgn * math.radians(r.uniform(45, 70)), ln * r.uniform(.35, .55), depth - 1, max(1, w - 1))
            branch(x2, y2, ang + math.radians(r.uniform(-18, 18)), ln * r.uniform(.6, .8), depth - 1, max(1, w - 1))
        for cx, cy in ((0, 0), (W, 0), (0, H), (W, H)):
            base = math.atan2(H / 2 - cy, W / 2 - cx)
            for _ in range(60):
                a = base + math.radians(r.uniform(-75, 75)); d0 = r.uniform(0, 120)
                branch(cx + math.cos(a) * d0 * .2, cy + math.sin(a) * d0 * .2, a, r.uniform(60, 210), 5, 2)
        C = np.clip(cv2.GaussianBlur(C, (0, 0), .8), 0, 1)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        n = cv2.resize(r.random((27, 48)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
        D = np.min([np.hypot((xx - cx) / W, (yy - cy) / H * .75) for cx, cy in ((0, 0), (W, 0), (0, H), (W, H))], axis=0) + (n - .5) * .08
        haze = np.clip(1 - D / .33, 0, 1) ** 1.6
        speck = (r.random((H, W)) > .985).astype(np.float32) * np.clip(1 - D / .34, 0, 1)
        _frost = (C * np.clip(1 - D / .36, 0, 1) ** .8, haze, speck, D)
    return _frost
_fog = None
_flk = None
def atmo(img, fx, t, dt):
    if not fx: return img
    f = img.astype(np.float32)
    fade = min(1, dt / .4)
    for kind in fx:
        if kind == 'snow':
            P = _parts('snow', 320, 3); L = np.zeros((H, W), np.float32)
            for x0, y0, sp, sz, ph, dr in P:
                z = .4 + sz                                  # depth: bigger = nearer = faster
                y = (y0 * (H + 40) + t * (40 + 110 * z)) % (H + 40) - 20
                x = (x0 * (W + 80) + t * 25 * z + 18 * z * math.sin(t * (.6 + dr) + ph * 6)) % (W + 80) - 40
                cv2.circle(L, (int(x), int(y)), max(2, int(1.5 + 4.5 * z)), 0.95, -1, cv2.LINE_AA)
            L = cv2.GaussianBlur(L, (0, 0), 1.1)[..., None] * fade
            f = f * (1 - L * .85) + 250 * L * .85
        elif kind == 'frost':
            global _frost
            if _frost is None:
                Fr = cv2.imread(os.path.join(ROOT, 'assets/plague/ep12/frost.png'), cv2.IMREAD_UNCHANGED).astype(np.float32)
                yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
                # uneven corners: each corner its own reach, soft falloff -> no frame look
                reach = {(0, 0): .30, (W, 0): .21, (0, H): .19, (W, H): .27}
                Ds = [np.hypot((xx - cx) / W, (yy - cy) / H * .6) / r for (cx, cy), r in reach.items()]
                D = np.min(Ds, axis=0)
                fall = np.clip(1 - D, 0, 1) ** 1.3
                col = Fr[..., :3]; g_ = col.mean(2, keepdims=True); col = g_ + (col - g_) * .55          # less saturated blue
                col = col * .9 + np.array([200, 196, 190], np.float32) * .1                            # pull toward the warm paper tone
                _frost = (col, Fr[..., 3] / 255 * fall ** .8 * .78, D)
            col, al, D = _frost; g = min(1, dt / 1.6)
            reveal = np.clip((ease(g) * 1.05 - D) / .25, 0, 1)
            A = (al * reveal)[..., None]; f = f * (1 - A) + col * A
        elif kind == 'rain':
            P = _parts('rain', 260, 5); L = np.zeros((H, W), np.float32)
            for x0, y0, sp, sz, ph, dr in P:
                y = (y0 * (H + 100) + t * (900 + 500 * sp)) % (H + 100) - 50; x = (x0 * (W + 200) - (y * .25)) % (W + 200) - 100
                cv2.line(L, (int(x), int(y)), (int(x + 9), int(y - 36)), float(.5 + .4 * sz), 1, cv2.LINE_AA)
            L = cv2.GaussianBlur(L, (0, 0), .7)[..., None] * fade; f = f * (1 - L * .5) + 225 * L * .5
        elif kind == 'embers':
            P = _parts('embers', 110, 9); L = np.zeros((H, W), np.float32)
            for x0, y0, sp, sz, ph, dr in P:
                life = (t * (.25 + .3 * sp) + ph) % 1.0
                y = H * (1.02 - life * (.7 + .3 * dr)); x = x0 * W + 40 * math.sin(t * 2 + ph * 9) + 60 * life * (dr - .5)
                a = math.sin(math.pi * life) * (.6 + .4 * math.sin(t * 13 + ph * 20))
                cv2.circle(L, (int(x), int(y)), max(2, int(2 + 3.5 * sz)), float(max(a, 0)), -1, cv2.LINE_AA)
            L = cv2.GaussianBlur(L, (0, 0), 1.6)[..., None] * fade
            f = f + L * np.array([60, 170, 255], np.float32) * 2.2
        elif kind == 'dust':
            P = _parts('dust', 120, 13); L = np.zeros((H, W), np.float32)
            for x0, y0, sp, sz, ph, dr in P:
                x = (x0 * W + t * (8 + 14 * sp) + 30 * math.sin(t * .4 + ph * 7)) % W; y = (y0 * H + 25 * math.sin(t * .3 + dr * 7) - t * 4) % H
                a = .35 + .35 * math.sin(t * 1.3 + ph * 11)
                cv2.circle(L, (int(x), int(y)), max(1, int(1 + 2 * sz)), float(a), -1, cv2.LINE_AA)
            L = cv2.GaussianBlur(L, (0, 0), 1.3)[..., None] * fade; f = f + L * np.array([150, 205, 240], np.float32) * .9
        elif kind == 'sun':
            yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
            ang = math.radians(28 + 3 * math.sin(t * .25)); u = xx * math.cos(ang) + yy * math.sin(ang)
            beams = (np.sin(u / 55 + t * .35) * .5 + .5) ** 6 + .6 * (np.sin(u / 23 - t * .2 + 1) * .5 + .5) ** 8
            fall = np.clip(1 - (xx / W * .7 + yy / H * .9), 0, 1) ** 1.5
            L = cv2.resize(beams * fall, (W, H))[..., None] * fade * (.85 + .15 * math.sin(t * .8))
            f = f + L * np.array([150, 215, 255], np.float32) * .75
        elif kind == 'flicker':   # gas lamps and candles breathe: warm glow around bright flames, each flame its own phase
            global _flk
            if _flk is None:
                r = np.random.default_rng(7); _flk = cv2.resize(r.random((9, 16)).astype(np.float32), (W // 4, H // 4), interpolation=cv2.INTER_CUBIC) * 40
            q = cv2.resize(img, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
            b_, g_, r_ = q[..., 0], q[..., 1], q[..., 2]
            m = np.clip((r_ - 170) / 60, 0, 1) * np.clip((g_ - 120) / 60, 0, 1) * np.clip((r_ - b_ - 40) / 60, 0, 1)
            k = .55 + .3 * np.sin(t * 7.3 + _flk) + .15 * np.sin(t * 17.1 + _flk * 1.7)
            glow = cv2.GaussianBlur(m * k, (0, 0), 9) * 1.6 + cv2.GaussianBlur(m * k, (0, 0), 3) * .6
            L = cv2.resize(glow, (W, H))[..., None] * fade
            f = f + L * np.array([40, 130, 255], np.float32) * .55
        elif kind == 'fog':
            global _fog
            if _fog is None:
                r = np.random.default_rng(21); n = r.random((60, 200)).astype(np.float32)
                _fog = cv2.GaussianBlur(cv2.resize(n, (W * 2, H)), (0, 0), 40); _fog = (_fog - _fog.min()) / (_fog.max() - _fog.min())
            off = int(t * 35) % W; L = _fog[:, off:off + W][..., None] * .26 * fade
            f = f * (1 - L) + 235 * L
    return np.clip(f, 0, 255).astype(np.uint8)

# ---------------- villain speech bubble: words appear in sync with the voice ----------------
_bub = {}
def bubble_layer(img, t):
    for b in spec.get('bubbles', []):
        if not (b['t0'] <= t < b['t1']): continue
        shown = [w for w, wt in b['words']]
        if b['words'][0][1] > t: continue
        key = id(b)
        if key not in _bub:
            f = ImageFont.truetype(FONT_RM, 58); words = [w for w, _ in b['words']]
            lines, cur = [], ''
            for w in words:
                if len(cur) + len(w) > 22 and cur: lines.append(cur); cur = w
                else: cur = (cur + ' ' + w).strip()
            lines.append(cur)
            d0 = ImageDraw.Draw(Image.new('L', (8, 8)))
            tw = max(d0.textlength(l, font=f) for l in lines); th = 66 * len(lines)
            rx, ry = tw / 2 / .74 + 30, th / 2 / .70 + 26           # ellipse that holds the text block
            pad = 70; Wd, Hd = int(2 * rx + 2 * pad), int(2 * ry + 2 * pad + 90)
            SS = 2; L = Image.new('RGBA', (Wd * SS, Hd * SS), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
            cx, cy = Wd / 2, pad + ry; r = np.random.default_rng(len(words) * 7 + len(lines))
            tx = b.get('tail', 'l'); sgn = -1 if tx == 'l' else 1
            def wob(n, amp):
                ph = r.uniform(0, 6, 3); k = np.arange(n) / n * 2 * np.pi
                return amp * (np.sin(3 * k + ph[0]) * .5 + np.sin(5 * k + ph[1]) * .3 + np.sin(9 * k + ph[2]) * .2)
            n = 220; k = np.arange(n) / n * 2 * np.pi; wv = wob(n, 5)
            pts = [((cx + (rx + wv[i]) * math.cos(k[i])) * SS, (cy + (ry + wv[i]) * math.sin(k[i])) * SS) for i in range(n)]
            # tail: a curved spike from the lower side toward the speaker
            base_a = math.pi / 2 - sgn * .55
            bx, by = cx + rx * math.cos(base_a), cy + ry * math.sin(base_a)
            tip = (cx + sgn * (rx * .55), cy + ry + 85)
            tailp = [((bx - 26 * sgn) * SS, (by - 6) * SS), (tip[0] * SS, tip[1] * SS), ((bx + 22 * sgn) * SS, (by - 2) * SS)]
            paper = (238, 226, 196, 255); ink = (52, 36, 22, 255)
            d.polygon(pts, fill=paper)
            # hatching shadow along the lower inner rim (engraving look)
            for j in range(60):
                aa = math.pi * (.15 + .7 * j / 59); x1 = cx + (rx - 4) * math.cos(aa); y1 = cy + (ry - 4) * math.sin(aa)
                x2 = cx + (rx - 22) * math.cos(aa) - 6; y2 = cy + (ry - 22) * math.sin(aa) - 6
                d.line((x1 * SS, y1 * SS, x2 * SS, y2 * SS), fill=(120, 96, 66, 120), width=SS)
            # double, slightly uneven ink outline
            for off, wdt in ((0, 4), (3, 1)):
                wv2 = wob(n, 5 + off * .3)
                pp = [((cx + (rx + off + wv2[i]) * math.cos(k[i])) * SS, (cy + (ry + off + wv2[i]) * math.sin(k[i])) * SS) for i in range(n)]
                gap = []
                seg = [pp[i] for i in range(n) if i not in gap]
                start = (max(gap) + 1) % n if gap else 0
                seg = [pp[(start + i) % n] for i in range(n) if (start + i) % n not in gap]
                d.line(seg, fill=ink, width=wdt * SS, joint='curve')
            # text
            TL = Image.new('RGBA', (Wd * SS, Hd * SS), (0, 0, 0, 0)); dt_ = ImageDraw.Draw(TL); boxes = []
            y = cy - th / 2
            for l in lines:
                ws = l.split(); x = cx - d0.textlength(l, font=f) / 2
                for w in ws:
                    dt_.text((x * SS, y * SS), w, font=ImageFont.truetype(FONT_RM, 58 * SS), fill=ink)
                    wl = d0.textlength(w, font=f); boxes.append((x - 2, x + wl + 4, y - 6, y + 70)); x += d0.textlength(w + ' ', font=f)
                y += 66
            TL = TL.resize((Wd, Hd), Image.LANCZOS)
            L = L.resize((Wd, Hd), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.4))
            # paper grain
            A = np.array(L).astype(np.float32); g = np.random.default_rng(3).normal(0, 6, A.shape[:2])
            A[..., :3] = np.clip(A[..., :3] + g[..., None], 0, 255)
            _bub[key] = (cv2.cvtColor(A.astype(np.uint8), cv2.COLOR_RGBA2BGRA), (cx, cy, rx, ry), cv2.cvtColor(np.array(TL), cv2.COLOR_RGBA2BGRA), boxes)
        S0, (bcx, bcy, brx, bry), TX, boxes = _bub[key]; u = min(1, (t - b['t0']) / .25)
        # pen write-on: each word is revealed left->right while it is being spoken
        ws_ = b['words']; M = np.zeros(TX.shape[:2], np.float32)
        for i, (w, wt) in enumerate(ws_):
            if wt > t or i >= len(boxes): break
            nxt = ws_[i + 1][1] if i + 1 < len(ws_) else wt + .45
            p_ = min(1, (t - wt) / max(.12, min(nxt - wt, .5)))
            x0b, x1b, y0b, y1b = boxes[i]; xe = x0b + (x1b - x0b) * p_
            M[int(y0b):int(y1b), int(x0b):int(xe)] = 1
            if xe < x1b: M[int(y0b):int(y1b), int(xe):int(xe) + 8] = np.linspace(1, 0, max(1, min(8, TX.shape[1] - int(xe))))[None, :M[int(y0b):int(y1b), int(xe):int(xe) + 8].shape[1]]
        ta = TX[..., 3:4].astype(np.float32) / 255 * M[..., None]
        S_ = S0.copy(); S_[..., :3] = (S0[..., :3] * (1 - ta) + TX[..., :3] * ta).astype(np.uint8)
        lastw = max(wt for w, wt in b['words'] if wt <= t)
        bump = .045 * math.exp(-(t - lastw) / .12)                 # little pop on every new word
        sc = (.75 + .25 * ease(u)) * (1 + bump + .012 * math.sin(t * 5.5)) * .72
        av = b.get('avoid')
        if av:                                           # keep clear of the hero: shrink until it fits beside him
            room = (W - 24 - (av[1] * W + 40)) if b['x'] > .5 else (av[0] * W - 40 - 24)
            sc = min(sc, room / S0.shape[1])
        S_ = cv2.resize(S_, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA); hh, ww = S_.shape[:2]
        fy = 7 * math.sin(t * 2.3 + b['x'] * 9); fx = 4 * math.sin(t * 1.7 + 1)
        ox, oy = b['x'] * W + fx, b['y'] * H + fy
        if av:
            if b['x'] > .5: ox = min(max(ox, av[1] * W + 40 + ww / 2 + 6), W - 18 - ww / 2)
            else: ox = max(min(ox, av[0] * W - 40 - ww / 2 - 6), 18 + ww / 2)
        oy = max(oy, hh / 2 + 10)                    # bubble centre on screen
        x0, y0 = int(ox - bcx * sc), int(oy - bcy * sc)
        # tail: drawn live, from the bubble rim toward the speaker's mouth, gently wiggling
        mx, my, _ = to_screen(*b['mouth'])
        cx_, cy_ = x0 + bcx * sc, y0 + bcy * sc; dx, dy = mx - cx_, my - cy_; dl = math.hypot(dx, dy) + 1e-6; ux, uy = dx / dl, dy / dl
        ang = math.atan2(uy * brx, ux * bry); ex, ey = cx_ + brx * sc * math.cos(ang), cy_ + bry * sc * math.sin(ang)
        reach = max(20, min(dl - math.hypot(ex - cx_, ey - cy_) - 45, 140)) * (.4 + .6 * ease(min(1, (t - b['t0']) / .35)))
        wig = 6 * math.sin(t * 7)
        tip = (ex + ux * reach - uy * wig, ey + uy * reach + ux * wig); nx, ny = -uy, ux
        base1 = (ex - ux * 14 + nx * 26, ey - uy * 14 + ny * 26); base2 = (ex - ux * 14 - nx * 18, ey - uy * 14 - ny * 18)
        mid1 = ((base1[0] + tip[0]) / 2 + nx * 8, (base1[1] + tip[1]) / 2 + ny * 8)
        poly = np.array([base1, mid1, tip, base2], np.float32)
        a_t = min(1, u * 2)
        if a_t > 0:
            ov = img.copy(); cv2.fillPoly(ov, [np.int32(poly * 4)], (196, 226, 238), cv2.LINE_AA, shift=2)
            cv2.polylines(ov, [np.int32(np.array([base1, mid1, tip, base2]) * 4)], False, (22, 36, 52), 3, cv2.LINE_AA, shift=2)
            img[:] = (img * (1 - a_t) + ov * a_t).astype(np.uint8)
        xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + ww, W), min(y0 + hh, H)
        P = S_[ya - y0:yb - y0, xa - x0:xb - x0]; a = P[..., 3:4].astype(np.float32) / 255 * min(1, u * 2)
        img[ya:yb, xa:xb] = (img[ya:yb, xa:xb] * (1 - a) + P[..., :3] * a).astype(np.uint8)
    return img

def compose(t):
    shots = spec['shots']; texts = spec.get('texts', [])
    sh = next((s for s in shots if s['t0'] <= t < s['t1']), shots[-1])
    img = render_shot(sh, t)
    if sh.get('ov'): img = apply_ov(img, sh, t)
    img = smoke(img, sh, t)
    img = atmo(img, sh.get('fx'), t, t - sh['t0'])
    img = labels_layer(img, sh, t)
    img = lice_layer(img, t)
    img = bubble_layer(img, t)
    fo = sh.get('fade_out')
    if fo and t > sh['t1'] - fo: img = (img * max(0, (sh['t1'] - t) / fo)).astype(np.uint8)
    if t < spec.get('fade_in', 0): img = (img * (t / spec['fade_in'])).astype(np.uint8)
    for f in spec.get('flashes', []):
        if 0 <= t - f < .22:
            a = (1 - (t - f) / .22) ** 2 * .85; img = (img * (1 - a) + np.array([228, 240, 248]) * a).astype(np.uint8)
    lay = text_layer(texts, t)
    if lay is not None:
        base_im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA')
        img = cv2.cvtColor(np.array(Image.alpha_composite(base_im, lay).convert('RGB')), cv2.COLOR_RGB2BGR)
    return finish(img, t)

def picture(path, a0=0, a1=None):
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(int(round(a0 * FPS)), int(round((a1 if a1 is not None else TOTAL) * FPS))):
        ff.stdin.write(compose(i / FPS).tobytes())
    ff.stdin.close(); ff.wait()

def picture_old(path):
    shots = spec['shots']; texts = spec.get('texts', [])
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    n = int(round(TOTAL * FPS))
    for i in range(n):
        t = i / FPS
        sh = next((s for s in shots if s['t0'] <= t < s['t1']), shots[-1])
        img = render_shot(sh, t)
        if sh.get('ov'): img = apply_ov(img, sh, t)
        fo = sh.get('fade_out')
        if fo and t > sh['t1'] - fo: img = (img * max(0, (sh['t1'] - t) / fo)).astype(np.uint8)
        if t < spec.get('fade_in', 0): img = (img * (t / spec['fade_in'])).astype(np.uint8)
        lay = text_layer(texts, t)
        if lay is not None:
            base_im = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA')
            img = cv2.cvtColor(np.array(Image.alpha_composite(base_im, lay).convert('RGB')), cv2.COLOR_RGB2BGR)
        ff.stdin.write(finish(img, t).tobytes())
    ff.stdin.close(); ff.wait()

# ---------------- sound ----------------
tt = lambda d: np.arange(N(d)) / SR
def filt(x, kind, f, order=2):
    f = np.atleast_1d(f); return sosfilt(butter(order, f / (SR / 2) if len(f) > 1 else f[0] / (SR / 2), btype=kind, output='sos'), x)
def noise(d): return rng.standard_normal(N(d))
def fade(x, a=.01, b=.05):
    x = x.copy(); na, nb = min(len(x), N(a)), min(len(x), N(b)); x[:na] *= np.linspace(0, 1, na); x[-nb:] *= np.linspace(1, 0, nb); return x
def norm(x, p=1.0): return x / (np.max(np.abs(x)) or 1) * p
def sweep(f0, f1, d, c=1.0): u = np.linspace(0, 1, N(d)) ** c; return np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * u) / SR)

def waves(d):
    x = filt(noise(d), 'lowpass', 300, 4) * (.55 + .45 * np.sin(2 * np.pi * tt(d) / 5.5) ** 2)
    return fade(x + .08 * filt(noise(d), 'bandpass', [600, 1400]) * (.5 + .5 * np.sin(2 * np.pi * tt(d) / 3.7 + 1)) ** 4, 1, 1)
def wind(d): return fade(filt(noise(d), 'bandpass', [150, 450], 4) * (.6 + .4 * np.sin(2 * np.pi * tt(d) / 7)), 1.5, 1.5)
def creak(d=.9, f=180):
    t = tt(d); pulses = (np.sin(2 * np.pi * (35 + 25 * t / d) * t) > .7).astype(float)
    return fade(filt(pulses * noise(d) * .5 + pulses, 'bandpass', [f, f * 6]) * np.sin(np.linspace(0, np.pi, N(d))), .05, .2)
def bell(f=196, d=4.0):
    t = tt(d); x = sum(g * np.sin(2 * np.pi * f * m * t) * np.exp(-t / (1.8 / m ** .5)) for m, g in [(1, 1), (2.0, .5), (2.4, .35), (3.0, .25), (4.2, .15)])
    return norm(fade(x, .002, .3), .5)
def step(): d = .16; return norm(filt(noise(d), 'lowpass', 900) * np.exp(-tt(d) / .025) + .4 * np.sin(2 * np.pi * 90 * tt(d)) * np.exp(-tt(d) / .04), .5)
def squeak(): d = .22; return norm(sweep(3200, 4400, d, .5) * np.sin(np.linspace(0, np.pi, N(d))) ** 2, .25)
def scurry(d=1.5):
    x = np.zeros(N(d))
    for k in range(int(d * 14)): n0 = N(rng.uniform(0, d - .05)); s = filt(noise(.03), 'bandpass', [2000, 6000]) * np.exp(-tt(.03) / .006); x[n0:n0 + len(s)] += s
    return x * .4
def murmur(d): return fade(filt(noise(d), 'bandpass', [250, 1100]) * (.5 + .5 * np.abs(np.sin(2 * np.pi * tt(d) * 1.7))), .4, .6) * .35
def gasp(): d = .5; return norm(fade(filt(noise(d), 'bandpass', [600, 2600]) * np.exp(-tt(d) / .18), .02, .1), .4)
def shutter(): d = .25; return norm(filt(noise(d), 'lowpass', 1500) * np.exp(-tt(d) / .03) + .5 * np.sin(2 * np.pi * 120 * tt(d)) * np.exp(-tt(d) / .05), .7)
def page(): d = .45; return norm(fade(filt(noise(d), 'highpass', 2500) * np.sin(np.linspace(0, np.pi, N(d))) ** 3, .02, .1), .35)
def boom(d=3.0):
    x = sweep(70, 28, d, .4) * np.exp(-tt(d) / .9) + .5 * filt(noise(d), 'lowpass', 160) * np.exp(-tt(d) / .4)
    return norm(fade(x, .003, .5), .9)
def riser(d=1.2): return norm(fade(filt(noise(d), 'bandpass', [300, 3000]) * np.linspace(0, 1, N(d)) ** 3, .1, .02), .45)
def drone(d):
    t = tt(d); out = np.zeros(N(d))
    for f, g in [(55, .5), (65.4, .35), (82.4, .3), (110, .18), (130.8, .12)]:
        out += g * np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * .07 * t * f / 55))
    out *= .7 + .3 * np.sin(2 * np.pi * t / 9)
    pulse = np.zeros(N(d))
    for k in np.arange(0, d, 2.4):     # slow heartbeat-like low pulse
        n0 = N(k); s = sweep(60, 40, .5, .5) * np.exp(-tt(.5) / .14); pulse[n0:n0 + len(s)] += s[:len(pulse) - n0]
    return fade(filt(out, 'lowpass', 900) * .6 + pulse * .5, 2, 2)
def whoosh(d=.45):
    x = filt(noise(d), 'bandpass', [400, 4000]) * np.sin(np.linspace(0, np.pi, N(d))) ** 2
    return norm(fade(x * (.4 + .6 * np.linspace(1, 0, N(d)) ** .5), .01, .05), .35)
def pop(): d = .12; return norm(sweep(900, 300, d, .5) * np.exp(-tt(d) / .03), .3)
def thud(): d = .5; return norm(sweep(110, 45, d, .5) * np.exp(-tt(d) / .12) + .3 * filt(noise(d), 'lowpass', 300) * np.exp(-tt(d) / .05), .8)
def buzz(d=2.5):
    t = tt(d); f = 520 + 60 * np.sin(2 * np.pi * 3.1 * t) + 30 * np.sin(2 * np.pi * 7.3 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .5 + .5 * np.sin(2 * np.pi * np.cumsum(f * 2) / SR)
    x = filt(x, 'bandpass', [400, 3000]) * (.5 + .5 * np.sin(np.linspace(0, np.pi, N(d))) ** .5) * (.7 + .3 * np.sin(2 * np.pi * 1.3 * t))
    return norm(fade(x, .2, .4), .22)
SFX = dict(buzz=buzz, whoosh=whoosh, pop=pop, thud=thud, waves=waves, wind=wind, creak=creak, bell=bell, step=step, squeak=squeak, scurry=scurry, murmur=murmur, gasp=gasp,
           shutter=shutter, page=page, boom=boom, riser=riser, drone=drone)

def sound(path):
    L = {k: np.zeros(N(TOTAL) + SR * 5) for k in ('vo', 'fx', 'mus')}
    def put(layer, t, x, g=1.0): n0 = N(t); n1 = min(n0 + len(x), len(L[layer])); L[layer][n0:n1] += x[:n1 - n0] * g
    for v in spec['vo']:
        sr, x = wavfile.read(os.path.join(ROOT, v['file'])); x = x.astype(np.float64); x = x.mean(1) if x.ndim > 1 else x
        if sr != SR: x = resample_poly(x, SR, sr)
        put('vo', v['t'], x / (np.max(np.abs(x)) or 1) * .85, v.get('gain', 1.0))
    for e in spec['sfx']:
        args = e.get('args', {}); x = SFX[e['kind']](**args); put('mus' if e['kind'] == 'drone' else 'fx', e['t'], x, e.get('gain', 1.0))
    bed = np.zeros_like(L['mus'])
    for m in spec.get('music', []):   # music bed: each entry loops its file (3 s crossfades) over [t0, t1] with fades
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', os.path.join(ROOT, m['file']), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'])
        x = np.frombuffer(raw, np.float32).astype(np.float64); x = x / (np.sqrt(np.mean(x ** 2)) or 1) * .07   # equal loudness per track
        t1 = TOTAL if m.get('t1', 'ALL') == 'ALL' else m['t1']; need = N(t1 - m['t0']); xf = N(3.0)
        y = x.copy()
        while len(y) < need:
            r = np.linspace(0, 1, xf); y = np.concatenate([y[:-xf], y[-xf:] * (1 - r) + x[:xf] * r, x[xf:]])
        y = y[:need].copy(); fi, fo = N(m.get('fade_in', 3.0)), N(m.get('fade_out', 3.0))
        y[:fi] *= np.linspace(0, 1, fi); y[-fo:] *= np.linspace(1, 0, fo)
        n0 = N(m['t0']); bed[n0:n0 + len(y)] += y[:len(bed) - n0] * m.get('gain', 1.0)
    v = L['vo']; env = np.convolve(np.abs(v), np.ones(N(.08)) / N(.08), 'same'); env = np.minimum(env / .06, 1)
    k = np.exp(-1 / (SR * .25)); sm = np.empty_like(env); y = 0.0
    for i in range(0, len(env), 48): y = max(env[i], y * k ** 48); sm[i:i + 48] = y
    mix = v + L['fx'] * (1 - .6 * sm) * .5 + L['mus'] * (1 - .55 * sm) * .4 * (.5 if spec.get('music') else 1) + bed * (1 - .6 * sm)
    mix = mix[:N(TOTAL)]; mix = mix / np.max(np.abs(mix)) * .89
    wavfile.write(path, SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))

def still(t, path):
    sh = next((s for s in spec['shots'] if s['t0'] <= t < s['t1']), spec['shots'][-1])
    cv2.imwrite(path, compose(t))

if __name__ == '__main__' and os.environ.get('RANGE'):   # RANGE="86,104" -> re-render only that span (video only) for patching
    a0, a1 = map(float, os.environ['RANGE'].split(','))
    tv, ta = out + '.v.mp4', out + '.a.wav'; picture(tv, a0, a1); sound(ta)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tv, '-ss', str(a0), '-t', str(a1 - a0), '-i', ta, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    os.remove(tv); os.remove(ta); sys.exit(0)
    shots = spec['shots']; texts = spec.get('texts', [])
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(int(round(a0 * FPS)), int(round(a1 * FPS))):
        t = i / FPS; sh = next((s for s in shots if s['t0'] <= t < s['t1']), shots[-1]); img = render_shot(sh, t)
        lay = text_layer(texts, t)
        if lay is not None:
            img = cv2.cvtColor(np.array(Image.alpha_composite(Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert('RGBA'), lay).convert('RGB')), cv2.COLOR_RGB2BGR)
        ff.stdin.write(finish(img, t).tobytes())
    ff.stdin.close(); ff.wait()
elif __name__ == '__main__' and os.environ.get('STILLS'):   # STILLS="12.5,40" -> OUT_12.5.jpg ...: check text placement without a render
    for t in os.environ['STILLS'].split(','): still(float(t), f'{out}_{t}.jpg')
elif __name__ == '__main__':
    tmp_v, tmp_a = out + '.v.mp4', out + '.a.wav'
    sound(tmp_a); picture(tmp_v)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp_v, '-i', tmp_a, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(tmp_v); os.remove(tmp_a); print('wrote', out)
