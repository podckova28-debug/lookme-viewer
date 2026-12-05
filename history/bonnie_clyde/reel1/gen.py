# vertical (9:16) frames for the Bonnie & Clyde short, same style and characters as the long video
import json, sys
sys.path.insert(0, "/home/user/lookme-viewer/history/bonnie_clyde")
from shots import STYLE, NEG, BON, CLY, FORD, CHAR
YOU = "a simple white round-headed stick figure with dot eyes (as in reference image), a 1930s gas-station attendant with a small white peaked cap, a blue-and-white striped shirt and a bow tie, exactly two stick arms and two stick legs"
V = [
 (f"{BON} and {CLY} standing side by side with cocky grins; next to them a green Robin Hood hat with a feather crossed out with a big red X", "not Robin Hoods", ["bonnie", "clyde"]),
 ("an empty old tin collection can with a paper label reading exactly 'FOR THE POOR', a single cobweb on it; still life, objects only: no people, no faces, no hands", "$0", []),
 (f"{CLY} pointing a pistol at {YOU} who has his hands up in front of an old red gas pump", "gas stations", ["clyde", "you"]),
 ("a few crumpled dollar bills and three coins on a worn wooden counter; still life, objects only: no people, no faces, no hands", "a few dollars", []),
 (f"{YOU} scratching his cap, a big question mark above his head", "legends?", ["you"]),
 ("an old 1930s box camera and two rolls of film on a wooden table in an empty room; still life, objects only: no people, no faces, no hands", "1933", []),
 (f"a black-and-white photograph with a white border of {BON} with a cigar in her mouth and one foot on the front bumper of {FORD}", "the photo", ["bonnie", "ford"]),
 (f"{BON} holding a cigar at arm's length and laughing, a tiny puff of smoke", "a joke", ["bonnie"]),
 ("a tall stack of 1930s newspapers, the top one with the big headline reading exactly 'CIGAR SMOKING GUN GIRL'; still life, objects only: no people, no faces, no hands", "everywhere", []),
 (f"{BON} and {CLY} as two broke kids sitting on the running board of {FORD}, a 'WANTED' paper poster with their faces pinned on the car door", "famous", ["bonnie", "clyde", "ford"]),
 ("a glamorous 1960s Hollywood movie poster of an invented beautiful gangster couple (generic invented faces, not resembling any real actor), sparkles around it, no text on the poster; still life, objects only", "1967", []),
 (f"{BON} and {CLY} laughing, each holding up a newspaper with their own photo on the front page", "publicity", ["bonnie", "clyde"]),
]
NOTE = (" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
        "the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it.")
R = []
for i, (d, n, refs) in enumerate(V, 1):
    p = STYLE + d + "." + NOTE.format(n=n) + (" Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure." if "stick figure" in d else " No stick figures.")
    p += " Vertical composition, the drawing in the lower three quarters, keep the top quarter empty white. Only what is described: do not add extra people or objects."
    if refs: p += " Reference images show the named people and the car: draw each with exactly that face, hair, clothes and shape."
    if "objects only" not in d: p += NEG
    q = {"model": "gpt_image_2_6", "aspect_ratio": "9:16", "use_unlim": False, "prompt": p}
    if refs: q["medias"] = [{"role": "image_references", "value": CHAR[r]} for r in refs]
    R.append({"index": i, "params": q})
json.dump({"a": R[:6], "b": R[6:]}, open(sys.argv[1], "w")); print(len(R))
