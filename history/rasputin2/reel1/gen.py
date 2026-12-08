# vertical (9:16) frames for the Rasputin short, same style and characters as the long video
import json, sys
sys.path.insert(0, "/home/user/lookme-viewer/history/rasputin2")
from shots import STYLE, NEG, RAS, YUS, YOU, CAKES, CHAR
V = [
 (f"{RAS} standing with arms crossed; beside him on the floor a black monk's hood and robe crossed out with a big red X", "not a monk", ["rasputin"]),
 (f"{RAS} standing in front of a small Siberian log hut in the snow, a birch tree behind", "Siberian peasant", ["rasputin"]),
 (f"{RAS} standing calmly on a frozen river, holding a small pink iced cake, a hole in the ice a few steps behind him", "unkillable?", ["rasputin"]),
 (f"{YUS} holding open the door of a yellow palace at night in falling snow, smiling and inviting someone in", "1916", ["yusupov"]),
 (f"{CAKES} and a glass of red wine on a lace table in a candle-lit vaulted basement, a small brown bottle with a skull label beside them; still life, objects only: no people, no faces, no hands", "poison", []),
 (f"{RAS} sitting at a small basement table holding up an empty plate and smiling, an empty wine glass in front of him", "more?", ["rasputin"]),
 (f"{YUS} on a stone basement staircase seen from behind, holding a small pistol, a small comic word 'BANG' in the air; no blood", "bang", ["yusupov"]),
 (f"{RAS} with wide open eyes grabbing the shoulder of a terrified {YUS} who jumps back; no blood", "the dead man?", ["rasputin", "yusupov"]),
 ("a stone bridge over a frozen river at night, a dark black hole in the ice below, falling snow; no people visible", "the river", []),
 ("an old 1917 autopsy report paper with the number 3 circled in red and a big green stamp reading 'NO POISON'; still life, objects only: no people, no faces, no hands", "3 bullets", []),
 (f"{YUS} as an elderly man with white hair telling a story by a fireplace, holding a book titled 'MY STORY'", "one man", ["yusupov"]),
 (f"{YOU} happily eating one of {CAKES}, perfectly fine, crumbs falling", "just cakes", ["you"]),
]
NOTE = (" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
        "the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it.")
R = []
for i, (d, n, refs) in enumerate(V, 1):
    p = STYLE + d + "." + NOTE.format(n=n) + (" Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure." if "stick-figure" in d else " No stick figures.")
    p += " Vertical composition, the drawing in the lower three quarters, keep the top quarter empty white. Only what is described: do not add extra people or objects."
    if refs: p += " Reference images show the named people: draw each with exactly that face, hair and clothes (older where described)."
    if "objects only" not in d: p += NEG
    q = {"model": "gpt_image_2_6", "aspect_ratio": "9:16", "use_unlim": False, "prompt": p}
    if refs: q["medias"] = [{"role": "image_references", "value": CHAR[r]} for r in refs]
    R.append({"index": i, "params": q})
json.dump({"a": R[:6], "b": R[6:]}, open(sys.argv[1], "w")); print(len(R))
