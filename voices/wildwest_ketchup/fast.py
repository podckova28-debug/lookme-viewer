"""wavs/ -> fast/: 1.08x tempo (as in the long videos), internal pauses longer than 0.28 s cut down to 0.28 s."""
import os, subprocess, numpy as np, soundfile as sf
os.makedirs('fast', exist_ok=True)
for f in sorted(os.listdir('wavs')):
    if not f.endswith('.wav'): continue
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'wavs/{f}', '-filter:a', 'atempo=1.08', '-ar', '24000', 'fast/_t.wav'], check=True)
    w, sr = sf.read('fast/_t.wav', dtype='float32')
    env = np.convolve(np.abs(w), np.ones(int(.02 * sr)) / int(.02 * sr), 'same'); quiet = env < .01
    out, i, n, keep = [], 0, len(w), int(.28 * sr)
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            out.append(w[i:i + min(j - i, keep)] if 0 < i and j < n else w[i:j]); i = j
        else:
            j = i
            while j < n and not quiet[j]: j += 1
            out.append(w[i:j]); i = j
    x = np.concatenate(out); sf.write(f'fast/{f}', x, sr); print(f, round(len(w) / sr, 2), '->', round(len(x) / sr, 2))
os.remove('fast/_t.wav')
