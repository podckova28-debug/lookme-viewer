# Lenin in the Jobs / Cleopatra / Bruce Lee stick-figure applique format (gpt_image_2_6): frame -> (part, line, prompt, note|arrow target). One shot per line.
# Hook: "born revolutionary, man of the people, stormed a palace - that's the poster story"; 'you' = a young soldier guarding the Smolny door in Oct 1917
# who will not let Lenin in without a pass (line 8 + part 6); callback at the end (nobody believes you). Running gags: Kerensky (headmaster -> his son),
# the pass, the wig and bandage, the bread inkwell, ~150 names. Executions, terror, famine and deaths are told plainly and briefly: no jokes, no bodies.
#
# STORY BIBLE (rules 17.12: rich period setting in every frame; every character labelled the first time they appear; notes never repeat words drawn in the picture)
#  Lenin 1917-1924: short, bald head with a reddish-brown fringe of hair at the back and sides, small reddish-brown goatee and moustache, lively narrow eyes,
#   dark three-piece suit, white shirt, dark tie with white polka dots, dark flat worker's cap in street scenes, dark winter coat in winter.
#  Volodya child (~10): curly reddish hair, grey school tunic with a belt. Student (17): short reddish hair, grey high-school uniform.
#  Lenin 1890s-1900s: young, already balding, reddish beard, dark suit. Disguise 1917: clean-shaven face, a dark wig, a white bandage around the jaw, worker's cap.
#  'You': a young soldier in Petrograd 1917: grey army greatcoat, grey peaked cap, a red armband, round face, a rifle slung on the back (never pointed at anyone).
#  Krupskaya: plain dark dress, hair in a bun, round face. Kerensky (1917): short brushed-back hair, military-style jacket. Father: grey beard, school inspector's uniform.
#  Mother: dark hair parted in the middle, long dark 1880s dress. Brother Alexander: dark hair, student uniform.
#  Recurring objects word for word: PASS (a small paper pass card), WIG, BRIDGE, TRAIN (the sealed train: a dark green 1917 railway carriage with chalk seals on the doors),
#   ARMOURED CAR (a 1917 grey armoured car), HUT (a hut made of hay by a lake), SMOLNY (a long pale yellow classical building with white columns), PALACE (a long green-and-white baroque palace).
#  Period 1870-1924, Russia / Siberia / Switzerland: no logos, no brand names, no modern objects; plain red flags without symbols; no hammer-and-sickle or swastika or any emblem;
#  no blood, no gore, no dead bodies, no weapons aimed at people.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm beige, black, white, brick red and a little gold accent, "
         "playful humorous cartoon tone; cut out on white. Detailed clothes with folds and fabric textures. "
         "Russia and Europe between 1870 and 1924: clothes, buildings and objects of the year of the scene; no logos, no brand names, no emblems or symbols on flags; "
         "no gore, no blood, no dead bodies, no weapon pointed at anyone. "
         "A full, detailed period setting around the action (room or street, furniture, props, textures) filling the picture, like the reference style image; "
         "but draw ONLY the people named in the description: no extra people or onlookers unless described. "
         "The scene is a cut-out on pure white paper: the white margin around it stays plain. Only if the description mentions a card, sign or label with words, write exactly those words; otherwise no writing. "
         "Every person, including people in portraits, posters and photos, is a stick figure, never a realistic portrait. ")
LENIN = ("stick-figure LENIN (as in reference image): short man, bald head with a reddish-brown fringe of hair at the back, small reddish-brown goatee and moustache, "
         "lively narrow eyes, dark three-piece suit, white shirt, dark polka-dot tie")
LENINCAP = LENIN + ", a dark flat worker's cap"
YOUNGLENIN = ("stick-figure young LENIN (as in reference image, but in the 1890s: already balding, reddish beard, dark suit and tie)")
DISGUISE = ("stick-figure LENIN in disguise (as in reference image, but clean-shaven, wearing a dark wig, a white bandage tied around his jaw, and a worker's cap)")
KID = "a stick-figure little boy of ten with curly reddish hair in a grey 1880s school tunic with a belt"
STUDENT = "a stick-figure seventeen-year-old with short reddish hair in a grey 1880s high-school uniform"
YOU = ("stick-figure 'you' (as in reference image): young soldier with a round face, grey army greatcoat, grey peaked cap, a red armband, a rifle slung on his back")
NADYA = "a stick-figure woman with a round face, hair in a bun, in a plain dark long dress"
DAD = "a stick-figure father with a grey beard in a dark 1880s school inspector's uniform"
MUM = "a stick-figure mother with dark hair parted in the middle in a long dark 1880s dress"
SASHA = "a stick-figure young man with dark hair in a dark 1880s student uniform"
KERENSKY_OLD = "a stick-figure stern old headmaster with grey side whiskers in a dark 1880s frock coat"
KERENSKY = "a stick-figure man with short brushed-back hair in a khaki military-style jacket"
STALIN = "a stick-figure man with thick black hair and a big black moustache in a plain grey military tunic, seen from behind or half in shadow"
PASS = "a small paper pass card"
TRAIN = "a dark green 1917 railway carriage with white chalk seals on its doors"
ACAR = "a grey 1917 armoured car with a small turret"
HUT = "a small hut made of hay beside a lake"
SMOLNY = "a long pale yellow classical building with white columns"
PALACE = "a long green-and-white baroque palace"
OBJ = "; still life, objects only: no people, no faces, no hands"
H = (" All hands are small SOLID plain WHITE round balls with a thin dark outline, no fingers, no thumbs, no lines inside the ball; every arm is ONE thin black ink line along its WHOLE length "
     "(never a fat white or skin-coloured tube, even below a sleeve) from its own shoulder or sleeve to ONE hand; no extra ball at the cuff, no arm coming out of the chest; "
     "two hands never merge into one ball and are never joined by a bar; every ball hand sits at the end of a visible arm.")
P = {}
P[0] = [
 (f"{LENINCAP} on a wooden tribune, one arm stretched forward, plain red flags behind him, a 1917 Petrograd street with old buildings in the background." + H, 'Lenin|Lenin'),
 (f"{LENINCAP} standing among stacks of grain sacks and factory crates in a 1917 workshop yard, hands on hips, a smoking factory chimney behind." + H, 'man of the people?|Lenin'),
 (f"{LENINCAP} running ahead with one arm raised in front of {PALACE}, plain red flags, snowy square." + H, 'stormed a palace?|Lenin'),
 (f"{LENIN} shrugging with a small smile next to an old propaganda poster on a brick wall showing a heroic stick figure, two big question marks above him." + H, "the poster story|the poster"),
 (f"{KID} at an upright piano in a cosy 1880s drawing room with lace curtains, a samovar and family portraits; {MUM} turning the music page." + H, 'a nobleman\'s son|the boy'),
 (f"{YOUNGLENIN} in a 1890s provincial courtroom, holding a thick legal folder and looking puzzled, a judge's bench with an empty chair and a big clock behind." + H, 'the lawyer|Lenin'),
 (f"{PALACE} at night in the snow, with only two small stick-figure young guards at the gate looking bored, one yawning." + H, 'barely defended|the guards'),
 (f"{YOU} waving at the viewer with a nervous grin on a 1917 Petrograd street with a tram and old shop fronts." + H, 'you|the soldier'),
 (f"{YOU} standing by a lamp post on a snowy 1917 Petrograd embankment, a river and a bridge behind him." + H, 'October 1917|the soldier'),
 (f"{YOU} standing beside a tall wooden double door in a long corridor, holding up {PASS} and checking it with a serious face." + H, 'your job|the pass'),
 (f"{YOU} blocking the tall double door with arms spread wide, a stern face, a queue of three stick-figure people holding passes." + H, 'nobody|the soldier'),
 (f"{KID} standing on a riverbank of the wide Volga with a small wooden town and church domes behind him, looking up at a giant question mark in the sky." + H, 'how?|the boy'),
]
P[1] = [
 ("an old 1870 wall calendar page showing APRIL 1870 pinned to a wooden wall, a small oil lamp and an icon shelf beside it" + OBJ, 'the beginning|the calendar'),
 (f"a small 1870s town on a high bank of the Volga with wooden houses, a church with green domes, steamboats on the river; a baby in a cradle in an open window" + OBJ.replace("no faces, ", ""), 'Simbirsk|the town'),
 (f"{DAD} in a 1870s study full of books and a globe, a medal on his chest, writing a report." + H, 'his father|the father'),
 (f"{MUM} at the upright piano in the drawing room, teaching {KID} and two small sisters who sit beside her." + H, 'his mother|the mother'),
 (f"{KID} at a school desk in an 1880s classroom raising his hand, a blackboard with sums, a stove and other empty desks." + H, 'top student|the boy'),
 (f"{STUDENT} holding a small gold medal on a ribbon in a school hall with a portrait frame and tall windows." + H, 'gold medal|the medal'),
 (f"{KERENSKY_OLD} at a big desk signing a certificate with a quill, a small gold medal on the desk, a school hall behind." + H, 'Kerensky|the headmaster'),
 (f"{STUDENT} tying a small string around his finger as a reminder, a thoughtful face, in a hallway with a coat rack." + H, 'remember|the string'),
 (f"a family portrait in an oval frame on a wall cracking down the middle, a dark ribbon on the corner of the frame" + OBJ, 'everything breaks|the portrait'),
 ("an empty armchair in a 1886 study with a closed book and a pair of spectacles on it, a candle burning low" + OBJ, 'his father dies|the armchair'),
 (f"{SASHA} in a dark 1880s room being led away by two stick-figure gendarmes in grey coats, a stack of papers on the floor." + H, 'his brother|the young man'),
 ("a secret 1880s student meeting table with papers, a hollowed-out book, chemistry flasks and a map of Saint Petersburg" + OBJ, 'a plot|the table'),
 ("a single candle on a prison window sill behind iron bars, a small crust of bread and a closed prayer book; snowy courtyard outside" + OBJ, 'twenty one|the candle'),
 (f"{STUDENT} sitting alone at a window in the family home in Simbirsk, looking out at the grey Volga with a very serious face." + H, 'seventeen|the student'),
]
P[2] = [
 (f"{STUDENT} with a small suitcase walking up the steps of a big white 1880s university building with columns in Kazan." + H, 'Kazan|the university'),
 ("an 1887 tear-off calendar with only three pages left on the nail, a student cap hanging beside it" + OBJ, 'a few months|the calendar'),
 (f"{STUDENT} shouting among four other stick-figure students waving their caps in a university hall with portraits and a staircase." + H, 'expelled|the student'),
 (f"{STUDENT} with a suitcase arriving at a country manor with a birch alley, a wooden fence and a policeman on a horse watching from the gate." + H, 'the countryside|the manor'),
 (f"{STUDENT} lying in a hammock under birch trees reading a thick book, a tower of other books on the grass, a samovar on a garden table." + H, 'reading|the books'),
 ("a thick old 1880s book titled 'MARX' lying open on a wooden table, covered in pencil notes and bookmarks, a magnifying glass and a candle beside it" + OBJ, 'again and again|the book'),
 (f"{YOUNGLENIN} in an exam hall in Saint Petersburg receiving a diploma from three stick-figure examiners at a long green table." + H, 'top marks|the diploma'),
 (f"{YOUNGLENIN} standing proudly in a small 1890s lawyer's office in Samara with a desk, shelves of law books and a brass sign on the door reading 'V. ULYANOV'." + H, 'Samara|Lenin'),
 ("a stack of about twelve tied paper case folders on a lawyer's desk with an inkwell and a brass lamp" + OBJ, 'a dozen cases|the folders'),
 (f"{YOUNGLENIN} in a courtroom slumping on a bench, holding his head, a judge's gavel coming down on the bench." + H, 'lost|Lenin'),
 (f"{YOUNGLENIN} hanging his lawyer's robe on a hook by the office door and putting on a coat, books stacked by the door." + H, 'not for him|the robe'),
 (f"{YOUNGLENIN} writing fast by candlelight in a small attic room full of pamphlets and books, a stack of printed leaflets beside him." + H, 'revolution|Lenin'),
]
P[3] = [
 (f"{YOUNGLENIN} talking to three stick-figure factory workers in caps in a smoky 1890s Saint Petersburg factory yard with chimneys and barrels." + H, 'the workers|the workers'),
 (f"{YOUNGLENIN} being led out of a doorway on a snowy street by two stick-figure gendarmes in grey greatcoats, a horse-drawn police sleigh waiting." + H, '1895|Lenin'),
 (f"{YOUNGLENIN} sitting at a small table in a narrow 1890s prison cell with a barred window, a cot, a stack of library books and an oil lamp." + H, 'prison|Lenin'),
 (f"close-up of an old library book open on a table, faint invisible lines between the printed lines, a small cup of milk with a tiny brush beside it" + OBJ, 'milk|the cup'),
 ("an old book page held over a candle flame, brown handwriting appearing between the printed lines" + OBJ, 'secret ink|the page'),
 ("a tiny inkwell made of bread with milk inside it on a prison table, a pen beside it, a barred window behind" + OBJ, 'bread inkwell|the inkwell'),
 (f"{YOUNGLENIN} at the prison table quickly popping a tiny piece of bread into his mouth with an innocent face, a stick-figure guard's eye peeping through the door hatch." + H, 'gulp|the bread'),
 ("a snowy Siberian village with log houses, birch trees, a frozen river and a horse sleigh on the road" + OBJ.replace("no faces, ", ""), 'Siberia|the village'),
 (f"{YOUNGLENIN} and {NADYA} standing together in a small wooden Siberian church, both smiling, a few candles and icons behind them." + H, 'Nadezhda Krupskaya|the woman'),
 (f"{YOUNGLENIN} skating on a frozen river with a hunting rifle on his back, {NADYA} waving from the bank in a fur hat, snowy birch forest behind." + H, 'skating|Lenin'),
 (f"{YOUNGLENIN} and {NADYA} writing at a table in a cosy log-house room with a big white stove, a cat asleep on the stove and snow at the window." + H, 'quiet|the room'),
 (f"{YOUNGLENIN} with a suitcase on the deck of a 1900 steamship leaving a harbour, looking back at the shore." + H, 'leaving Russia|Lenin'),
]
P[4] = [
 (f"{LENIN} with a suitcase covered in travel labels standing on a 1900s European railway platform under a big station clock." + H, 'abroad|Lenin'),
 ("a big old map of Europe pinned to a wall with a red string zigzagging between pins at Munich, London, Geneva, Paris, Krakow and Zurich" + OBJ, 'six cities|the map'),
 (f"{LENIN} folding small newspapers into the false bottom of a suitcase in a cramped print room with a hand printing press and stacks of paper." + H, 'smuggled|the suitcase'),
 (f"{LENIN} writing his signature 'LENIN' on a sheet of paper at a desk with a quill, crumpled papers with crossed-out names on the floor." + H, 'a new name|the signature'),
 ("a big pile of small paper name tags with different made-up names on a desk, a few falling off the edge" + OBJ, '150 names|the name tags'),
 (f"{LENIN} and a rival stick-figure revolutionary with glasses pulling a long party banner in two, the cloth tearing in the middle, in a 1903 meeting hall with chairs." + H, '1903|the banner'),
 (f"{LENIN} standing on a chair in the meeting hall pointing at a small chalkboard reading 'BOLSHEVIKS = MAJORITY'." + H, 'the majority|the chalkboard'),
 (f"{LENIN} with only four stick-figure supporters on one side of the meeting hall, a much bigger crowd of stick figures on the other side." + H, 'not really|the small group'),
 (f"a newspaper headline board on a 1903 street reading 'BOLSHEVIKS', a glue pot and brush beside it" + OBJ.replace("no faces, ", ""), 'the name sticks|the board'),
 (f"{LENIN} and {NADYA} in a small 1917 Zurich room above a shoemaker's shop, boots hanging in the shop window below, a narrow old street." + H, 'Zurich|the shop'),
 (f"{LENIN} speaking to a small group of six stick-figure young listeners in a modest Zurich meeting room, a tired face, one hand raised." + H, 'I may not live to see it|Lenin'),
 ("a 1917 Swiss calendar with six weeks crossed out in red, a newspaper on the desk with the headline 'REVOLUTION IN RUSSIA'" + OBJ, 'six weeks later|the newspaper'),
]
P[5] = [
 ("an empty golden imperial throne in a grand hall, a crown lying on the seat, a crumpled abdication paper on the floor" + OBJ, 'February 1917|the throne'),
 (f"{LENIN} pacing in the small Zurich room, holding a newspaper, a big map of Europe on the wall with war lines and little cannons drawn on it." + H, 'stuck|Lenin'),
 (f"a stick-figure German diplomat in a spiked 1917 helmet and grey uniform sliding a ticket across a café table to {LENIN}." + H, 'an offer|the ticket'),
 (f"{TRAIN} on tracks through the German countryside, steam puffing, {LENIN} looking out of the window." + H, 'the sealed train|the seals'),
 (f"a big map of Europe with a small train drawn moving from Germany toward Russia, a German general pointing at the Russian front line with a stick" + OBJ.replace("no faces, no hands", "no faces"), 'the plan|the map'),
 (f"{LENIN} stepping off the train at night onto the platform of a 1917 Petrograd railway station with tall arched windows and plain red flags." + H, 'Finland Station|Lenin'),
 (f"{LENINCAP} standing on top of {ACAR} at night, one arm raised, a searchlight beam behind him, plain red flags." + H, 'the armoured car|the car'),
 ("three hand-painted banners on poles reading 'PEACE', 'LAND' and 'BREAD' against a 1917 Petrograd street with tram wires" + OBJ.replace("no faces, ", ""), 'three words|the banners'),
 ("a 1917 government arrest warrant pinned to a wall with a small drawn portrait of a stick figure, a police whistle and a lantern beside it" + OBJ, 'wanted|the warrant'),
 (f"stick-figure LENIN (as in reference image, but now clean-shaven) looking in a small mirror and shaving off his beard with a razor, a basin and towel, {HUT} seen through the window." + H, 'no beard|Lenin'),
 (f"stick-figure LENIN (as in reference image, but clean-shaven, in a worker's cap) sitting on a stump outside {HUT} writing in a notebook on his knee, a lake, reeds and a small rowing boat behind him." + H, 'the haystack|the hut'),
]
P[6] = [
 ("a 1917 Petrograd street at night with a tram, lit windows and a big tear-off calendar on a wall showing 25 OCTOBER" + OBJ.replace("no faces, ", ""), 'the moment|the calendar'),
 (f"{YOU} pointing at himself with a surprised grin, the long corridor and tall double door behind him." + H, 'you!|the soldier'),
 (f"{YOU} standing guard at the tall double door at the top of the steps of {SMOLNY} at night, lanterns and a few parked 1917 motor cars." + H, 'Smolny|the building'),
 (f"{DISGUISE} walking up the steps toward {YOU} in the lantern light, waving cheerfully." + H, 'a short man|the man'),
 (f"{YOU} holding out one hand palm up for a pass, {DISGUISE} patting his empty coat pockets." + H, 'no pass|the pockets'),
 (f"{YOU} blocking the door with his arms crossed and a stern face, {DISGUISE} looking up at him with raised eyebrows." + H, 'no!|the soldier'),
 (f"a stick-figure tall bodyguard in a worker's coat arguing loudly with {YOU} at the door, while {DISGUISE} slips past behind them into the building among three other stick figures." + H, 'slips past|the man in the wig'),
 (f"plain red flags over a 1917 Petrograd bridge with two small stick-figure sailors and an old post office and a railway station in the background at night." + H, 'the bridges|the bridge'),
 (f"{PALACE} at night with only a few stick-figure young cadets and three stick-figure women soldiers standing by the gate, rifles held upright, looking unsure." + H, 'the defenders|the cadets'),
 (f"the grand staircase of the palace in the early morning light, plain red flags, a few stick-figure sailors walking up calmly, an overturned chair." + H, '2 a.m.|the staircase'),
 (f"{KERENSKY} hurrying away from the palace in an open 1917 motor car, looking back over his shoulder." + H, 'Kerensky|Kerensky'),
 (f"two framed pictures side by side on a wall: {KERENSKY_OLD} signing a medal, and {KERENSKY} in his motor car." + H, 'father and son|the pictures'),
]
P[7] = [
 (f"{LENIN} sitting behind a big desk in a 1918 government office with tall windows, telephones and piles of papers, a plain red flag in the corner." + H, 'the head|Lenin'),
 (f"{LENIN} signing a long treaty at a table with a stick-figure German officer, a big map behind them with a large part shaded and cut off." + H, 'peace|the map'),
 (f"{LENIN} looking out of a train window as the walls and towers of the Moscow Kremlin with red brick towers come into view." + H, 'Moscow|the Kremlin'),
 ("a big 1918 map of Russia with red and white arrows pushing against each other, little toy soldiers in red and white on it" + OBJ, 'civil war|the map'),
 ("two groups of toy tin soldiers facing each other on a map table, one painted red and one painted white, a burning candle in between" + OBJ, 'Reds and Whites|the toy soldiers'),
 (f"{LENIN} in a coat and cap leaving a 1918 Moscow factory yard after a speech, a crowd of stick figures behind; a small cloud of smoke at the side." + H, 'August 1918|Lenin'),
 (f"{LENIN} sitting up in a bed with a bandaged shoulder, a doctor in a white coat beside him, a pile of papers on the blanket." + H, 'survives|Lenin'),
 ("a doctor's X-ray of a neck with a small bullet visible, clipped to a lit window, a 1922 calendar beside it" + OBJ, 'the bullet|the bullet'),
 ("a dark 1918 office with a desk, a single lamp, a stack of arrest orders and a rubber stamp; a heavy door half open" + OBJ, 'the Red Terror|the orders'),
 ("an empty cold prison corridor with closed iron doors and a single lamp, snow falling past a barred window" + OBJ, 'no trial|the corridor'),
 (f"a small market stall reopening with bread, apples and boots, a stick-figure trader smiling, and {LENIN} watching from a corner with his hands behind his back." + H, 'March 1921|the stall'),
 ("an empty bread shop window with bare shelves and a 1921 sign 'NO BREAD', a long empty queue rope outside" + OBJ.replace("no faces, ", ""), 'famine|the shop'),
]
P[8] = [
 (f"{LENIN} sitting in a wicker chair on a terrace of a country house in Gorki, a blanket on his knees, autumn trees behind." + H, '1922|Lenin'),
 (f"{LENIN} in the wicker chair with one arm resting still on the blanket, a cane against the chair, a quiet garden." + H, 'strokes|Lenin'),
 (f"{LENIN} in the wicker chair dictating, {NADYA} writing fast on a notepad beside him, a lamp and a tea glass on a side table." + H, 'the letter|the notepad'),
 (f"{STALIN} standing in a long dim corridor, his shadow stretching across the floor toward the viewer." + H, 'Stalin|Stalin'),
 ("a typed 1923 letter on a desk with one line underlined in red pencil: 'MOVE HIM'" + OBJ, 'too rude|the letter'),
 ("the typed letter lying in an open desk drawer that is being slowly pushed shut, dust on the desk" + OBJ, 'nobody does|the drawer'),
 ("an empty wicker chair on the terrace in winter, a blanket folded on it, snow falling on the garden" + OBJ, '21 January 1924|the chair'),
 ("a dark red granite mausoleum on a snowy Red Square with the Kremlin wall and a tower behind it, two tiny guards at the door" + OBJ.replace("no faces, ", ""), 'the mausoleum|the mausoleum'),
 ("the same red granite mausoleum on Red Square today, a modern queue of small stick-figure tourists with cameras and a summer sky" + OBJ.replace("no faces, ", ""), 'still there|the queue'),
 ("an old city street sign being changed: a worker's ladder, the old sign 'PETROGRAD' on the ground and a new sign 'LENINGRAD' going up" + OBJ.replace("no faces, ", ""), 'renamed|the new sign'),
 (f"{KID} at the upright piano in the cosy drawing room, a small framed portrait of his brother on top of the piano." + H, 'born a revolutionary?|the boy'),
 (f"{LENIN} with a pile of suitcases covered in Swiss, French and English travel labels, a worker's cap in his hand." + H, 'man of the people?|the suitcases'),
 ("an old 1920s film camera on a tripod in a palace courtyard, a director's megaphone and a clapperboard on a chair, painted crowd extras' caps on a rack" + OBJ, 'staged|the camera'),
 (f"{YOU} older, with grey hair, in a 1960s Leningrad kitchen with a teapot, telling a story with big gestures to two stick-figure grandchildren." + H, 'you|the old soldier'),
 (f"{YOU} older, holding up {PASS} proudly at the kitchen table, the grandchildren grinning." + H, 'the story|the pass'),
 (f"{YOU} older, alone at the kitchen table, the grandchildren walking away laughing." + H, 'nobody believes|the grandchildren'),
 (f"{LENIN} standing on a small stage between two wooden signs reading 'HERO?' and 'OPENED THE DOOR?'." + H, 'comments|the signs'),
 ("(reused: Cleopatra character reference from history/cleopatra2/chars/cleo.jpg; ending points to Cleopatra, user 18.12)", 'next time|Cleopatra'),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure LENIN (": "lenin", "stick-figure young LENIN (": "lenin", "stick-figure LENIN in disguise (": "lenin", "stick-figure LENIN (as in reference image, but": "lenin", "stick-figure 'you'": "you"}
JOAN_STYLE = "ff7be593-ec68-4574-9c34-16db87fc0e8b"
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/lenin.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if l.strip() and not l.startswith("#")}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return ("stick-figure" in d or "stick figure" in d) and "objects only" not in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    n, _, tgt = n.partition("|"); tgt = tgt or "the thing the note refers to"
    note = (f" Handwritten black-ink marker note '{n}' with exactly ONE simple clean arrow (one smooth stroke, one arrowhead, no underline, no second arrow) placed in open white space "
            f"at MID-HEIGHT on the left or right side of the picture, NEVER along the top edge, with a wide empty margin above it, so the whole note is fully visible and never cut off by any edge; the arrow points at {tgt} and stops just short of it with a clear gap, never touching or overlapping anything." if n else " No handwritten notes.")
    if is_people(i):
        note += (" Every person here is a simple white round-headed stick figure with a simple ink face and thin black ink limbs, small round white hands, "
                 "exactly two arms, two hands and two legs, every hand attached to its own arm, dressed as described; draw exactly the stick figures described and no others.")
    elif "objects only" in d: note += " No living people."
    extra = " Do not add extra people. Keep the white margin around the scene plain white."
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra + (NEG if is_people(i) else "")
def request(i):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    pr = prompt(i)
    if is_people(i):   # 18.12: objects-only frames got people copied from the style image -> no style image there
        m.append({"role": "image_references", "value": JOAN_STYLE})
        pr += " The last reference image is ONLY a drawing-style example: copy its drawing style and its level of detail, not its people, objects, emblems or scene."
    q = {"model": "gpt_image_2_6", "aspect_ratio": "16:9", "use_unlim": False, "use_case": "illustration", "prompt": pr}
    if m: q["medias"] = m
    return {"index": i, "params": q}
PAPER_COLOR = (196, 104, 74)   # terracotta paper, the whole video (user 18.12)
STAMPS = {}
DROP_NOTES = {}
FORCE_NOTES = {1, 8, 15, 16, 19, 23, 47, 84, 101,   # first appearances: Lenin, you, father, mother, Kerensky's father, brother, Krupskaya, Kerensky, Stalin
               10, 25, 31, 36, 37, 40, 45, 54, 60, 66, 75, 79, 93, 94, 100, 102, 103, 105, 108, 112}   # arrows glued to the scene (notes_audit 18.12)
if __name__ == "__main__":
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    print(len(SHOTS), "lines")
