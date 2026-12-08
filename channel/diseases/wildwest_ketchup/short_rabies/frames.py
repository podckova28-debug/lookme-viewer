"""Rabies Short ("What dying from rabies felt like", Wild West): one native 9:16 frame per VO line, ketchup-reel format."""
import json
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "tall vertical picture: the subject is big and drawn in the lower three quarters, the top quarter is plain empty white; "
      "cut out on white like a sticker, no sky, no night background, no dark areas. ")
PP = "Every person has exactly one head, two arms, two hands with five fingers, two legs; hands clearly drawn; people stand apart, not overlapping. "
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, one straight line torso, both arms from the shoulders, both legs from the hips, "
       "a round white head with dot eyes and an expressive mouth, simple white mitten hands, exactly two arms and two legs, "
       "wearing a small brown cowboy hat, a small red neckerchief and small brown boots, ")
NT = " No text anywhere."
F = [
 ('s00', "a cartoon skunk with four legs, wild crazy spiral eyes and bared teeth, standing on a patch of dry dirt, a big slanted red rubber-stamp mark across the picture with the single word 'RABIES' in bold capital letters. No other text."),
 ('s01', YOU + "lying asleep in a rolled-out bedroll next to a small campfire, one arm stretched out, a cartoon skunk with four legs biting his mitten hand, little shock lines." + NT),
 ('s02', YOU + "standing and tying a strip of plain white cloth around one mitten hand with the other mitten hand, shrugging and whistling, little music notes." + NT),
 ('s03', "a big cartoon white mitten hand of a stick figure with a strip of cloth around the wrist and two tiny red bite marks on it, little yellow tingling sparks and wavy heat lines around the bite; objects only, not gory." + NT),
 ('s04', "an old-fashioned medical textbook diagram: a plain outline of a human arm, shoulder and head like a simple mannequin, one thin nerve line drawn from the hand up the arm to the brain, tiny red dots creeping along the nerve towards the brain; objects only, clean educational diagram." + NT),
 ('s05', YOU + "sitting up in a bedroll, red-faced and sweating, eyes wide open with dark circles, holding his head with one mitten hand, a small lantern beside him." + NT),
 ('s06', YOU + "holding a tin cup of water up to his mouth with one mitten hand, the other mitten hand gripping his throat, eyes bulging, unable to drink, sweat drops." + NT),
 ('s07', YOU + "recoiling in terror away from a tin cup of water on a small wooden table, a little cartoon swirl of wind blowing on his face, both arms raised to shield himself." + NT),
 ('s08', YOU + "holding his throat with one mitten hand, a little drip of drool falling from his open mouth, miserable, not gory." + NT),
 ('s09', PP + "a pioneer woman in a plain long dress and a sunbonnet holding up a small round hairy brown stone between two fingers, looking hopeful, beside her a small open wooden box." + NT),
 ('s10', "a simple wooden hourglass with the last few grains of sand falling, next to a candle that has just gone out with a thin wisp of smoke; objects only." + NT),
 ('s11', "a small modern glass vaccine vial and a modern syringe lying next to a cowboy hat; objects only, no letters." + NT),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F], open('frames.json', 'w'), indent=1)
r = [{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F)]
json.dump({'a': r[:6], 'b': r[6:]}, open('req.json', 'w'))
