# Steve Jobs in the Joan-2 stick-figure format (detailed, gpt_image_2_6): frame -> (part, line, prompt, note|arrow target). One shot per line.
# Hook: hero + legend first (garage, built it himself), "you" = young Apple engineer from line 8; callback at the end (blue computer in your garage).
# Running gags: "even the back of the fence"; 2 a.m. phone calls; two Steves. No jokes about illness or death.
# Rules: NO logos or brand marks anywhere (no apple symbol, no bitten apple, no brand names on devices); devices are plain and unbranded.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm beige, denim blue, black, white and a little red accent, "
         "playful humorous cartoon tone; cut out on white. Rich detail exactly like the reference style: detailed clothes with folds and fabric textures, "
         "detailed furniture, props and a small piece of setting under and around the figures; the main figures are large and fill most of the frame height. "
         "California, USA, 1955 to 2011: objects match the year of the scene, no gore, no blood. Even night or indoor scenes keep the background pure white paper. "
         "ABSOLUTELY NO LOGOS: no apple symbol, no bitten-apple shape, no brand marks or brand names on any computer, phone, music player, clothing or box; all devices are plain and unbranded. "
         "No flags. Only if the description mentions a date card, write that date on a small hand-lettered paper card; otherwise no date cards. "
         "Add rich period detail only to the clothes and setting that are described; no extra people. "
         "Every person, including people on screens, posters and photos, is a stick figure, never a realistic portrait. Any writing is minimal and spelled exactly as given. ")
JOBS = ("stick-figure STEVE JOBS (as in reference image): short greying dark hair, small round rimless glasses, black turtleneck, blue jeans, grey sneakers")
JOBS84 = ("stick-figure STEVE JOBS (as in reference image, but about 29: short dark-brown hair, no glasses, no beard, a dark suit, white shirt and a bow tie)")
JOBS75 = ("stick-figure young STEVE JOBS (as in reference image, but about 20: long straight dark-brown hair to the shoulders, a short beard, no glasses, worn jeans and a plain white t-shirt)")
KID = ("stick-figure little STEVE (as in reference image, but a 10-year-old boy: short dark hair, no glasses, striped t-shirt and jeans)")
WOZ = ("stick-figure WOZ (as in reference image): chubby, curly brown hair, full brown beard, big square glasses, plaid shirt, jeans")
YOU = ("stick-figure 'you' (as in reference image): young engineer with short ginger hair, blue striped shirt with a clip-on name badge, khaki trousers")
YOUO = ("stick-figure 'you' (as in reference image, but older, with greying ginger hair): blue striped shirt, khaki trousers")
SCUL = "a stick-figure businessman with neat grey hair, a dark suit and a red tie"
DAD = "a stick-figure father with a crew cut in grey mechanic's overalls"
MUM = "a stick-figure mother with short curly brown hair in a 1950s dress"
OBJ = "; still life, objects only: no people, no faces, no hands"
H = " All hands are small SOLID filled plain white round circles with no fingers and no thumbs."
P = {}
P[0] = [
 (f"{JOBS75} proudly standing in a cluttered suburban garage next to a workbench with a beige computer box, holding a soldering iron", "the legend|the garage"),
 (f"{JOBS75} heroically holding up a plain wooden-cased computer board like a trophy, a halo of light around it", "built it himself?|the computer board"),
 (f"{JOBS} standing on a small hill pointing at the horizon, where a glowing phone, a music player and a computer float like a sunrise", "the future|the glowing devices"),
 ("an old framed painting on a wall showing a garage with a glowing light coming out of it, a big red stamp 'LEGEND' across the frame" + OBJ, "legend|the red stamp"),
 (f"{WOZ} shrugging with a sheepish smile, holding a circuit board he obviously made himself." + H, "his co-founder|Woz"),
 (f"{JOBS} standing with arms crossed and a big red question mark above his head", "so what did he do?|the question mark"),
 ("four small picture frames in a row: an old telephone, a cardboard box being carried out of an office, a small white pocket music player, a sunrise" + OBJ, "the story|the picture frames"),
 (f"{YOU} waving at the viewer with a big friendly grin." + H, "you|the engineer"),
 (f"{YOU} sitting at a cluttered 1980s office desk with a beige computer with no logo, a date card '1985'." + H, "1985|the engineer"),
 (f"{YOU} in pyjamas, sleepily answering a ringing beige desk phone at night next to an alarm clock showing 2:00, a small lit lamp." + H, "2 a.m.|the alarm clock"),
 (f"{JOBS84} standing in a corporate hallway while two stick-figure businessmen in suits whisper behind his back." + H, "this week|Steve Jobs"),
 (f"{JOBS84} scratching his head beside a big red question mark", "how?|Steve Jobs"),
]
P[1] = [
 ("San Francisco hills with small 1950s houses and a cable car, a date card '1955'" + OBJ, "San Francisco|the hills"),
 ("a hospital crib with a sleeping newborn stick-figure baby wrapped in a white blanket, a small paper tag on the crib" + OBJ.replace("no people, no faces, ", "no adults, "), "a baby boy|the crib"),
 (f"{DAD} and {MUM} smiling and holding a swaddled baby in front of a small suburban house." + H, "Paul & Clara|the parents"),
 ("a small wooden baby name plaque reading 'STEVEN' with a little rattle beside it" + OBJ, "Steven|the plaque"),
 (f"{DAD} in a garage working on an old car with a wrench, {KID} watching." + H, "the garage|the father"),
 (f"{DAD} pointing at the back of a wooden fence, showing it to {KID}, both looking at the neatly finished boards." + H, "the back of the fence|the back of the fence"),
 (f"{JOBS} many years later, standing alone and looking thoughtfully at a neatly finished wooden fence." + H, "for life|Steve Jobs"),
 (f"{KID} sitting at a school desk looking bored, chin on one hand, a paper airplane on the desk." + H, "bored|the boy"),
 (f"{KID} grinning while two small harmless garden snakes slither across a 1960s classroom floor", "snakes|the snakes"),
 (f"a 1960s teacher's chair with a tiny sparkling firework under it, {KID} peeking from behind a door and grinning", "oops|the firework"),
 (f"{JOBS75} as a 16-year-old, shaking hands with {WOZ}, younger, in a suburban street." + H, "1971|the two boys"),
 (f"{WOZ} as a young man proudly showing a homemade electronics board covered in wires." + H, "Steve Wozniak|Woz"),
 (f"{JOBS75} and {WOZ} standing side by side, each with a name tag reading 'STEVE'." + H, "two Steves|the two name tags"),
 (f"{WOZ} soldering a circuit board on the left, {JOBS75} on the right holding up a price tag and talking to a customer." + H, "builds / sells|the two Steves"),
 (f"{JOBS75} and {WOZ} doing a high five." + H, "deal|the high five"),
]
P[2] = [
 ("a small plain blue electronic box with a keypad and wires, with a little red 'ILLEGAL' warning sign beside it" + OBJ, "illegal|the blue box"),
 (f"{WOZ} holding the small blue box next to an old telephone receiver, musical notes coming out of it." + H, "free calls|the blue box"),
 (f"{WOZ} speaking into a telephone with a fake serious face, a speech bubble with a cartoon globe and the word 'VATICAN', {JOBS75} trying not to laugh." + H, "the Pope?|the telephone"),
 ("a big old-fashioned bedroom at night with a sleeping figure's slippers by the bed and a little 'Zzz' cloud, a telephone ringing on the bedside table" + OBJ, "asleep|the 'Zzz' cloud"),
 (f"{JOBS75} and {WOZ} sneaking away with a cardboard box full of small blue boxes, looking over their shoulders." + H, "stop!|the box"),
 (f"{JOBS75} walking out of a college gate with ivy-covered brick buildings, carrying a backpack." + H, "dropped out|the student"),
 (f"{JOBS75} sitting at the back of a classroom drawing beautiful calligraphy letters with a broad pen." + H, "calligraphy|the letters"),
 ("an old beige computer screen showing a few elegant serif letters 'Aa'" + OBJ, "fonts|the letters"),
 (f"{JOBS75} at a messy 1970s video game workbench with arcade cabinets, a little green stink cloud around him, a coworker holding his nose." + H, "Atari|the stink cloud"),
 (f"{JOBS75} alone at a workbench at night under a single lamp, a crescent moon in a small window", "night shift|the moon"),
 (f"{JOBS75} walking on a dusty road in India in loose clothes, carrying a small bag." + H, "India|the traveller"),
 (f"{JOBS75}, now with a shaved head, standing at an airport door shrugging." + H, "no enlightenment|the shaved head"),
 (f"{WOZ} in a small room surrounded by wires, proudly looking at a new circuit board." + H, "Woz|the board"),
 ("a bare green computer circuit board with chips, a plain keyboard and a small screen, no case, no logo" + OBJ, "a computer|the board"),
]
P[3] = [
 ("a small date card '1976' leaning on a workbench covered with electronic parts" + OBJ, "1976|the date card"),
 (f"{WOZ} showing a bare computer board to a small crowd of excited hobbyists at a club table." + H, "the club|the board"),
 (f"{JOBS75} staring at the board with dollar signs shining in his eyes." + H, "a business|the dollar signs"),
 (f"{JOBS75} handing car keys to a buyer next to an old orange-and-white Volkswagen van, {WOZ} handing over a pocket calculator." + H, "sold|the van"),
 (f"{JOBS75} holding a fresh red apple from an orchard and smiling, apple trees behind him." + H, "the name|the apple in his hand"),
 (f"a 1970s electronics shop counter with an order slip reading '50 computers', a stick-figure shop owner in a short-sleeved shirt pointing at it." + H, "first order|the order slip"),
 (f"{JOBS75}, {WOZ} and two stick-figure friends assembling circuit boards around a kitchen table and in a garage behind." + H, "the garage (a bit)|the garage"),
 ("a beige plastic home computer from 1977 with a built-in keyboard and a colour television screen showing colourful bars, no logo" + OBJ, "Apple II|the computer"),
 ("a long queue of happy stick-figure customers carrying boxed beige computers out of a store, no logos on the boxes" + H, "hit|the queue"),
 ("a 1980 stock-exchange board with rising numbers and a date card '1980'" + OBJ, "goes public|the board"),
 (f"{JOBS75}, now with shorter hair and no beard, sitting on a big pile of money bags, looking surprised." + H, "age 25|Steve Jobs"),
 (f"{JOBS75}, with shorter hair and no beard, walking barefoot through a modern office, coworkers staring at his bare feet." + H, "barefoot|his bare feet"),
]
P[4] = [
 (f"{JOBS75}, with shorter hair, arriving at a low modern research building with a plain sign 'RESEARCH LAB', a date card '1979'." + H, "1979|the building"),
 ("a 1970s computer with a screen showing little picture icons and windows, and a small box-shaped mouse on a cord" + OBJ, "the mouse|the mouse"),
 (f"{JOBS75}, with shorter hair, staring at a computer screen with his mouth wide open, little sparkles around his head." + H, "amazed|Steve Jobs"),
 ("two stick-figure researchers in lab coats shrugging next to the computer with the mouse." + H, "Xerox?|the researchers"),
 (f"{JOBS84} running out of the building clutching a notebook full of sketches of windows and a mouse." + H, "Jobs does|the notebook"),
 ("a 1984 living room television showing a bold dramatic advert of a stick figure throwing a hammer at a giant screen, a date card '1984'" + OBJ, "the advert|the television"),
 ("a small beige all-in-one computer with a built-in screen showing a smiling face icon, a mouse next to it, a big price tag, no logo" + OBJ, "expensive|the price tag"),
 ("a stack of unsold boxed beige computers in a warehouse with a cobweb on them, no logos" + OBJ, "not selling|the boxes"),
 (f"{SCUL} standing next to a soft drinks crate full of plain unlabeled bottles." + H, "John Sculley|the businessman"),
 (f"{JOBS84} talking passionately to {SCUL}, pointing at the sky full of stars, the businessman holding a plain bottle of fizzy drink." + H, "sugared water?|the bottle"),
 (f"{SCUL} shaking hands with {JOBS84}, both smiling." + H, "he came|the handshake"),
 (f"{SCUL} and three stick-figure board members around a long table, all looking stern at {JOBS84} standing alone." + H, "the board|the table"),
 (f"{JOBS84} walking out through glass office doors carrying a cardboard box of his things." + H, "out|the box"),
 (f"{JOBS84} sitting alone on a park bench, holding the cardboard box on his lap, looking at the ground." + H, "age 30|Steve Jobs"),
 (f"{YOU} at a window of the office building watching sadly, with one hand on the glass." + H, "you|the engineer"),
]
P[5] = [
 (f"{JOBS84}, now in a black sweater instead of the suit, standing in a new empty office with bare white walls and one desk." + H, "NeXT|the sign"),
 ("a perfect matte black cube computer on a desk, with a monitor and keyboard, no logo" + OBJ, "the cube|the black cube"),
 ("the black cube computer with a huge price tag '$6,500' hanging from it" + OBJ, "$6,500|the price tag"),
 ("an empty computer shop with the black cube on a stand and dust and cobwebs around it" + OBJ, "nobody buys|the cube"),
 ("a stick-figure scientist with neat short hair and a cardigan typing on the black cube computer, its screen showing simple web pages." + H, "the first web browser|the screen"),
 ("the black cube computer with a little gold medal hanging on it" + OBJ, "not bad|the medal"),
 (f"{JOBS84}, in a black sweater, signing a paper and shaking hands with a stick-figure film director with a grey beard, a model spaceship on the desk." + H, "$10 million|the paper"),
 ("a small studio building with a plain sign 'ANIMATION STUDIO' and a big desk lamp on the roof" + OBJ, "Pixar|the sign"),
 (f"{JOBS84}, in a black sweater, sitting behind a desk with a growing pile of bills, writing another cheque." + H, "paying|the bills"),
 ("a film reel and a 1995 computer monitor showing a simple shiny 3D toy block being animated, a date card '1995'" + OBJ, "all on computers|the monitor"),
 ("a 1995 cinema front with a marquee reading 'NOW SHOWING' in plain letters, no characters, no logos" + OBJ, "Toy Story|the marquee"),
 ("a cinema with a long queue of excited stick-figure families with popcorn." + H, "a hit|the queue"),
 (f"{JOBS84}, in a black sweater, opening a door and being buried in an avalanche of money." + H, "billionaire|the money"),
 ("a small office building with a big crack running down it and a grey rain cloud above" + OBJ, "Apple?|the crack"),
]
P[6] = [
 ("a calendar page '1996' with a big red warning triangle, falling numbers on a chart" + OBJ, "trouble|the chart"),
 ("a black cube computer being carried into a big office building on a moving trolley" + OBJ, "buys NeXT|the cube"),
 (f"{JOBS} stepping out of the black cube box like a jack-in-the-box, grinning." + H, "and Steve|Steve Jobs"),
 (f"{JOBS} back in a big office, sitting on the edge of a desk, a big wall clock with '90 days' written under it." + H, "90 days|the clock"),
 (f"{JOBS} drawing a simple grid of four squares on a whiteboard and crossing out a long list of other products." + H, "four|the grid"),
 (f"{JOBS} shaking hands with a stick-figure man with neat hair and big glasses in a sweater, a giant cheque reading '$150,000,000' between them." + H, "old rival|the cheque"),
 (f"{JOBS} posing in front of a mirror." + H, "the outfit|Steve Jobs"),
 ("a black turtleneck, a pair of blue jeans and grey sneakers laid out neatly on a bed" + OBJ, "every day|the clothes"),
 ("an open wardrobe with a long row of identical black turtlenecks hanging inside" + OBJ, "100 turtlenecks|the turtlenecks"),
 ("a 1998 computer with a round see-through bright blue plastic case, no logo, a date card '1998'" + OBJ, "iMac|the blue computer"),
 ("a happy crowd of stick figures carrying home see-through colourful computers in blue, orange, green and purple, no logos." + H, "fun|the crowd"),
 ("a small office building now standing proud and repaired, with sunshine above it" + OBJ, "alive|the building"),
 (f"{YOU}, now with a few grey hairs, shaking hands with {JOBS} in an office corridor." + H, "you again|the handshake"),
 (f"{YOU} in pyjamas answering a ringing phone at night next to an alarm clock showing 2:00." + H, "2 a.m. (again)|the alarm clock"),
]
P[7] = [
 (f"{JOBS} on a dark stage with a spotlight, holding up a small white rectangular music player with a round wheel, no logo, a date card '2001'." + H, "2001|the music player"),
 ("a jeans pocket with a tiny white music player peeking out and a stream of music notes flowing into it" + OBJ, "1,000 songs|the pocket"),
 ("a small white music player with a round click wheel and white earphones, no logo" + OBJ, "iPod|the music player"),
 (f"{JOBS} at a meeting table with three stick-figure music executives in suits holding records, a price tag '99¢' in the middle." + H, "99 cents|the price tag"),
 ("a date card 'JAN 9 2007' on a stage lectern under a spotlight" + OBJ, "2007|the date card"),
 (f"{JOBS} on stage holding up three fingers, a big screen behind him." + H, "three products?|the three fingers"),
 ("three simple icons on a big stage screen: a music note, an old phone handset, a globe" + OBJ, "music, phone, internet|the icons"),
 (f"{JOBS} on stage, the three icons on the big screen merging into one." + H, "one device|the screen"),
 (f"{JOBS} on stage holding up a sleek black glass phone with no buttons and no logo, the audience of stick figures cheering." + H, "iPhone|the phone"),
 ("a hand-free close-up still life: a black glass touchscreen phone lying next to an old phone with a full keyboard that has a big red cross over it" + OBJ, "no keyboard|the old phone"),
 ("a row of many different touchscreen phones, all plain black glass rectangles, no logos" + OBJ, "never the same|the row of phones"),
]
P[8] = [
 (f"{JOBS}, thinner, sitting quietly on a bench in a garden, looking at a tree." + H, "ill|Steve Jobs"),
 ("a quiet hospital corridor with a single chair and a window, a date card '2003'" + OBJ, "2003|the date card"),
 (f"{JOBS}, thinner, working at a desk late in the evening under a lamp." + H, "working|Steve Jobs"),
 ("a desk with a neat letter on it and a pair of round rimless glasses resting on the letter, a date card 'AUG 2011'" + OBJ, "steps down|the letter"),
 ("an empty garden bench under a tree with autumn leaves, a black turtleneck folded on the bench, a date card 'OCT 5 2011'" + OBJ, "2011|the bench"),
 ("a single candle burning on a table next to a small vase with one flower" + OBJ, "age 56|the candle"),
 ("a quiet night sky full of stars above a garden" + OBJ, "oh wow|the stars"),
 ("the old framed garage painting with the red 'LEGEND' stamp, now with a question mark next to it" + OBJ, "the legend|the painting"),
 (f"{WOZ} smiling and holding up the bare circuit board, {JOBS} next to him pointing at Woz." + H, "Woz did|Woz"),
 ("a computer mouse, an old phone and a small radio on a table, each with a little tag reading 'not him'" + OBJ, "not him|the tags"),
 (f"{JOBS} holding a messy tangle of wires in one hand and a smooth simple white device in the other, comparing them." + H, "simple & beautiful|the white device"),
 ("the neatly finished back of the wooden fence from his childhood, in warm light" + OBJ, "the fence|the fence"),
 (f"{YOUO} in a garage next to a see-through blue computer, proudly patting it." + H, "you|the blue computer"),
 (f"{YOUO} in the garage pointing at the blue computer and talking to two stick-figure neighbours who look unconvinced." + H, "where it started|the blue computer"),
 (f"{JOBS} on a stage looking at the viewer, a big red question mark beside him, two signs 'GENIUS?' and 'SALESMAN?'." + H, "comments|the signs"),
 ("a magician's top hat, a padlock, chains and a key on a table" + OBJ, "next time|the padlock"),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
for i, s in enumerate(SHOTS, 1):
    if not s[2]: REUSE[i] = i - 1
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure STEVE JOBS (": "jobs", "stick-figure young STEVE JOBS (": "jobs", "stick-figure little STEVE (": "jobs",
       "stick-figure WOZ (": "woz", "stick-figure 'you'": "you"}
JOAN_STYLE = "ff7be593-ec68-4574-9c34-16db87fc0e8b"   # Joan-2 frame 81 (rich detailed stick-figure scene)
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if l.strip() and not l.startswith("#")}
CONTINUITY = []
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return "stick-figure" in d or "stick figure" in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    n, _, tgt = n.partition("|"); tgt = tgt or "the thing the note refers to"
    note = (f" Handwritten black-ink marker note '{n}' with exactly ONE simple clean arrow (one smooth stroke, one arrowhead, no underline, no second arrow) placed in open white space; "
            f"the arrow points directly at {tgt} and stops just short of it with a small gap, never touching or overlapping anything." if n else " No handwritten notes.")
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
        pr += " The last reference image is ONLY a drawing-style example: copy its stick-figure drawing style and its level of detail, not its people, objects, emblems or scene."
    q = {"model": "gpt_image_2_6", "aspect_ratio": "16:9", "use_unlim": False, "prompt": pr}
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
