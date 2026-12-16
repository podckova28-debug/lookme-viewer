# builds the dynamic timeline: sub-shots with camera moves, punch-ins, hits, flashes, lice, sfx
import json, math, cv2, numpy as np
T = json.load(open('tools/plague/ep11_timeline_trim.json'))
base = T['base']
VILLAIN = set('c04a c05a c06a c09a c11a c13a c16a c18a c21a c26a c28a c30a c31a'.split())
LINES = {l.split('|')[0]: l.split('|')[1] for l in open('tools/plague/ep11_lines.txt')}
CHAPTER = ['Granada, 1489', 'Oxford, 1577', 'Summer 1812', 'Ireland, 1847', 'Charles Nicolle', 'Russia, 1919', "Rudolf Weigl", 'Naples, 1943',
           'What He Does to You', 'What He Leaves Behind', 'Still here', 'Typhus is not typhoid']
FIX = {'c23a': 'channel/diseases/entire11_typhus/fixes/c23a.jpg'}

MAN = {'c01a':[(.37,.42),(.6,.45)],'c01b':[(.37,.45),(.63,.5)],'c03a':[(.3,.45),(.45,.63)],'c03b':[(.42,.4),(.6,.45)],
 'd02a':[(.37,.5),(.63,.5)],'c06a':[(.45,.4),(.55,.45)],'d04a':[(.37,.5),(.63,.5)],'c10a':[(.37,.5),(.63,.5)],'d05a':[(.37,.45),(.63,.5)],
 'c12b':[(.4,.42),(.6,.4)],'d08a':[(.45,.5),(.55,.5)],'c12c':[(.37,.42),(.63,.4)],'c13a':[(.42,.37),(.5,.4)],'c14a':[(.37,.6),(.63,.5)],
 'd09a':[(.37,.5),(.63,.5)],'c15a':[(.4,.5),(.5,.37)],'c17a':[(.4,.5),(.6,.5)],'c19a':[(.37,.45),(.63,.45)],'c19b':[(.37,.5),(.63,.5)],
 'c20a':[(.37,.5),(.6,.45)],'c20d':[(.45,.5),(.55,.5)],'c20c':[(.63,.5),(.4,.5)],'c21a':[(.4,.45),(.55,.45)],'c22a':[(.37,.5),(.63,.5)],
 'c22b':[(.4,.5),(.55,.5)],'c23a':[(.37,.55),(.6,.45)],'d13a':[(.37,.5),(.63,.5)],'c23b':[(.4,.5),(.6,.5)],'c24a':[(.4,.45),(.63,.5)],
 'd14a':[(.37,.5),(.63,.5)],'c24b':[(.37,.55),(.55,.5)],'c25a':[(.4,.55),(.6,.5)],'d15a':[(.37,.45),(.63,.45)],'c27a':[(.4,.5),(.6,.5)],
 'd16a':[(.37,.45),(.63,.45)],'d17a':[(.37,.55),(.55,.55)],'c29a':[(.4,.45),(.55,.45)],'c30a':[(.42,.37),(.45,.4)],'c32a':[(.37,.55),(.5,.5)],
 'd12a':[(.4,.5),(.6,.5)],'c17b':[(.37,.5),(.63,.5)],'c17c':[(.4,.5),(.6,.5)],'d11a':[(.37,.5),(.63,.5)],'c20b':[(.45,.45),(.6,.5)],
 'c28a':[(.4,.4),(.55,.45)],'c26a':[(.45,.4),(.5,.45)],'d07a':[(.37,.5),(.63,.5)],'d10a':[(.45,.5),(.6,.45)],'c08a':[(.37,.5),(.63,.5)],
 'c08b':[(.37,.55),(.55,.5)],'c11a':[(.45,.4),(.6,.4)],'c16a':[(.5,.4),(.5,.45)],'c09a':[(.5,.4),(.5,.45)],'c04a':[(.4,.4),(.5,.45)]}
_foc = {}
def focus(img):
    """two most detailed 1.35x windows (cx, cy), ordered left->right"""
    if img in MAN: return MAN[img]
    if img in _foc: return _foc[img]
    im = cv2.imread(f'{base}/{img}.jpg', 0).astype(np.float32); im = cv2.resize(im, (480, 270))
    m = cv2.blur(im * im, (9, 9)) - cv2.blur(im, (9, 9)) ** 2; m = np.sqrt(np.maximum(m, 0))
    win = (int(480 / 1.35), int(270 / 1.35)); S = cv2.boxFilter(m, -1, win, normalize=True)
    pts = []
    for _ in range(2):
        y, x = np.unravel_index(np.argmax(S), S.shape); pts.append((x / 480, y / 270))
        cv2.circle(S, (x, y), 150, 0, -1)
    pts = [(min(max(x, .37), .63), min(max(y, .37), .63)) for x, y in pts]
    pts.sort(); _foc[img] = pts; return pts

MOVES = [((.5, .5, 1.0), (.5, .5, 1.1)), ((.5, .5, 1.13), (.5, .5, 1.0)), ((.42, .5, 1.16), (.58, .5, 1.16)),
         ((.58, .5, 1.16), (.42, .5, 1.16)), ((.5, .58, 1.14), (.5, .44, 1.14))]
shots = []; mi = 0; prev = None; whoosh = []; hits = []; lice = []; flashes = []
for s in T['shots']:
    d = s['t1'] - s['t0']; img = s['img']
    n = 1 if d <= 4.3 else 2 if d <= 7.6 else 3 if d <= 11 else 4
    cut = [s['t0'] + d * k / n for k in range(n + 1)]
    A, B = focus(img)
    for k in range(n):
        if k == 0:
            if img in VILLAIN: a, b = (.5, .5, 1.0), (.5, .45, 1.16)
            else: a, b = MOVES[mi % len(MOVES)]; mi += 1
        elif k == n - 1 and n >= 3: a, b = (.5, .5, 1.22), (.5, .5, 1.0)
        else:
            c = A if k % 2 == 1 else B
            a, b = (c[0] - .015, c[1], 1.26), (c[0] + .015, c[1] - .01, 1.33)
        sh = {'img': img, 'from': list(a), 'to': list(b), 't0': round(cut[k], 3), 't1': round(cut[k + 1], 3)}
        if k == 0 and img != prev: sh['punch'] = .07
        elif k > 0: sh['punch'] = .03
        shots.append(sh)
    if img != prev and s['t0'] > .5: whoosh.append(s['t0'] - .12)
    prev = img
T['shots'] = shots
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if LINES.get(k) == 'TYPHUS':
        hits.append(round(v['t'] + .05, 3))
        lice.append({'t0': v['t'] + .3, 't1': v['t'] + 4.6, 'n': 3, 'seed': len(lice) + 7, 'size': 64})
for tx in T['texts']:
    tx['pop'] = True
    if any(tx['text'].startswith(c) for c in CHAPTER) and tx['text'] != 'Summer 1812: 600,000 men': flashes.append(round(tx['t0'] - .2, 3))
# louse-explainer moments get crawling lice too
for s in shots:
    if s['img'] in ('c07a', 'c07b', 'c08b') and s.get('punch') == .07:
        lice.append({'t0': s['t0'] + .2, 't1': s['t0'] + 3.8, 'n': 2, 'seed': int(s['t0']), 'size': 56})
T['hits'] = hits; T['flashes'] = flashes; T['lice'] = lice; T['louse_png'] = 'assets/plague/ep11/louse.png'
T['sfx'] += [{'kind': 'whoosh', 't': round(t, 3), 'gain': .55} for t in whoosh]
T['sfx'] += [{'kind': 'thud', 't': t, 'gain': .7} for t in hits]
T['sfx'] += [{'kind': 'scurry', 't': round(l['t0'], 3), 'args': {'d': 2.5}, 'gain': .5} for l in lice]
T['sfx'] += [{'kind': 'riser', 't': round(t - 1.0, 3), 'args': {'d': 1.0}, 'gain': .5} for t in flashes]
T['sfx'] += [{'kind': 'boom', 't': round(t + .2, 3), 'args': {'d': 2.0}, 'gain': .45} for t in flashes]
T['sfx'] += [{'kind': 'pop', 't': round(tx['t0'], 3), 'gain': .35} for tx in T['texts']]
json.dump(T, open('tools/plague/ep11_timeline_dyn.json', 'w'), indent=1)
L = [s['t1'] - s['t0'] for s in shots]
print('shots', len(shots), 'avg', round(sum(L) / len(L), 2), 'max', round(max(L), 2), 'hits', len(hits), 'flashes', len(flashes), 'lice', len(lice))
