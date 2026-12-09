"""Sailors diseases (food-and-drinks format): one frame per VO line, quick settle (no zoom), section pauses, music.
python3 timeline.py -> timeline.json ; build_whatif.py timeline.json out.mp4"""
import json, os, wave
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
VO = 'voices/sailors_ketchup/fast'
def dur(i):
    w = wave.open(os.path.join(REPO, VO, i + '.wav')); return w.getnframes() / w.getframerate()
ids = [l.split('|')[0] for l in open(os.path.join(REPO, 'voices/sailors_ketchup/lines.txt')) if l.strip()]
shots, vo, marks = [], [], {}
ROLE = {l.split('|')[0]: l.split('|')[1] for l in open(os.path.join(REPO, 'voices/sailors_ketchup/lines.txt')) if l.strip()}
ANIM = {   # a few moments that get their own motion
 'b02': {'jolt': [[.4, 7]]},                  # hauling rope in the heat
 'c04': {'wiggle': 1.6},                      # cramps
 'd05': {'wiggle': 1.6},                      # wobbly legs
 'f04': {'wiggle': 1.4},                      # scratching
 'g05': {'wiggle': 1.8},                      # malaria shivers
 'h02': {'jolt': [[.3, 10]]},                 # cannonball
 'l02': {'jolt': [[.5, 9]]},                  # the last stitch
}
t = 0.3
for k, i in enumerate(ids):
    if k and i[0] != ids[k - 1][0]: t += .28            # chapter break: 0.5 s total, as in the food channel
    if i[0] not in marks: marks[i[0]] = t
    d = dur(i); seg = d + .22   # audio-driven, like ketchup: 0.22 s between lines, no minimum
    vo.append({'file': f'{VO}/{i}.wav', 't': round(t + .03, 3)})
    sh = {'img': i, 'from': [.5, .5, 1.0], 'to': [.5, .5, 1.0], 'settle': .25, 't0': round(t, 3), 't1': round(t + seg, 3),
          'pop': .38, 'float': 4.0, 'phase': k * 1.7}          # sticker motion: springy pop-in, then a gentle bob
    if ROLE.get(i) == 'LADY': sh['float'] = 7.0     # the villain sways a bit more
    sh.update(ANIM.get(i, {}))
    shots.append(sh)
    t += seg
shots[0]['t0'] = 0.0
for a, b in zip(shots, shots[1:]): a['t1'] = b['t0']
TOTAL = round(t + 1.5, 3); shots[-1]['t1'] = TOTAL; shots[-1]['fade_out'] = 1.0
G = .2
music = [{'file': 'channel/diseases/music/main_theme.mp3', 't0': 0, 't1': 'ALL', 'gain': G, 'fade_in': 1.0, 'fade_out': 3}]   # main channel theme, quiet (user: tavern bed sounded odd)
spec = {'base': 'channel/diseases/sailors_ketchup/f', 'fade_in': .3, 'music': music, 'shots': shots, 'texts': [], 'vo': vo, 'sfx': [], 'duration': TOTAL, 'vignette': 0}
json.dump(spec, open(os.path.join(HERE, 'timeline.json'), 'w'), indent=1)
print(len(shots), 'shots', f'{TOTAL:.1f} s')
for c, s in marks.items(): print(c, f'{int(s // 60)}:{int(s % 60):02d}')
