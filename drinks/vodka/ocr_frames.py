# Reads the handwritten notes on every frame (EasyOCR) -> frames/ocr.json {frame: [[text, conf, x0, y0, x1, y1], ...]}
# Run with the chatterbox venv (has torch): cb/bin/python -I ocr_frames.py <frames_dir>
import sys, json, glob, os, easyocr
d = sys.argv[1]
r = easyocr.Reader(["en"], gpu=False, verbose=False)
out = {}
for p in sorted(glob.glob(f"{d}/f*.png")):
    k = int(os.path.basename(p)[1:-4])
    res = r.readtext(p)
    out[k] = [[t, float(c), int(min(x for x, y in b)), int(min(y for x, y in b)), int(max(x for x, y in b)), int(max(y for x, y in b))] for b, t, c in res]
    print(k, [x[0] for x in out[k]], flush=True)
json.dump(out, open(f"{d}/ocr.json", "w"), indent=0)
