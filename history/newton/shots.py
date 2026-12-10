# Isaac Newton in the Joan-of-Arc stick-figure style: frame -> (part, line, prompt, note). One frame per script line (no reuse).
# "You" = stick-figure London counterfeiter (tricorn, yellow waistcoat) whom Newton hunts; callback at the end.
# Style rule (user): every person looks like the Joan thumbnail stickman: big plain white round head, simple ink face,
# arms and legs as thin single black ink lines, small round white hands, minimal clothing on the torso; white background.
# Rules: arrows point toward the named thing and stop short; no gore, no blood, no hanging shown; no real-celebrity likeness.
import os
STYLE = ("Pure white background; loose ink-line illustration with soft watercolour, sepia, brown, slate blue, gold and deep red accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. England and Europe 1640s to 1727: no modern objects, "
         "no gore, no blood, no wounds, no dead bodies. Even in night or indoor scenes the background stays pure white paper: show night only with a small candle, lantern or moon, never with dark shading. ")
STICK = (" Every person is drawn as a simple stick figure exactly like the reference style: a big plain white round head with a simple ink face "
         "(dot eyes, small mouth, ink eyebrows), arms and legs as thin single black ink lines, small round white hands, only minimal clothing on the torso "
         "(no full baggy clothes, no gloves, no chubby bodies). Exactly two arms, two hands and two legs each, every hand attached to its own arm.")
NEWTON = ("stick-figure NEWTON (as in reference image): long wavy light-grey periwig around the round white head, stern face, white lace cravat, small brown coat")
NEWTONY = ("stick-figure young NEWTON (as in reference image, but about 25, with his own long straight dark-brown shoulder-length hair instead of the wig, "
           "plain white collar and a small black scholar's gown)")
TEEN = ("stick-figure teenage NEWTON (as in reference image, but a skinny 18-year-old with his own long straight dark-brown hair, no wig, plain white collar, "
        "small worn brown coat)")
BOY = ("stick-figure little ISAAC (as in reference image, but a small boy with short messy dark-brown hair, no wig, a plain grey smock)")
YOU = ("stick-figure 'you' (as in reference image): counterfeiter with a battered black tricorn hat, sly grin, stubble dots, red neck scarf, "
       "small patched mustard-yellow waistcoat")
HOOKE = "a stick-figure Robert Hooke: thin and hunched, untidy long dark hair, sly face, dark coat"
HALLEY = "a stick-figure Edmond Halley: cheerful face, short curly brown wig, blue coat"
CHAL = "a stick-figure William Chaloner: smug grin, curly black wig, flashy red coat with gold buttons"
LEIB = "a stick-figure Gottfried Leibniz: enormous curly black wig, round cheerful face, dark green coat"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} hammering fake coins at a small workbench with a lit candle on it, a small calendar '1698'", "you"),
 ("a pile of silver coins, many with their edges clipped off, a pair of shears and silver shavings" + OBJ, "clipped"),
 (f"{YOU} strolling past a dozing stick-figure night watchman with a lantern, whistling", "nobody"),
 (f"{YOU} slipping a coin into the hand of a stick-figure constable who looks away innocently", "bribed"),
 ("the stone gate of the Royal Mint inside the Tower of London with a sign 'ROYAL MINT' and a brand new brass plate 'NEW WARDEN'" + OBJ, "new boss"),
 (f"{NEWTON} in a silly disguise (big fake black beard and a floppy sailor hat) peeking out of a dark tavern doorway at night", "disguise"),
 (f"{NEWTON} at a small table in a stone prison room writing with a quill while a nervous stick-figure prisoner sits opposite", "notes"),
 (f"{NEWTON} standing proudly between a brass telescope and a glass prism making a rainbow, a laurel wreath on a small stand", "most famous"),
 (f"{NEWTON} pointing straight at the viewer with a stern frown", "coming for you"),
 ("three small gold picture frames on a wall: one with a red apple, one with a glass alchemy flask, one with a big integral sign ∫" + OBJ, "3 things"),
 (f"{NEWTON} sitting under an apple tree, a red apple bouncing off the top of his wig with a comic 'BONK'", "myth?"),
 (f"{NEWTON} calmly sitting at a very tidy desk with a single book and a candle, a little halo of light around him", "pure science?"),
 (f"{NEWTON} alone at a desk proudly holding up a page with a huge integral sign ∫", "alone?"),
 (f"{NEWTON} looking very old and frail, sitting by a fireplace holding an apple and telling a story to a stick-figure young man with a notebook", "aged 80"),
 (f"{NEWTON} holding a scroll labelled 'LAWSUIT' and pointing at the viewer, eyebrows furious", "sue you"),
 ("two quill pens crossed like swords over a page of mathematics, ink splattered everywhere" + OBJ, "the fight"),
]
P[1] = [
 ("a small stone farmhouse in the snow in the English countryside, a small calendar 'DEC 25, 1642'" + OBJ, "Woolsthorpe"),
 ("a tiny newborn stick-figure baby wrapped in a white cloth, sitting inside a small pewter beer pot on a table, looking surprised", "a quart pot"),
 ("a stick-figure village doctor in a black hat shaking his head over a small wooden cradle", "won't live?"),
 ("an empty wooden chair with a man's hat and coat hanging on it, a small calendar with three months torn off" + OBJ, "his father"),
 (f"a stick-figure mother in a white bonnet riding away in a small carriage beside a stick-figure old priest in black; {BOY} aged three standing in the road waving", "remarried"),
 (f"{BOY} holding hands with a stick-figure grandmother in a shawl in front of the stone farmhouse", "grandma"),
 (f"{BOY} with arms crossed and a deep grumpy frown, glaring at a distant carriage on the road", "never forgives"),
 (f"{TEEN} writing a list by candlelight with a quill, looking guilty", "list of sins"),
 ("an old parchment list of handwritten lines numbered 1 to 14, number 13 circled in red, a tiny doodle of a house with little flames next to it" + OBJ, "#13"),
 (f"{BOY} sitting alone at a school desk in an empty classroom building a small wooden model windmill", "lonely"),
 ("a small wooden model windmill, a wooden water clock and a stone sundial on a table" + OBJ, "inventions"),
 ("a dark village at night with two stick-figure villagers pointing up in fright at a kite in the sky carrying a glowing paper lantern", "ghost?"),
 (f"a stick-figure mother in a white bonnet handing a pitchfork to {TEEN}", "farmer?"),
 (f"{TEEN} reading a book under a tree while sheep wander out through an open field gate behind him", "terrible farmer"),
 (f"a stick-figure uncle in a black clergyman's coat waving as {TEEN} climbs onto a coach with a sign 'CAMBRIDGE'", "Cambridge"),
]
P[2] = [
 ("the gate of Trinity College, Cambridge, with towers and a small calendar '1661'" + OBJ, "Trinity"),
 (f"{TEEN} carrying a tray of food to a lazy stick-figure rich student in a fancy feathered hat lounging in an armchair", "servant"),
 (f"{TEEN} sweeping a student room and nibbling a leftover crust of bread", "leftovers"),
 (f"{TEEN} secretly reading a big book under the desk while a stick-figure lecturer in a gown drones at a lectern", "ignores"),
 (f"{TEEN} holding up a long blunt needle near the side of his eye, squinting, next to a sketch of an eye diagram", "the bodkin"),
 ("a big red sign 'DON'T TRY THIS' with a cartoon wagging finger" + OBJ, "please don't"),
 ("a wooden door painted with a big red cross and the words 'LORD HAVE MERCY 1665'" + OBJ, "plague"),
 (f"{NEWTONY} riding on a horse cart full of books along a country road toward a stone farmhouse", "home"),
 (f"{NEWTONY} at a farmhouse table covering pages with mathematical symbols, candles burnt down", "new maths"),
 (f"{NEWTONY} holding a glass prism in a sunbeam from a window, a rainbow spread on the wall", "prism"),
 (f"{NEWTONY} sitting at a window at night looking at the Moon, a thought bubble with curved arrows", "gravity"),
 ("the gold picture frame with the red apple, a big red question mark next to it" + OBJ, "myth #1"),
 ("an apple tree in a farmhouse garden with one red apple falling" + OBJ, "the apple"),
 (f"{NEWTONY} sitting on a bench a few steps away from the apple tree, an apple landing on the grass beside the bench, not on him", "not his head"),
 (f"{NEWTONY} looking up at the Moon and down at a falling apple, two dotted lines from them to his head", "why not the Moon?"),
 (f"{NEWTON} looking very old, telling a story by a fireplace to a stick-figure young man scribbling in a notebook, a small calendar '1726'", "60 years later"),
 ("the gold picture frame with the red apple, a big red stamp 'HALF TRUE' across it" + OBJ, "half true"),
]
P[3] = [
 (f"{NEWTONY} in a black professor's gown and square cap standing proudly at a lectern", "professor at 26"),
 (f"{NEWTONY} holding a small reflecting telescope, a little round mirror shown inside it", "mirror telescope"),
 ("three stick-figure gentlemen in grey periwigs gasping around a small reflecting telescope on a table", "amazed"),
 ("an empty lecture hall with rows of empty wooden benches and a lonely lectern" + OBJ, "nobody came"),
 (f"{NEWTONY} lecturing passionately to rows of empty benches, pointing at a chalkboard full of maths", "anyway"),
 (f"{NEWTONY} at a desk at night scribbling, a full plate of food going cold beside him, candles burnt down", "forgot to eat"),
 (f"{NEWTONY} standing beside a dinner table holding a fork in the air, lost in thought, his chair still empty", "forgot to sit"),
 (f"{NEWTONY} red-faced and furious, steam puffing from his head, tearing a letter in two", "explodes"),
 (f"{HOOKE} peering through a big brass microscope with a sly smile", "Robert Hooke"),
 (f"{NEWTONY} locking a manuscript labelled 'OPTICKS' into a wooden chest while glaring sideways", "not until he's dead"),
 ("a cobwebbed wooden chest with a calendar beside it showing '1672' crossed out and '1703'" + OBJ, "30 years"),
]
P[4] = [
 (f"{HALLEY} knocking at a Cambridge door that {NEWTONY} opens, a small calendar '1684'", "Halley"),
 (f"{HALLEY} holding up a drawing of the Sun and a planet with a dotted orbit and a big question mark", "the question"),
 (f"{NEWTONY} calmly drawing a neat ellipse orbit around a sun on a sheet of paper", "an ellipse"),
 (f"{HALLEY} kneeling and begging while {NEWTONY} writes with a quill behind a huge stack of pages", "18 months"),
 ("a big leather-bound book with the title 'PRINCIPIA' on its cover" + OBJ, "Principia"),
 ("a simple diagram of an apple, the Moon and planets, each pulled by the same thin red arrow" + OBJ, "one law"),
 ("a stick-figure treasurer in a grey periwig turning an empty money purse upside down", "no money"),
 ("an old leather book titled 'HISTORY OF FISHES' with a big fish drawn on the cover" + OBJ, "fish"),
 (f"{HALLEY} handing a bag of coins to a stick-figure printer standing by a wooden printing press", "Halley pays"),
 ("the gold picture frame with the alchemy flask, a big red question mark next to it" + OBJ, "myth #2"),
 ("a huge pile of handwritten pages with a label 'ALCHEMY'" + OBJ, "1,000,000 words"),
 (f"{NEWTONY} in a smoky alchemy laboratory with a small furnace and bubbling glass flasks, holding up a tiny gold nugget", "gold?"),
 (f"{NEWTONY} reading a huge Bible with calculations scribbled in the margins", "end of the world"),
 ("a calendar page showing '2060' with a small handwritten label 'NOT BEFORE'" + OBJ, "2060"),
 (f"{NEWTONY} heating a glass flask of shiny silver mercury over a candle, wisps of fumes", "mercury"),
 ("a single lock of grey hair in a glass lab dish with a small label 'Hg' and a magnifying glass" + OBJ, "his hair"),
 (f"{NEWTONY} wide awake at night with dark circles under his eyes, sitting in bed by a candle, a calendar '1693'", "breakdown"),
 (f"{NEWTONY} scribbling an angry letter, crumpled letters piled around him", "angry letters"),
 ("the gold picture frame with the alchemy flask, a big red stamp 'BUSTED' across it" + OBJ, "busted"),
]
P[5] = [
 (f"{NEWTON} packing books into a travel trunk, a small calendar '1696'", "1696"),
 (f"two stick-figure friends in grey periwigs handing {NEWTON} a scroll reading 'WARDEN OF THE ROYAL MINT'", "easy job"),
 ("a comfy red armchair with a soft cushion and a small gold label 'WARDEN'" + OBJ, "a reward"),
 (f"{NEWTON} rolling up his sleeves at a desk piled high with ledgers", "he works"),
 ("a heap of worn, bent and clipped old silver coins" + OBJ, "disaster"),
 ("shears clipping the edge of a silver coin, silver shavings falling into a small melting pot" + OBJ, "clipping"),
 (f"{NEWTON} supervising two stick-figure workers at a big screw coin press, fresh shiny coins in a basket", "new coins"),
 (f"{NEWTON} pinning a poster 'COUNTERFEITERS WANTED' with a drawing of a coin onto a wall", "counterfeiters"),
 (f"{YOU} frozen at his workbench, sweating, the shadow of a long curly periwig falling on the wall behind him", "that's you"),
 (f"{NEWTON} trying on disguises in front of a mirror: a big fake black beard and a floppy sailor hat", "disguises"),
 (f"{NEWTON} in disguise (big fake black beard, floppy sailor hat) passing a coin to a stick-figure informer in a dark tavern corner", "informers"),
 (f"{NEWTON} signing a paper 'ARREST WARRANT' with a quill at a desk with a small sign 'MAGISTRATE'", "warrants"),
 ("a wooden board with 28 chalk tally marks and a small drawing of a coin" + OBJ, "28"),
]
P[6] = [
 (f"{CHAL} posing proudly with his thumbs in his coat", "William Chaloner"),
 (f"{CHAL} sitting on top of a huge pile of fake gold coins", "thousands"),
 (f"{CHAL} giving a speech to three stick-figure gentlemen in wigs on benches, pointing at a sign 'MINT' with a thumbs down", "Parliament"),
 (f"{NEWTON} red-faced, crushing a quill in his fist", "personal"),
 (f"{NEWTON} at a desk covered in letters, witness statements and records pinned together with red string", "the case"),
 (f"{CHAL} in a stone prison cell writing a letter, tears on his cheeks", "begging"),
 (f"{NEWTON} dropping an unopened letter into a drawer with a cold face", "no reply"),
 ("a judge's wooden gavel and a court paper reading 'GUILTY - 1699'" + OBJ, "guilty"),
 (f"{YOU} sweating nervously, clutching his bag of coins and looking over his shoulder", "lucky?"),
]
P[7] = [
 (f"{NEWTON} sitting in a grand carved president's chair with a ceremonial mace beside it, a small calendar '1703'", "President"),
 (f"{NEWTON} proudly holding up a fresh book titled 'OPTICKS'", "1704"),
 (f"a stick-figure Queen Anne with a small crown and a blue gown touching a sword to the shoulder of {NEWTON} who kneels", "Sir Isaac"),
 (f"{NEWTON} fuming with steam puffing from his wig", "furious"),
 (f"{LEIB} proudly holding a book titled 'CALCULUS'", "Leibniz"),
 (f"{NEWTON} and {LEIB} pointing at each other angrily across a table", "stole it!"),
 ("the gold picture frame with the integral sign ∫, a big red question mark next to it" + OBJ, "myth #3"),
 ("two desks far apart, each with a candle and a page of calculus, a long dotted line between them" + OBJ, "both"),
 ("an old page showing the symbols 'dy/dx' and '∫' written large in ink" + OBJ, "his notation"),
 ("three stick-figure gentlemen in grey periwigs sitting at a long table with papers, a small calendar '1712'", "the committee"),
 ("a judge's gavel and a paper reading 'NEWTON WINS'" + OBJ, "the verdict"),
 (f"{NEWTON} secretly writing a report by candlelight, a small paper sign 'ANONYMOUS' on the desk", "the author"),
]
P[8] = [
 (f"{NEWTON} staring in horror at a falling chart labelled 'SOUTH SEA COMPANY'", "1720"),
 ("a pile of gold coins with a tag '£20,000' flying away on little wings" + OBJ, "millions"),
 (f"{NEWTON} alone at a dinner table set for one, a cat on the chair opposite", "never married"),
 ("a candle just blown out with a wisp of smoke, a white lily and a small calendar '20 MARCH 1727'" + OBJ, "84"),
 ("the Gothic front of Westminster Abbey with its two square towers" + OBJ, "Westminster Abbey"),
 ("the three gold picture frames on the wall: apple, alchemy flask and integral sign ∫" + OBJ, "3 things"),
 ("the gold picture frame with the red apple crossed out with a red X" + OBJ, "no bump"),
 ("the gold picture frame with the alchemy flask, a red stamp 'HALF ALCHEMIST'" + OBJ, "alchemist"),
 ("the gold picture frame with the integral sign ∫, a red stamp 'RIGGED'" + OBJ, "rigged"),
 (f"{NEWTON} gazing proudly at a brass model of the planets orbiting the Sun", "the universe"),
 (f"{NEWTON} in disguise (big fake black beard, floppy sailor hat) peeking around a street corner at {YOU} who is counting coins", "people like you"),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = ""
REF = {"stick-figure NEWTON (": "newton", "stick-figure young NEWTON (": "newton", "stick-figure teenage NEWTON (": "newton",
       "stick-figure little ISAAC (": "newton", "stick-figure 'you'": "you"}
JOAN_STYLE = "e13ba7e4-6f48-456f-b37a-6025a288115e"
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if not l.startswith("#")}
# continuity plan: (first line, last line, who-substring, words the prompt must contain)
CONTINUITY = [
 (1, 16, "stick-figure NEWTON (", ["periwig"]),            # cold open: old Newton in wig
 (17, 31, "NEWTON (", ["no wig"]),                          # childhood: no wig
 (39, 80, "young NEWTON (", ["instead of the wig"]),        # Cambridge years: own hair
 (81, 123, "stick-figure NEWTON (", ["periwig"]),           # Mint and later: wig
]
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return "stick-figure" in d or "stick figure" in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
            f"the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it." if n else " No handwritten notes.")
    if is_people(i): note += STICK + " Draw exactly the people described and no others."
    else: note += " No people at all."
    extra = " Only what is described: do not add extra people or objects. Keep the background pure white."
    if refs(i): extra += " Character reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra
def request(i, model="gpt_image_2_6", quality=None):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    if is_people(i): m.append({"role": "image_references", "value": JOAN_STYLE})
    q = {"model": model, "aspect_ratio": "16:9", "use_unlim": False, "prompt": prompt(i) + (" The last reference image is ONLY a drawing-style example: copy its stick-figure style, not its girl, text or scene." if is_people(i) else "")}
    if model == "gpt_image_2_5": q.update({"variant": "flare", "quality": quality or "low"})
    if m: q["medias"] = m
    return {"index": i, "params": q}
if __name__ == "__main__":
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    bad = []
    for a, b, who, need in CONTINUITY:
        for k in range(a, b + 1):
            d = SHOTS[k - 1][2]
            if who in d and not all(w in d for w in need): bad.append((k, who, need))
    print(len(SHOTS), "lines/frames; continuity problems:", bad)
