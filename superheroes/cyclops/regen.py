# prints Higgsfield batch requests to re-draw frames that failed the strict anatomy QA
# usage: python3 regen.py 1 4 8 ...   (indices into shots.SHOTS)
import json, sys, shots
FIX = (" ANATOMY IS CRITICAL: draw every hand carefully and clearly — each visible hand has one thumb and four separate fingers, "
       "no fused, melted, missing or extra fingers, no extra hands or arms, every hand attached to its own arm; feet normal. "
       "Glove colours stay consistent on both hands.")
VISOR = (" The red visor glows only at its front lens: no red glow, streak or beam at the sides, temples or back of the head.")
NOTE = {
    1: " The gloved hand holding the bread clearly shows a thumb and four fingers.",
    4: " Each grey teammate has exactly two arms and grey gloves on both hands with clearly separate fingers; the four figures walk in a staggered line with clear space between them, their feet and boots never overlapping.",
    34: " The boy has bare hands (no gloves) and wears a small brown parachute harness; his green jacket is zipped closed.",
    35: " His hands are bare. The parachute lying on the ground beside him is scorched, with burnt holes and a wisp of smoke.",
    44: " The hand resting on the counter is a clearly drawn yellow glove with one thumb and four fingers.",
    47: " No red glow anywhere except the front lens of the visor; the back of his head, his ear and his hair show no red at all. The inspector holds his clipboard with both of his own hands and holds no pen; there is no other hand anywhere.",
    8: " No beam at all, the visor just glows softly at the front.",
    49: " His gloves are normal and solid, nothing dripping or melting.",
    73: " The woman under the table has exactly two arms and two hands, both clearly hers.",
    98: " Both of his hands are in yellow gloves.",
    59: " Each dancer has exactly two arms; each dancer has both arms raised high above the head, and no other arms or hands near them.",
    53: " The hero and the bride stand side by side facing the priest, NOT holding hands: the bride holds a small bouquet with both hands, the hero's arms hang at his sides.",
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
