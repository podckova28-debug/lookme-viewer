# prints Higgsfield batch requests to re-draw frames that failed the strict anatomy QA
# usage: python3 regen.py 1 4 8 ...   (indices into shots.SHOTS)
import json, sys, shots
FIX = (" ANATOMY IS CRITICAL: draw every hand carefully and clearly — each visible hand has one thumb and four separate fingers, "
       "no fused, melted, missing or extra fingers, no extra hands or arms, every hand attached to its own arm; feet normal. "
       "Glove colours stay consistent on both hands.")
VISOR = (" The red visor glows only at its front lens: no red glow, streak or beam at the sides, temples or back of the head.")
NOTE = {
    1: " The gloved hand holding the bread clearly shows a thumb and four fingers.",
    4: " Each grey teammate has exactly two arms and grey gloves on both hands.",
    8: " No beam at all, the visor just glows softly at the front.",
    49: " His gloves are normal and solid, nothing dripping or melting.",
    73: " The woman under the table has exactly two arms and two hands, both clearly hers.",
    98: " Both of his hands are in yellow gloves.",
    125: " Every person's hands are clearly drawn with five fingers.",
}
out = []
for i in map(int, sys.argv[1:]):
    ln, k, p, r = shots.SHOTS[i]
    hero = "red-visor hero" in p
    params = {"model": "gpt_image_2_5", "quality": "low", "aspect_ratio": "16:9",
              "prompt": shots.STYLE + p + NOTE.get(i, "") + FIX + (VISOR if hero else "")}
    if r.strip():
        params["medias"] = [{"value": shots.REF[c], "role": "image_references"} for c in r.split()]
    out.append({"index": i, "params": params})
print(json.dumps(out, ensure_ascii=False))
