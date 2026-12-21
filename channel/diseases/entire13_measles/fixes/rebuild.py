# ep13 Measles: one picture per beat, cuts on word gaps, place/time captions on their picture,
# atmosphere per picture, 2-3 flying mosquitoes on some villain lines and water-barrel shots
import json
T = json.load(open('tools/plague/ep13_timeline_trim.json')); LW = json.load(open('out/linewords2.json'))
W = []
for v in T['vo']: W += [(w[0], v['t'] + w[1]) for w in LW[v['file']]]
W3 = []
for v in T['vo']: W3 += [(v['t'] + w[1], v['t'] + w[2]) for w in LW[v['file']]]
REPLACE = {}
SPLIT = {
 'c01a': [('q18', None), ('c01a', 'seven year')],
 'c01b': [('c01b', None), ('q01', 'teaching her')],
 'c06a': [('c06a', None), ('q02', 'when you cough')],
 'd04a': [('d04a', None), ('q03', 'his closest')],
 'c08a': [('c08a', None), ('q04', 'around 2')],
 'c20a': [('c20a', None), ('q12', 'in the united')],
 'c20b': [('c20b', None), ('q13', 'and four to')],
 'c28a': [('q16', None)],
 'c28b': [('c28a', None), ('c28b', 'has saved')],
 'c02a': [('p01', None), ('c02a', 'within an hour'), ('p02', 'within 12')],
 'c09a': [('c09b', None), ('c09a', 'to keep going')],
 'c09b': [('c09a', None), ('q05', 'with new babies')],
 'd09a': [('d09a', None), ('p03', 'he wipes'), ('p04', 'leaving you')],
 'c14a': [('c14b', None)],
 'c14b': [('c14a', None)],
 'c15a': [('c15b', None), ('p17', 'sailed to')],
 'c15b': [('q06', None), ('c15a', 'instead they')],
 'c17a': [('c17c', None), ('q07', 'in the north')],
 'c17c': [('c17a', None), ('q08', 'more than')],
 'c17b': [('c17b', None), ('p15', 'he traveled'), ('q09', 'he worked out')],
 'd11a': [('d11a', None), ('p16', 'the old people')],
 'c19b': [('q10', None), ('p23', 'crowds came')],
 'c19c': [('c19b', None), ('c19c', 'perhaps a quarter')],
 'c23a': [('c23a', None), ('p05', 'begging parents'), ('c01a', 'he had already')],
 'd13a': [('d13a', None), ('p07', 'but a weakened'), ('p08', 'and very rarely')],
 'c25a': [('c25a', None), ('p09', 'like tiny')],
 'c27a': [('p11', None), ('p10', 'but two years'), ('q14', 'a fraudulent')],
 'c27b': [('c27a', None), ('p12', 'but the fear'), ('p13', 'and he came')],
 'c31a': [('p14', None), ('c31a', 'he was stopped'), ('q17', 'racing through')],
}
def find(phrase, a, b):
    q = phrase.split()
    for i in range(len(W) - len(q) + 1):
        if a - .5 <= W[i][1] <= b + .5 and all(W[i + k][0] == q[k] for k in range(len(q))): return W[i][1] - .12
    raise SystemExit(f'anchor not found: {phrase} {a:.1f}-{b:.1f}')
old = T['shots']
for s in old: s['img'] = REPLACE.get(s['img'], s['img'])
shots = []; seen = set()
for s in old:
    seq = SPLIT.get(s['img'], [(s['img'], None)]) if s['img'] not in seen else [(s['img'], None)]; seen.add(s['img'])
    t0 = s['t0']
    if seq[0][1]:
        t0 = find(seq[0][1], s['t0'] - 4, s['t1']); shots[-1]['t1'] = round(t0, 3)
    ts = [t0] + [find(p, s['t0'], s['t1']) for _, p in seq[1:]] + [s['t1']]
    for k, (img, _) in enumerate(seq): shots.append({'img': img, 't0': round(ts[k], 3), 't1': round(ts[k + 1], 3)})
# merge accidental neighbours with the same picture
m = [shots[0]]
for s in shots[1:]:
    if s['img'] == m[-1]['img']: m[-1]['t1'] = s['t1']
    else: m.append(s)
shots = m
RECAP = [('c03a', 'for thousands of years he'), ('c03b', 'a disease almost'), ('p15', 'he was beaten'), ('c21b', 'a sick boy'), ('c22b', 'and two small'), ('c30a', 'but every time we')]
ra = find('for thousands of years he', 288, 300); r0 = next(k for k, s_ in enumerate(shots) if s_['t1'] > ra + .3)
if shots[r0]['t0'] < ra - .2: shots[r0]['t1'] = ra; r0 += 1
r1 = next(k for k, s_ in enumerate(shots) if s_['img'] == 'p14')
a0, b0 = ra, shots[r1]['t0']
ts = [a0] + [find(p, a0, b0) for _, p in RECAP[1:]] + [b0]
shots[r0:r1] = [{'img': im, 't0': round(ts[k], 3), 't1': round(ts[k + 1], 3)} for k, (im, _) in enumerate(RECAP)]
def snap_all():
    for k in range(1, len(shots)):
        t = shots[k]['t0']
        for a, b in W3:
            if a + .05 < t < b - .05:
                nxt = min([a2 for a2, _ in W3 if a2 >= b - .01] or [b])
                nt = round(min(b + .04, (b + nxt) / 2), 3)
                if nt < shots[k]['t1'] - .6: shots[k]['t0'] = nt; shots[k - 1]['t1'] = nt
                break
snap_all()
# drop slivers (<0.8s) into the previous shot
m = [shots[0]]
for s in shots[1:]:
    if s['t1'] - s['t0'] < .8: m[-1]['t1'] = s['t1']
    else: m.append(s)
shots = m
# ---- captions: rebuilt from scratch, one per picture, place/time first ----
CAP = {'q18': 'England, November 1962', 'c03a': 'Almost every child caught it', 'd02a': 'A virus', 'c06b': 'Up to two hours in the air',
 'd03a': '9 in 10 catch it', 'd04a': 'Cousin of rinderpest, a cattle plague', 'c08a': 'About 2,500 years ago', 'd05a': 'He needs big crowds',
 'c09a': 'A city of 250,000 or more', 'c10a': 'Persia, around 900: al-Razi', 'c12a': 'Fever, cough, red eyes', 'd07a': 'White spots, then the rash',
 'c12c': 'Pneumonia', 'c12d': 'The brain: 1 case in 1,000', 'd09a': 'Immune amnesia', 'c14b': 'Across the Atlantic', 'c14a': 'Mexico, 1531',
 'c15b': 'Hawaii to London, 1824', 'p17': 'Kamehameha II and Kamāmalu', 'c15a': 'London, 1824', 'c17c': 'Faroe Islands, 1846',
 'c17a': '6,000 of 8,000 fell ill', 'c17b': 'Dr Peter Panum', 'p16': 'Immune since 1781', 'c19a': 'Fiji, 1875', 'p23': 'Welcoming the king home',
 'c19c': 'Perhaps a quarter died', 'c20a': 'USA, before 1963', 'c20b': '3 to 4 million cases a year', 'c21a': 'Boston, 1954',
 'c21b': 'David Edmonston, 13', 'd12a': '1963: the vaccine', 'c22a': 'Maurice Hilleman', 'c22b': 'MMR', 'c23a': 'Roald Dahl, 1986',
 'p08': 'SSPE: 7 to 10 years later', 'd14a': 'Herd immunity: 95 in 100', 'p11': 'USA, 2000: eliminated', 'p10': '1998: a fraudulent study',
 'p12': 'Vaccination rates fell', 'p13': 'Outbreaks return', 'd15a': 'Measles today', 'q16': 'About 95,000 deaths in 2024',
 'c28a': 'Almost 60 million lives saved', 'p14': 'Nome, Alaska, 1925'}
keep = [x for x in T['texts'] if x['text'].isupper() or x['text'] in ('What He Does to You', 'What He Leaves Behind')]
for x in keep:
    if x['text'] in ('What He Does to You', 'What He Leaves Behind'): x['y'] = 985; x['size'] = 60
    if x['text'] == 'NEXT TIME': x['x'], x['y'] = 1480, 120
    if x['text'] == 'SUBSCRIBE': x['x'], x['y'] = 1480, 215
    if x['text'] in ('MEASLES', 'THE RED JESTER'): x['x'] = 1310
first = {}
for s in shots: first.setdefault(s['img'], s)
texts = keep[:]
chapter_at = [(x['t0'], x['t1']) for x in keep if x['y'] == 985]
for img, c in CAP.items():
    if img not in first: continue
    s = first[img]; t0 = s['t0'] + .2; t1 = min(s['t1'] - .25, t0 + 4.5)
    if t1 - t0 < 1.0: continue
    if any(a - .2 <= t0 < b for a, b in chapter_at): t0 = max(t0, max(b for a, b in chapter_at if a - .2 <= t0 < b) + .1)
    if t1 - t0 < 1.0: continue
    texts.append({'text': c, 'x': 84, 'y': 1012, 'size': 44, 'anchor': 'ls', 'cap': True, 't0': round(t0, 3), 't1': round(t1, 3)})
T['texts'] = sorted(texts, key=lambda x: x['t0'])
for tx in T['texts']: tx['pop'] = True
# ---- camera ----
MOV = [((.5, .5, 1.0), (.5, .5, 1.07)), ((.47, .5, 1.06), (.53, .5, 1.06)), ((.5, .5, 1.07), (.5, .5, 1.0)), ((.53, .48, 1.06), (.47, .52, 1.06)), ((.45, .55, 1.08), (.52, .5, 1.02))]
SCHEME = lambda im: im[0] == 'd' or im == 'p03'
for i, s in enumerate(shots):
    a, b = MOV[i % 5]
    if SCHEME(s['img']): a, b = (.5, .5, 1.0), (.5, .5, 1.02)
    s['from'], s['to'] = list(a), list(b)
# ---- atmosphere ----
ATMO = {
 'sun': 'q03 q04 q05 q06 q07 q10 q12 q16 c01a c03a c04a c06b c07a c08a c09a c09b c11a c13a c14b c15b c19a p23 c19c c20a c21a c22b c24a c25a p09 c26a c28b c29a c30a p01 p05 p07 p17 c27b'.split(),
 'dust': 'q02 q04 q05 c06b c08a c09a c09b c28b'.split(),
 'fog': 'c17c c18a'.split(),
 'snow': 'c31a q17'.split(), 'frost': 'c31a p14 q17 q18'.split(),
}
for s in shots: s['fx'] = [k for k, v in ATMO.items() if s['img'] in v]
SMOKE = {'c19a': [(.86, .3, .6, .4)]}
for s in shots:
    if s['img'] in SMOKE: s['smoke'] = [list(e) for e in SMOKE[s['img']]]
LAB = {  # (text, circle x, circle y, circle r) from HoughCircles; label sits centred above its number
 'd14a': [('not enough immune', .142, .192, .044), ('most immune', .469, .191, .044), ('the gap closes', .814, .191, .044)],
 'p03': [('immune memory', .262, .108, .044), ('wiped', .738, .108, .044)]}
CW = .0122
def place(t, ax, ay, side):
    w = len(t) * CW
    if side == 'r': return ax + .06 + w / 2, ay
    if side == 'l': return ax - .06 - w / 2, ay
    if side == 'b': return ax, ay + .11
    return ax, ay - .11
for s in shots:
    if s['img'] in LAB:   # above the number; if that would leave the frame, beside it on the right
        s['labels'] = [({'x': max(x, .02 + len(a) * CW / 2), 'y': round(y - r - .052, 3)} if y - r - .052 > .06 else
                        {'x': round(x + r * .6 + .025 + len(a) * CW / 2, 3), 'y': y}) | {'t': a, 's': 42} for a, x, y, r in LAB[s['img']]]
# ---- mosquitoes ----
bugs = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k in ():   # no viruses on villain lines
        sh_ = next(x for x in shots if x['t0'] - .01 <= v['t'] + .3 < x['t1'])
        bugs.append({'t0': v['t'] + .3, 't1': sh_['t1'], 'n': 2 + len(bugs) % 2, 'seed': len(bugs) + 11, 'size': 90})
for s in shots:
    if s['img'] in ('c06a', 'c06b'):   # only where the narration talks about droplets in the air
        bugs.append({'t0': s['t0'] + .1, 't1': s['t1'], 'n': 1 if s['img'] == 'c06a' else 2, 'seed': int(s['t0']) + 5, 'size': 70})
T['shots'] = shots; T['lice'] = bugs; T['louse_png'] = 'assets/plague/ep13/virus.png'; T['bug_fly'] = True
T['sfx'] = [e for e in T['sfx'] if e['kind'] in ('drone', 'wind', 'boom')]
T['sfx'] += [] and [{'kind': 'buzz', 't': round(b['t0'], 3), 'args': {'d': round(min(3.0, b['t1'] - b['t0']), 2)}, 'gain': .5} for b in bugs]
# ---- villain lines: speech bubble + slow push-in on him ----
BUB = {'c04a': (.75, .3, (.34, .22), (.18, .52)), 'c07a': (.75, .3, (.41, .17), (.25, .52)), 'c11a': (.75, .22, (.31, .17), (.1, .55)),
 'c13a': (.25, .22, (.7, .24), (.5, .85)), 'c16a': (.8, .25, (.49, .17), (.36, .62)), 'c18a': (.78, .2, (.43, .2), (.3, .58)),
 'c24a': (.82, .2, (.4, .2), (.15, .65)), 'c26a': (.83, .2, (.5, .33), (.05, .68)), 'c29a': (.78, .32, (.32, .25), (.15, .55))}
VILL = {l.split('|')[0] for l in open('tools/plague/ep13_lines.txt') if l.split('|')[1] == 'MEASLES'}
bubbles = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k not in VILL: continue
    s = next((x for x in shots if x['t0'] - .05 <= v['t'] + .2 < x['t1']), None)
    if not s or s['img'] not in BUB: continue
    ws = [(w[0], round(v['t'] + w[1], 3)) for w in LW[v['file']]]
    txt = [l.split('|')[2].strip() for l in open('tools/plague/ep13_lines.txt') if l.split('|')[0] == k][0]
    import re
    orig = re.findall(r"[A-Za-z0-9'!?.,]+", txt)
    norm = lambda x: re.sub(r'[^a-z0-9]', '', x.lower())
    out = []; j = 0
    for w, tw in ws:                             # restore punctuation/case from the script
        k2 = j
        while k2 < len(orig) and norm(orig[k2]) != w and not (k2 + 1 < len(orig) and norm(orig[k2]) + norm(orig[k2 + 1]) == w): k2 += 1
        if k2 < len(orig) and norm(orig[k2]) == w: out.append((orig[k2], tw)); j = k2 + 1
        elif k2 + 1 < len(orig): out.append((orig[k2] + ' ' + orig[k2 + 1], tw)); j = k2 + 2
        else: out.append((w, tw))
    OVR = {'A03': dict(enumerate(['Ninety-five', 'in', 'a hundred.', 'Leave', 'me', 'one', 'gap,', 'just', 'one,', 'and', "I'll", 'find', 'it.'])), 'L13': {0: 'Sixty-five'}}   # spoken numbers, as in the script
    out = [(OVR.get(k, {}).get(n, w), tw) for n, (w, tw) in enumerate(out)]
    x, y, mouth, avoid = BUB[s['img']]
    bubbles.append({'t0': round(out[0][1] - .05, 3), 't1': round(s['t1'] - .1, 3), 'words': out, 'x': x, 'y': y, 'mouth': list(mouth), 'avoid': list(avoid)})
    s['from'], s['to'] = [.5, .5, 1.0], [.45 if x > .5 else .55, .45, 1.09]
T['bubbles'] = bubbles
# soft whoosh on every other cut (not inside villain bubbles)
for k in range(1, len(shots)):
    t = shots[k]['t0']
    if k % 2 == 0 and not any(b['t0'] - .3 < t < b['t1'] + .3 for b in bubbles):
        T['sfx'].append({'kind': 'whoosh', 't': round(t - .2, 3), 'args': {'d': .4}, 'gain': .14})
json.dump(T, open('tools/plague/ep13_timeline_v2.json', 'w'), indent=1)
L = sorted(s['t1'] - s['t0'] for s in shots)
print('shots', len(shots), 'min', round(L[0], 2), 'avg', round(sum(L) / len(L), 2), 'max', round(L[-1], 2))
print('long:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] > 5.5])
print('short:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] < 1.5])
