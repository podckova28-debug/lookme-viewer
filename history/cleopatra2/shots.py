# Cleopatra in the Jobs / Joan-2 stick-figure format (detailed, gpt_image_2_6): frame -> (part, line, prompt, note|arrow target). One shot per line.
# Hook: "most beautiful / Egyptian - one might be true", written by her enemy; "you" = a Roman legionary in Alexandria, 30 BC (line 7); callback at the end (you tell Rome she was the smartest).
# Running gags: Octavian's busy writer (scroll + reed pen, "Coward" underlined three times); the carpet; "Egyptian. Again."; you always stuck holding shields.
# No gore, no blood, no bodies: deaths are shown by empty objects (an empty throne, a floating crown, an empty couch, a helmet on a step). No jokes about death itself.
#
# STORY BIBLE (rules for every prompt; user 16.12: minimum rework, same look and logic as Jobs)
#  Cleopatra is GREEK, never an Egyptian-costume film queen: dark hair in a neat braided "melon" bun, a thin white diadem ribbon tied round the head,
#    small pearl earrings, a long pale-blue Greek chiton with a narrow gold border, sandals. Girl (~10) / young queen (18-21) / queen (28-39): same face and hair.
#    Only exception: Tarsus (dressed as Aphrodite, golden gown, rose garland) - said in the prompt.
#  Julius Caesar: 52, thin, balding, thin grey hair combed forward, a green laurel wreath, a white toga with a purple border.
#  Mark Antony: curly dark hair, short dark beard, broad, bronze muscle armour, red military cloak.
#  Octavian: young, thin, short neat light-brown fringe, clean-shaven, serious, white toga with a purple border. Augustus (line 121) = same, a little older, laurel wreath.
#  'You': young Roman legionary, ginger fringe, freckles, bronze helmet with a red crest, red tunic, mail shirt, big curved rectangular red shield, sandals.
#  The writer (Octavian's): bald, round glasses-free face, a smug grin, a plain grey tunic, always holds a papyrus scroll and a reed pen.
#  Recurring objects, described word for word the same every time: CARPET, BARGE, FIGS, PHAROS, STATUE, SCROLL, MAP.
#  Period 69-30 BC, Alexandria / Rome / Tarsus / Actium: scrolls and papyrus only (no books, no paper), oil lamps, reed pens, wax tablets, coins;
#    no glass windows, no clocks, no stirrups, no flags, no banners with letters, no light bulbs, no Christian symbols, no modern objects
#    (the only modern scene is the scientist, lines 69-70, said in the prompt). Pyramids and the Sphinx only as ancient ruins far away.
#  Dates/numbers from the script: born ~69 BC; father dies 51 BC, she is 18; brother Ptolemy XIII is 10; Caesar arrives 48 BC, he is 52, she 21;
#    other brother 12; Rome 46 BC; Ides of March 44 BC; Tarsus 41 BC; ten million sesterces; twins 40 BC; kingdoms 34 BC; Actium 2 Sept 31 BC;
#    Octavian at Alexandria 30 BC; she dies Aug 30 BC aged 39; cobra up to two metres; ruled 21 years; nine languages.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm beige, sand, gold, Mediterranean blue, black, white and a little red accent, "
         "playful humorous cartoon tone; cut out on white. Rich detail exactly like the reference style: detailed clothes with folds and fabric textures, "
         "detailed furniture, props and a small piece of setting under and around the figures; the main figures are large and fill most of the frame height. "
         "Ptolemaic Egypt, Rome and the Mediterranean, 69 to 30 BC: Greek and Roman clothes and objects of that time, papyrus scrolls (no books, no paper), oil lamps, "
         "no glass windows, no clocks, no stirrups, no light bulbs, no modern objects; NOBODY wears glasses or spectacles (they did not exist yet); no gore, no blood, no dead bodies. Even night or indoor scenes keep the background pure white paper. "
         "No flags, no logos. Only if the description mentions a card or label with words, write exactly those words; otherwise no writing and no date cards. "
         "Add rich period detail only to the clothes and setting that are described. Draw ONLY the people named in the description: no extra queens, generals, soldiers or onlookers. No Egyptian-film costumes (no cobra crowns, no striped pharaoh headdresses, no ankhs) unless the description asks for them; no laurel wreaths except on Caesar, Augustus or where described; only the hero legionary has a red helmet crest. No fleur-de-lis or medieval patterns. Keep the setting simple and uncluttered: a few period props, the main action clearly readable. "
         "Every person, including people on posters, statues and paintings, is a stick figure, never a realistic portrait. Any writing is minimal and spelled exactly as given. ")
CLEO = ("stick-figure CLEOPATRA (as in reference image): young Greek queen, dark hair in a neat braided bun with a thin white diadem ribbon tied round her head, small pearl earrings, "
        "a long pale-blue Greek chiton with a narrow gold border, sandals")
CLEOG = ("stick-figure little CLEOPATRA (as in reference image, but a 10-year-old girl: same dark braided bun, no diadem, a simple pale-blue Greek tunic)")
CAESAR = ("stick-figure JULIUS CAESAR (as in reference image): thin older man, balding with thin grey hair combed forward, a green laurel wreath, a white toga with a purple border")
ANTONY = ("stick-figure MARK ANTONY (as in reference image): broad, curly dark hair, short dark beard, bronze muscle armour, a red military cloak")
OCTA = ("stick-figure OCTAVIAN (as in reference image): young and thin, short neat light-brown fringe, clean-shaven, serious face, a white toga with a purple border")
YOU = ("stick-figure 'you' (as in reference image): young Roman legionary with a ginger fringe and freckles, bronze helmet with a red crest, red tunic, mail shirt, sandals, "
       "a big curved rectangular red shield")
WRITER = ("a stick-figure Roman writer: bald head, smug grin, plain grey tunic, holding a papyrus scroll and a reed pen")
BOY = "a stick-figure 10-year-old boy king with a short dark fringe, a thin white diadem ribbon and a too-big purple cloak, pouting"
BOY12 = "a stick-figure bored 12-year-old boy, taller and skinnier, with messy light-brown curly hair, a thin white diadem ribbon and a plain green tunic"
CAESARION = "a stick-figure toddler with short light-brown curly hair, a tiny white toga with a purple border and a tiny green laurel wreath"
POETS = "three stick-figure Roman poets with dark curly hair, ivy wreaths and light-blue tunics"
SOLDIERS = "plain stick-figure soldiers in bronze helmets WITHOUT crests"
SERV = "a stick-figure Sicilian servant with a curly black beard and a plain brown tunic"
CARPET = "a rolled-up red rug with a gold border pattern"
BARGE = "a long golden barge with purple sails and silver oars"
FIGS = "a woven reed basket of green and purple figs"
PHAROS = "the tall white Pharos lighthouse of Alexandria with a fire on top"
STATUE = "a life-size golden statue of Cleopatra in the Greek style (a stick figure in gold with a braided bun, a diadem ribbon and a long Greek chiton, its ball hands gold too; no Egyptian headdress, no cobra)"
SCROLL = "a long papyrus scroll"
MAP = "a papyrus map of the Mediterranean Sea"
OBJ = "; still life, objects only: no people, no faces, no hands"
H = (" All hands are small SOLID plain WHITE round balls with a thin dark outline, no fingers, no thumbs, no lines inside the ball; every arm is ONE thin black ink line along its WHOLE length "
     "(never a fat white or skin-coloured tube, even below a sleeve) from its own shoulder or sleeve to ONE hand; no extra ball at the cuff, no arm coming out of the chest; "
     "two hands never merge into one ball and are never joined by a bar; every ball hand sits at the end of a visible arm.")
P = {}
P[0] = [
 (f"{CLEO} posing proudly with a small bronze hand mirror, little sparkles around her, a golden throne behind her." + H, 'the legend|Cleopatra'),
 (f"{CLEO} standing in front of the ancient pyramids and the Sphinx far away in the desert, smiling at the viewer." + H, 'Egyptian?|the pyramids'),
 (f"{CLEO} shrugging between two wooden signposts, each with a big question mark painted on it." + H, ''),
 (f"{CLEO} standing beside white Greek marble columns, holding a painted Greek amphora with a black-figure pattern." + H, 'Greek|the columns'),
 (f"{OCTA} sitting at a desk with a smirk, while {WRITER} scribbles on {SCROLL} beside him." + H, 'her enemy|Octavian'),
 ("four small picture frames in a row: two speech bubbles with Greek and Egyptian letters, " + CARPET + ", a large white pearl in a gold cup, a golden Roman eagle standard" + OBJ, 'the story|the picture frames'),
 (f"{YOU} waving at the viewer with a big friendly grin, the shield in his other hand." + H, 'you|the soldier'),
 (f"{YOU} standing guard on a hot stone quay in Alexandria under a blazing sun, {PHAROS} behind him across the harbour." + H, '30 BC|the soldier'),
 (f"{OCTA} standing triumphantly on a stone dock with arms raised, {YOU} standing behind him, holding his own big red shield in front of him, looking tired." + H, 'your boss|Octavian'),
 (f"{WRITER} standing proudly, holding up the scroll and the reed pen." + H, 'his writer|the writer'),
 (f"{WRITER} half buried in a mountain of papyrus scrolls, scribbling furiously with the reed pen." + H, 'busy|the scrolls'),
 (f"{CLEOG} standing on tiptoe trying on a big plain gold circlet crown that is far too large for her (no cobra, no wings), in front of a bronze mirror." + H, 'how?|the girl'),
]
P[1] = [
 (f"{MAP} half unrolled on a wooden table, Alexandria marked with a small red dot on the Egyptian coast" + OBJ, 'the beginning|the map'),
 (f"a stick-figure baby girl with a tiny dark tuft of hair asleep in a golden crib with blue cushions on a palace terrace, {PHAROS} and ships in the harbour behind; nobody else in the picture." + H, '69 BC|the baby'),
 ("a long painted family tree on a plain palace wall: many small round portraits of stick-figure kings and queens in white diadems, connected by gold lines; no furniture and no people in front of it" + OBJ.replace("no faces, ", ""), '300 years|the family tree'),
 ("four stick-figure Ptolemaic royals in Greek chitons and white diadems standing in a row on a palace terrace in Egypt, hands on hips, a small pyramid far behind them." + H, 'still Greek|the royals'),
 ("a stick-figure Macedonian general in a bronze Greek helmet with a horsehair crest and a short cloak, carrying a heavy golden throne away under one arm, pyramids far behind." + H, 'Ptolemy|the general'),
 ("a row of five identical stick-figure kings with white diadems and purple cloaks, each with a small name tag reading 'PTOLEMY'." + H, 'all of them|the kings'),
 ("a row of four stick-figure queens, all in Greek chitons with white diadem ribbons (no Egyptian costume, no laurel wreaths), hands on hips, with small name tags reading 'CLEOPATRA', 'BERENICE', 'ARSINOE', 'CLEOPATRA'." + H, ''),
 ("a long banquet table with six identical stick-figure royals in white diadems sitting behind it, their ball hands resting on the table top, and a confused stick-figure servant holding a stack of wax tablets by its edge." + H, 'confusing|the servant'),
 (f"{CLEO} as a teenager standing beside a big carved stone plaque with the Roman numeral 'VII'." + H, 'that\'s her|Cleopatra'),
 ("a stick-figure royal brother and sister in Greek chitons with white diadem ribbons, standing awkwardly side by side with hands at their sides at a small palace wedding altar with flowers." + H, 'family|the couple'),
 ("a stick-figure royal brother and sister in Greek chitons with white diadem ribbons (no Egyptian costume, no armour, no laurel) pulling a golden throne in a tug of war, both scowling." + H, 'a lot|the throne'),
 (f"{CLEOG} at a low table, one ball hand on a papyrus sheet of hieroglyphs and the other resting on the table, with a stick-figure bald Egyptian priest teacher in a white linen robe." + H, 'Egyptian|the hieroglyphs'),
 (f"{CLEO} as a teenager talking, surrounded by five speech bubbles containing Greek letters, Hebrew letters, hieroglyphs and other ancient scripts." + H, 'nine languages|the speech bubbles'),
 ("a stick-figure old Greek writer with a long white beard and a white himation, writing on a papyrus scroll, a lyre leaning beside his desk." + H, 'Plutarch|the writer'),
 (f"{CLEO} standing confidently with her hands on her hips, while far away across the harbour a big Roman warship with red sails appears.", 'trouble ahead|the warship'),
]
P[2] = [
 ("an empty golden throne in a quiet palace hall with a crown resting on a purple cushion on the seat and two lit oil lamps" + OBJ, '51 BC|the throne'),
 (f"{CLEO} at 18 kneeling while a stick-figure bald Egyptian priest in white linen holds a white diadem ribbon by both ends above her head." + H, '18|Cleopatra'),
 (f"{SCROLL} unrolled on a table, with two small drawn portraits of a young woman and a small boy side by side on it" + OBJ.replace("no faces, ", ""), 'the will|the scroll'),
 (f"{BOY} sitting on a golden throne far too big for him, feet dangling." + H, 'ten|the boy'),
 (f"{CLEO} rolling her eyes, standing beside {BOY} at a small palace wedding altar with flowers." + H, 'naturally|the couple'),
 (f"{CLEO} and {BOY} sitting on two thrones back to back, both scowling with their ball hands resting on the armrests." + H, ''),
 (f"three bare-headed stick-figure Greek palace advisers in long robes, each pushing with both ball hands on the back of {CLEO}, who looks indignant, out through a tall palace gate." + H, 'the advisers|the advisers'),
 (f"{CLEO} in a desert army camp with tents, sitting on a camp stool beside a camel, a few {SOLDIERS} with spears behind her." + H, 'Syria|the camp'),
 (f"a large Roman warship with red sails and oars arriving in the harbour of Alexandria, {PHAROS} on the shore" + OBJ, '48 BC|the ship'),
 (f"{CAESAR} stepping off a gangplank onto the quay, waving." + H, 'Caesar|Caesar'),
 (f"{CLEO} with a sudden bright idea: a glowing oil lamp hovering above her head, one finger-less round hand raised." + H, 'idea|the oil lamp'),
 (f"a running race on a dusty track: {CLEO} and {BOY} sprinting side by side toward {CAESAR} who stands behind a rope finish line held between two short wooden posts, holding up a laurel wreath." + H, 'the race|the finish line'),
 (f"{CLEO} stopping short with a worried face, hands on her hips." + H, 'one problem|Cleopatra'),
 (f"the stone walls of Alexandria lined with many {SOLDIERS}, white tunics, holding spears and round shields; {BOY} stands on the wall among them, pointing." + H, 'his army|the soldiers'),
]
P[3] = [
 (f"{SERV} rowing a small boat at night under a crescent moon, {CARPET} lying in the boat." + H, 'smuggled|the carpet'),
 (f"{SERV} carrying {CARPET} over his shoulder with both arms wrapped round it, one ball hand on top and one under it, walking up the palace steps, two small sandalled feet poking out of one end." + H, 'one servant|the servant'),
 (f"{SERV} unrolling {CARPET} across a palace floor in front of {CAESAR}, who sits on a chair." + H, ''),
 (f"{CLEO} popping up from the unrolled {CARPET} with arms wide, {CAESAR} amazed on his chair." + H, 'ta-da|Cleopatra'),
 (f"{CAESAR} suspiciously lifting the corner of {CARPET} with one round hand before sitting down." + H, 'just checking|Caesar'),
 (f"{CAESAR} and {CLEO} standing side by side, with small round age tags hanging on their clothes reading '52' and '21'." + H, ''),
 (f"{CAESAR} and {CLEO} shaking hands over {MAP} on a table, the sun rising through an open window arch behind them." + H, 'allies|the handshake'),
 (f"{CAESAR} and {CLEO} sitting together on a garden bench, hands in their laps, little red hearts floating above them." + H, ''),
 (f"{BOY} in plain oversized bronze armour leading a small army of {SOLDIERS}, pointing forward with a wooden sword." + H, 'war|the boy king'),
 ("an empty small wooden boat drifting on the river Nile among tall papyrus reeds, a small golden crown floating on the water beside it" + OBJ, 'the Nile|the crown'),
 (f"{CLEO} sitting on the golden throne, triumphant, her round hands resting on the armrests, a golden crown on a cushion beside her." + H, 'queen again|Cleopatra'),
 (f"{CLEO} signing a papyrus document with a reed pen at a table, beside {BOY12} who yawns." + H, 'paperwork|the document'),
 (f"{CLEO} and {BOY12} sitting at opposite ends of a very long stone bench, both bored, looking away from each other." + H, ''),
 (f"{CLEO} holding a swaddled baby in both arms, a ball hand under the baby and one at its side, {CAESAR} beside her looking proud." + H, 'Caesarion|the baby'),
 (f"{CAESARION}, standing proudly with hands on hips; nobody else in the picture." + H, 'little Caesar|the toddler'),
]
P[4] = [
 (f"{CLEO} carried on a curtained litter by four stick-figure bearers, each with both ball hands on the poles, through a Roman street with temples, stick-figure Romans in togas staring." + H, '46 BC|the litter'),
 (f"{CLEO} on the balcony of a villa with gardens and cypress trees, beside the river Tiber, Roman temples across the river." + H, 'the villa|the villa'),
 (f"{STATUE} inside a Roman temple with marble columns" + OBJ.replace("no faces, ", ""), 'gold|the statue'),
 ("three stick-figure Roman senators in white togas gasping in horror, hands on their cheeks." + H, 'horrified|the senators'),
 (f"{STATUE} on a pedestal, three small stick-figure Romans in togas below it shaking their round fists." + H, ''),
 (f"{YOU} standing guard, bored, beside {STATUE} on its pedestal." + H, 'you|the soldier'),
 ("the Roman Senate hall: an empty curule chair, a fallen green laurel wreath and a white toga with a purple border lying on the marble floor; calm, no blood" + OBJ, '44 BC|the laurel'),
 (f"a bare-headed stick-figure Roman official in a plain toga (no wreath) reading out {SCROLL} to three plain stick-figure Romans in togas." + H, 'the will|the scroll'),
 (f"{CAESARION}, looking sad, sitting alone on a stone step; nobody else in the picture." + H, 'not him|the boy'),
 (f"{OCTA} at 18, holding up {SCROLL} with a smug smile." + H, 'Octavian|Octavian'),
 (f"{CLEO} hurrying up a gangplank onto a ship, servants carrying wooden chests behind her." + H, 'fast|Cleopatra'),
 (f"{CLEO} on the golden throne in Alexandria, with {CAESARION} on a tiny throne beside her." + H, ''),
 (f"{MAP} torn into two halves, west and east, the halves pulled apart" + OBJ, 'split|the map'),
]
P[5] = [
 (f"a giant papyrus map of the Mediterranean on the floor, clearly torn into two pulled-apart halves: {OCTA} stands on the western half (Italy) and {ANTONY} on the eastern half (Greece, Egypt)." + H, 'Antony|Antony'),
 (f"{ANTONY} seated on a raised chair in a Greek city square of Tarsus with Greek columns (no lighthouse, no Egyptian columns), holding {SCROLL}, impatient." + H, '41 BC|the scroll'),
 (f"{BARGE} on a river, {CLEO} reclining on it dressed as the goddess Aphrodite in a shining golden gown with a rose garland, two stick-figure boys fanning her." + H, 'Tarsus|the barge'),
 (f"{ANTONY} tapping his foot with his hands on his hips, waiting." + H, 'sorry?|Antony'),
 (f"a big banquet in a palace hall full of flowers and food: {CLEO} and {ANTONY} side by side, each raising a golden cup with their own arm, two stick-figure musicians each holding a lyre." + H, 'party|the banquet'),
 (f"{ANTONY} asleep in a pile of cushions and flower garlands, a sun and a moon drawn above him." + H, 'for days|Antony'),
 (f"{CLEO} and {ANTONY} shaking hands on a bet over a table with tall stacks of gold coins." + H, 'the bet|the coins'),
 (f"{CLEO} holding a golden cup in one ball hand while a huge white pearl falls freely into it from above, {ANTONY} staring." + H, 'the pearl|the pearl'),
 ("THIS ONE SCENE IS MODERN (the only exception to the period rule): a present-day laboratory, modern glass lab beaker and goggles allowed; a modern stick-figure scientist in a white lab coat and safety goggles watching a glass beaker with a pearl in it on a lab bench." + H, 'tested|the beaker'),
 ("THIS ONE SCENE IS MODERN (the only exception to the period rule): a present-day laboratory, modern glass lab beaker allowed; the same modern stick-figure scientist in a white lab coat asleep at the lab bench with the head resting on folded arms, beside the glass beaker with the pearl, cobwebs on the beaker." + H, 'very long|the beaker'),
 (f"{CLEO} winking at the viewer, holding the golden cup." + H, ''),
 (f"{ANTONY} rowing a small boat eagerly after {BARGE} which sails away ahead." + H, 'follows|Antony'),
 (f"{CLEO} and {ANTONY} and two stick-figure friends in Greek clothes, each raising one cup in their own hand at a feast table, other hands on the table." + H, 'the club|the cups'),
 (f"{YOU} standing outside a closed door, holding a tall stack of red shields, music notes coming from behind the door." + H, 'you|the soldier'),
 ("two baby cradles side by side, one with a golden sun painted on it and one with a silver crescent moon painted on it, a tiny stick-figure baby asleep in each; nobody else in the picture." + H, 'twins|the cradles'),
 (f"{WRITER} in Rome, two plain Roman temple columns behind him (no Colosseum), holding the reed pen up and admiring its sharp tip, grinning, a small knife lying on the table." + H, 'meanwhile|the writer'),
]
P[6] = [
 (f"{ANTONY} at a Roman wedding with a stick-figure Roman bride with wavy light-brown hair and a flame-orange Roman bridal veil, {OCTA} watching, arms crossed with hands tucked out of sight." + H, 'Octavia|the bride'),
 (f"{ANTONY} tiptoeing away carrying a small leather sack tied to a stick over his shoulder toward a ship, looking back over his shoulder." + H, 'anyway|Antony'),
 (f"{ANTONY} on a stage in Alexandria handing small plain gold circlets, one at a time, to {CLEO} and four stick-figure children with thin stick arms: a 13-year-old boy with light-brown curly hair and a small laurel wreath, a boy and girl twin pair, and a toddler." + H, '34 BC|the crowns'),
 (f"{OCTA} with a sly grin, his two ball hands held close together in front of his chest with a small gap between them." + H, 'perfect|Octavian'),
 (f"{OCTA} on a speaker's platform pointing at a painted wooden board showing {CLEO} drawn as a witch with a pointy hat, a crowd of stick-figure Romans below." + H, 'sorceress|the painted board'),
 (f"{WRITER} writing the word 'EGYPTIAN' in big letters on {SCROLL}." + H, 'again|the scroll'),
 (f"{OCTA} shaking his head at a portrait of {ANTONY} on a wall." + H, ''),
 (f"{OCTA} pointing at Egypt on {MAP}, rows of {SOLDIERS} marching behind him." + H, 'war|Octavian'),
 (f"a big bronze balance scale: on one heavy low pan a small {ANTONY}, on the other pan, flying up, a small {CLEO}." + H, 'easier|Cleopatra'),
 (f"{POETS}, each holding one reed pen in one ball hand, writing on scrolls at a long desk, {WRITER} standing at the end directing them." + H, 'the poets|the poets'),
 (f"{POETS} proudly holding up by its edges a painted wooden board showing a silly crocodile monster wearing a white diadem." + H, 'monster|the painted board'),
 (f"{POETS} shrugging, one holding an empty picture frame with a question mark in it." + H, 'never met her|the poets'),
]
P[7] = [
 ("two fleets of ancient wooden warships with oars and square sails facing each other on the sea off a rocky Greek coast" + OBJ, 'Actium|the fleets'),
 ("a large ancient warship with purple sails breaking out of the battle line and sailing away, other warships behind" + OBJ, 'away|the ship'),
 (f"{ANTONY} on the deck of a small fast warship, pointing ahead, chasing the ship with purple sails in the distance." + H, 'follows|Antony'),
 (f"a line of {SOLDIERS}, brown tunics, on a beach laying down their shields and spears on the sand; nobody else in the picture, no queen, no general." + H, 'surrender|the soldiers'),
 (f"{YOU} (the only one with a red crest) among the same plain crestless surrendering soldiers on a Greek beach (no Egyptian statues, no palms), still holding the shield, looking confused." + H, 'you|the soldier'),
 ("three big question marks floating above a calm sea with a few distant ships; nothing else, no table, no columns" + OBJ, 'why?|the question marks'),
 ("three small picture frames in a row: a map with a curved arrow from western Greece south-east to Egypt, a scared stick-figure face with no hat or wreath, a puffing wind cloud blowing a sail; nothing below the frames" + OBJ.replace("no faces, ", ""), ''),
 (f"{WRITER} writing confidently on {SCROLL}, nodding to himself." + H, 'they know|the writer'),
 (f"{SCROLL} on a desk with the word 'COWARD' written in big letters, a reed pen beside it" + OBJ, ''),
 (f"{WRITER} finishing underlining the word 'COWARD' three times on {SCROLL}, very pleased." + H, ''),
 (f"{OCTA} standing on the quay of Alexandria with {PHAROS} behind him, rows of {SOLDIERS} arriving by ship." + H, '30 BC|Octavian'),
 ("a bronze muscle breastplate and a red military cloak lying on a palace step at sunset, no helmet; calm, no blood" + OBJ, ''),
 (f"{CLEO} standing with dignity in a palace room, two stick-figure Roman guards at the door, one of them {YOU}." + H, 'captured|Cleopatra'),
]
P[8] = [
 (f"{OCTA} smiling and imagining a parade: a big thought bubble shows a Roman triumph chariot with laurels and a crowd." + H, 'the triumph|the thought bubble'),
 (f"{CLEO} frowning at a small painting on the wall that shows a small stick-figure queen in a white diadem walking sadly behind a Roman triumph chariot." + H, 'seen it|the painting'),
 (f"a stick-figure maidservant with dark hair tied back and a plain white linen dress carrying {FIGS} with both ball hands into a room; nobody else in the picture." + H, 'the figs|the basket'),
 (f"an empty golden couch with purple cushions in a quiet palace room, a white diadem ribbon lying on the cushion and {FIGS} beside it; calm, no people" + OBJ, 'golden couch|the couch'),
 ("a single lit oil lamp beside a white diadem ribbon on a small marble table" + OBJ, '39|the diadem'),
 (f"{FIGS} on a table with a big question mark above it" + OBJ, 'snake?|the basket'),
 ("two stick-figure ancient writers: an old one with a long white beard and a white himation, and one with short dark curly hair, arguing over a papyrus scroll, both shrugging." + H, 'not sure|the writers'),
 (f"a long Egyptian cobra stretched out on the sand beside a long wooden measuring rod, next to the small {FIGS} for scale" + OBJ, 'two metres|the cobra'),
 ("a small clay vial with a stopper standing alone on a plain marble table, nothing else" + OBJ, 'poison?|the vial'),
 (f"{MAP} on a plain table with a big brush painting Egypt red; nothing else on the table" + OBJ, 'province|the map'),
 (f"{OCTA} a little older, still clean-shaven with the short neat light-brown fringe, NOT balding, wearing a laurel wreath, standing like a statue on a marble pedestal." + H, 'Augustus|Augustus'),
 (f"a tall stack of papyrus scrolls with red wax seals, {WRITER} leaning on it proudly." + H, 'official|the scrolls'),
 (f"a painted wooden board showing a glamorous stick-figure Egyptian-film-style queen (a stick figure, not a realistic woman) with heavy eye make-up and a cobra crown, pyramids behind her" + OBJ.replace("no faces, ", ""), ''),
 (f"{CLEO} standing hands on hips, unimpressed, beside the glamorous painted board, now torn into two halves on the floor." + H, 'Greek|Cleopatra'),
 (f"{CLEO} on the golden throne surrounded by scrolls and speech bubbles with different ancient scripts, ships and {PHAROS} behind her." + H, '21 years|Cleopatra'),
 (f"a sandy shore of Alexandria by the sea, {PHAROS} small in the distance, a small wooden shovel stuck in the sand and a big question mark above" + OBJ, 'never found|the shovel'),
 (f"{YOU} with NO helmet (his ginger hair and freckles visible, helmet on the bench) in a Roman tavern, telling a story with big gestures to three plain stick-figure Roman men in plain tunics at a table with cups." + H, 'you|the soldier'),
 (f"{YOU} with NO helmet (his ginger hair visible) putting one ball hand on his forehead in despair, while the same three plain stick-figure Roman men in plain tunics each hold up one little red heart." + H, 'pretty?|the friends'),
 (f"{CLEO} on a small stage between two wooden signs reading 'GENIUS?' and 'VILLAIN?'." + H, 'comments|the signs'),
 ("a dark stone castle on a rocky hill under a big moon, a bat flying past; nothing else in the picture" + OBJ, 'next time|the castle'),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
for i, s in enumerate(SHOTS, 1):
    if not s[2]: REUSE[i] = i - 1
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure CLEOPATRA (": "cleo", "stick-figure little CLEOPATRA (": "cleo", "stick-figure JULIUS CAESAR (": "caesar",
       "stick-figure MARK ANTONY (": "antony", "stick-figure OCTAVIAN (": "octavian", "stick-figure 'you'": "you"}
JOAN_STYLE = "ff7be593-ec68-4574-9c34-16db87fc0e8b"   # Joan-2 frame 81 (rich detailed stick-figure scene)
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/cleo.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if l.strip() and not l.startswith("#")}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return "stick-figure" in d or "stick figure" in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    n, _, tgt = n.partition("|"); tgt = tgt or "the thing the note refers to"
    note = (f" Handwritten black-ink marker note '{n}' with exactly ONE simple clean arrow (one smooth stroke, one arrowhead, no underline, no second arrow) placed in open white space; "
            f"the arrow points directly at {tgt} and stops just short of it with a small gap, never touching or overlapping anything." if n else " No handwritten notes.")
    if is_people(i) and "objects only" not in d:
        note += (" Every person here is a simple white round-headed stick figure with a simple ink face and thin black ink limbs, small round white hands, "
                 "exactly two arms, two hands and two legs, every hand attached to its own arm, dressed as described; draw exactly the stick figures described and no others.")
    elif "objects only" in d: note += " No living people."
    extra = " Only what is described: do not add extra people or objects. Keep the background pure white."
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra + (NEG if is_people(i) and "objects only" not in d else "")
def request(i):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    pr = prompt(i)
    if is_people(i):
        m.append({"role": "image_references", "value": JOAN_STYLE})
        pr += " The last reference image is ONLY a drawing-style example: copy its stick-figure drawing style and its level of detail, not its people, objects, emblems or scene."
    q = {"model": "gpt_image_2_6", "aspect_ratio": "16:9", "use_unlim": False, "use_case": "illustration", "prompt": pr}
    if m: q["medias"] = m
    return {"index": i, "params": q}
if __name__ == "__main__":
    import json, sys
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    print(len(SHOTS), "lines,", len(SHOTS) - len(REUSE), "frames, reuse", REUSE)
    if len(sys.argv) > 2 and sys.argv[1] == "list":
        print(json.dumps([request(int(i)) for i in sys.argv[2].split(",")]))
    elif len(sys.argv) > 2:
        a, b = int(sys.argv[1]), int(sys.argv[2])
        print(json.dumps([request(i) for i in range(a, b + 1) if i not in REUSE]))
# filled after the frames are generated and reviewed (same rules as Jobs)
STAMPS = {45: "TA-DA!", 65: "NOT HIM", 101: "SURRENDER", 110: "CAPTURED"}   # punchlines; the matching note is dropped
DROP_NOTES = {45: "all", 65: "all", 101: "all", 110: "all"}
# always laid: the arrow is drawn into the scene (28, 86), or the note names a person / place
FORCE_NOTES = {28, 86, 1, 7, 17, 26, 35, 38, 55, 66, 70, 71, 72, 86, 98, 121}
