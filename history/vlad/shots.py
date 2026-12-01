# frame -> (part, line index, prompt, note). One shot per script line (ketchup/Napoleon/Cleopatra formula).
# Running gags: stick-figure Ottoman soldier "you"; the German PRINTER and his COPIES SOLD counter; "still not a vampire".
# Violence only implied: stakes as distant silhouettes, nothing on them, no blood or bodies.
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, deep crimson, forest green and gold accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. 15th-century Eastern Europe and Ottoman Empire: no modern objects, "
         "no glass bottles, no firearms, no gore, no blood. ")
VLAD = ("VLAD DRACULA (as in reference image): lean, long wavy dark-brown hair to the shoulders, a long thick dark moustache and no beard, "
        "intense green eyes, slightly hooked nose, crimson velvet cap with pearls, a gold brooch and a feather, crimson kaftan with gold buttons, "
        "fur-lined dark-green cloak")
VBOY = "young VLAD at 12 (as in reference image, the boy on the left): a thin scowling boy with dark wavy hair to the shoulders, green eyes, crimson tunic"
RADU = "little RADU at 8 (as in reference image, the boy on the right): a sweet smiling boy with light-brown curls and big eyes, light-blue tunic"
RADUM = ("grown-up RADU (as in reference image, the curly boy on the right, now a handsome man of about 26): soft light-brown curls, big eyes, "
         "light-blue Ottoman kaftan with gold embroidery and a small white turban")
MEH = ("SULTAN MEHMED (as in reference image): big hooked nose, full dark-brown beard, heavy eyebrows, a very large white round turban, "
       "long dark-green gold-embroidered kaftan over a red robe")
PRINT = ("the GERMAN PRINTER (as in reference image): chubby cheerful man with a fringe of grey hair, round red cheeks, a red cap, a sly money-loving grin, "
         "ink-stained leather apron over a brown tunic")
MATT = "KING MATTHIAS (as in reference image): clean-shaven round face, light-brown bob haircut, gold crown, blue-and-gold robe with ermine"
DAD = "VLAD'S FATHER, a burly medieval Wallachian prince with a long dark moustache, a tall fur hat and a crimson fur-trimmed coat"
STOKER = "BRAM STOKER, a Victorian Irish writer with reddish-brown hair and a full reddish beard, dark three-piece suit"
YOU = "stick-figure 'you' as an Ottoman soldier (as in reference image) with a small white turban around a pointed helmet and a red coat with a sash"
OBJ = "; still life, objects only: no people, no faces, no hands"
STAKES = ("a field of hundreds of tall bare sharpened wooden stakes standing like a dead forest on a hill, seen from very far away as thin dark "
          "silhouettes against a pale sky, nothing on them; no people")
P = {}
P[0] = [
 (f"{YOU} standing proudly holding a short spear","you"),
 ("a huge Ottoman army with horsemen and red banners marching through green rolling hills; small distant figures","June 1462"),
 ("an old stone village well with a wooden sign showing a skull and crossbones hanging on it" + OBJ,"poisoned"),
 ("a small wooden village burned to black ruins, thin smoke rising; no people",""),
 (f"{YOU} sitting by a campfire at night, startled, looking over his shoulder at dark trees","every night"),
 (f"{YOU} on a hilltop looking at a distant walled medieval town with church towers","the capital"),
 ("the dark edge of a strange forest on a hill far away, ominous grey sky; no people",""),
 (STAKES,"not trees"),
 (f"{YOU} with his jaw dropped, his spear falling from his hand","20,000"),
 (f"{MEH} on a white horse, turning the horse around with a grim face","the Sultan"),
 (f"{VLAD} standing with arms crossed and a cold smile","Vlad III"),
 (f"{YOU} scratching his turban with three thought bubbles above him",""),
 ("a cartoon vampire bat with fangs" + OBJ,"vampire?"),
 ("a wooden name sign reading exactly 'DRACULA'" + OBJ,"Dracula?"),
 ("the shadow of a horned monster on a stone wall" + OBJ,"monster?"),
 ("a big red rubber stamp 'WRONG' over a cartoon vampire bat" + OBJ,"nope"),
 ("a big green tick next to a wooden name sign reading exactly 'DRACULA'" + OBJ,"true!"),
 ("a balance scale with a golden halo on one pan and red devil horns on the other" + OBJ,"depends"),
 (f"{PRINT} pulling the lever of a wooden printing press, grinning","his enemies"),
 (f"{PRINT} counting a pile of gold coins next to a tall stack of printed pamphlets","selling well"),
]
P[1] = [
 ("an old parchment map with a dotted path leading back to a little medieval town" + OBJ,"the beginning"),
 ("a colourful medieval Transylvanian town on a hill with a tall clock tower; no people","c. 1431"),
 (f"{DAD} standing proudly, hands on hips","Vlad II"),
 (f"{DAD} kneeling while an old knight hangs a gold dragon medallion on a chain around his neck","Order of the Dragon"),
 (f"{DAD} proudly showing off a huge gold dragon pendant on his chest","new name"),
 ("a parchment with the name 'Vlad Dracul' written in fancy letters and a little gold dragon drawn beside it" + OBJ,""),
 ("a gold heraldic dragon emblem with curled tail and wings" + OBJ,"the Dragon"),
 (f"{DAD} holding a baby wrapped in a crimson blanket with a tiny gold dragon embroidered on it, beaming","Dracula"),
 ("a family tree drawn on parchment: a big gold dragon at the top and a tiny gold dragon below labelled 'son'" + OBJ,"son of the Dragon"),
 ("a little wooden cradle with a small toy dragon in it" + OBJ,"that's it"),
 ("a cute cartoon bat with a big red X over it" + OBJ,"no bats"),
 ("a wooden coffin with a big red X over it" + OBJ,"no coffins"),
 (f"{DAD} showing off his dragon pendant to three bored knights at a round table","knight club"),
 ("a simple map: a small country labelled 'WALLACHIA' squeezed between a big 'OTTOMAN EMPIRE' below and 'HUNGARY' above" + OBJ,"stuck"),
 ("a giant white Ottoman turban looming over a tiny map" + OBJ,"south"),
 ("a giant gold Hungarian crown looming over a tiny map" + OBJ,"north"),
 (f"{DAD} juggling a white turban and a gold crown, sweating","keep both happy"),
 (f"{DAD} watching both the turban and the crown fall to the floor, wincing","impossible"),
]
P[2] = [
 (f"{DAD} shaking hands with an old Ottoman sultan with a grey beard and a big white turban","the deal"),
 (f"{DAD} waving goodbye sadly as two boys ride away in an Ottoman cart","hostages"),
 (f"{VBOY}, scowling with arms crossed","Vlad"),
 (f"{RADU}, smiling sweetly and waving","Radu"),
 ("two boys, a scowling dark-haired one in crimson and a smiling curly one in light blue, in an Ottoman palace courtyard with blue tiles and a fountain","Ottoman court"),
 ("two boys, a scowling dark-haired one in crimson and a smiling curly one in light blue, riding small horses with an Ottoman teacher in a turban","lessons"),
 (f"{RADU} laughing happily while riding a pony","loves it"),
 (f"{RADU} laughing together with a teenage Ottoman prince with a big nose and a small white turban","best friends"),
 (f"{VBOY} sulking alone in a corner with arms crossed","hates it"),
 (f"{VBOY} being scolded by a stern Ottoman teacher in a turban who wags his finger","trouble"),
 ("a messenger galloping on a horse holding up a sealed letter","news"),
 ("a group of scheming bearded Wallachian nobles in tall fur hats whispering together","boyars"),
 ("a broken sword and a fallen fur hat lying on the ground" + OBJ,"brother"),
 (f"{VBOY} clenching his fist with an angry face and a single tear","he'll remember"),
]
P[3] = [
 (f"{VLAD} sitting on a carved wooden throne in a stone hall","1456"),
 (f"{VLAD} standing triumphantly with a sword raised","about 25"),
 (f"{VLAD} writing a plan on parchment with a quill, cunning smile","the plan"),
 ("a parchment list with the first line reading exactly 'STEP 1: BOYARS'" + OBJ,""),
 (f"a long feast table with red-painted Easter eggs and round bread, bearded nobles in tall fur hats sitting along it, {VLAD} at the head smiling","Easter feast"),
 (f"{VLAD} at the feast raising one finger as he asks a question","how many princes?"),
 ("a smug bearded noble in a tall fur hat with a speech bubble containing only the number '7'",""),
 ("another smug bearded noble in a tall fur hat with a speech bubble containing only the number '20'",""),
 (f"{VLAD} with a cold icy stare","wrong answer"),
 ("guards leading old nobles in fur hats away through a dark doorway, seen from behind","the old ones"),
 ("young nobles in torn clothes carrying stones up a steep mountain path to a half-built castle on a cliff","build a castle"),
 ("a parchment list with the second line reading exactly 'STEP 2: CRIME'" + OBJ,""),
 ("a golden cup standing on the edge of a stone fountain in a medieval town square","golden cup"),
 ("the same golden cup on the stone fountain with cobwebs on it" + OBJ,"nobody stole it"),
 ("a nervous thief in a ragged hood staring at a golden cup on a fountain, sweating, then tiptoeing away","nobody dared"),
 ("a single tall sharpened wooden stake standing alone on a hill against a red evening sky; no people","the stake"),
 ("an old parchment banner reading exactly 'VLAD THE IMPALER' in gothic letters" + OBJ,"the nickname"),
]
P[4] = [
 ("a stack of old printed pamphlets with a big question mark above it" + OBJ,"true?"),
 ("a big green tick" + OBJ,"some"),
 ("a big red X" + OBJ,"some not"),
 ("a medieval German street with timber-framed houses; no people","Germany"),
 ("a wooden 15th-century printing press" + OBJ,"printing press"),
 (f"{PRINT} reading a horror pamphlet and grinning greedily","horror sells"),
 (f"a crowd of medieval townspeople grabbing pamphlets from {PRINT} at his market stall","bestseller"),
 ("an old woodcut-style pamphlet cover titled exactly 'DRACOLE WAIDA' showing a prince eating at a small table with tall bare stakes far behind him" + OBJ,"the cover"),
 (f"{PRINT} next to a wooden board reading exactly 'COPIES SOLD: 10,000'","bestseller"),
 (f"{PRINT} flicking extra red ink drops onto a pamphlet with a brush, grinning","more drama"),
 ("angry German merchants in Transylvania standing in front of their burned shop","his enemies"),
 ("angry German merchants writing furiously with quills at a table","merchants"),
 (f"{VLAD} reading a pamphlet about himself, outraged","his biography"),
 ("a map of Europe with dozens of little pamphlets flying across it like birds" + OBJ,"all over Europe"),
 (f"{VLAD} sighing with a facepalm","that's Vlad"),
]
P[5] = [
 (f"{MEH} sitting on a golden throne","Mehmed II"),
 ("giant bronze cannons firing at the tall walls of Constantinople with domes behind; small distant figures","1453"),
 (f"{MEH} standing proudly with one foot on a big globe","most powerful"),
 (f"{MEH} holding out his open palm, demanding","tribute"),
 ("an open wooden chest full of gold coins" + OBJ,"gold"),
 ("a long row of small empty boys' caps hanging on wooden pegs" + OBJ,"500 boys"),
 (f"{VLAD} with arms crossed, shaking his head","no"),
 ("two Ottoman envoys with very large turbans walking into a stone hall","envoys"),
 (f"two Ottoman envoys with very large turbans standing proudly with their chins up before {VLAD} on his throne","turbans on"),
 (f"{VLAD} holding a hammer and a handful of nails with a cold smile while two Ottoman envoys gulp nervously","the story"),
 (f"{VLAD} on horseback leading a line of riders across a frozen river at night","winter 1461"),
 (f"{VLAD} writing a letter at a wooden desk by candlelight","letter"),
 ("a parchment showing only the big number '23,884'" + OBJ,""),
 ("an old wooden abacus next to a parchment covered in tally marks" + OBJ,"he kept count"),
 (f"{MEH} riding at the head of a huge army","coming"),
]
P[6] = [
 ("a gigantic Ottoman army camp with hundreds of tents stretching to the horizon; small distant figures","~90,000"),
 ("a small group of Wallachian horsemen on a hill","~30,000"),
 (f"{VLAD} smirking slyly","no fair fight"),
 (f"{VLAD} riding away from burning fields","scorched earth"),
 (f"{VLAD} pouring a clay jug into a stone well","poison"),
 ("ragged coughing men walking toward a line of Ottoman tents","sick"),
 ("Wallachian riders with torches charging into an Ottoman camp at night","night attack"),
 (f"{VLAD} at night slashing his sword into an empty pillow inside a tent","missed"),
 (f"{VLAD} lifting a tent flap and finding a startled Ottoman vizier in a nightcap","wrong tent"),
 (f"{MEH} on his horse staring ahead in horror","the forest"),
 (STAKES,"Targoviste"),
 (f"{MEH} leading his army away, turning back","turns back"),
 (f"{VLAD} raising his sword triumphantly","Vlad wins"),
 (f"{VLAD} with his victory smile freezing awkwardly","sort of"),
]
P[7] = [
 ("an Ottoman tent with the silhouette of a man inside" + "; no faces","someone"),
 (f"{RADUM}, smiling","Radu"),
 (f"{RADUM} at the head of an Ottoman army next to chests of gold","little brother"),
 ("bearded Wallachian nobles in tall fur hats running from one side of a line to the other","switch sides"),
 (f"{VLAD} riding alone through snowy mountains","to Hungary"),
 (f"{MATT} pointing sternly while two guards hold {VLAD} by the arms","arrested"),
 ("a parchment letter with a big wax seal, addressed exactly 'To the Sultan'" + OBJ,"letters"),
 ("a big red rubber stamp 'FAKE?' over a sealed parchment letter" + OBJ,"forged?"),
 (f"{VLAD} sitting bored in a locked tower room, tally marks on the wall","12 years"),
 (f"{PRINT} next to a wooden board reading exactly 'COPIES SOLD: 100,000'","still selling"),
 (f"{VLAD}, a little older with grey streaks in his hair, back on his wooden throne","1476"),
 ("a wooden board with two crescent moons drawn on it" + OBJ,"2 months"),
 ("a quiet battlefield at dusk with a fallen crimson velvet cap with a feather lying on the grass; no people","near Bucharest"),
 ("an Ottoman rider carrying a closed wooden box toward the domes of Constantinople","Constantinople"),
 ("a small white monastery on an island in a lake with a big question mark above it; no people","where?"),
]
P[8] = [
 (f"{STOKER} writing at a desk by an oil lamp","1890s"),
 ("a handwritten manuscript page with 'Count Wampyr' crossed out" + OBJ,"Count Wampyr"),
 (f"{STOKER} in a library reading an old book, eyes widening","Dracula!"),
 ("an open old book with a handwritten margin note reading exactly 'DRACULA = DEVIL?'" + OBJ,"drac"),
 (f"{STOKER} cutting the word 'DRACULA' out of a page with scissors","that's all"),
 ("a small paper label reading exactly 'DRACULA'" + OBJ,"the name"),
 (f"{STOKER} sitting in a cosy London armchair, a map of Romania on the wall with a red X","never went"),
 ("a gothic castle on a cliff at night with a bat flying past the moon; no people","Count Dracula"),
 (f"{VLAD} standing stern with arms crossed","terrible things"),
 (f"{VLAD} drinking from a goblet of water and rolling his eyes","not blood"),
 (f"{VLAD} looking into a wall mirror, his reflection clearly visible in it","still not a vampire"),
 (f"{YOU} buying plastic vampire fangs at a modern souvenir stall with bat mugs, Bran Castle on a rock behind","you again"),
 (f"{VLAD} standing outside a picturesque castle on a rock, shrugging","never lived here"),
 (f"a bronze statue of {VLAD} on a stone pedestal with flowers at its base; no living people","a hero"),
 (f"{VLAD} standing proudly","Vlad III"),
 ("a cartoon bat with a red X over it" + OBJ,"not a vampire"),
 ("a gold heraldic dragon emblem with a big green tick next to it" + OBJ,"son of the Dragon"),
 (f"{PRINT} writing a horror pamphlet on one side, and a Romanian schoolteacher writing a hero book on the other side","depends who's writing"),
 (f"{YOU} pointing at a big red subscribe-style button with a little gold dragon on top","subscribe"),
 ("two wooden signs on poles: one with a golden halo and the word 'hero', one with red horns and the word 'monster'" + OBJ,"hero or monster?"),
 (f"{YOU} sitting on a stone with a wax tablet and a stylus, waiting","comments"),
]
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct people: every person has exactly two arms, two hands, two legs and five fingers per hand; no extra or floating limbs."
REF = {"VLAD DRACULA (": "vlad", "young VLAD": "boys", "little RADU": "boys", "grown-up RADU": "boys", "SULTAN MEHMED (": "mehmed",
       "GERMAN PRINTER (": "printer", "KING MATTHIAS (": "matthias", "stick-figure 'you'": "you"}
CHAR = {}
import os
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j)}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = f" Handwritten marker note with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline): '{n}'." if n else " No handwritten notes."
    if "stick-figure" in d:
        note += " Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure."
    else: note += " No stick figures."
    extra = " Only what is described: do not add extra people or objects."
    if refs(i): extra += " Reference images show the named people: draw each with exactly that face, hair and clothes, in the pose described."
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
    print(len(SHOTS))
