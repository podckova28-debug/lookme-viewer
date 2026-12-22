# vertical (9:16) comic frames for the Blackbeard short, same style refs and character sheets as the long video
import json, sys
sys.path.insert(0, "/home/user/lookme-viewer/history/blackbeard")
from shots import STYLE, STYLE_REFS, PREF, LOOK, RULES
BB, MAY = "Blackbeard (as in the sheet)", "Robert Maynard (as in the sheet)"
V = [
 f"close-up of {BB} glaring straight at the viewer, grey smoke curling up from slow-burning fuses tucked under his hat, dark stormy sky behind",
 f"chest-level close-up of {BB}: three pairs of flintlock pistols hanging in the leather sling across his crimson coat, smoke drifting down from his hat, his beard braided with red ribbons",
 f"{BB} standing on a ship deck, calmly pointing one pistol up at the sky, three frightened merchant sailors kneeling unharmed in front of him with raised hands",
 f"{BB} sitting relaxed on a wooden barrel on his ship's deck, legs crossed, smirking, a cup in his hand",
 "a frightened merchant captain on his small ship's deck hurriedly lowering the sail by its rope, looking over his shoulder in terror at a big pirate ship approaching through grey smoke, the pirate ship flies a plain black flag",
 f"{BB} emerging from thick grey smoke on a merchant ship's deck, eyes glowing, the merchant crew backing away with their hands up, swords dropped on the deck",
 f"{BB} on his ship's deck opening a wooden chest full of small glass medicine bottles, the low roofs and church steeple of colonial Charleston harbour far behind",
 f"{BB} on the deck of a small sloop at dawn, drawing his cutlass, looking at a small navy sloop coming closer through morning mist; {MAY} stands on that navy sloop",
 f"{BB} and {MAY} fighting with swords on a small ship's deck, blades clashing, powder smoke around them",
 f"{BB} down on one knee on the deck, exhausted, his cutlass slipping from his hand, his hat fallen off, powder smoke; no blood, no wounds",
 "his black tricorn hat lying on wooden deck planks, slow-burning fuses still smoking under its brim, two flintlock pistols beside it; objects only: no people",
 f"close-up of {BB} grinning knowingly at the viewer through curling smoke, one eyebrow raised, dark sky behind",
]
R = []
for i, d in enumerate(V, 1):
    medias = [{"role": "image_references", "value": v} for v in STYLE_REFS]; char = ""
    for n, mid in PREF.items():
        if f"{n} (as in the sheet)" in d:
            medias.append({"role": "image_references", "value": mid})
            char += f"Reference image {len(medias)} shows {n} ({LOOK[n]}): draw him with exactly that face, hair, beard and clothes. "
    if char: char += "Each named person appears ONCE; nobody else in the scene may look like them. "
    p = (STYLE + char + "Every person has exactly two arms, two hands and two legs; hands attached to arms. No gore, no blood, no dead bodies, no wounds. "
         + RULES + "SCENE (vertical 9:16, full-bleed comic panel, main subject in the lower two thirds, the top fifth is calm sky, smoke or plain background): "
         + d + ". No text, no captions, no title, no letters anywhere.")
    R.append({"index": i, "params": {"model": "gpt_image_2_5", "variant": "flare", "quality": "low", "aspect_ratio": "9:16",
                                     "use_unlim": False, "medias": medias, "prompt": p}})
json.dump({"reqs": R}, open(sys.argv[1], "w")); print(len(R))
