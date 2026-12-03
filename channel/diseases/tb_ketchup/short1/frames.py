"""TB Short #1 ("They dug her up to stop a vampire"): one native 9:16 frame per VO line, ketchup-reel format."""
import json
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "tall vertical picture: the subject is big and drawn in the lower three quarters, the top quarter is plain empty white; cut out on white. ")
PP = "Every person has exactly one head, two arms, two hands with five fingers, two legs; hands clearly drawn; people stand apart, not overlapping. "
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small black top hat, ")
ROD = ("Rod the bacterium: one small cute rod-shaped pale pink bacterium character like a short sausage, with dot eyes and a smug little mouth, "
       "wearing a shiny yellow waxy raincoat with the hood up, tiny stick arms with white mitten hands and two tiny stick legs, ")
NT = " No text anywhere."
F = [
 ('s00', "an old wooden coffin standing upright in a snowy New England graveyard, a big slanted red rubber-stamp mark across it with the single word 'VAMPIRE?' in bold capital letters, bare trees; no people. No other text."),
 ('s01', "a lonely 1890s New England farmhouse on a snowy hill at dusk, smoke from the chimney, bare trees, a small family graveyard with three gravestones beside it; no people." + NT),
 ('s02', PP + "a thin young 1890s man in a coat and wool scarf sitting alone on a wooden chair by a fireplace, coughing into a white handkerchief with a few small red spots; not gory." + NT),
 ('s03', PP + "three suspicious 1890s New England farmers in coats and wide hats whispering to each other in the snow, one holding a lantern, all glancing sideways at a small graveyard; " + YOU + "behind them raising one eyebrow." + NT),
 ('s04', "two shovels stuck in fresh dark earth in a snowy village graveyard at dawn, a pickaxe and a lantern beside them; no people." + NT),
 ('s05', "an old wooden coffin lying on the snow with frost crystals on its lid, the lid slightly open, a lantern beside it, only darkness visible inside; objects only, nothing gory." + NT),
 ('s06', "a small old stone burial crypt built into a snowy hillside with an iron door, icicles hanging from the roof, a thermometer on the wall showing freezing cold; no people." + NT),
 ('s07', "a flat rock in the snow with a small fire burning on it, and a tin cup of grey water beside it; objects only, not gory." + NT),
 ('s08', YOU + "covering his mouth with both mitten hands, eyes wide in disgust, looking at a tin cup of grey water on a little table." + NT),
 ('s09', "a tin cup lying on its side, empty, in the snow next to a small simple gravestone; objects only." + NT),
 ('s10', ROD + "standing on a windowsill of a snowy farmhouse window, smirking and waving, little coughing clouds floating around him." + NT),
 ('s11', PP + "a German scientist with round glasses, a short dark beard and a white lab coat looking into a brass microscope in a lab, a tiny pink rod bacterium visible in a small circle above the eyepiece." + NT),
 ('s12', YOU + "standing in the snow with a big unopened envelope with a red wax seal in his hands, face-palming with the other hand." + NT),
]
json.dump([{'id': i, 'prompt': ST + p} for i, p in F], open('frames.json', 'w'), indent=1)
r=[{'index': k, 'params': {'model': 'gpt_image_2_6', 'aspect_ratio': '9:16', 'use_unlim': False, 'prompt': ST + p}} for k, (i, p) in enumerate(F)]
json.dump({'a': r[:12], 'b': r[12:]}, open('req2.json', 'w'))
