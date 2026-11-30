"""Smallpox Short #1 ("A cow beat smallpox"): one native 9:16 frame per VO line, in the ketchup-reel format."""
import json
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm dusty rose and old-gold accents; "
      "tall vertical picture: the subject is big and drawn in the lower three quarters, the top quarter is plain empty white; cut out on white. ")
PP = "Every person has exactly one head, two arms, two hands with five fingers, two legs; hands clearly drawn. "
COW = "Blossom the cow: a friendly brown-and-white English dairy cow with a little brass bell on a leather collar, "
JEN = "Edward Jenner: an 18th-century English country doctor with grey hair tied back, a dark blue coat and a white cravat, "
BOY = "James: an 8-year-old 18th-century English boy with messy brown hair, a white shirt and a brown waistcoat, "
MAID = "a cheerful 18th-century English milkmaid in a white bonnet and apron, "
SP = ("Smallpox as a villain: a smug 18th-century aristocrat with a tall curly powdered wig, a pale face covered in small red pockmarks and two black beauty patches, "
      "a lace jabot, a dark plum velvet frock coat with gold embroidery, ")
NT = " No text anywhere."
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small black tricorn hat, ")
F = [
 ('s00', None),   # v1 frame: cow with the HERO stamp
 ('s01', YOU + "fainting backwards in shock in front of a vast field of small simple wooden grave crosses stretching to the horizon, muted grey and brown, a few crows." + NT),
 ('s02', PP + MAID + "posing like a superhero with fists on her hips, chest out, a red cape flowing behind her apron, " + COW.split(':')[1] + "standing proudly beside her." + NT),
 ('s03', PP + MAID + "holding up her hand to show two or three small blisters on it, shrugging casually; " + YOU + "next to her peering at the hand through a magnifying glass, unimpressed." + NT),
 ('s04', None),
 ('s05', None),
 ('s06', PP + JEN + "gently scratching the upper arm of " + BOY + "with a small lancet, the boy wincing bravely; " + YOU + "in the foreground covering his eyes with both mitten hands but peeking between them." + NT),
 ('s07', PP + BOY + "sitting on a wooden chair, nervous, gripping the seat, while " + SP + "looms over him with a sly grin, reaching out; " + YOU + "at the side with his hands on his head and his mouth wide open in horror." + NT),
 ('s08', None),
 ('s09', YOU + "tiptoeing towards a brown-and-white cow with a brass bell, holding a small lancet behind his back; the cow gives him a suspicious side-eye; a big red hand-drawn circle with a diagonal line over the whole scene like a 'no' sign. No text anywhere."),
 ('s10', YOU + "saluting respectfully in front of a large glass display case on an old wood-panelled library wall, the case holds a flattened brown-and-white cow hide, warm lamplight." + NT),
 ('s11', YOU + "looking in surprise at his own upper arm, which has a small round sticking plaster and a few brown-and-white cow spots spreading around it, a tiny cow bell hanging from his tricorn." + NT),
 ('s12', None),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F if p], open('frames_v2.json', 'w'), indent=1)   # None = keep the v1 frame
print(json.dumps([{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F) if p], ensure_ascii=False))
