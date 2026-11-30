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
F = [
 ('s00', COW + "standing proudly, chest out, looking at the viewer; across the cow a big slanted red rubber-stamp mark with the single word 'HERO' in bold capital letters. No other text."),
 ('s01', "a vast field of small simple wooden grave crosses stretching to the horizon, solemn, muted grey and brown, a few crows." + NT),
 ('s02', PP + MAID + "holding a wooden milk pail, putting one finger to her lips with a secretive smile, " + COW.split(':')[1] + "peeking from behind her." + NT),
 ('s03', PP + MAID + "sitting on a three-legged stool milking the brown-and-white cow; close-up on her hand with two or three small blisters, not gory." + NT),
 ('s04', PP + SP + "bouncing off the smiling milkmaid with a perfectly smooth clear face as if she were made of rubber, he tumbles backwards in shock, motion lines." + NT),
 ('s05', PP + JEN + "in his study holding up a small lancet, eyes wide with a mad bright idea, a little lightbulb above his head." + NT),
 ('s06', PP + JEN + "gently scratching the upper arm of " + BOY + "with a small lancet, the boy wincing bravely, the milkmaid with a bandaged hand watching." + NT),
 ('s07', PP + BOY + "sitting on a wooden chair, nervous, gripping the seat, while " + SP + "looms over him from behind with a sly grin, reaching out." + NT),
 ('s08', PP + BOY + "grinning and healthy with clear skin, shrugging with both hands up; " + SP + "behind him staring in disbelief, his jaw dropped." + NT),
 ('s09', "an old wood-panelled library wall with a large glass display case holding a flattened brown-and-white cow hide, warm lamplight, leather books on shelves." + NT),
 ('s10', COW + "wearing a golden Roman laurel wreath on her head, standing on a marble pedestal like a Roman statue, proud." + NT),
 ('s11', COW + "sitting on top of a small smiling planet Earth, waving a hoof at the viewer." + NT),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F], open('frames.json', 'w'), indent=1)
print(json.dumps([{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F)], ensure_ascii=False))
