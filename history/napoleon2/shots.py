# Napoleon v2 in the Joan-2 stick-figure style (etalon: history/joan2): frame -> (part, line, prompt, note). One shot per script line.
# Hook: hero + myth first ("he was short"), "you" (British sailor who carries him to Saint Helena) from line 7; callback at the end.
# Running gags: Gillray drawing him smaller; the rats/goats; "he wasn't short" -> nobody believes you.
# Rules: arrows point toward the named thing and stop short; no gore, no blood, no dead bodies, no fire on people; death only by an empty chair.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, sepia, dark green, navy blue, gold and red accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. France, Europe and the seas 1770s to 1840: no modern objects, "
         "no gore, no blood, no wounds, no dead bodies. Even night or indoor scenes keep the background pure white paper. ")
NAP = ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, "
       "dark-green military coat with red collar and gold buttons, white waistcoat, black boots")
NAPF = ("stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, "
        "white waistcoat, black boots")
NAPY = ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, "
        "black bicorne hat, plain dark-blue officer's coat with red collar), black boots")
BOY = ("stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar")
TEEN = ("stick-figure teenage NAPOLEONE (as in reference image, but 16 years old and a little taller): straight dark-brown hair to the ears, "
        "dark-blue artillery officer's coat with red collar")
YOU = ("stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, "
       "black neckerchief, white canvas trousers")
YOUO = ("stick-figure 'you' (as in reference image, but older, with grey stubble dots): British sailor, flat round black sailor's hat, short navy-blue jacket, "
        "red-and-white striped shirt, white trousers")
JOS = ("stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl")
GIL = ("stick-figure GILLRAY (as in reference image): round spectacles, messy grey hair tied back, brown coat, yellow waistcoat, quill pen")
MUM = "a stick-figure mother with dark hair in a bun and a long black dress"
POPE = "a stick-figure pope in a long white robe, white skullcap and red shoulder cape"
ML = "stick-figure MARIE LOUISE: blonde curls, small diamond tiara, long pale-blue dress"
WEL = "stick-figure WELLINGTON: long hooked nose, dark-blue coat, black bicorne hat worn front-to-back"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots drawn very tiny, about knee-high, standing next to a normal-sized wooden chair, looking annoyed', 'short?'),
 ('three stick-figure people in 1800s clothes pointing and laughing at a very tiny stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots', 'everybody'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots at normal adult height, arms crossed, smug, next to the same wooden chair', 'nope'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots standing beside a tall old wooden measuring rod with a mark at 169, next to a moustached French grenadier stick figure in a tall bearskin hat and blue coat with white crossbelts, no bicorne, exactly the same height', '169 cm'),
 ('stick-figure GILLRAY (as in reference image): round spectacles, messy grey hair tied back, brown coat, yellow waistcoat, quill pen sitting at a wooden drawing desk drawing a very tiny cartoon Napoleon with a huge hat, grinning mischievously', 'the culprit'),
 ('stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar standing alone on a tiny island, a huge map of Europe behind him, a crowd of white rabbits on one side and a grinning quill pen on the other', 'the story'),
 ("stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, black neckerchief, white canvas trousers waving at the viewer with a big grin", 'you'),
 ("stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, black neckerchief, white canvas trousers on the wooden deck of a sailing ship coiling a rope, a small calendar 'OCT 1815' pinned to the mast", 'October 1815'),
 ('a tiny steep volcanic rock island alone in a huge blue ocean, a small sailing warship anchored near it; still life, objects only: no people, no faces, no hands', 'Saint Helena'),
 ("stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots standing at the ship's rail with hands behind his back looking gloomily at the sea, stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, black neckerchief, white canvas trousers coiling rope behind him", 'the passenger'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots standing like a giant on top of a big old map of Europe, hands on hips', 'most of Europe'),
 ('a small grey one-storey farmhouse with puddles and a little rain cloud over it; still life, objects only: no people, no faces, no hands', 'his empire'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots sitting on a wooden crate in a bare room, a small grey rat sitting on the floor looking up at him', 'roommate'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots shrugging, a big red question mark floating beside him', 'how?'),
]
P[1] = [
 ('a small Corsican mountain village of stone houses with olive trees and two goats on a rocky island; still life, objects only: no people, no faces, no hands', 'Corsica'),
 ('a watercolour map of the island of Corsica in a big blue Mediterranean sea, a small compass rose; still life, objects only: no people, no faces, no hands', 'Mediterranean'),
 ("a large iron key with a paper tag 'CORSICA' lying on a parchment treaty with two red wax seals, a small calendar '1768'; still life, objects only: no people, no faces, no hands", '1768'),
 ("a stick-figure mother with dark hair in a bun and a long black dress holding a swaddled baby in a small stone house, a small calendar 'AUG 15 1769' on the wall", 'Ajaccio'),
 ("a wooden cradle with a grumpy baby inside and a name board on it reading 'NAPOLEONE DI BUONAPARTE'; still life, objects only: no people, no hands", 'his name'),
 ('a stick-figure father in a fancy white wig and lace jabot turning his empty trouser pockets inside out, a moth flying out', 'no money'),
 ('a stick-figure mother with dark hair in a bun and a long black dress standing proudly beside eight small stick-figure children lined up by height', '8 kids'),
 ("stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar sitting on a horse coach with a small suitcase, waving goodbye, a signpost 'BRIENNE'", 'age 9'),
 ('stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar holding a French dictionary upside down, a speech bubble full of question marks', 'French?'),
 ('stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar standing alone with a frown while three stick-figure schoolboys in blue school coats point and laugh at him', 'teased'),
 ('stick-figure little NAPOLEONE (as in reference image): skinny 10-year-old boy, messy straight dark-brown hair, too-big blue school coat with red collar sitting alone under a tree reading a book, a pile of books beside him', 'reads'),
 ("three old leather books stacked: 'ALEXANDER', 'CAESAR', 'MATHS', with a brass drawing compass on top; still life, objects only: no people, no faces, no hands", 'favourites'),
 ("stick-figure teenage NAPOLEONE (as in reference image, but 16 years old and a little taller): straight dark-brown hair to the ears, dark-blue artillery officer's coat with red collar standing next to a small bronze cannon holding up a certificate reading '42 / 58'", '42nd of 58'),
 ("stick-figure teenage NAPOLEONE (as in reference image, but 16 years old and a little taller): straight dark-brown hair to the ears, dark-blue artillery officer's coat with red collar shrugging beside a long list of names pinned to a board, his name circled near the bottom", 'average'),
 ("stick-figure teenage NAPOLEONE (as in reference image, but 16 years old and a little taller): straight dark-brown hair to the ears, dark-blue artillery officer's coat with red collar smirking and patting the bronze cannon", 'yet'),
]
P[2] = [
 ('four stick-figure Parisians in red caps and striped trousers cheering and throwing hats in front of a grey stone fortress, the Bastille', '1789'),
 ('a golden crown lying tipped over on the seat of an empty red velvet throne; still life, objects only: no people, no faces, no hands', 'the king'),
 ('a stick-figure mother with dark hair in a bun and a long black dress and three stick-figure children in a small sailing boat leaving a rocky island, carrying bundles', '1793'),
 ('a stick-figure mother with dark hair in a bun and a long black dress and three stick-figure children standing on a stone quay with bundles, looking lost', 'refugees'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots at a small desk writing with a quill, a parchment where 'Buonaparte' is crossed out", 'new name'),
 ("a harbour with a stone fortress and four British sailing warships anchored inside, small calendar '1793'; still life, objects only: no people, no faces, no hands", 'Toulon'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots on a hilltop looking through a brass spyglass at a harbour far below, two stick-figure old generals with grey wigs arguing over a map behind him", 'captain, 24'),
 ('three bronze cannons on a grassy hill aimed down at sailing ships in a harbour below; still life, objects only: no people, no faces, no hands', 'the plan'),
 ('British sailing warships leaving a harbour in a hurry, small puffs of cannon smoke on the hill; still life, objects only: no people, no faces, no hands', 'bye!'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots proudly showing off new gold epaulettes and a bigger bicorne hat", 'general at 24'),
 ('five stick-figure men in top hats and long coats marching angrily with walking sticks toward a grand Paris palace', '1795'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots standing with arms crossed beside two bronze cannons in a cobbled Paris street", 'cannons'),
 ("three stick-figure Paris ladies and gentlemen in fancy 1790s clothes with fans peeking curiously around a doorway at stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots", 'Paris society'),
]
P[3] = [
 ("stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl at a party holding a fan and smiling, stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots staring at her across the room", 'Rose'),
 ('stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl smiling sweetly while a very long unrolled paper bill trails from her hand onto the floor', 'debts'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots with small red hearts floating around his head, a dreamy smile", 'in love'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots holding up a card with the name 'JOSEPHINE' written on it, stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl raising one eyebrow", 'Josephine'),
 ("a small fat fawn pug with a black face lying in the middle of a big canopy bed, growling, stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots, but wearing only a long white nightshirt and a white nightcap instead of his coat and hat, standing beside the bed", 'Fortune'),
 ("a small fat fawn pug with a black face playfully nipping the ankle of stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots, but wearing only a long white nightshirt and a white nightcap instead of his coat and hat, who hops on one leg with a comic yelp", 'ouch'),
 ("the small fat fawn pug sleeping smugly in the middle of the canopy bed while stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots, but wearing only a long white nightshirt and a white nightcap instead of his coat and hat, squeezes onto the very edge", 'the pug stays'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots riding away on a brown horse waving his hat, stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl waving a handkerchief from a doorway, small calendar 'MARCH 1796'", '2 days later'),
 ('three ragged stick-figure soldiers in torn blue coats standing barefoot, one holding an empty bowl', 'no boots'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots on a stone bridge pointing forward with his sword raised, while three stick-figure soldiers in white coats run away in the distance", 'again and again'),
 ('a wooden cart loaded with gold coins, a framed painting and a white marble statue; still life, objects only: no people, no faces, no hands', 'souvenirs'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots at a small field desk in a tent writing a letter with a quill, a tall pile of sealed letters beside him", 'several a day'),
 ('stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl lounging on a sofa reading a book, a big pile of unopened letters on the floor beside her', 'barely answers'),
 ("stick-figure GILLRAY (as in reference image): round spectacles, messy grey hair tied back, brown coat, yellow waistcoat, quill pen at a London desk holding up a newspaper with the headline 'BONAPARTE', grinning", 'London'),
 ("a cartoon print pinned to a wall showing a tiny man with an enormous bicorne hat, with the title 'LITTLE BONEY'; still life, objects only: no people, no hands", 'Little Boney'),
 ('stick-figure GILLRAY (as in reference image): round spectacles, messy grey hair tied back, brown coat, yellow waistcoat, quill pen drawing an even smaller Napoleon on a sheet of paper, chuckling', 'smaller'),
]
P[4] = [
 ("an old watercolour map of the Mediterranean with a dotted line and small sailing ships from France to Egypt, small calendar '1798'; still life, objects only: no people, no faces, no hands", '1798'),
 ('a column of six stick-figure soldiers in blue coats and tall black shakos marching across yellow sand', 'army'),
 ('four stick-figure scientists in wigs and spectacles on the sand: one with a telescope, one with a notebook, one with a measuring tape, one holding a beetle', '150+ scientists'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots on a white horse in front of the pyramids raising his hat in victory", 'pyramids'),
 ('sailing warships in a bay at dusk, several sinking with big splashes and smoke; still life, objects only: no people, no faces, no hands', 'French fleet'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots sitting on a sand dune with his chin in his hand, a camel standing beside him", 'stuck'),
 ('two stick-figure soldiers in blue coats lifting a big dark stone slab covered in writing out of the sand', 'a stone'),
 ('the Rosetta Stone, a dark grey stone slab with three bands of different ancient writing; still life, objects only: no people, no faces, no hands', '3 scripts'),
 ("the Rosetta Stone in a glass museum case with a small label 'BRITISH MUSEUM'; still life, objects only: no people, no faces, no hands", 'still there'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots reading a letter with a shocked face, his hat jumping off his head", 'bad news'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots in a small sailing boat waving goodbye, two stick-figure soldiers on the beach staring with open mouths", 'bye'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots striding through the doors of a grand government hall, small calendar 'NOV 1799'", 'takeover'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots being pushed back by two angry stick-figure politicians in long red robes, his hat crooked, calendar 'NOV 1799'", 'shoved'),
 ("stick-figure young BONAPARTE (as in reference image, but a thin 25-year-old with long straight dark-brown hair to the shoulders, black bicorne hat, plain dark-blue officer's coat with red collar), black boots, but wearing a red velvet consul's coat with gold embroidery instead of his blue coat, standing proudly beside a sign 'CONSUL'", 'age 30'),
]
P[5] = [
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots at a desk piled high with papers, writing very fast with a quill', 'to work'),
 ("a classical stone building with columns and the words 'BANQUE DE FRANCE', money bags at the door; still life, objects only: no people, no faces, no hands", '1800'),
 ('a small schoolhouse with a bell and a new straight road with milestones leading away; still life, objects only: no people, no faces, no hands', 'schools, roads'),
 ("a thick leather book with the title 'CODE CIVIL' on a wooden reading stand; still life, objects only: no people, no faces, no hands", 'Civil Code'),
 ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots looking unimpressed at a sign 'FIRST CONSUL', a thought bubble with a golden crown", 'not enough'),
 ("a stick-figure pope in a long white robe, white skullcap and red shoulder cape standing in a gothic cathedral raising one hand in blessing, small calendar 'DEC 2 1804'", 'Notre Dame'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots, but bareheaded with no hat (his bicorne on a cushion beside him), placing a golden laurel crown on his own head with both hands, a stick-figure pope in a long white robe, white skullcap and red shoulder cape watching with a surprised face', 'himself!'),
 ("a huge coronation painting in a gold frame hanging on a museum wall, a measuring tape along its bottom edge reading '10 m'; still life, objects only: no people, no hands", "his mum's in it"),
 ("a stick-figure mother with dark hair in a bun and a long black dress sitting in an armchair with arms crossed and an unimpressed face, a small signpost 'ROMA' beside her", 'in Rome'),
 ("two lines of sailing warships firing at sea, white cannon smoke, small calendar '1805'; still life, objects only: no people, no faces, no hands", 'Trafalgar'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots on a hill looking through a spyglass, the sun breaking through fog over a valley below', 'Austerlitz'),
 ('a cartoon print showing a tiny man in a huge bicorne hat carving a globe-shaped Christmas pudding with a big knife; still life, objects only: no people, no hands', '1805'),
 ('stick-figure GILLRAY (as in reference image): round spectacles, messy grey hair tied back, brown coat, yellow waistcoat, quill pen grinning and holding up the pudding cartoon print', 'still tiny'),
 ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots in hunting boots holding a hunting horn, stick-figure officers behind him, a small calendar '1807'", 'rabbit hunt'),
 ('a big wooden crate with its lid open and dozens of fluffy white tame rabbits hopping out; still life, objects only: no people, no hands', 'tame!'),
 ('hundreds of fluffy white rabbits hopping happily straight toward stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots, who looks alarmed', 'charge!'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots running toward a carriage with his hat flying off, a few white rabbits hopping after him', 'retreat'),
 ('a black bicorne hat lying on the grass surrounded by curious white rabbits sniffing it; still life, objects only: no people, no hands', 'bunnies 1, emperor 0'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots standing on a big map of Europe scratching his head', '1810'),
 ('an empty golden royal cradle with a small crown hanging over it; still life, objects only: no people, no faces, no hands', 'no heir'),
]
P[6] = [
 ('stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl looking sad beside an empty golden cradle', 'no child'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots and stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl at opposite ends of a long table each signing a parchment, stick-figure JOSEPHINE (as in reference image): dark-brown curly hair piled up with a thin gold headband, long white high-waisted dress, red shawl dabbing her eye with a handkerchief', 'divorce'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots standing proudly next to stick-figure MARIE LOUISE: blonde curls, small diamond tiara, long pale-blue dress, not touching, a stick-figure emperor in a white coat shrugging behind them', 'age 18'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots beaming beside a golden cradle with a baby wearing a tiny crown', 'King of Rome'),
 ("a big red wooden sign 'MISTAKE' with an arrow pointing at a map of Russia; still life, objects only: no people, no faces, no hands", 'uh-oh'),
 ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots on a white horse leading a very long column of small stick-figure soldiers on a road with a signpost 'RUSSIA'", '600,000'),
 ('three stick-figure Russian soldiers in long green coats and tall shakos walking away with their backs turned, grey smoke rising from distant barns behind them', 'retreat!'),
 ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots riding a white horse toward colourful onion domes of the Kremlin, small calendar 'SEPT 1812'", 'Moscow'),
 ('an empty Moscow street with wooden houses and one cat sitting in the middle; still life, objects only: no people, no faces, no hands', 'empty'),
 ('the Moscow skyline of onion domes with a big orange glow and smoke clouds behind it; still life, objects only: no people, no faces, no hands', 'fire'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots sitting at a table tapping his fingers, a clock on the wall, an empty letter tray', 'no reply'),
 ('stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots and three stick-figure soldiers trudging through deep snow with blankets over their shoulders, snowflakes falling', 'winter'),
 ('one shivering stick-figure soldier wrapped in a blanket standing alone in the snow', '1 in 5'),
]
P[7] = [
 ('a map of Europe with big red arrows from every side pointing at France; still life, objects only: no people, no faces, no hands', 'everyone'),
 ("stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots sitting at a table signing a paper with his head down, small calendar 'APRIL 1814'", 'abdicates'),
 ('a watercolour map of Italy with the small island of Elba circled in red and a tiny golden crown drawn on it; still life, objects only: no people, no faces, no hands', 'Elba'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots standing alone on a small rocky island with one little house', 'Emperor of Elba'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots inspecting a row of five goats lined up like soldiers', 'the army'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots tapping his foot next to a wall calendar with ten pages torn off', '10 months'),
 ("stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots stepping off a small boat onto a sandy beach followed by three stick-figure soldiers, small calendar 'MARCH 1815'", 'escape'),
 ('four stick-figure soldiers in blue coats and tall black shakos standing in a row holding muskets upright, looking serious', 'stop him!'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots facing the viewer and opening his green coat wide with both hands, chest out', 'here I am'),
 ('', ''),
 ('four stick-figure soldiers in blue coats and tall black shakos cheering and throwing their hats in the air', 'switched'),
 ("stick-figure WELLINGTON: grey hair, prominent hooked nose, plain dark-blue civilian frock coat, white cravat, no red collar, black bicorne worn front-to-back, on a hill looking through a spyglass, a wooden signpost 'WATERLOO'", 'Wellington'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots looking in horror at a hill where three stick-figure soldiers in dark-blue Prussian coats appear, his hat falling off', 'the Prussians'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots walking up a gangplank onto a British sailing warship, a stick-figure British captain with grey hair, navy-blue Royal Navy coat with white lapels and a fore-and-aft hat, saluting', 'surrender'),
 ("stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, black neckerchief, white canvas trousers on the ship's deck waving at the viewer", 'you again'),
]
P[8] = [
 ("stick-figure 'you' (as in reference image): British sailor, flat round black sailor's hat, short navy-blue jacket over a red-and-white striped shirt, black neckerchief, white canvas trousers at the rail of a sailing ship approaching a tiny steep rock island in a huge ocean", 'Saint Helena'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots, but wearing a wide straw hat instead of his bicorne, sitting at a card table, sneakily pulling a card out of his sleeve', 'cheats'),
 ("a letter on a table addressed in big handwriting 'General Bonaparte'; still life, objects only: no people, no faces, no hands", 'General?'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots turning his back on a letter on the table, arms crossed, nose in the air', 'refuses'),
 ('an empty armchair by a window with a black bicorne hat resting on it and a candle; still life, objects only: no people, no faces, no hands', 'May 1821'),
 ("a cloth measuring tape and an open doctor's notebook on a table; still life, objects only: no people, no faces, no hands", 'measured'),
 ("an open notebook page reading '5 pieds 2 pouces' in neat handwriting; still life, objects only: no people, no faces, no hands", 'French inches'),
 ('a tall wooden measuring board with a mark at 5 ft 6 in; still life, objects only: no people, no faces, no hands', '5 ft 6 in'),
 ('stick-figure older NAPOLEON (as in reference image, but with a small round belly and a plain dark-green coat without gold): huge black bicorne hat worn sideways, white waistcoat, black boots standing in a line-up of four ordinary stick-figure men all exactly the same height: a baker in an apron, a farmer in a straw hat, a clerk in a brown coat, a sailor in a striped shirt', 'average'),
 ("two stick-figure London gentlemen in top hats laughing at a small old broadsheet newspaper with a column reading '5 ft 2'", '5 ft 2!'),
 ('an empty drawing desk with a quill in an ink pot and an unfinished sketch; still life, objects only: no people, no faces, no hands', 'unfinished'),
 ("the small 'LITTLE BONEY' cartoon print pinned on a wall, faded but still there; still life, objects only: no people, no hands", 'still here'),
 ('two small stick-figure visitors leaning over a round marble balustrade looking down at a huge dark-red stone tomb under a golden dome', 'look down'),
 ("stick-figure 'you' (as in reference image, but older, with grey stubble dots): British sailor, flat round black sailor's hat, short navy-blue jacket, red-and-white striped shirt, white trousers in a tavern telling a story to two stick-figure men holding mugs, holding his hand flat at normal shoulder height", "he wasn't short!"),
 ("stick-figure 'you' (as in reference image, but older, with grey stubble dots): British sailor, flat round black sailor's hat, short navy-blue jacket, red-and-white striped shirt, white trousers frowning while the two stick-figure men with mugs laugh at him", 'nobody believes'),
 ("stick-figure NAPOLEON (as in reference image): huge black bicorne hat worn sideways, short dark hair lock on the forehead, dark-green military coat with red collar and gold buttons, white waistcoat, black boots looking at the viewer with one eyebrow raised between two wooden signs 'HERO?' and 'TYRANT?'", 'comments'),
 ('a golden Egyptian royal crown with a cobra next to a Greek vase and a big red question mark; still life, objects only: no people, no faces, no hands', 'next time'),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
for i, s in enumerate(SHOTS, 1):
    if not s[2]: REUSE[i] = i - 1
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure NAPOLEON (": "nap", "stick-figure older NAPOLEON (": "nap", "stick-figure young BONAPARTE (": "nap",
       "stick-figure little NAPOLEONE (": "boy", "stick-figure teenage NAPOLEONE (": "boy", "stick-figure 'you'": "you",
       "stick-figure JOSEPHINE (": "jos", "stick-figure GILLRAY (": "gil"}
JOAN_STYLE = "40f67ca1-8d00-433e-b326-892ad6a2b306"
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if l.strip() and not l.startswith("#")}
CONTINUITY = [  # (first, last, who-substring, words that must be in the prompt)
    (1, 14, "NAPOLEON (", ["bicorne"]),
]
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return "stick-figure" in d or "stick figure" in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten black-ink marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
            f"the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it." if n else " No handwritten notes.")
    if is_people(i):
        note += (" Every person here is a simple white round-headed stick figure with a simple ink face and thin black ink limbs, small round white hands, "
                 "exactly two arms, two hands and two legs, every hand attached to its own arm, dressed as described; draw exactly the stick figures described and no others.")
    else: note += " No people and no stick figures."
    extra = " Only what is described: do not add extra people or objects. Keep the background pure white."
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra + (NEG if is_people(i) else "")
def request(i):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    pr = prompt(i)
    if is_people(i):
        m.append({"role": "image_references", "value": JOAN_STYLE})
        pr += " The last reference image is ONLY a drawing-style example: copy its stick-figure style, not its girl, armour, banner or scene."
    q = {"model": "gpt_image_2_5", "variant": "flare", "quality": "low", "aspect_ratio": "16:9", "use_unlim": False, "prompt": pr}
    if m: q["medias"] = m
    return {"index": i, "params": q}
if __name__ == "__main__":
    import json, sys
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    print(len(SHOTS), "lines,", len(SHOTS) - len(REUSE), "frames, reuse", REUSE)
    if len(sys.argv) > 2:
        a, b = int(sys.argv[1]), int(sys.argv[2])
        print(json.dumps([request(i) for i in range(a, b + 1) if i not in REUSE]))
