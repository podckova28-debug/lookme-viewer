# Joan of Arc in the channel's Food & Drinks style (like Mead): frame -> (part, line index, prompt, note). One shot per script line.
# User: more jokes, more stick figures, fewer detailed people. Almost everyone is a stick figure; the detailed Joan appears only at the end.
# Running gags: stick-figure English archer "you" (the letter "go home", running at Patay, the old archer at the end);
# the banner, not a sword (cobwebbed sword); "Joan of Arc" is not her name.
# Rules: arrows point toward the named thing and stop short with a gap; no gore, no fire, no blood (arrows comic, stuck in armour);
# no real-celebrity likeness; clothes fit the place; no extra people.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, sepia, royal blue, gold and English-red accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. Medieval France 1410s to 1430s: no modern objects, "
         "no gore, no blood, no wounds, no fire, no dead bodies. ")
YOU = ("stick-figure 'you' (as in reference image): English archer stick figure with a round steel kettle helmet, white tunic with a red Saint George cross, longbow")
JS = ("stick-figure JOAN (as in reference image): stick figure with a short dark-brown bob haircut, small silver breastplate, white banner with gold fleur-de-lis")
JP = ("stick-figure young JEANNE (as in reference image, but ignore the reference's clothes and haircut): stick figure with long dark-brown hair in one braid "
      "and a plain red peasant dress, no armour, no banner")
JT = ("stick-figure JOAN (as in reference image, but ignore the reference's armour and banner): stick figure with a short dark-brown bob haircut, "
      "a plain brown man's tunic and dark hose")
CH = "stick-figure CHARLES (as in reference image): long droopy nose, worried eyebrows, floppy dark-blue hat, blue robe with gold fleur-de-lis"
CHK = "stick-figure KING CHARLES (as in reference image, but with a golden crown instead of the hat): long droopy nose, blue robe with gold fleur-de-lis"
JOAN = ("JOAN OF ARC (as in reference image, detailed, not a stick figure): slim 19-year-old girl, short dark-brown bob haircut, plain kind face, "
        "but wearing a simple long plain white linen dress instead of armour, no banner")
CAP = "stick-figure captain with a huge black moustache, a steel helmet with a red plume and a breastplate"
CLERK = "stick-figure clerk in a brown robe writing with a quill on parchment at a small desk"
JUDGE = "stick-figure judges in black robes and tall black caps"
BISHOP = "a chubby stick-figure bishop with a sly grin and a tall white bishop's mitre"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} standing proudly in front of a few white army tents (English camp: plain white tents with small red Saint George cross pennants, no fleur-de-lis anywhere), the walled medieval city of Orleans small in the distance", "you"),
 ("a wooden post outside a plain white English army tent with a small red Saint George cross pennant, with scratched tally marks, seven groups, and a small parchment calendar nailed to it reading 1429" + OBJ, "7 months"),
 (f"{YOU} shivering in the drizzle beside a plain white English army tent with a small red Saint George cross pennant and a tiny sad campfire, holding a wooden bowl of grey porridge with a fly over it, giving a thumbs up", "cold & bored"),
 ("", ""),
 (f"a stick-figure messenger on a brown horse handing a folded letter with a red wax seal to {YOU}", "a letter"),
 ("", ""),
 (f"{JT} pointing a finger up with a determined face, dictating, while a {CLERK}", "dictated"),
 ("an unrolled parchment letter with big handwritten words 'GO HOME' and a small fleur-de-lis seal" + OBJ, "or else"),
 (f"{YOU} and two other English archer stick figures (same helmet and tunic) rolling on the grass laughing, one holding the letter", "ha ha"),
 (f"{JS} riding a white horse through an open city gate at night, five stick-figure townspeople holding torches and cheering", "she's here"),
 (f"{YOU} and two other English archer stick figures marching away in a line carrying bundles, {YOU} looking back sadly over his shoulder", "going home"),
 ("", ""),
 ("three small empty wooden picture frames hanging on a stone wall: one with a drawing of a big sword, one with a pointed black witch's hat, one with the words 'JOAN OF ARC'" + OBJ, "3 things"),
 (f"{JS} but holding a huge sword instead of the banner, fierce comic battle pose, swinging it like a movie barbarian", "warrior?"),
 ("a pointed black witch's hat sitting on a broom" + OBJ, "witch?"),
 ("a wooden shop-style sign hanging on two chains with the carved words 'JOAN OF ARC'" + OBJ, "her name?"),
 (f"{JS} holding her banner with a happy face; next to her a big sword crossed out with a red X", "wrong"),
 ("a pointed black witch's hat on a broom, crossed out with a big red X" + OBJ, "wrong"),
 ("", ""),
]
P[1] = [
 ("a tiny medieval village beside a river: a small stone church with a bell tower, five thatched cottages, two cows, a wooden signpost reading 'DOMREMY'; no people", "1412"),
 (f"a stick-figure farmer father with a straw hat and a stick-figure mother in a white headscarf smiling over a wooden cradle with a tiny stick-figure baby with a brown tuft of hair", "Jeanne"),
 ("a wooden cottage door with a painted name board reading 'DARC'" + OBJ, "just a surname"),
 ("a stick-figure blacksmith with a leather apron at an anvil, a wooden sign above him reading 'JOHN OF SMITH', a big red question mark beside him", "?"),
 ("an old parchment map of France: the north and Paris painted English red with a tiny English flag, the east painted yellow with a tiny Burgundy flag, the south blue with a tiny French fleur-de-lis flag, two crossed swords in the corner" + OBJ, "70 years of war"),
 ("", ""),
 (f"{CH} sitting on a wooden stool looking glum, an empty red cushion next to him where a crown should be", "no crown"),
 ("", ""),
 (f"{JP} in a small cottage garden with a wooden fence and an apple tree, looking up in surprise at a soft beam of golden light from the sky", "a voice"),
 (f"{JP} holding one finger over her lips, 'shh', a small parchment calendar beside her reading '3 YEARS'", "shh"),
 (f"tiny {JP} holding a lamb, looking up at golden glowing words 'SAVE FRANCE' written in the sky", "the order"),
 ("", ""),
]
P[2] = [
 (f"{JP} walking up to a stone fortress gate where a stick-figure guard with a spear stands", "Vaucouleurs"),
 (f"{CAP} laughing so hard he leans back, both of his two hands resting on his belly; he has only these two arms", "the captain"),
 (f"{CAP} pointing away down the road while a stick-figure cousin in a peasant tunic and cap leads {JP} away by the hand", "box her ears"),
 (f"{JP} standing at the fortress gate again with arms crossed, {CAP} in the gateway facepalming, tally marks chalked on the wall", "again..."),
 ("an old rolled parchment scroll, half open, with a little drawing of a girl and a fleur-de-lis and wax seal" + OBJ, "prophecy"),
 (f"{JP} walking down a medieval village street followed by a line of six curious stick-figure townspeople in tunics", "fans"),
 ("", ""),
 (f"{JT} holding big scissors, a long cut-off brown braid lying on the floor, looking pleased with the new bob haircut", "new look"),
 ("", ""),
 (f"{JT} riding a horse along a dark forest road at night with six stick-figure men in helmets on horses behind her, a crescent moon", "6 men"),
 ("an old parchment map with a dotted path from a small fortress in the east to a castle on a river in the west, a crescent moon drawn along the path, the words '350 MILES'" + OBJ, "11 days"),
 ("a medieval castle with round towers on a hill above a wide river, small town below, spring trees; no people", "Chinon"),
]
P[3] = [
 ("", ""),
 (f"{CH} looking into an almost empty coin purse, three small coins in his palm, a sweat drop", "broke"),
 (f"a grand throne room: a stick-figure man in a fake crown sitting on the throne with both hands on the armrests, and five stick-figure courtiers in fancy hats standing in a row in front with their arms simply hanging down at their sides, with {CH} half hidden behind them peeking out", "find him"),
 (f"{JT} kneeling in front of {CH} in the crowd, the stick figure on the throne in a fake crown looking shocked", "found him"),
 (f"{JT} whispering into the ear of {CH}, whose eyes go wide", "secret"),
 ("", ""),
 (f"{JT} sitting on a stool facing three {JUDGE} holding huge books", "3 weeks"),
 (f"one of the stick-figure churchmen in black robes asking a question, {JT} smirking, the other two churchmen gasping", "better French"),
 ("a parchment document with a red wax seal and a big green check mark" + OBJ, "nothing evil"),
 ("an old parchment map with the city of Orleans circled in red ink" + OBJ, "the test"),
 ("", ""),
 ("", ""),
]
P[4] = [
 (f"{JS} in new shiny armour with both hands on her hips admiring herself in a tall mirror, a white horse next to her; her white banner reading 'JHESUS MARIA' stands upright in a wooden stand on the ground, nobody holds it", "upgrade"),
 (f"{JS} charging on a white horse holding her banner high, a sheathed sword at her belt", "banner, not sword"),
 ("", ""),
 (f"{JS} holding her banner pole happily with one hand, the other hand on her hip; the sheathed sword at her belt is covered in cobwebs with a little spider", "never used"),
 ("", ""),
 ("", ""),
 ("two stone towers at the end of a long stone bridge over a river, stick-figure soldiers with wooden ladders in front of them", "the towers"),
 (f"{JS} sitting on the ground with an annoyed face and a cartoon arrow stuck in the shoulder plate of her armour, no blood", "ouch"),
 (f"{JS} climbing back onto her horse with a small bandage on her shoulder, a sundial beside her showing afternoon", "back by evening"),
 (f"the two stone towers with a French fleur-de-lis flag on top, stick-figure French soldiers cheering, {JS} waving her banner", "they fall"),
 ("", ""),
 ("two torn calendar pages: one reading '7 MONTHS' crossed out, one reading '9 DAYS' circled in red" + OBJ, "9 days"),
 (f"{YOU} pointing at a big red 'SUBSCRIBE' button", "subscribe"),
 ("a golden crown on a red cushion with a white banner with gold fleur-de-lis leaning beside it" + OBJ, "next: a crown"),
]
P[5] = [
 ("an old parchment map: a Gothic cathedral drawn in the north-east labelled 'REIMS', surrounded by many small enemy flags" + OBJ, "Reims"),
 (f"{JS} planting her banner on the walls of three small towns in a row, comic, the towns getting smaller", "one by one"),
 ("an open field: stick-figure French knights on horses charging, stick-figure English archers turning around in surprise", "Patay"),
 (f"{YOU} running away fast with legs spinning in a cartoon blur, his helmet flying off, a dust cloud", "you again"),
 ("a stick-figure English commander with a huge moustache and fancy armour, sweat drop, being led away by two stick-figure French soldiers holding a rope tied round his wrists", "Talbot"),
 (f"inside a Gothic cathedral with tall stained-glass windows: {CH} kneeling at the altar while a stick-figure archbishop in a mitre lowers a big golden crown onto his head", "king!"),
 (f"{JS} standing proudly beside a cathedral altar holding her banner", "Jeanne"),
 ("", ""),
 (f"{JS} holding her banner, which is tattered and patched with a little bandage, both looking proud", "shared the honour"),
 (f"{JS} standing on a big parchment map of France holding her banner, a red arrow on the map turning around and going back north", "90-year war"),
 (f"{CHK} on a throne yawning, while a small dark rain cloud hangs over {JS} standing nearby", "uh oh"),
]
P[6] = [
 (f"{CHK} sitting at a table covered in papers with two stick-figure envoys in fancy hats, all three with both hands resting flat on the table, chatting; {JS} stands to the side tapping her foot impatiently", "talks"),
 (f"{JS} with stick-figure soldiers with ladders in front of the walls of medieval Paris, the towers of Notre-Dame behind", "Paris"),
 (f"{JS} sitting on the grassy edge of a moat at sunset, arms crossed, stubborn face, her two thin stick legs dangling over the water, a small cartoon crossbow bolt stuck in the flat steel plate on her thigh, no blood", "not leaving"),
 (f"a stick-figure messenger handing {JS} a scroll with the word 'RETREAT'", "retreat"),
 (f"{JS} sitting bored on a velvet cushion in a palace hall, one hand covering her yawn, the other hand resting in her lap, a scroll with a big gold seal beside her", "promoted"),
 (f"{JS} leading five stick-figure soldiers out of a town gate on horses", "Compiegne"),
 (f"a town gate shut with a big wooden bar, {JS} alone outside knocking on it", "locked out"),
 (f"a stick-figure archer in a yellow tunic pulling the cloak of {JS}, who tumbles comically off her horse", "caught"),
 (f"{CHK} on his throne covering his ears and looking away, a small treasure chest beside him locked with a big padlock", "no ransom"),
 (f"a tall stone castle tower at night, a tiny {JS} jumping from the top with arms flailing", "20 metres"),
 (f"{JS} sitting dazed on the grass at the foot of the tower, cartoon stars circling her head", "don't try this"),
 (f"left: a stick-figure Burgundian lord in a yellow tunic holding a rope tied loosely round the wrists of {JT} standing in the middle with no banner; right: a stick-figure English lord in a red tunic holding out a big bag of gold coins toward the Burgundian lord", "10,000 pounds"),
]
P[7] = [
 ("", ""),
 ("a stack of parchment papers with the word 'WITCHCRAFT' on top, being dropped into a wicker waste basket" + OBJ, "dropped"),
 (f"a stick-figure English lord in a red tunic whispering to {BISHOP}, a scroll between them with a little devil doodle", "the plan"),
 ("a golden crown with little devil horns doodled on it in black ink" + OBJ, "if evil..."),
 ("a gloomy stone castle with a round tower under grey clouds, a parchment calendar nailed to the gate reading 1431; no people", "Rouen 1431"),
 (f"{BISHOP} sitting behind a high wooden judge's desk", "the judge"),
 (f"a long table of ten {JUDGE} on one side, and {JT} sitting alone on a small stool on the other side", "dozens vs nobody"),
 (f"{BISHOP} pointing a finger with a speech scroll containing a big question mark", "trap"),
 ("a parchment diagram drawn in ink: two paths labelled 'YES' and 'NO', both arrows leading to the same big red word 'GUILTY'" + OBJ, "no way out"),
 (f"{JT} answering calmly with a little smile, three {JUDGE} with jaws dropped and question marks above them", "her answer"),
 ("", ""),
 (f"{JT} standing on a wooden platform in front of a small crowd of stick figures, a stick-figure clerk holding out a paper and a quill to her, a folded dress on a chair", "the paper"),
 (f"{JT} in a small stone prison cell with a barred window, a folded dress left in the corner", "men's clothes"),
 ("a pair of medieval brown hose (trousers) laid on a table with a big red wax seal stamped 'GUILTY'" + OBJ, "the crime"),
]
P[8] = [
 ("an old medieval market square at dawn with half-timbered houses and a church spire, quiet and empty, a few pigeons; no people, no fire", "30 May 1431"),
 (f"{JOAN} standing calmly with her hands folded together, looking up, soft morning light", "19"),
 ("", ""),
 (f"{YOU} but with a sad face (small frown) and without his bow, standing and tying two small sticks together into a little cross with a piece of string; the bow is not in the picture", "someone like you"),
 ("a simple little cross made of two sticks tied with string, lying on a stone step in soft light" + OBJ, "Jesus"),
 ("a stick-figure English official in a fine red robe walking away, holding his head in his hands", "we are lost"),
 ("an old parchment document with a big red stamp reading 'NULL AND VOID' and a papal seal" + OBJ, "1456"),
 (f"a church stained-glass window showing {JS} with a golden halo and her banner", "1920: saint"),
 ("", ""),
 ("", ""),
 ("a wooden shop-style sign hanging on two chains with the carved words 'JOAN OF ARC', crossed out with a red X" + OBJ, "never used"),
 ("an old parchment letter with a wobbly hand-written signature 'Jehanne' at the bottom and a small wax seal" + OBJ, "Jeanne la Pucelle"),
 ("", ""),
 (f"an old version of {YOU} with a long white beard and no helmet, sitting by a fireplace telling a story to three small stick-figure grandchildren, holding an old letter", "go home"),
]

# Frames reused for a neighbouring line (same scene; the note fits both lines) - saves generations. Empty entries above are reuses.
REUSE = {4: 3, 6: 7, 12: 11, 19: 16, 25: 24, 27: 28, 31: 30, 38: 35, 40: 41, 44: 43, 49: 48, 54: 3, 55: 7, 58: 59, 60: 10, 61: 57,
         66: 11, 77: 76, 93: 18, 103: 102, 109: 108, 115: 13, 116: 17, 119: 118}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure 'you'": "you", "stick-figure JOAN (": "joans", "stick-figure young JEANNE (": "joans", "stick-figure CHARLES (": "charles",
       "stick-figure KING CHARLES (": "charles", "JOAN OF ARC (": "joan"}
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j)}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
            f"the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it." if n else " No handwritten notes.")
    if "stick-figure" in d or "stick figure" in d:
        note += (" Every person here is a simple white round-headed stick figure with dot eyes and thin black ink limbs (exactly two arms and two legs), "
                 "dressed as described; draw exactly the stick figures described and no others.")
    else: note += " No stick figures."
    extra = " Only what is described: do not add extra people or objects."
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra + ("" if "objects only" in d else NEG)
def request(i):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    q = {"model": "gpt_image_2_6", "aspect_ratio": "16:9", "use_unlim": False, "prompt": prompt(i)}
    if m: q["medias"] = m
    return {"index": i, "params": q}
if __name__ == "__main__":
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    empty = [i for i, s in enumerate(SHOTS, 1) if not s[2]]
    assert sorted(empty) == sorted(REUSE), (set(empty) ^ set(REUSE))
    print(len(SHOTS), "lines,", len(SHOTS) - len(REUSE), "frames")
