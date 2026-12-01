"""Scurvy Short #1 ("The lemon everyone ignored"): one native 9:16 frame per VO line, ketchup-reel format."""
import json
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, lemon-yellow and warm amber accents; "
      "tall vertical picture: the subject is big and drawn in the lower three quarters, the top quarter is plain empty white; cut out on white. ")
PP = "Every person has exactly one head, two arms, two hands with five fingers, two legs; hands clearly drawn. "
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small red-and-white striped knitted beanie, ")
LEMON = "the lemon: one bright yellow lemon character with small dot eyes and a little mouth, thin black stick arms and two thin stick legs, white mitten hands, "
SC = ("Scurvy as a villain: a gaunt grinning ghostly old sea dog with pale grey-green skin and purple bruise spots, swollen purple gums with gaps where teeth fell out, "
      "a battered black tricorn, a tattered navy-blue 18th-century captain's coat with tarnished brass buttons, ")
LIND = "James Lind: a young 18th-century Scottish naval surgeon with his own brown hair tied back, a dark blue naval coat and a white neckcloth, "
NT = " No text anywhere."
F = [
 ('s00', LEMON + "standing proudly on a wooden ship's barrel, chest out; across the lemon a big slanted red rubber-stamp mark with the single word 'IGNORED' in bold capital letters. No other text."),
 ('s01', "a long row of many identical soft red knitted wool caps lying on the ground, stretching into the distance, a lonely 18th-century sailing ship small on the horizon; objects only." + NT),
 ('s02', YOU + "holding a small hand mirror up to his wide-open mouth, his gums purple, one tooth flying out of his mouth with motion lines, shocked eyes." + NT),
 ('s03', YOU + "looking in horror at his own thin stick forearm, where an old scar line is splitting open a little, small shock lines around his head; not gory." + NT),
 ('s04', YOU + "on the left fainting backwards, and " + LEMON + "on the right shrugging with both hands up, unimpressed." + NT),
 ('s05', PP + LIND + "standing on the wooden deck of an 18th-century warship holding a quill and a notebook, twelve thin sick sailors sitting in two rows of hammocks behind him." + NT),
 ('s06', PP + "two thin sailors in striped shirts and red knitted caps happily eating oranges and lemons, one already jumping up and dancing a jig, the other smiling with juice dripping." + NT),
 ('s07', PP + "three gloomy sailors in striped shirts and red knitted caps sitting in a row: one sipping from a small bottle of vinegar with a sour face, one drinking a cup of seawater with a disgusted face, one holding a tiny glass vial of sulphuric acid, horrified; all three pale and sick." + NT),
 ('s08', YOU + "standing with both mitten hands on his head and his mouth wide open in disbelief." + NT),
 ('s09', LEMON + "sitting alone on a small wooden bench, waiting, a cobweb growing between it and the bench, a tall pile of dusty paper letters beside it, a tiny calendar with many pages torn off." + NT),
 ('s10', LEMON + "looking shocked and offended while a small green lime character with dot eyes, stick arms and white mitten hands steals its place on top of a ship's barrel, waving smugly." + NT),
 ('s11', SC + "kicking open a ship's cabin door and strolling back in with a huge grin, arms spread wide like a returning guest." + NT),
 ('s12', LEMON + "standing with its arms crossed, a tiny gold crown on its head, a small satisfied smile; " + YOU + "beside it, bowing respectfully." + NT),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F], open('frames.json', 'w'), indent=1)
print(json.dumps([{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F)], ensure_ascii=False))
