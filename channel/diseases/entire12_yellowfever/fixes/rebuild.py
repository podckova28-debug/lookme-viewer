# ep12 Yellow Fever: one picture per beat, cuts on word gaps, place/time captions on their picture,
# atmosphere per picture, 2-3 flying mosquitoes on some villain lines and water-barrel shots
import json
T = json.load(open('tools/plague/ep12_timeline_trim.json')); LW = json.load(open('out/linewords2.json'))
W = []
for v in T['vo']: W += [(w[0], v['t'] + w[1]) for w in LW[v['file']]]
W3 = []
for v in T['vo']: W3 += [(v['t'] + w[1], v['t'] + w[2]) for w in LW[v['file']]]
REPLACE = {'c22b': 'n24', 'c38a': 'n22', 'c16d': 'n10'}
SPLIT = {
 'c01a': [('n01', None), ('c01a', 'an american'), ('m01', 'a colleague')],
 'c01b': [('c01b', None), ('m30', 'that has just')],
 'c02a': [('c02a', None), ('m03', 'the whites')],
 'c03a': [('c03a', None), ('n03', 'it emptied')],
 'd02a': [('d02a', None), ('m04', 'and he cant'), ('n05', 'he rides')],
 'c06a': [('c06a', None), ('m05', 'the one with')],
 'c08a': [('c08a', None), ('m06', 'in clean')],
 'd05a': [('d05a', None), ('m07', 'ships carried')],
 'c11a': [('c11a', 'and in the ships'), ('n06', 'the first clear')],
 'c12a': [('c12a', None), ('n07', 'english sailors'), ('m08', 'perhaps after')],
 'd07a': [('d07a', None), ('m09', 'after a day')],
 'd08a': [('d08a', None), ('m10', 'patients bleed')],
 'c14c': [('c14c', None), ('m11', 'and that one')],
 'c16a': [('c16a', None), ('m12', 'in 1793')],
 'c16b': [('c16b', None), ('m13', 'among them')],
 'c17a': [('n08', None), ('m14', 'and asked'), ('n09', 'richard allen'), ('c17a', 'nursed the'), ('m15', 'the belief')],
 'c19a': [('n11', None), ('c19a', 'to retake'), ('n12', 'where enslaved')],
 'c19b': [('c19b', None), ('m16', 'and later')],
 'c19c': [('c19c', None), ('m17', 'yellow fever tore')],
 'c20a': [('n13', None), ('c20a', 'the first nation')],
 'd10a': [('n04', 'and napoleon'), ('d10a', 'had already')],
 'd11a': [('d11a', None), ('m18', 'in memphis')],
 'c23a': [('c23a', None), ('n14', 'for 20')],
 'c24a': [('m21', None), ('c24a', 'volunteers slept')],
 'c24b': [('c24b', None), ('m22', 'none of them')],
 'c25a': [('c25a', None), ('m23', 'the mosquito was'), ('c25b', 'a year later')],
 'c25b': [('n16', None), ('n15', 'finley had')],
 'c28a': [('c28a', None), ('n17', 'around 20')],
 'c28b': [('n18', None), ('c28b', 'and in 1914')],
 'c30a': [('c30a', None), ('m24', 'created a')],
 'c31a': [('c31a', None), ('m25', 'with a vaccination')],
 'd15a': [('d15a', None), ('m26', 'and then lifelong')],
 'd17a': [('d17a', None), ('m27', 'among monkeys')],
 'c34a': [('c34a', None), ('m28', 'even though')],
 'c35a': [('c35a', None), ('m29', 'now lives'), ('n19', 'the same mosquito')],
 'n22': [('n22', None), ('n20', 'he killed'), ('n23', 'and hes making')],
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
CAP = {'n01': 'Havana, August 1900', 'c01b': 'Inside: an infected mosquito', 'c02a': 'Fever, and the eyes turn yellow', 'c02b': 'Jesse Lazear',
 'c03a': 'Three centuries of terror', 'n03': 'Port cities emptied', 'd02a': 'A virus', 'c06a': 'Aedes aegypti',
 'd03a': 'Only the female bites', 'c07a': 'She bites by day', 'c08a': 'Barrels, buckets, flower pots', 'c08b': 'A mosquito nursery',
 'c10a': 'The forests of Africa', 'd05a': 'The Atlantic slave trade', 'n06': 'Barbados and Yucatán, 1640s', 'c12a': 'Vómito negro: black vomit',
 'n07': 'Yellow Jack', 'c14a': 'Three to six days after the bite', 'd07a': 'The second wave', 'd08a': 'The liver fails',
 'c14b': 'Half of them die', 'c14c': 'Immune for life', 'm12': 'Philadelphia, 1793', 'd09a': 'About 1 in 10 died',
 'c16b': '20,000 fled', 'c16c': 'Bleeding made it worse', 'n08': 'Dr Benjamin Rush', 'n09': 'Richard Allen and Absalom Jones',
 'n11': 'Saint-Domingue, 1802', 'n12': 'They had won their freedom', 'c19b': 'Waiting for the rains',
 'c19c': 'The fever tore through the French', 'c19d': 'General Leclerc died, 1802', 'n13': 'Haiti, 1804: independence',
 'n04': 'Paris, 1803', 'd10a': 'The Louisiana Purchase', 'c22a': 'The American South, 1878', 'd11a': 'Up the Mississippi', 'm18': 'Memphis, 1878', 'c22c': 'A city emptied',
 'd12a': 'Bad air? Dirty sheets?', 'n24': 'Burning tar to clean the air', 'c23a': 'Havana, 1881: Carlos Finlay', 'n14': 'Nobody believed him',
 'm21': 'Havana, 1900: Walter Reed', 'c24a': 'The dirty-sheets hut', 'm22': 'Nobody got sick', 'c25a': 'The mosquito was the answer', 'c25b': 'Clara Maass',
 'n16': 'Havana, 1901', 'n15': 'She died at 25. Finlay was right', 'c27a': 'William Gorgas', 'd13a': 'Lids, oil and screens', 'c27b': 'Gone from Havana',
 'c28a': 'Panama, 1880s', 'n17': 'About 20,000 workers died', 'n18': 'Panama, 1905: the mosquito brigades', 'c28b': '1914: the canal opens',
 'c30a': 'New York, 1937: Max Theiler', 'd14a': 'One shot, protected for life', 'm25': 'The yellow card', 'm27': 'Forests of Africa and South America', 'm28': 'Vaccination day',
 'd15a': 'Exhaustion, then immunity', 'd16a': 'He redrew the map', 'c32a': 'Stop the insect, stop the disease',
 'd17a': 'Today',  'c35a': 'In cities worldwide', 'n19': 'Dengue, Zika, yellow fever',
 'n20': 'London, 1824', 'n21': 'Fiji, 1875'}
keep = [x for x in T['texts'] if x['text'].isupper() or x['text'] in ('What He Does to You', 'What He Leaves Behind')]
for x in keep:
    if x['text'] in ('What He Does to You', 'What He Leaves Behind'): x['y'] = 985; x['size'] = 60
    if x['text'] == 'NEXT TIME': x['x'], x['y'] = 1480, 120
    if x['text'] == 'SUBSCRIBE': x['x'], x['y'] = 1480, 215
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
SCHEME = lambda im: im[0] == 'd' or im == 'n19'
for i, s in enumerate(shots):
    a, b = MOV[i % 5]
    if SCHEME(s['img']): a, b = (.5, .5, 1.0), (.5, .5, 1.02)
    s['from'], s['to'] = list(a), list(b)
# ---- atmosphere ----
ATMO = {
 'sun': 'm05 m06 m07 m08 m11 m12 m13 m14 m16 m21 m22 m26 m27 m28 m29 n01 c01a c03a n03 c04a c06a c08a c09a c10a c10b c11a n06 c12a n07 c14c c14d c16a c16b n09 n10 c19a n11 n12 c20a n13 c22a c22c c23a n14 c24b c25b n15 c27a c27b c28b n18 c29a c32a c34a c35a n21 c01b n05 c17a c33a c36a c37a n04 n08'.split(),
 'dust': 'm12 m13 m18 m19 m11 n01 c03a n03 c16a c16b c22a c22c c24a c28a n17 c36a'.split(),
 'rain': 'm17 c19b c19c c19d c28a'.split(), 'fog': 'c05a c37a'.split(),
 'embers': 'c18a n24'.split(),
}
for s in shots: s['fx'] = [k for k, v in ATMO.items() if s['img'] in v]
SMOKE = {'m20': [(.62, .5, 1.0, .6)], 'm18': [(.3, .12, .6, .4), (.4, .12, .6, .4)], 'c18a': [(.78, .55, 1.6, .6)], 'n24': [(.69, .46, 1.0, .6), (.38, .5, .6, .6), (.87, .56, 1.1, .6)],
 'c22a': [(.33, .2, .8, .4)], 'c28b': [(.56, .23, .8, .5)], 'n17': [(.25, .3, .5, .4), (.72, .27, .5, .4)],
 'n01': [(.3, .3, .5, .3)], 'c28a': [(.47, .45, .6, .4)], 'c19d': [(.1, .7, .3)], 'n13': [(.36, .53, .25)]}
for s in shots:
    if s['img'] in SMOKE: s['smoke'] = [list(e) for e in SMOKE[s['img']]]
LAB = {  # (text, circle x, circle y, circle r) from HoughCircles on the source picture; label sits centred above its number
 'd02a': [('bacterium', .17, .242, .045), ('virus', .421, .376, .048), ('mosquito', .723, .219, .043)],
 'd03a': [('bite', .095, .247, .05), ('a week', .35, .247, .045), ('virus inside', .555, .247, .045), ('passes on', .827, .247, .045)],
 'd12a': [('bad air?', .055, .173, .057), ('dirty sheets?', .404, .173, .057), ('the mosquito', .753, .173, .057)],
 'd13a': [('lids', .144, .269, .051), ('oil', .479, .274, .053), ('screens', .848, .188, .048)],
 'd14a': [('vaccine', .142, .21, .059), ('one shot', .465, .207, .059), ('for life', .833, .215, .059)],
 'd16a': [('Haiti', .158, .186, .045), ('Louisiana', .494, .186, .045), ('Panama', .838, .186, .045)]}
CW = .0122
def place(t, ax, ay, side):
    w = len(t) * CW
    if side == 'r': return ax + .06 + w / 2, ay
    if side == 'l': return ax - .06 - w / 2, ay
    if side == 'b': return ax, ay + .11
    return ax, ay - .11
for s in shots:
    if s['img'] in LAB: s['labels'] = [{'x': max(x, .02 + len(a) * CW / 2), 'y': round(y - r - .052, 3), 't': a, 's': 42} for a, x, y, r in LAB[s['img']]]
# ---- mosquitoes ----
bugs = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k in ('C04', 'L04', 'L16', 'L22', 'T03'):
        sh_ = next(x for x in shots if x['t0'] - .01 <= v['t'] + .3 < x['t1'])
        bugs.append({'t0': v['t'] + .3, 't1': sh_['t1'], 'n': 2 + len(bugs) % 2, 'seed': len(bugs) + 11, 'size': 150})
for s in shots:
    if s['img'] in ('c08a', 'c08b', 'c11a', 'c36a', 'm06', 'm29', 'm07'):
        bugs.append({'t0': s['t0'] + .1, 't1': s['t1'], 'n': 2 if s['img'] != 'c08b' else 3, 'seed': int(s['t0']) + 5, 'size': 135})
T['shots'] = shots; T['lice'] = bugs; T['louse_png'] = 'assets/plague/ep12/mosquito.png'; T['bug_fly'] = True
T['sfx'] = [e for e in T['sfx'] if e['kind'] in ('drone', 'wind', 'boom')]
T['sfx'] += [{'kind': 'buzz', 't': round(b['t0'], 3), 'args': {'d': round(min(3.0, b['t1'] - b['t0']), 2)}, 'gain': .5} for b in bugs]
# ---- villain lines: speech bubble + slow push-in on him ----
BUB = {'c04a': (.8, .2, (.48, .31), (.24, .63)), 'c09a': (.2, .2, (.52, .16), (.38, .7)), 'c13a': (.8, .14, (.5, .21), (.3, .6)),
 'c15a': (.8, .2, (.42, .22), (.3, .6)), 'c18a': (.78, .2, (.36, .36), (.08, .5)), 'c21a': (.85, .15, (.58, .3), (.3, .72)),
 'c26a': (.8, .2, (.48, .13), (.34, .6)), 'c29a': (.8, .2, (.46, .17), (.3, .62)), 'c33a': (.82, .15, (.45, .22), (.25, .62)),
 'c36a': (.2, .17, (.64, .19), (.5, .85))}
VILL = {l.split('|')[0] for l in open('tools/plague/ep12_lines.txt') if l.split('|')[1] == 'YELLOWJACK'}
bubbles = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k not in VILL: continue
    s = next((x for x in shots if x['t0'] - .05 <= v['t'] + .2 < x['t1']), None)
    if not s or s['img'] not in BUB: continue
    ws = [(w[0], round(v['t'] + w[1], 3)) for w in LW[v['file']]]
    txt = [l.split('|')[2].strip() for l in open('tools/plague/ep12_lines.txt') if l.split('|')[0] == k][0]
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
    x, y, mouth, avoid = BUB[s['img']]
    bubbles.append({'t0': round(out[0][1] - .05, 3), 't1': round(s['t1'] - .1, 3), 'words': out, 'x': x, 'y': y, 'mouth': list(mouth), 'avoid': list(avoid)})
    s['from'], s['to'] = [.5, .5, 1.0], [.45 if x > .5 else .55, .45, 1.09]
T['bubbles'] = bubbles
# soft whoosh on every other cut (not inside villain bubbles)
for k in range(1, len(shots)):
    t = shots[k]['t0']
    if k % 2 == 0 and not any(b['t0'] - .3 < t < b['t1'] + .3 for b in bubbles):
        T['sfx'].append({'kind': 'whoosh', 't': round(t - .2, 3), 'args': {'d': .4}, 'gain': .14})
json.dump(T, open('tools/plague/ep12_timeline_v2.json', 'w'), indent=1)
L = sorted(s['t1'] - s['t0'] for s in shots)
print('shots', len(shots), 'min', round(L[0], 2), 'avg', round(sum(L) / len(L), 2), 'max', round(L[-1], 2))
print('long:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] > 5.5])
print('short:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] < 1.5])
