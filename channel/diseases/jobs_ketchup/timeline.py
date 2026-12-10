"""Deadly jobs: one frame per VO line, quick settle, section pauses, music.
python3 timeline.py -> timeline.json ; build_whatif.py timeline.json out.mp4"""
import json, os, wave
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
VO = 'voices/jobs_ketchup/fast'
def dur(i):
    w = wave.open(os.path.join(REPO, VO, i + '.wav')); return w.getnframes() / w.getframerate()
ids = [l.split('|')[0] for l in open(os.path.join(REPO, 'voices/jobs_ketchup/lines.txt')) if l.strip()]
import numpy as np, soundfile as sf
def cut_points(i, d, n):
    """n switch times inside clip i: middles of pauses (>=0.12 s) closest to equal splits; fallback to equal splits"""
    if n == 0: return []
    w, sr = sf.read(os.path.join(REPO, VO, i + '.wav'), dtype='float32'); w = w if w.ndim == 1 else w.mean(1)
    env = np.convolve(np.abs(w), np.ones(int(.02 * sr)) / int(.02 * sr), 'same') < .01
    gaps, j = [], 0
    while j < len(env):
        if env[j]:
            k = j
            while k < len(env) and env[k]: k += 1
            if (k - j) / sr >= .12 and j > 0 and k < len(env): gaps.append((j + k) / 2 / sr)
            j = k
        else: j += 1
    out = []
    for q in range(1, n + 1):
        target = d * q / (n + 1); best = min(gaps, key=lambda g: abs(g - target), default=None)
        out.append(best if best is not None and abs(best - target) < d * .25 and best not in out else target)
    return sorted(out)
shots, vo, marks = [], [], {}
ROLE = {l.split('|')[0]: l.split('|')[1] for l in open(os.path.join(REPO, 'voices/jobs_ketchup/lines.txt')) if l.strip()}
ANIM = {   # a few moments that get their own motion
 'c03': {'wiggle': .4},                      # chills
 'd04': {'wiggle': .4},                      # hatter's shakes
 'e05': {'jolt': [[.3, 3]]},                 # pop
 'f05': {'wiggle': .4},                      # fever
}
t = 0.3
for k, i in enumerate(ids):
    if k and i[0] != ids[k - 1][0]: t += .28            # chapter break: 0.5 s total, as in the food channel
    if i[0] not in marks: marks[i[0]] = t
    d = dur(i); seg = d + .22   # audio-driven, like ketchup: 0.22 s between lines, no minimum
    vo.append({'file': f'{VO}/{i}.wav', 't': round(t + .03, 3)})
    imgs = [i] + [i + c for c in 'xyz' if os.path.exists(os.path.join(HERE, 'f', i + c + '.jpg'))]
    cuts = [0.0] + cut_points(i, d, len(imgs) - 1)            # extra frames switch on at pauses inside the line
    for m, img in enumerate(imgs):
        sh = {'img': img, 'from': [.5, .5, 1.0], 'to': [.5, .5, 1.0], 'settle': .25, 't0': round(t + cuts[m], 3), 't1': round(t + seg, 3),
              'pop': .38, 'float': 1.2, 'phase': (k + m) * 1.7}   # sticker motion: springy pop-in, then a gentle bob
        sh.update(ANIM.get(img, {}))
        shots.append(sh)
    t += seg
shots[0]['t0'] = 0.0
for a, b in zip(shots, shots[1:]): a['t1'] = b['t0']
TOTAL = round(t + 1.5, 3); shots[-1]['t1'] = TOTAL; shots[-1]['fade_out'] = 1.0
G = .2
music = [{'file': 'channel/diseases/music/main_theme.mp3', 't0': 0, 't1': 'ALL', 'gain': G, 'fade_in': 1.0, 'fade_out': 3}]   # main channel theme, quiet
spec = {'base': 'channel/diseases/jobs_ketchup/f', 'fade_in': .3, 'music': music, 'shots': shots, 'texts': [], 'vo': vo, 'sfx': [], 'duration': TOTAL, 'vignette': 0}
json.dump(spec, open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print(len(shots), 'shots', f'{TOTAL:.1f} s')
for c, s in marks.items(): print(c, f'{int(s // 60)}:{int(s % 60):02d}')
