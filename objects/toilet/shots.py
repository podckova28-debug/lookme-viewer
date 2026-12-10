# frame -> (part, line index, prompt, note). One shot per script line (ketchup formula, The Entire History of Stuff).
# Running gags: the shared Roman sponge on a stick (p0, p2, p3, p7, p8); "twenty strangers" (p0 -> p8).
# "you" wears the costume of each era (CONTINUITY); same white round head, dot eyes, thin black body-line.
# Rules: every note's arrow points at the thing the note names; no gore, nothing gross shown (waste never drawn:
# implied by splashes of plain water, closed lids, buckets); plain white background; nobody shown mid-act, people sit fully clothed.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm sand and terracotta palette "
         "with aqua-blue water and golden yellow accents, playful humorous cartoon tone; cut out on white, lots of white space. "
         "ONE consistent style for the whole film: flat 2D storybook illustration seen straight from the front or side with only gentle perspective (no isometric view, no 3D model or diorama look), the same medium-weight loose black ink outline everywhere; all real people are simple cartoon characters with skin-coloured round faces, hair, small dot eyes, a simple round nose and simple cartoon hands, never realistic or detailed faces, and never drawn like the stick figure. "
         "{ERA}: no modern objects, no smartphones, no plastic, no flags, no gore, no blood, no dead bodies, no excrement shown. ")
ERA = {0: "Ancient Rome, about 100 AD", 1: "Prehistoric and Bronze Age", 2: "Ancient Rome, about 100 AD",
       3: "Ancient Greece and imperial China", 4: "Medieval Europe", 5: "Tudor England, 1590s", 6: "Georgian and Victorian London",
       7: "Victorian Britain and 19th-early 20th century America", 8: "Present day"}
CONTINUITY = {  # what "you" wears in each part (head, eyes, proportions never change; the figure itself stays white)
    0: "a short off-white Roman tunic with a rope belt and simple sandals", 2: "a short off-white Roman tunic with a rope belt and simple sandals",
    4: "a loose brown medieval peasant shirt with a rope belt and a small felt cap",
    6: "a dark Victorian frock coat and a small top hat", 7: "a dark Victorian frock coat and a small top hat",
    8: "a plain modern red T-shirt and jeans"}
def YOU(p): return f"stick-figure 'you' (as in reference image) wearing {CONTINUITY[p]}"
LAT = ("an open Roman public latrine (as in reference image): one long continuous marble bench along a plain ochre wall with a row of "
       "keyhole-shaped holes, a shallow water channel in the stone floor in front of the bench, no walls or doors between the seats")
SPONGE = "a yellow sea sponge tied to the end of a short wooden stick"
HAR = ("SIR JOHN HARINGTON (as in reference image): slim Elizabethan gentleman with a pointed brown beard and moustache, "
       "white ruff collar, black doublet with gold buttons, black hat with a feather, mischievous grin")
ROM = "a Roman man in a white toga"
OBJ = "; still life, objects only: no people, no faces, no hands"
NEG = (" Anatomically correct people: every person has exactly one head, two arms, two hands, two legs and five fingers per hand;"
       " no extra or floating limbs.")
REF = {"stick-figure 'you'": "you", "as in reference image): one long": "latrine", "SIR JOHN HARINGTON": "harington"}
CHAR = {}  # filled from chars/jobs.txt
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars", "jobs.txt")
if os.path.exists(_j):
    CHAR = dict(l.split()[:2] for l in open(_j) if l.strip() and not l.startswith("#"))
P = {}
P[0] = [  # cold open, Ostia
 (f"{YOU(0)} standing in a sunny Roman port street with columns and a few amphorae, looking nervous and holding his tummy", "you, 100 AD"),
 (f"{YOU(0)} hopping from foot to foot with a desperate face, a little sweat drop flying off his head", "need to go"),
 (f"{YOU(0)} walking hopefully through a stone archway into a Roman building", "public toilet"),
 (f"{LAT}, empty, seen wide", "no walls"),
 ("a plain empty stone doorway with no door in it, just a gap; ancient Roman stonework; no people", "no doors"),
 (f"{LAT}, empty, the row of holes clearly visible; count exactly twenty holes", "20 seats"),
 (f"{LAT} with a long row of cheerful Roman men in tunics and togas sitting side by side on the bench, all fully clothed, chatting and laughing", "strangers"),
 (f"{YOU(0)} sitting awkwardly on the marble bench of {LAT}, squeezed between two Roman men, knees together, both hands on his knees", "you"),
 (f"{ROM} sitting on the bench turning to {YOU(0)} sitting beside him, the man smiling and gesturing with one hand, 'you' looking embarrassed", "small talk"),
 (f"{YOU(0)} sitting on the bench and looking left and right with a puzzled face, a big question mark above his head; the bench is completely empty beside him: there is NO toilet paper, no paper roll, no sponge, no stick anywhere in the picture", "toilet paper?"),
 ("only one empty arched stone wall niche with a cobweb in it and nothing inside it; nothing else in the picture" + OBJ, "nothing"),
 (f"{SPONGE}, drawn big in the centre, with little sparkle lines" + OBJ, "a sponge"),
 (f"{SPONGE} standing upright in a wooden bucket of water with a few salt crystals scattered beside it" + OBJ, "salt water"),
 (f"{YOU(0)} staring in horror at {SPONGE} that a smiling Roman man is politely offering him", "shared"),
 ("a big question mark drawn as a long curling roll of plain white toilet paper" + OBJ, "before toilet paper?"),
 (f"on the left a small Roman marble latrine bench, on the right a small modern bathroom door with a closed lock, a long curved dotted arrow from left to right" + OBJ, "how?"),
]
P[1] = [
 ("a big old leather-bound book open at its first page with a tiny drawing of a cave" + OBJ, "the beginning"),
 ("a single leafy bush in an empty grassy meadow with a small hand-made wooden sign stuck in the ground next to it reading exactly 'TOILET'" + OBJ, ""),
 ("close-up of a muddy path between the walls of two round Neolithic huts, a little cloud of flies buzzing over one smelly spot marked with wavy green smell lines; no people", "towns"),
 ("a Neolithic stone house half sunk into the ground at Skara Brae, Orkney, with a stone-lined drain channel running out of the wall; no people", "Skara Brae, ~3000 BC"),
 ("a small Stone Age stone cell in a wall with a drain opening at its base, an archaeologist's brush and trowel lying beside it" + OBJ, "first toilet?"),
 ("a tidy Bronze Age Indus Valley brick house with a brick seat over a clay pipe leading to a covered brick drain in the street; no people", "Mohenjo-daro"),
 ("a neat straight brick street drain with brick covers running along a row of mud-brick houses; no people", "~2500 BC"),
 ("a muddy 18th-century European street with a ditch of dirty water down the middle; no people", "1800s!"),
 ("a Minoan palace room with red columns, a stone seat over a drain and a clay water jug standing next to it; no people", "Knossos"),
 (f"{YOU(0)} waving cheerfully, a row of Roman columns behind him", "the Romans"),
]
P[2] = [
 ("a huge arched stone sewer tunnel opening into the river Tiber in Rome, clean water flowing out; no people", "Cloaca Maxima"),
 ("on the left a rich Roman villa with a private latrine seat in a corner, on the right a long public latrine bench; no people", "rich vs everyone"),
 (f"{LAT} seen from the side, the long row of holes, no dividers between seats; no people", "no dividers"),
 (f"three Roman men in togas sitting side by side on the bench of {LAT}, fully clothed, one telling a joke, one laughing, one shaking hands with his neighbour", "business"),
 ("a cut-away drawing of a Roman latrine bench showing a stream of clear blue water running underneath it in a stone channel" + OBJ, "running water"),
 (f"{LAT}, close-up of the front of the bench and the shallow channel of clear blue water in the floor in front of it, small ripples; no people, no objects on the bench", "clean water"),
 (f"{SPONGE} being dipped into a shallow water channel in a stone floor" + OBJ, "the sponge"),
 (f"{SPONGE} lying on a plain stone ledge, like a museum label next to it reading exactly 'TERSORIUM'" + OBJ, ""),
 (f"three small panels in a row: {SPONGE} in a channel, the sponge being rinsed, the sponge back in a bucket" + OBJ, "used, rinsed, back"),
 (f"{YOU(0)} walking into the latrine, freezing as he sees {SPONGE} waiting in a bucket", "next person"),
 ("a faded wall painting of the Roman goddess Fortuna holding a cornucopia and a ship's rudder, on an ochre latrine wall, a tiny cartoon demon peeking from behind it" + OBJ, "Fortuna"),
 ("a large clay pot by a Roman street corner next to a wooden tub with a toga soaking in it" + OBJ, "laundry"),
 ("a stern Roman emperor with a laurel wreath, a balding head and a big square jaw, sitting on a throne and pointing at a tax scroll, visible from the chest up", "Vespasian"),
 ("a stern balding Roman emperor with a laurel wreath holding up a gold coin to a younger man in a toga who is wrinkling his nose, both visible from the waist up", "money doesn't smell"),
]
P[3] = [
 (f"{SPONGE} with a big red question mark beside it" + OBJ, "not everyone"),
 ("a small pile of smooth round pottery fragments next to a Greek amphora" + OBJ, "pessoi"),
 ("a rough jagged pottery shard drawn big, with a little 'ouch' spark" + OBJ, "not soft"),
 ("close-up of an old wooden bucket holding a random jumble: a corn cob, a big dock leaf, a clump of grass, a smooth pebble and a scrap of wool", "whatever was around"),
 ("a neat row of a big green leaf, a clump of moss, a snowball and a seashell" + OBJ, "leaves, moss, snow, shells"),
 (f"a single cartoon left hand drawn on its own, waving, a small water jug beside it" + OBJ.replace(", no hands", ""), "the left hand"),
 ("a stack of hand-made Chinese paper sheets next to a brush and ink stone" + OBJ, "China"),
 ("an elderly Chinese scholar in 6th-century robes with a long thin beard, sitting at a low desk and wagging one finger sternly at a scroll, visible from the waist up", "589 AD"),
 ("a worn scroll of classical writing with a small corner torn off" + OBJ, "somebody was"),
 ("a gigantic stack of paper sheets towering inside a Ming-dynasty palace storeroom with red pillars; no people", "720,000 sheets"),
 ("one huge paper sheet held up on a wooden frame next to a measuring stick" + OBJ, "60 x 90 cm"),
 ("a small modern toilet roll next to an enormous sheet of paper" + OBJ, "not toilet paper"),
 ("a neatly made bed with a giant paper sheet on it as a bedsheet" + OBJ, "a bedsheet"),
 ("a recycling arrow symbol drawn in ink with a Chinese farmhouse roof inside it" + OBJ, "recycling"),
 ("a clay model of a Han-dynasty farmhouse with a tiny privy hut on stilts above a walled pig pen, a pig standing in the pen; no people", "Han dynasty"),
 ("a smug fat pink pig in a pen looking satisfied, licking its lips; no people", "the pig"),
]
P[4] = [
 ("close-up of a cracked Roman lead water pipe broken in two, a last drip of water falling out, weeds growing through the crack", "476 AD"),
 ("close-up of a small wooden box-like privy room sticking out of a castle's stone wall on two wooden brackets, a round hole visible in its floor; no people", "garderobe"),
 ("a medieval castle wall with a long dark stain running down from a small garderobe box to the moat below; no people", "the moat"),
 (f"{YOU(4)} standing at the edge of a castle moat, about to dive, then stopping with a horrified face and pinching his nose", "nope"),
 ("a small stone garderobe room with a wooden seat with a hole and medieval robes and dresses hanging on hooks above it, a moth flying away" + OBJ, "no moths"),
 ("medieval robes hanging on hooks with a little guard's helmet drawn on top as a joke" + OBJ, "guard the robes"),
 ("a closed ceramic chamber pot with a lid on a wooden floor beside a medieval bed" + OBJ, "chamber pot"),
 ("a tall narrow Edinburgh tenement with a medieval woman in a white cap leaning out of an upper window holding a lidded pot and shouting, visible from the waist up", "gardyloo!"),
 ("an old French dictionary open with a small drawing of a water splash" + OBJ, "gardez l'eau"),
 (f"{YOU(4)} jumping aside on a cobbled street as a splash of brown liquid lands right behind him", "not water"),
 ("a cut-away drawing of a medieval house with a stone-lined cesspit below the floor, nearly full" + OBJ, "cesspit"),
 ("two medieval workers with buckets, a long ladder and a lantern next to a cesspit opening, both wearing cloth masks", "gong farmers"),
 ("a medieval worker with a lantern under a starry night sky proudly holding up a heavy coin purse, visible from the waist up", "well paid"),
 ("on the left a tuft of soft white wool, on the right a scratchy bundle of hay" + OBJ, "rich vs everyone"),
]
P[5] = [
 ("an Elizabethan writing desk with a quill, an inkpot and a crumpled paper reading exactly 'ENOUGH!'" + OBJ, "1596"),
 (f"{HAR}, standing with arms crossed, grinning", "Sir John Harington"),
 ("a wooden toilet seat on a box with a lead water cistern above it, a pipe and a small brass valve handle, like an inventor's diagram" + OBJ, "the first flush"),
 (f"{HAR} proudly presenting his wooden flushing toilet with a sweep of one arm, a banner above it reading exactly 'AJAX'", "a jakes"),
 ("close-up of a wooden flushing toilet seat with a red velvet cushion and a small gold crown painted on the lid, a lead cistern above it", "for the Queen"),
 (f"{HAR} sitting at a desk and writing in a big book with a quill, giggling", "book of jokes"),
 ("a group of Elizabethan courtiers in ruffs laughing loudly and pointing at an open book", "laughing"),
 ("a dusty abandoned wooden flushing toilet under cobwebs in an empty Tudor room; no people", "nobody"),
 ("an hourglass with two hundred written on it and cobwebs" + OBJ, "~200 years"),
]
P[6] = [
 (f"{YOU(6)} pinching his nose with a disgusted face, wavy green smell lines rising around him", "the smell"),
 ("a cut-away diagram of a straight vertical pipe from a toilet down to a cesspit, wavy green smell lines rising back up the pipe" + OBJ, "smell comes back"),
 ("a Georgian watchmaker with a powdered wig and spectacles holding a small curved S-shaped pipe and smiling, visible from the waist up", "Alexander Cumming, 1775"),
 ("a cut-away diagram of an S-shaped pipe with blue water sitting in the lower bend, green smell lines stopped by the water" + OBJ, "water seal"),
 ("the pipes under a bathroom sink showing a curved U-bend trap" + OBJ, "still there"),
 ("close-up of a printed Victorian admission ticket with a small drawing of a glass palace and the words reading exactly 'GREAT EXHIBITION 1851'", "1851"),
 ("a Victorian plumber with mutton-chop sideburns and a bowler hat proudly opening the door of a row of mahogany flush toilet cubicles, visible from the waist up", "George Jennings"),
 ("a long queue of Victorian ladies and gentlemen waiting in front of public toilet cubicles, a big penny coin floating above", "827,280 visitors"),
 (f"{YOU(6)} handing a big copper penny to a Victorian attendant at a turnstile", "spend a penny"),
 ("close-up of a big round Victorian brick drain pipe in a river embankment pouring murky brown water into the river; no people", "the Thames"),
 ("close-up of a tall Gothic Parliament window with heavy curtains soaked and dripping with white lime water, a bucket of lime below, wavy green smell lines drifting in from outside; no people", "1858"),
 (f"{YOU(6)} standing on a London bridge in summer, holding a handkerchief over his nose", "the Great Stink"),
 ("a bald Victorian engineer with a huge bushy moustache standing proudly in front of a giant brick sewer tunnel, visible from the waist up", "Joseph Bazalgette"),
 ("a long curving Victorian brick sewer tunnel with water flowing through it, lamps on the walls; no people", "still in use"),
]
P[7] = [
 ("a Victorian shop front with a plain sign reading exactly 'T. CRAPPER, SANITARY ENGINEER' and toilets in the window; no people", "Thomas Crapper"),
 ("a jolly Victorian plumber with a round face, a beard and a bowler hat proudly showing a toilet with a chain-pull cistern, visible from the waist up", "real plumber"),
 ("a Victorian toilet with a chain-pull cistern and a big red X stamped over a paper reading exactly 'INVENTOR'" + OBJ, "not the inventor"),
 ("an old medieval manuscript page with a small word circled in red ink" + OBJ, "older word"),
 ("a Victorian bowler hat sitting on its own with a tiny tear drop falling next to it" + OBJ, "sorry, Thomas"),
 ("a single sheet of paper drawn floating with a question mark" + OBJ, "the paper?"),
 ("a small 1850s paper packet of flat sheets with an ornate plain label and a tiny drawing of an aloe leaf" + OBJ, "1857"),
 ("a dusty unsold stack of packets on a store shelf with cobwebs" + OBJ, "flop"),
 ("an old thick mail-order catalogue and a farmer's almanac on a wooden bench" + OBJ, "free"),
 ("the inside of a wooden outhouse, a few torn catalogue pages hanging on a nail by the door" + OBJ, "on a nail"),
 ("a farmer's almanac with a round hole punched in its top corner, hanging on a nail" + OBJ, "hole included"),
 ("a white paper roll with a dotted perforation line, a small dotted scissors icon" + OBJ, "perforated"),
 ("a toilet roll drawn as rough sandpaper texture with little spiky lines" + OBJ, "rough"),
 ("a 1930s magazine advertisement with a toilet roll in the centre and a plain headline reading exactly 'SPLINTER-FREE!'" + OBJ, "1935"),
 (f"{YOU(7)} looking at a tiny wooden splinter with a magnifying glass, horrified", "splinter"),
 (f"{YOU(7)} sitting in a wooden outhouse holding a toilet roll and looking relieved, a small thought bubble above his head showing {SPONGE}", "still better"),
]
P[8] = [
 ("a clean modern white toilet in a tidy small bathroom" + OBJ, "today"),
 ("a globe with little toilet icons on most continents and a few empty gaps" + OBJ, "almost"),
 ("a simple world map with soft shading over parts of Africa and South Asia and a small water drop icon" + OBJ, "3.5 billion"),
 ("a modern high-tech toilet with a side control panel full of little buttons and musical notes floating out of a tiny speaker" + OBJ, "Japan"),
 ("a huge tower of white toilet rolls stacked like a pyramid" + OBJ, "100+ rolls a year"),
 (f"{YOU(8)} with his arms crossed and a stubborn face facing a toilet roll holder", "the big debate"),
 ("two toilet roll holders side by side, one roll hanging with the paper over the top, one with the paper under" + OBJ, "over or under?"),
 ("an old patent drawing of a perforated toilet paper roll on a holder with the paper hanging over the top" + OBJ, "1891 patent"),
 ("a judge's wooden gavel resting on a toilet roll" + OBJ, "case closed"),
 (f"{YOU(8)} locking a modern bathroom door, a small thought bubble above his head showing a long Roman marble latrine bench", "Ostia"),
 (f"{LAT} with twenty Roman men sitting side by side, fully clothed, and {SPONGE} in a bucket in front of them, all of them looking at the sponge", "20 strangers, 1 sponge"),
 (f"{YOU(8)} holding {SPONGE} at arm's length with a doubtful face, a speech bubble with a question mark", "would you?"),
 ("a woman in a shawl and a white cap, visible from the waist up, holding a long pea shooter to her lips with both hands and aiming it up at a small upstairs window, tiny peas flying", "next time"),
]
# frames without a note (keeps notes on ~60 % of frames; punchlines and self-explaining objects stay clean)
NONOTE = {28,2,3,5,8,9,11,13,17,18,21,26,29,30,31,32,33,35,36,38,41,43,44,46,49,52,53,54,56,59,60,62,65,66,73,76,77,78,80,81,84,95,98,99,101,105,106,108,109,110,115,118,121}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
SHOTS = [(p, l, d, "" if k in NONOTE else n) for k, (p, l, d, n) in enumerate(SHOTS, 1)]
# EXTRA: second frame for the 28 longest lines (shown for the second half of the line) -> frames 123..150, in this order
NOFACE = "; still life, objects only: no people, no human faces, no hands"
EXTRA = [
 ((7, 6), "close-up of a single flat sheet of 1850s toilet paper with a man's name printed small and repeated in pale letters reading exactly 'J.C. GAYETTY'" + OBJ, "his name on every sheet"),
 ((1, 3), "close-up of a small stone-lined drain channel running out from under a thick Stone Age dry-stone wall, a trickle of water in it" + OBJ, ""),
 ((2, 10), "a small cute cartoon horned demon peeking out of a round hole in a white marble latrine bench, grinning mischievously" + NOFACE, "latrine demon"),
 ((8, 3), "close-up of a toilet side control panel with many tiny buttons with simple icons, one button with a musical note glowing" + OBJ, "fake flush sound"),
 ((1, 5), "close-up of a brick seat built into a mud-brick wall with a round clay pipe leading out through the wall" + OBJ, "brick toilet"),
 ((6, 2), "a Georgian watchmaker's wooden workbench with a small curved S-shaped brass pipe lying among watch gears and tiny tools" + OBJ, "the bend"),
 ((7, 13), "a cheerful cartoon toilet roll with a little golden halo above it and sparkles around it" + NOFACE, ""),
 ((4, 1), "view looking straight down through a round hole in a wooden plank floor at a castle moat far below" + OBJ, "the hole"),
 ((6, 10), "a Victorian gentleman in a frock coat and top hat, visible from the chest up, holding his nose with one hand, eyes watering", ""),
 ((6, 12), "a big unrolled Victorian engineering plan of London with many branching blue sewer lines drawn on it and a pair of brass compasses lying on top" + OBJ, "1,100 miles"),
 ((3, 7), "close-up of a scroll of classical Chinese writing with one big red brush-stroke X painted across its corner" + OBJ, ""),
 ((3, 9), "a Ming palace servant in a blue robe, visible from the waist up, struggling to carry a tall teetering stack of paper sheets in both arms", ""),
 ((8, 12), "a single small round green dried pea flying through the air toward a closed small window with tiny motion lines" + OBJ, "peas!"),
 ((5, 1), "a framed portrait of Queen Elizabeth the First as a simple cartoon character, visible from the chest up, with a big white ruff, curly red hair and pearls, raising one eyebrow", "his godmother"),
 ((6, 6), "close-up of one big old Victorian copper penny coin with a young queen's head in profile" + OBJ, "1 penny"),
 ((1, 2), "a small lidded clay pot on a mud floor with a cloud of buzzing flies around it and green smell lines" + OBJ, ""),
 ((8, 4), "a modern shopping trolley piled high with big packs of white toilet rolls" + OBJ, "per person!"),
 ((5, 3), "an old Tudor book page with the handwritten word 'JAKES' circled in ink" + OBJ, "jakes = toilet"),
 ((1, 8), "close-up of a painted Minoan clay jug tipping and pouring water into a stone drain hole" + OBJ, "flush!"),
 ((2, 0), "cut-away drawing of a huge stone-arched sewer tunnel running under a Roman paved street, water flowing inside it" + OBJ, "still works"),
 ((3, 1), "close-up of a few hand-sized smooth round pottery discs with painted Greek patterns" + OBJ, "pessoi"),
 ((2, 13), "close-up of a gold Roman coin with an emperor's head on it, little sparkle lines and a small 'sniff' symbol beside it" + OBJ, ""),
 ((4, 4), "a little clothes moth flying away in panic from a medieval wool robe on a hook, wavy green smell lines rising beside the robe" + OBJ, "bye, moths"),
 ((8, 2), "a simple pit latrine: a small corrugated-metal hut with its door open showing a plain concrete slab with a hole" + OBJ, ""),
 ((2, 1), "a private latrine seat in a rich Roman villa: a single marble seat under a painted wall with a small fresco of birds" + OBJ, "rich Romans"),
 ((5, 2), "close-up of a brass valve with a lever on the bottom of a lead water cistern, water gushing down a pipe" + OBJ, "valve"),
 ((7, 11), "close-up of a hand-cranked iron 19th-century machine punching a neat row of little holes across a strip of paper" + OBJ, "perforations"),
 ((5, 0), "an inkpot and a quill on a desk surrounded by a pile of crumpled-up papers" + OBJ, ""),
]
SHOTS += [(p, l, d, n) for (p, l), d, n in EXTRA]
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
            f"the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it." if n else " No handwritten notes.")
    note += (" Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure; it has a plain white round head with dot eyes and NO nose."
             if "stick-figure" in d else " No stick figures.")
    extra = " Only what is described: do not add extra people or objects. No brand logos."
    if refs(i): extra += " Reference images show the named character or place: draw it with exactly that face, shape and style."
    era = ERA[p] if p != 3 else ("Ancient Greece and the ancient world" if l < 6 else "Imperial China")
    one = "" if "panels" in d else " One single picture, not a collage, not a sticker sheet, no separate panels."
    return STYLE.replace("{ERA}", era) + d + "." + one + note + extra + ("" if "objects only" in d else NEG)
def request(i):
    m = [{"role": "image_references", "value": CHAR[r]} for r in refs(i) if r in CHAR]
    q = {"model": "gpt_image_2_5", "aspect_ratio": "16:9", "quality": "low", "use_unlim": False, "prompt": prompt(i)}
    if m: q["medias"] = m
    return {"index": i, "params": q}
if __name__ == "__main__":
    vo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vo")
    for p in range(9):
        n = len([l for l in open(f"{vo}/p{p}.txt") if l.strip()]); assert n == len(P[p]), (p, n, len(P[p]))
    print(len(SHOTS), "shots (", len(EXTRA), "extra );", sum(1 for s in SHOTS if "stick-figure" in s[2]), "with you;", sum(1 for s in SHOTS if s[3]), "notes")
