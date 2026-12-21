# ep02 Cholera (remake): one picture per beat, cuts on word gaps, place/time captions on their picture,
# atmosphere per picture, 2-3 flying mosquitoes on some villain lines and water-barrel shots
import json
T = json.load(open('tools/plague/ep02_timeline_trim.json')); LW = json.load(open('out/linewords2.json'))
W = []
for v in T['vo']: W += [(w[0], v['t'] + w[1]) for w in LW[v['file']]]
W3 = []
for v in T['vo']: W3 += [(v['t'] + w[1], v['t'] + w[2]) for w in LW[v['file']]]
REPLACE = {}
SPLIT = {
 'd01a': [('d01a', None), ('s01a', 'anywhere from')],
 'd02a': [('d02a', None), ('s02b', 'for the unlucky'), ('s02a', 'so pale')],
 'd03a': [('s03a', None), ('d03a', 'painful cramps'), ('s03b', 'the skin on')],
 'd07a': [('c14b', None)],
 'd08a': [('c16a', None), ('d08a', 'the killer kind')],
 'd09a': [('d09a', None), ('c27b', 'rising from')],
 'd10a': [('c34b', None)],
 'd11a': [('d11a', None), ('c49b', 'filtered its')],
 'd04a': [('d04a', None), ('a01a', 'as long as')],
 'd05a': [('d05a', None), ('c41b', 'modern sewers'), ('c49b', 'filtered drinking'), ('a02a', 'every time you')],
 'c18a': [('c14a', None), ('c18a', 'ancient texts')],
 'c19a': [('c19a', None), ('c20c', 'and this time')],
 'c42a': [('c42a', None), ('c30a', 'it did what')],
 'c44a': [('c07a', None), ('c44a', 'in 1854'), ('c07b', 'saw comma'), ('c18a', 'hardly anyone')],
 'c46a': [('c32b', None), ('c46a', 'in 1892')],
 'c49c': [('c20c', None), ('c24a', 'in 1851'), ('c49c', 'european states'), ('c36a', 'it was the start')],
 'c26c': [('c26c', None), ('c13b', 'after drinking')],
 'c50a': [('c01b', None), ('c50a', 'the problem')],
 'c38a': [('c38a', None), ('c27a', 'went back')],
 'd13a': [('d13a', None), ('c58a', 'almost always')],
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
RECAP = [('c22a', '200 years seven'), ('c24c', 'a killer that'), ('c41c', 'beaten not by'), ('c51b', 'and a spoonful')]
ra = find('200 years seven', 515, 530); r0 = next(k for k, s_ in enumerate(shots) if s_['t1'] > ra + .3)
if shots[r0]['t0'] < ra - .2: shots[r0]['t1'] = ra; r0 += 1
r1 = next(k for k, s_ in enumerate(shots) if s_['img'] == 'c60a')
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
CAP = {'c01a': 'Broad Street, London, August 1854', 'c02a': '127 dead in three days', 'c04a': 'The water pump on the corner',
 'c07a': 'Vibrio cholerae', 'd01a': 'A few hours to 5 days', 'd02a': 'Rice-water diarrhoea',
 'd03a': 'Cramps, sunken eyes, wrinkled skin', 'c13a': 'Untreated: about half died', 'c14b': 'The Ganges delta',
 'c14c': 'Copepods', 'd08a': 'Bacterium + virus = cholera toxin', 'c18b': 'Bengal', 'c19a': 'Jessore, Bengal, 1817', 'c20b': 'Along the routes of empire',
 'c23a': 'Russia, then Europe', 'c23b': 'Sunderland, October 1831', 'c23c': 'Quebec and New York, 1832', 'c24a': 'Paris, 1832',
 'c25a': 'Cholera riots', 'c26b': 'James K. Polk, 1849', 'c26c': 'Tchaikovsky, St Petersburg, 1893', 'c27a': 'The miasma theory',
 'c28b': 'The Thames', 'c31a': 'Dr John Snow', 'c33b': 'The Broad Street map', 'd10a': 'Brewery, workhouse, the widow',
 'c36b': '8 September 1854', 'c38b': "A baby's nappies, a leaking cesspit", 'c39a': 'John Snow died in 1858', 
 'c41a': 'Joseph Bazalgette', 'c41b': 'More than 1,000 miles of sewers', 'c44a': 'Florence, 1854: Filippo Pacini', 'c45a': 'Robert Koch, 1883',
 'c46a': 'Max von Pettenkofer, Munich, 1892', 'c49a': 'Hamburg, 1892', 'c49b': 'Altona filtered its water', 'c49c': 'Paris, 1851',
 'd12a': 'Dhaka and Calcutta, 1960s', 'c51b': 'Oral rehydration solution', 'c52a': 'Bangladesh, 1971', 'c52b': 'Dr Dilip Mahalanabis', 'c53a': 'The Lancet', 'c55a': 'Vaccines and antibiotics', 'c56a': 'Sulawesi, Indonesia, 1961',
 'c57a': 'Haiti, 2010', 'c57b': 'Yemen, 2016 to 2021', 'c58a': 'Where there is no clean water'}
CH = ('WHAT HE DOES TO YOU', 'WHAT HE LEAVES BEHIND')
INFRAME = ('1817 – 2026', '20 L', 'THE BLUE', 'DEATH', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', '1830', 'THE PUMP', 'WATER', 'SALT', 'SUGAR', '30%', '<4%')
keep = [x for x in T['texts'] if x['text'] in ('CHOLERA', 'NEXT TIME', 'SUBSCRIBE', 'THE GREAT STINK') + CH + INFRAME]   # titles + words drawn into the pictures
for x in keep:   # in-picture words live only on their own picture
    if x['text'] in INFRAME[1:]:
        sh_ = next(s_ for s_ in shots if s_['t0'] <= (x['t0'] + x['t1']) / 2 < s_['t1'])
        x['t0'] = max(x['t0'], sh_['t0'] + .1); x['t1'] = min(x['t1'], sh_['t1'] - .1)
num = [x for x in keep if x['text'] in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII') and x['t0'] > 480]
rc = next(s_ for s_ in shots if s_['img'] == 'c22a' and s_['t0'] > 520)   # recap 'seven pandemics' shows the numerals again
keep += [dict(x, t0=round(rc['t0'] + .15 + .12 * k, 3), t1=round(rc['t1'] - .1, 3)) for k, x in enumerate(num)]
for x in keep:
    if x['text'] in CH: x['text'] = x['text'].title().replace(' To ', ' to '); x['y'] = 985; x['size'] = 60; x.pop('style', None)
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
SCHEME = lambda im: im[0] == 'd' or im in ('c10a', 'c09a', 's03a', 'c42a', 'c38b', 'c33b', 'c52c', 'c49b', 'a02a')
for i, s in enumerate(shots):
    a, b = MOV[i % 5]
    if SCHEME(s['img']): a, b = (.5, .5, 1.0), (.5, .5, 1.02)
    s['from'], s['to'] = list(a), list(b)
for s in shots:   # pictures with words drawn on them stay still, so the words stay on their frames
    if s['img'] in ('c22a', 'c12c', 'c51b', 'c52c', 'c10b', 'c23a', 'c33b'): s['from'], s['to'] = [.5, .5, 1.0], [.5, .5, 1.0]
# ---- atmosphere ----
NIGHT = 'c01a c01b c01c c02a c02b c03a c04a c04b c05a c06a c07a c07c c08a c09b c10b c11a s04a c12a c12b c12c c13a c13b c15a c17a c18a c18b c19a c20a c20c c21a c22a c23a c23b c23c c24a c24b c24c c25a c25b c26a c26b c26c c26d c27a c27b c28a c28b c29a c30a c30b c31a c31b c32a c32b c33a c34a c34b c35a c36a c36b c37a c38a c39a c40a c40b c41a c41b c41c c43a c44a c45a c45b c46a c47a c48a c49a c49c c49d c51a c51b c52b c53a c54a c55a a03a c59a c60a s01a s02a s02b a01a c56a c57a c57b'.split()
ATMO = {
 'flicker': NIGHT,
 'rain': 'c01a c01c c02a c03a c04a c04b c05a c06a c08a c09b c11a s04a c13a c15a c17a c24b c25a c26a c26d c28b c29a c33a c36b c37a c38a c47a a03a c59a c12c'.split(),
 'fog': 'c01c c02b c06a c18b c19a c23b c23c c24a c28a c33a c40a c49a c52a'.split(),
 'embers': 'c30a c25a'.split(),
}
for s in shots: s['fx'] = [k for k, v in ATMO.items() if s['img'] in v]
SMOKE = {'c30a': [(.63, .32, .9, .5)], 'c02b': [(.3, .25, .6, .5), (.52, .3, .5, .5)], 'c28a': [(.3, .15, .5, .5)], 'c41c': [(.75, .2, .6, .4)]}
for s in shots:
    if s['img'] in SMOKE: s['smoke'] = [list(e) for e in SMOKE[s['img']]]
LAB = {}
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
    if False:
        bugs.append({'t0': s['t0'] + .1, 't1': s['t1'], 'n': 1 if s['img'] == 'c06a' else 2, 'seed': int(s['t0']) + 5, 'size': 70})
T['shots'] = shots; T['lice'] = bugs; T['louse_png'] = 'assets/plague/ep12/mosquito.png'; T['bug_fly'] = True
T['sfx'] = [e for e in T['sfx'] if e['kind'] in ('drone', 'wind', 'boom')]
T['sfx'] += [] and [{'kind': 'buzz', 't': round(b['t0'], 3), 'args': {'d': round(min(3.0, b['t1'] - b['t0']), 2)}, 'gain': .5} for b in bugs]
# ---- villain lines: speech bubble + slow push-in on him ----
BUB = {'c03a': (.8, .22, (.44, .2), (.28, .66)), 'c05a': (.82, .22, (.45, .24), (.2, .6)), 'c08a': (.82, .22, (.51, .17), (.38, .66)),
 'c11a': (.83, .3, (.49, .15), (.3, .66)), 's04a': (.2, .25, (.49, .18), (.38, .62)), 'c15a': (.82, .22, (.48, .25), (.2, .64)),
 'c17a': (.18, .25, (.54, .17), (.33, .72)), 'c21a': (.8, .62, (.4, .2), (.2, .66)), 'c26a': (.75, .25, (.34, .2), (.18, .52)),
 'c26d': (.82, .45, (.46, .17), (.25, .72)), 'c29a': (.8, .25, (.3, .18), (.15, .62)), 'c35a': (.17, .22, (.49, .15), (.33, .64)),
 'c37a': (.82, .25, (.45, .15), (.3, .66)), 'c43a': (.15, .22, (.44, .17), (.3, .62)), 'c47a': (.18, .25, (.5, .17), (.33, .66)),
 'c49d': (.87, .5, (.48, .28), (.18, .76)), 'c54a': (.85, .25, (.42, .22), (.08, .7)), 'a03a': (.78, .25, (.4, .14), (.25, .52)),
 'c59a': (.83, .2, (.47, .17), (.3, .75))}
VILL = {l.split('|')[0] for l in open('tools/plague/ep02_lines.txt') if l.split('|')[1] == 'CHOLERA'}
bubbles = []
for v in T['vo']:
    k = v['file'].split('/')[-1][:-4]
    if k not in VILL: continue
    s = next((x for x in shots if x['t0'] - .05 <= v['t'] + .2 < x['t1']), None)
    if not s or s['img'] not in BUB: continue
    ws = [(w[0], round(v['t'] + w[1], 3)) for w in LW[v['file']]]
    txt = [l.split('|')[2].strip() for l in open('tools/plague/ep02_lines.txt') if l.split('|')[0] == k][0]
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
    if len(orig) == len(ws): out = [(o, tw) for o, (_, tw) in zip(orig, ws)]   # same word count: take the script's own spelling
    x, y, mouth, avoid = BUB[s['img']]
    bubbles.append({'t0': round(out[0][1] - .05, 3), 't1': round(s['t1'] - .1, 3), 'words': out, 'x': x, 'y': y, 'mouth': list(mouth), 'avoid': list(avoid)})
    s['from'], s['to'] = [.5, .5, 1.0], [.45 if x > .5 else .55, .45, 1.09]
T['bubbles'] = bubbles
# soft whoosh on every other cut (not inside villain bubbles)
for k in range(1, len(shots)):
    t = shots[k]['t0']
    if k % 2 == 0 and not any(b['t0'] - .3 < t < b['t1'] + .3 for b in bubbles):
        T['sfx'].append({'kind': 'whoosh', 't': round(t - .2, 3), 'args': {'d': .4}, 'gain': .14})
json.dump(T, open('tools/plague/ep02_timeline_v2.json', 'w'), indent=1)
L = sorted(s['t1'] - s['t0'] for s in shots)
print('shots', len(shots), 'min', round(L[0], 2), 'avg', round(sum(L) / len(L), 2), 'max', round(L[-1], 2))
print('long:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] > 5.5])
print('short:', [(s['img'], round(s['t1'] - s['t0'], 1)) for s in shots if s['t1'] - s['t0'] < 1.5])
