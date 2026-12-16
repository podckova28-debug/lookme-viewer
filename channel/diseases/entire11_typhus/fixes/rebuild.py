# polio-style rebuild: one picture per beat, cuts anchored to spoken words, captions follow their picture,
# atmospheric overlays per picture, lice on villain lines
import json, re
T = json.load(open('tools/plague/ep11_timeline_trim.json')); LW = json.load(open('out/linewords2.json'))
W = []
for v in T['vo']: W += [(w[0], v['t'] + w[1]) for w in LW[v['file']]]
SPLIT = {
 'c01a': [('c01a', None), ('n01', 'cant stop')], 'c01b': [('c01b', None), ('n02', 'and a red')],
 'c03a': [('n03', None), ('c03a', 'but in')], 'c03b': [('n04', None), ('c03b', 'inside their')],
 'c06a': [('n05', None), ('c06a', 'and it needs')], 'd04a': [('n06', None), ('d04a', 'but his')],
 'c10a': [('c10a', 'it only'), ('n07', 'perhaps')], 'd05a': [('n08', None), ('n09', 'because his'), ('d05a', 'and no')],
 'c12c': [('n10', None), ('c12c', 'and wake')], 'c14a': [('n11', None), ('c14a', 'during the')],
 'd09a': [('d09a', None), ('n12', 'and around')],
 'c15a': [('n13', None), ('c15a', 'sick prisoners'), ('n14', 'within weeks'), ('n15', 'it became')],
 'c17a': [('c17a', None), ('n16', 'packed together'), ('n17', 'typhus spread')],
 'c19a': [('n18', None), ('n19', 'crowded into'), ('c19a', 'so many')],
 'c19b': [('n20', None), ('c19b', 'more than'), ('n21', 'many of')],
 'c20a': [('c20a', None), ('n22', 'typhus patients')], 'c20d': [('c20d', None), ('n23', 'and given')],
 'c20c': [('c20c', None), ('n24', 'both died')],
 'c22a': [('c22b', None), ('n25', 'killing around')], 'd12a': [('d12a', None), ('c22a', 'and 3')], 'c22b': [('n26', None)],
 'c23a': [('n27', None), ('c23a', 'made a')], 'd13a': [('d13a', None), ('n28', 'people who')],
 'c23b': [('n29', None), ('n30', 'the job'), ('c23b', 'and his')], 'd15a': [('d15a', None), ('n31', 'and years')],
 'c27a': [('n32', None), ('d16a', 'he shaped')], 'd16a': [('c27a', None), ('n33', 'and the habit')],
 'd17a': [('d17a', None), ('n34', 'he still')], 'c29a': [('c29a', None), ('n35', 'in the united')],
 'c32a': [('c32a', None), ('n36', 'it freed'), ('n37', 'stopped an'), ('n38', 'and was')],
}
def find(phrase, a, b):
    q = phrase.split()
    for i in range(len(W) - len(q) + 1):
        if a - .5 <= W[i][1] <= b + .5 and all(W[i + k][0] == q[k] for k in range(len(q))): return W[i][1] - .12
    raise SystemExit(f'anchor not found: {phrase} {a:.1f}-{b:.1f}')
old = T['shots']; shots = []; seen = set()
for s in old:
    seq = SPLIT.get(s['img'], [(s['img'], None)]) if s['img'] not in seen else [(s['img'], None)]; seen.add(s['img'])
    t0 = s['t0']
    if seq[0][1]:
        t0 = find(seq[0][1], s['t0'] - 3, s['t1']); shots[-1]['t1'] = round(t0, 3)
    ts = [t0] + [find(p, s['t0'], s['t1']) for _, p in seq[1:]] + [s['t1']]
    for k, (img, _) in enumerate(seq): shots.append({'img': img, 't0': round(ts[k], 3), 't1': round(ts[k + 1], 3), 'src': s['img']})
# captions follow their picture
for tx in T['texts']:
    src = next((s for s in old if s['t0'] - .3 <= tx['t0'] < s['t1']), None)
    if not src or tx['text'].isupper(): continue
    seg = next((s for s in shots if s['img'] == src['img'] and abs(s['t0'] - src['t0']) < 30), None)
    if seg is None: tx['t1'] = tx['t0']; continue      # picture no longer used -> drop caption
    d = min(tx['t1'] - tx['t0'], seg['t1'] - seg['t0'] - .35)
    tx['t0'] = round(seg['t0'] + .2, 3); tx['t1'] = round(tx['t0'] + d, 3)
T['texts'] = [t for t in T['texts'] if t['t1'] > t['t0']]
# ---- snap every cut out of a word: to the gap right after it ----
W3 = []
for v in T['vo']: W3 += [(v['t'] + w[1], v['t'] + w[2]) for w in LW[v['file']]]
def snap_all():
    for k in range(1, len(shots)):
        t = shots[k]['t0']
        for a, b in W3:
            if a + .05 < t < b - .05:
                nxt = min([a2 for a2, _ in W3 if a2 >= b - .01] or [b])
                nt = round(min(b + .04, (b + nxt) / 2), 3)
                if nt < shots[k]['t1'] - .6: shots[k]['t0'] = nt; shots[k - 1]['t1'] = nt
                break
# ---- story fixes: picture order follows the narration; captions sit on the picture they describe ----
def seq_set(start_img, plan):
    i = next(k for k, x in enumerate(shots) if x['img'] == start_img)
    n = len(plan); t_end = shots[i + n - 1]['t1']; t = shots[i]['t0']
    for k, (img, anchor) in enumerate(plan):
        nt = find(anchor, t - 1, t_end) if anchor else t
        if k: shots[i + k - 1]['t1'] = round(nt, 3)
        shots[i + k]['img'] = img; shots[i + k]['t0'] = round(nt, 3); t = nt
    shots[i + n - 1]['t1'] = round(t_end, 3)
seq_set('d03a', [('d03a', None), ('c07a', 'scratches the itch'), ('c07b', 'lice love'), ('c08b', 'people who'), ('c08a', 'soldiers prisoners')])
seq_set('c17b', [('d10a', None), ('c17b', 'stripped the')])
seq_set('c23a', [('d13a', None), ('c23a', 'to keep')])
seq_set('c24a', [('c24b', None), ('c24a', 'teams sprayed'), ('d14a', 'for the first')])
CAP = {'c01a': 'Russia, December 1812', 'd02a': 'Rickettsia prowazekii', 'c06a': None, 'd03a': None, 'c07a': 'The itch does the rest',
 'c07b': 'Hiding in the seams', 'c08b': 'No baths, no clean clothes', 'c08a': 'Soldiers, prisoners, refugees', 'c10a': None,
 'n07': 'About 100,000 years ago', 'n08': 'Ancient Greece', 'n11': 'Granada, 1489', 'c14a': None, 'n13': 'Oxford, 1577: the Black Assize',
 'c15a': None, 'd10a': 'About 600,000 went in, few came back', 'c17b': 'The lice moved with the coats', 'n18': 'Ireland, 1847',
 'c19a': 'The coffin ships', 'n20': 'Grosse Île, Canada, 1847', 'c19b': None, 'd12a': 'Russia, 1919: 25 million cases', 'c22a': None,
 'n26': 'Either socialism defeats the louse...', 'n27': 'Lviv: Rudolf Weigl', 'd13a': 'A vaccine from lice', 'c23a': None,
 'n28': "Weigl's lice feeders", 'n29': 'Lviv, 1941-44: under occupation', 'c24b': 'Naples, 1943', 'c24a': 'DDT', 'd14a': 'Stopped in winter',
 'd17a': 'Today', 'c20c': None, 'n24': 'Ricketts and Prowazek', 'n34': 'The Andes', 'n35': 'United States', 'd06a': None, 'd15a': None}
first = {}
for x in shots: first.setdefault(x['img'], x)
T['texts'] = [tx for tx in T['texts'] if not any(tx['text'] == c for c in ('December 1812', 'Rickettsia prowazekii', 'The itch does the rest', 'Scratch, scratch',
 'Hiding in the seams', 'No baths, no clean clothes', 'Soldiers, prisoners, refugees', 'Clothes made a new home for lice', 'About 100,000 years ago',
 'Granada, 1489', 'Oxford, 1577: the Black Assize', 'About 600,000 went in, few came back', 'The lice moved with the coats', 'Ireland, 1847: the coffin ships',
 'Grosse Île, Canada', 'Either socialism defeats the louse...', 'Russia, 1919: 25 million cases', "Rudolf Weigl's lice feeders", 'A vaccine from lice',
 'Naples, 1943', 'DDT', 'Ricketts and Prowazek', 'Stopped in winter', 'Still here', 'Fever, headache, aching muscles', 'He can come back'))]
for img, c in CAP.items():
    if c is None: continue
    x = first[img]; t0 = x['t0'] + .2; t1 = min(x['t1'] - .25, t0 + 4.5)
    T['texts'].append({'text': c, 'x': 960, 'y': 985, 'size': 50, 't0': round(t0, 3), 't1': round(t1, 3)})
T['texts'].append({'text': 'Clothes made a new home for lice', 'x': 960, 'y': 985, 'size': 50, 't0': round(first['c10a']['t0'] + .2, 3), 't1': round(first['c10a']['t1'] - .25, 3)})
for tx in T['texts']:                       # chapter titles over busy schemes go to the bottom caption line
    if tx['text'] in ('What He Does to You', 'What He Leaves Behind'): tx['y'] = 985; tx['size'] = 60
for tx in T['texts']:                       # end card: top-right, clear of the faces
    if tx['text'] == 'NEXT TIME': tx['x'], tx['y'] = 1480, 120
    if tx['text'] == 'SUBSCRIBE': tx['x'], tx['y'] = 1480, 215
T['texts'].sort(key=lambda x: x['t0'])
snap_all()
for tx in T['texts']:
    seg = next((x for x in shots if x['t0'] - .5 <= tx['t0'] - .2 < x['t1']), None)
# gentle camera like polio: alternate push / pull / drift
MOV = [((.5, .5, 1.0), (.5, .5, 1.04)), ((.5, .5, 1.04), (.5, .5, 1.0)), ((.485, .5, 1.035), (.515, .5, 1.035)), ((.515, .5, 1.035), (.485, .5, 1.035))]
SCHEME = lambda im: im[0] == 'd' or im in ('n05', 'n06', 'n10', 'n32')
for i, s in enumerate(shots):
    a, b = MOV[i % 4]
    if SCHEME(s['img']): a, b = (.5, .5, 1.0), (.5, .5, 1.02)
    s['from'], s['to'] = list(a), list(b); del s['src']
ATMO = {
 'snow': 'c01a c01b c02b n01 n02 n03 c05a c17b c17c c22a n26 n27 n30 c26a c30a c31a c04a c13a c22b c23b n25'.split(),
 'sun': 'c02a n08 n11 c14a c17a n17 n16 c20a n22 n23 c20b n33 n34 n35 n36 n37 n38 c25a c12c n31 n24 n28 n29 n04 c03a n13 n12 n19 n20'.split(),
 'embers': 'c01b c04a c09a c14b c17b c10a c20d'.split(), 'rain': ['c14b'],
 'dust': 'c02a c17a n17 c07a c08a c15a n13 n16 c11a c16a c21a'.split(), 'fog': 'n09 c30a c31a n15 c32a'.split(),
}
for s in shots: s['fx'] = [k for k, v in ATMO.items() if s['img'] in v] + (['frost'] if s['img'] in ATMO['snow'] else [])
SMOKE = {'c01a': [(.84, .2, 1.1, .6)], 'c02b': [(.88, .3, .8, .6)], 'c09a': [(.12, .62, .7, .5), (.88, .62, .7, .5)], 'c13a': [(.25, .75, 1.2)],
 'c14b': [(.5, .6, .9)], 'c18a': [(.72, .5, 1.6, .7)], 'n02': [(.92, .22, .8)], 'n08': [(.62, .68, .9)], 'n11': [(.5, .52, 1.0)],
 'c20d': [(.45, .42, 1.0), (.62, .4, .8)], 'c27a': [(.84, .4, 1.1)], 'c12b': [(.3, .25, .6)], 'c24b': [(.9, .62, .6, .5)], 'c22a': [(.36, .62, .7, .4)],
 'c26a': [(.86, .72, .8, .5)], 'c04a': [(.83, .8, .9, .3)], 'c01b': [(.5, .82, .8, .3)], 'c17b': [(.83, .85, .6, .3)],
 'c21a': [(.18, .45, .35)], 'c24a': [(.03, .62, .6, .5)], 'n18': [(.74, .44, .5)], 'c10a': [(.33, .75, .8, .3)]}
# (text, anchor x, anchor y, side): anchor = the numbered circle / the drawn thing; label sits beside it on empty parchment
LAB = {'n05': [("can't live alone", .227, .136, 'r'), ('lives inside cells', .696, .133, 'r')],
 'd03a': [('bite', .127, .248, 'a'), ('moves on', .38, .25, 'a'), ('droppings', .629, .251, 'a'), ('scratch', .879, .253, 'a')],
 'n06': [('ticks', .202, .114, 'r'), ('insects', .662, .117, 'r')],
 'n10': [('he sleeps', .214, .132, 'r'), ('he wakes', .745, .133, 'r')],
 'd11a': [('lousy clothes', .158, .207, 'a'), ('boiled', .513, .207, 'a'), ('clean', .863, .207, 'a')],
 'd15a': [('weak heart', .145, .172, 'a'), ('lost toes', .478, .172, 'a'), ('comes back', .816, .172, 'a')],
 'd16a': [('armies', .142, .202, 'a'), ('migrations', .482, .191, 'a'), ('hygiene', .855, .203, 'a')]}
CW = .0122   # label width per character, as a fraction of the frame width (size 36)
def place(t, ax, ay, side):
    w = len(t) * CW
    if side == 'r': return ax + .06 + w / 2, ay
    if side == 'l': return ax - .06 - w / 2, ay
    if side == 'b': return ax, ay + .11
    return ax, ay - .11
for s in shots:
    if s['img'] in SMOKE: s['smoke'] = [list(e) for e in SMOKE[s['img']]]
    if s['img'] in LAB: s['labels'] = [dict(zip(('x', 'y'), place(a, x, y, sd)), t=a, s=42) for a, x, y, sd in LAB[s['img']]]
VILLAIN_LINES = {l.split('|')[0] for l in open('tools/plague/ep11_lines.txt') if l.split('|')[1] == 'TYPHUS'}
lice = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k in ('C04', 'L11', 'L14', 'L26', 'T02'): sh_ = next(x for x in shots if x['t0'] - .01 <= v['t'] + .3 < x['t1']); lice.append({'t0': v['t'] + .3, 't1': sh_['t1'], 'n': 2 + (len(lice) % 2), 'seed': len(lice) + 7, 'size': 80})
for s in shots:
    if s['img'] == 'c07b': lice.append({'t0': s['t0'] + .1, 't1': s['t1'], 'n': 3, 'seed': 5, 'size': 70})
T['shots'] = shots; T['lice'] = lice; T['louse_png'] = 'assets/plague/ep11/louse.png'
T['sfx'] += [{'kind': 'scurry', 't': round(l['t0'], 3), 'args': {'d': 2.0}, 'gain': .45} for l in lice]
for tx in T['texts']: tx['pop'] = True
json.dump(T, open('tools/plague/ep11_timeline_v2.json', 'w'), indent=1)
L = sorted(s['t1'] - s['t0'] for s in shots)
print('shots', len(shots), 'min', round(L[0], 2), 'avg', round(sum(L) / len(L), 2), 'max', round(L[-1], 2))
print('long:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] > 5])
print('dupes in a row:', [shots[i]['img'] for i in range(1, len(shots)) if shots[i]['img'] == shots[i - 1]['img']])
