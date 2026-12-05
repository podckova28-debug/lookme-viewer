"""Plague Short ("What dying from the Black Death felt like"): one native 9:16 frame per VO line, ketchup-reel format."""
import json
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "tall vertical picture: the subject is big and drawn in the lower three quarters, the top quarter is plain empty white; cut out on white. ")
PP = "Every person has exactly one head, two arms, two hands with five fingers, two legs; hands clearly drawn; people stand apart, not overlapping. "
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small brown medieval peasant hood with a short point, ")
NT = " No text anywhere."
F = [
 ('s00', "a medieval wooden cog ship at a harbour at dusk, small rats running down the mooring rope onto the quay, a big slanted red rubber-stamp mark across the picture with the words 'BLACK DEATH' in bold capital letters; no people. No other text."),
 ('s01', YOU + "walking cheerfully along a muddy lane, whistling, not noticing a tiny cartoon flea with six legs biting his ankle." + NT),
 ('s02', YOU + "lying in a simple wooden bed under a blanket, shivering with motion lines, red face, a wet cloth on his forehead, both arms on top of the blanket." + NT),
 ('s03', YOU + "lifting one arm and staring in horror at a big round swelling in his armpit, the size of an egg, not gory." + NT),
 ('s04', "an old-fashioned medical textbook diagram: a simple outline of a human torso and arm like a plain mannequin with no details, the small lymph nodes drawn as a chain of little round beads in the armpit, one bead swollen bigger and darker than the others; objects only, clean educational diagram." + NT),
 ('s05', YOU + "sitting on the edge of a wooden bed hugging a wooden bucket, looking green and sick, a few dark blotches on his arms, not gory." + NT),
 ('s06', "a simple drawing of one human hand with exactly five fingers, the fingertips darkened, drawn like an old medical woodcut; objects only, not gory." + NT),
 ('s07', PP + "a medieval physician in a long dark red robe and a round red cap, a grey beard, cheerfully holding up a dried flat toad on a string; beside him " + YOU + "lying in bed looking horrified." + NT),
 ('s08', "a medieval sand hourglass almost empty next to a single candle that has just gone out, a thin wisp of smoke; objects only." + NT),
 ('s09', "ten small simple wooden figures standing in a row, five of them tipped over; objects only." + NT),
 ('s10', "an old parchment map of Europe with only coastlines and no borders, a dark shadow spreading across it from the east; objects only, no letters." + NT),
 ('s11', YOU + "sitting up in bed, smiling with relief, holding a small modern pill bottle in one mitten hand and a glass of water in the other." + NT),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F], open('frames.json', 'w'), indent=1)
r=[{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F)]
json.dump({'a': r[:6], 'b': r[6:]}, open('req.json', 'w'))
