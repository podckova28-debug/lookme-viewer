# close every gap between voice lines to a fixed beat, measured on actual speech (not file edges)
import json, numpy as np, soundfile as sf
T = json.load(open('tools/plague/ep12_timeline_trim.json'))
VILL = {l.split('|')[0] for l in open('tools/plague/ep12_lines.txt') if l.split('|')[1] == 'YELLOWJACK'}
def speech(f):
    x, sr = sf.read(f); x = x if x.ndim == 1 else x.mean(1)
    on = np.where(np.abs(x) > .01)[0]; return on[0] / sr, on[-1] / sr
vs = sorted(T['vo'], key=lambda v: v['t']); anch = [(0, 0)]; cur = None
for i, v in enumerate(vs):
    a, b = speech(v['file']); s0, e0 = v['t'] + a, v['t'] + b
    k = v['file'].split('/')[-1][:-4]; pk = vs[i - 1]['file'].split('/')[-1][:-4] if i else ''
    if cur is None: ns = s0
    else:
        og = s0 - pe0
        gap = .3 if (k in VILL or pk in VILL) else .4
        if og > 1.8: gap = 2.0 if k == 'L01' else .7       # title card / chapter breath
        ns = cur + gap
    anch += [(s0, ns), (e0, ns + (e0 - s0))]
    v['t'] = round(ns - a, 3); cur = ns + (e0 - s0); pe0 = e0
end_old = T['duration']; anch.append((end_old, cur + 5.0))
A = np.array(anch); M = lambda t: float(np.interp(t, A[:, 0], A[:, 1]))
for s in T['shots'] + T['texts']: s['t0'] = round(M(s['t0']), 3); s['t1'] = round(M(s['t1']), 3)
for e in T['sfx']:
    e['t'] = round(M(e['t']), 3)
    if 'd' in e.get('args', {}) and e['args']['d'] > 100: e['args']['d'] = round(cur + 5, 3)
for m in T['music']:
    m['t0'] = round(M(m['t0']), 3)
    if m['t1'] != 'ALL': m['t1'] = round(M(m['t1']), 3)
T['duration'] = round(cur + 5.0, 3)
json.dump(T, open('tools/plague/ep12_timeline_trim.json', 'w'), indent=1)
print('old', round(end_old, 1), 'new', T['duration'])
