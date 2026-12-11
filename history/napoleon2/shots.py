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
 (f"{NAP} drawn very tiny, about knee-high, standing next to a normal-sized wooden chair, looking annoyed", "short?"),
 (f"three stick-figure people in 1800s clothes pointing and laughing at a very tiny {NAP}", "everybody"),
 (f"{NAP} at normal adult height, arms crossed, smug, next to the same wooden chair", "nope"),
 (f"{NAP} standing against a wall height chart marked in centimetres with a line at 169, beside a stick-figure French soldier exactly the same height", "169 cm"),
 (f"{GIL} sitting at a wooden drawing desk drawing a very tiny cartoon Napoleon with a huge hat, grinning mischievously", "the culprit"),
 (f"{BOY} standing alone on a tiny island, a huge map of Europe behind him, a crowd of white rabbits on one side and a grinning quill pen on the other", "the story"),
 (f"{YOU} waving at the viewer with a big grin", "you"),
 (f"{YOU} on the wooden deck of a sailing ship coiling a rope, a small calendar 'OCT 1815' pinned to the mast", "October 1815"),
 ("a tiny steep volcanic rock island alone in a huge blue ocean, a small sailing warship anchored near it" + OBJ, "Saint Helena"),
 (f"{NAPF} standing at the ship's rail with hands behind his back looking gloomily at the sea, {YOU} coiling rope behind him", "the passenger"),
 (f"{NAP} standing like a giant on top of a big old map of Europe, hands on hips", "most of Europe"),
 ("a small grey one-storey farmhouse with puddles and a little rain cloud over it" + OBJ, "his empire"),
 (f"{NAPF} sitting on a wooden crate in a bare room, a small grey rat sitting on the floor looking up at him", "roommate"),
 (f"{NAPF} shrugging, a big red question mark floating beside him", "how?"),
]
P[1] = [
 ("a watercolour map of the island of Corsica in a blue sea, a small compass rose" + OBJ, "Corsica"),
 ("a small Corsican mountain village of stone houses with olive trees and two goats" + OBJ, "Mediterranean"),
 ("a large iron key with a paper tag 'CORSICA' lying on a parchment treaty with two red wax seals, a small calendar '1768'" + OBJ, "1768"),
 (f"{MUM} holding a swaddled baby in a small stone house, a small calendar 'AUG 15 1769' on the wall", "Ajaccio"),
 ("a wooden cradle with a grumpy baby inside and a name board on it reading 'NAPOLEONE DI BUONAPARTE'" + OBJ.replace("no faces, ", ""), "his name"),
 ("", ""),
 ("a stick-figure father in a fancy white wig and lace jabot turning his empty trouser pockets inside out, a moth flying out", "no money"),
 (f"{MUM} standing proudly beside eight small stick-figure children lined up by height", "8 kids"),
 (f"{BOY} sitting on a horse coach with a small suitcase, waving goodbye, a signpost 'BRIENNE'", "age 9"),
 (f"{BOY} holding a French dictionary upside down, a speech bubble full of question marks", "French?"),
 (f"{BOY} standing alone with a frown while three stick-figure schoolboys in blue school coats point and laugh at him", "teased"),
 (f"{BOY} sitting alone under a tree reading a book, a pile of books beside him", "reads"),
 ("three old leather books stacked: 'ALEXANDER', 'CAESAR', 'MATHS', with a brass drawing compass on top" + OBJ, "favourites"),
 (f"{TEEN} standing next to a small bronze cannon holding up a certificate reading '42 / 58'", "42nd of 58"),
 (f"{TEEN} shrugging beside a long list of names pinned to a board, his name circled near the bottom", "average"),
 (f"{TEEN} smirking and patting the bronze cannon", "yet"),
]
P[2] = [
 ("four stick-figure Parisians in red caps and striped trousers cheering and throwing hats in front of a grey stone fortress, the Bastille", "1789"),
 ("a golden crown lying tipped over on the seat of an empty red velvet throne" + OBJ, "the king"),
 (f"{MUM} and three stick-figure children in a small sailing boat leaving a rocky island, carrying bundles", "1793"),
 (f"{MUM} and three stick-figure children standing on a stone quay with bundles, looking lost", "refugees"),
 (f"{NAPY} at a small desk writing with a quill, a parchment where 'Buonaparte' is crossed out", "new name"),
 ("a parchment with a big elegant ink signature 'Bonaparte' and a quill pen beside it" + OBJ, "French!"),
 ("a harbour with a stone fortress and four British sailing warships anchored inside, small calendar '1793'" + OBJ, "Toulon"),
 (f"{NAPY} on a hilltop looking through a brass spyglass at a harbour far below, two stick-figure old generals with grey wigs arguing over a map behind him", "captain, 24"),
 ("three bronze cannons on a grassy hill aimed down at sailing ships in a harbour below" + OBJ, "the plan"),
 ("British sailing warships leaving a harbour in a hurry, small puffs of cannon smoke on the hill" + OBJ, "bye!"),
 (f"{NAPY} proudly showing off new gold epaulettes and a bigger bicorne hat", "general at 24"),
 ("five stick-figure men in top hats and long coats marching angrily with walking sticks toward a grand Paris palace", "1795"),
 (f"{NAPY} standing with arms crossed beside two bronze cannons in a cobbled Paris street", "cannons"),
 ("an empty cobbled Paris street with dropped top hats and walking sticks and a little drifting smoke" + OBJ, "minutes"),
 (f"three stick-figure Paris ladies and gentlemen in fancy 1790s clothes with fans peeking curiously around a doorway at {NAPY}", "Paris society"),
]
P[3] = [
 (f"{JOS} at a party holding a fan and smiling, {NAPY} staring at her across the room", "Rose"),
 (f"{JOS} smiling sweetly while a very long unrolled paper bill trails from her hand onto the floor", "debts"),
 (f"{NAPY} with small red hearts floating around his head, a dreamy smile", "in love"),
 (f"{NAPY} holding up a card with the name 'JOSEPHINE' written on it, {JOS} raising one eyebrow", "Josephine"),
 (f"a small fat fawn pug with a black face lying in the middle of a big canopy bed, growling, {NAPY} standing beside the bed in a white nightshirt", "Fortune"),
 (f"a small fat fawn pug with a black face playfully biting the ankle of {NAPY} in a white nightshirt, who hops on one leg with a comic yelp", "ouch"),
 (f"the small fat fawn pug sleeping smugly in the middle of the canopy bed while {NAPY} squeezes onto the very edge", "the pug stays"),
 (f"{NAPY} riding away on a brown horse waving his hat, {JOS} waving a handkerchief from a doorway, small calendar 'MARCH 1796'", "2 days later"),
 ("three ragged stick-figure soldiers in torn blue coats standing barefoot, one holding an empty bowl", "no boots"),
 (f"{NAPY} on a stone bridge pointing forward with his sword raised, while three stick-figure soldiers in white coats run away in the distance", "again and again"),
 ("a wooden cart loaded with gold coins, a framed painting and a white marble statue" + OBJ, "souvenirs"),
 (f"{NAPY} at a small field desk in a tent writing a letter with a quill, a tall pile of sealed letters beside him", "several a day"),
 (f"{JOS} lounging on a sofa reading a book, a big pile of unopened letters on the floor beside her", "barely answers"),
 (f"{GIL} at a London desk holding up a newspaper with the headline 'BONAPARTE', grinning", "London"),
 ("a cartoon print pinned to a wall showing a tiny man with an enormous bicorne hat, with the title 'LITTLE BONEY'" + OBJ.replace("no faces, ", ""), "Little Boney"),
 (f"{GIL} drawing an even smaller Napoleon on a sheet of paper, chuckling", "smaller"),
 ("a sheet of drawing paper with a microscopic Napoleon in the middle and a magnifying glass lying beside it" + OBJ.replace("no faces, ", ""), "smaller..."),
]
P[4] = [
 ("an old watercolour map of the Mediterranean with a dotted line and small sailing ships from France to Egypt, small calendar '1798'" + OBJ, "1798"),
 ("a column of six stick-figure soldiers in blue coats and tall hats marching across yellow sand", "army"),
 ("four stick-figure scientists in wigs and spectacles on the sand: one with a telescope, one with a notebook, one with a measuring tape, one holding a beetle", "150+ scientists"),
 (f"{NAPY} on a white horse in front of the pyramids raising his hat in victory", "pyramids"),
 ("sailing warships in a bay at dusk, several sinking with big splashes and smoke" + OBJ, "Nelson"),
 (f"{NAPY} sitting on a sand dune with his chin in his hand, a camel standing beside him", "stuck"),
 ("two stick-figure soldiers in blue coats lifting a big dark stone slab covered in writing out of the sand", "a stone"),
 ("the Rosetta Stone, a dark grey stone slab with three bands of different ancient writing" + OBJ, "3 scripts"),
 ("the Rosetta Stone in a glass museum case with a small label 'BRITISH MUSEUM'" + OBJ, "still there"),
 (f"{NAPY} reading a letter with a shocked face, his hat jumping off his head", "bad news"),
 (f"{NAPY} in a small sailing boat waving goodbye, two stick-figure soldiers on the beach staring with open mouths", "bye"),
 (f"{NAPY} striding through the doors of a grand government hall, small calendar 'NOV 1799'", "takeover"),
 (f"{NAPY} being pushed back by two angry stick-figure politicians in long red robes, his hat crooked", "shoved"),
 (f"{NAPY} in a red coat with gold embroidery standing proudly beside a sign 'FIRST CONSUL'", "First Consul"),
 (f"{NAPY} looking at a small cake with a single candle and a number '30' on it", "30"),
]
P[5] = [
 (f"{NAP} at a desk piled high with papers, writing very fast with a quill", "to work"),
 ("a classical stone building with columns and the words 'BANQUE DE FRANCE', money bags at the door" + OBJ, "1800"),
 ("a small schoolhouse with a bell and a new straight road with milestones leading away" + OBJ, "schools, roads"),
 ("a thick leather book with the title 'CODE CIVIL' on a wooden reading stand" + OBJ, "Civil Code"),
 ("a globe surrounded by several small copies of the same 'CODE CIVIL' book" + OBJ, "still today"),
 (f"{NAP} looking unimpressed at a sign 'FIRST CONSUL', a thought bubble with a golden crown", "not enough"),
 (f"{POPE} standing in a gothic cathedral holding a golden crown, small calendar 'DEC 2 1804'", "Notre Dame"),
 (f"{NAP} placing a golden laurel crown on his own head with both hands, {POPE} watching with a surprised face", "himself!"),
 ("a huge coronation painting in a gold frame hanging on a museum wall, a measuring tape along its bottom edge reading '10 m'" + OBJ.replace("no faces, ", ""), "his mum's in it"),
 (f"{MUM} at home in an armchair knitting, arms crossed, unimpressed", "actually home"),
 ("two lines of sailing warships firing at sea, white cannon smoke, small calendar '1805'" + OBJ, "Trafalgar"),
 (f"{NAP} on a hill looking through a spyglass, the sun breaking through fog over a valley below", "Austerlitz"),
 (f"{NAP} in hunting boots holding a hunting horn, stick-figure officers behind him, a small calendar '1807'", "rabbit hunt"),
 ("a big wooden crate with its lid open and dozens of fluffy white tame rabbits hopping out" + OBJ.replace("no faces, ", ""), "tame!"),
 (f"hundreds of fluffy white rabbits hopping happily straight toward {NAP}, who looks alarmed", "charge!"),
 (f"{NAP} running toward a carriage with his hat flying off, a few white rabbits hopping after him", "retreat"),
 ("a black bicorne hat lying on the grass surrounded by curious white rabbits sniffing it" + OBJ.replace("no faces, ", ""), "bunnies 1, emperor 0"),
 ("a cartoon print showing a tiny man in a huge bicorne hat carving a globe-shaped Christmas pudding with a big knife" + OBJ.replace("no faces, ", ""), "1805"),
 (f"{GIL} grinning and holding up the pudding cartoon print", "still tiny"),
 (f"{NAP} standing on a big map of Europe scratching his head", "1810"),
 ("an empty golden royal cradle with a small crown hanging over it" + OBJ, "no heir"),
]
P[6] = [
 (f"{JOS} looking sad beside an empty golden cradle", "no child"),
 (f"{NAP} and {JOS} at opposite ends of a long table each signing a parchment, {JOS} dabbing her eye with a handkerchief", "divorce"),
 (f"{NAP} standing proudly next to {ML}, not touching, a stick-figure emperor in a white coat shrugging behind them", "age 18"),
 (f"{NAP} beaming beside a golden cradle with a baby wearing a tiny crown", "King of Rome"),
 ("a big red wooden sign 'MISTAKE' with an arrow pointing at a map of Russia" + OBJ, "uh-oh"),
 (f"{NAP} on a white horse leading a very long column of small stick-figure soldiers on a road with a signpost 'RUSSIA'", "600,000"),
 ("three stick-figure Russian soldiers in long green coats walking away with their backs turned, one waving without looking", "no battle"),
 ("empty wheat fields with grey smoke rising from distant barns, no people" + OBJ, "scorched earth"),
 (f"{NAP} riding a white horse toward colourful onion domes of the Kremlin, small calendar 'SEPT 1812'", "Moscow"),
 ("an empty Moscow street with wooden houses and one cat sitting in the middle" + OBJ, "empty"),
 ("the Moscow skyline of onion domes with a big orange glow and smoke clouds behind it" + OBJ, "fire"),
 (f"{NAP} sitting at a table tapping his fingers, a clock on the wall, an empty letter tray", "waiting"),
 ("an empty silver letter tray with a cobweb on it" + OBJ, "no reply"),
 (f"{NAP} and three stick-figure soldiers trudging through deep snow with blankets over their shoulders, snowflakes falling", "winter"),
 ("one shivering stick-figure soldier wrapped in a blanket standing alone in the snow", "1 in 5"),
]
P[7] = [
 ("a map of Europe with big red arrows from every side pointing at France" + OBJ, "everyone"),
 (f"{NAPF} sitting at a table signing a paper with his head down, small calendar 'APRIL 1814'", "abdicates"),
 ("a watercolour map of Italy with the small island of Elba circled in red" + OBJ, "Elba"),
 (f"{NAPF} proudly holding a small wooden sign 'EMPEROR'", "still emperor"),
 (f"{NAPF} standing alone on a small rocky island with one little house", "Emperor of Elba"),
 (f"{NAPF} inspecting a row of five goats lined up like soldiers", "the army"),
 (f"{NAPF} tapping his foot next to a wall calendar with ten pages torn off", "10 months"),
 (f"{NAPF} stepping off a small boat onto a sandy beach followed by three stick-figure soldiers, small calendar 'MARCH 1815'", "escape"),
 ("four stick-figure soldiers in blue coats standing in a row holding muskets upright, looking serious", "stop him!"),
 (f"{NAPF} facing the viewer and opening his green coat wide with both hands, chest out", "here I am"),
 ("", ""),
 ("four stick-figure soldiers in blue coats cheering and throwing their hats in the air", "switched"),
 (f"{WEL} on a hill looking through a spyglass, a wooden signpost 'WATERLOO'", "Wellington"),
 (f"{NAPF} looking in horror at a hill where three stick-figure soldiers in dark-blue Prussian coats appear, his hat falling off", "the Prussians"),
 (f"{NAPF} walking up a gangplank onto a British sailing warship, a stick-figure British captain saluting", "surrender"),
 (f"{YOU} on the ship's deck waving at the viewer", "you again"),
]
P[8] = [
 (f"{YOU} at the rail of a sailing ship approaching a tiny steep rock island in a huge ocean", "Saint Helena"),
 (f"{NAPF} in a straw hat sitting at a card table, sneakily pulling a card out of his sleeve", "cheats"),
 ("a letter on a table addressed in big handwriting 'General Bonaparte'" + OBJ, "General?"),
 (f"{NAPF} turning his back on a letter on the table, arms crossed, nose in the air", "refuses"),
 ("an empty armchair by a window with a black bicorne hat resting on it and a candle" + OBJ, "May 1821"),
 ("a cloth measuring tape and an open doctor's notebook on a table" + OBJ, "measured"),
 ("an open notebook page reading '5 pieds 2 pouces' in neat handwriting" + OBJ, "5 ft 2 in"),
 ("two wooden rulers side by side labelled 'FRENCH INCH' and 'ENGLISH INCH', the French one visibly longer" + OBJ, "French inches"),
 ("a tall wooden measuring board with a mark at 5 ft 6 in" + OBJ, "5 ft 6 in"),
 (f"{NAP} standing in a line-up of four ordinary stick-figure men all exactly the same height", "average"),
 (f"{GIL} laughing at a newspaper with the big headline '5 FT 2!'", "5 ft 2!"),
 ("an empty drawing desk with a quill in an ink pot and an unfinished sketch" + OBJ, "unfinished"),
 ("the small 'LITTLE BONEY' cartoon print pinned on a wall, faded but still there" + OBJ.replace("no faces, ", ""), "still here"),
 ("a huge dark-red stone tomb in a round marble crypt under a golden dome, seen from above" + OBJ, "1840"),
 ("two small stick-figure visitors leaning over a marble balustrade looking down at a huge dark-red stone tomb", "look down"),
 (f"{YOUO} in a tavern telling a story to two stick-figure men holding mugs, holding his hand flat at normal shoulder height", "he wasn't short!"),
 (f"{YOUO} frowning while the two stick-figure men with mugs laugh at him", "nobody believes"),
 (f"{NAP} looking at the viewer with one eyebrow raised between two wooden signs 'HERO?' and 'TYRANT?'", "comments"),
 ("a golden Egyptian royal crown with a cobra next to a Greek vase and a big red question mark" + OBJ, "next time"),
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
