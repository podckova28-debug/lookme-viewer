# prints Higgsfield batch requests for generated shots [a, b) (indices into the generate-list)
import json, sys, shots
gen = [(i, s) for i, s in enumerate(shots.SHOTS) if not s[2].startswith("REUSE")]
a, b = int(sys.argv[1]), int(sys.argv[2])
out = []
for i, (ln, k, p, r) in gen[a:b]:
    params = {"model": "gpt_image_2_5", "quality": "low", "aspect_ratio": "16:9", "prompt": shots.STYLE + p}
    if r.strip():
        params["medias"] = [{"value": shots.REF[c], "role": "image_references"} for c in r.split()]
    out.append({"index": i, "params": params})
print(json.dumps(out, ensure_ascii=False))
