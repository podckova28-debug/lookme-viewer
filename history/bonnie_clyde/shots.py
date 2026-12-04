# frame -> (part, line index, prompt, note). One shot per script line (ketchup/Napoleon/Cleopatra/Dracula formula).
# Running gags: stick-figure gas-station attendant "you" (robbed for $28); the cigar photo; small takings.
# Rules learned: every note's arrow must point at the thing the note names (numbers -> the counted thing);
# no gore: shootings implied only (muzzle-free, no bodies, no blood); plain white background.
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, dusty sepia, faded red and denim-blue accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. Early 1930s Texas and the American South: no modern objects, "
         "no smartphones, no plastic, no flags, no gore, no blood, no dead bodies. ")
BON = ("BONNIE PARKER (as in reference image): very petite young woman, strawberry-blonde short wavy bob, dark beret worn at an angle, "
       "fitted knee-length dark red dress with a belt, short grey cardigan")
CLY = ("CLYDE BARROW (as in reference image): short skinny young man, dark slicked-back hair, narrow face, cocky grin, grey fedora, "
       "dark pinstriped three-piece suit slightly too big for him")
CLYP = ("CLYDE BARROW (as in reference image, same face and hair only; ignore the clothes in the reference): short skinny young man, dark slicked-back hair, "
        "narrow face, in a plain loose white cotton prison uniform (white shirt and white trousers), no jacket, no tie, no hat")
IN = (" with CLYDE BARROW (as in reference image) at the steering wheel and BONNIE PARKER (as in reference image) in the front passenger seat, "
      "both clearly visible inside through the windscreen")
FORD = "a black 1932 Ford V8 sedan (as in reference image)"
HAM = "FRANK HAMER (as in reference image): big broad retired Texas Ranger, stern weathered face, wide light Stetson hat, long brown coat, badge"
REP = "the NEWSPAPER REPORTER (as in reference image): skinny excited man with round glasses, fedora with a PRESS card, braces, notepad"
YOU = "stick-figure 'you' (as in reference image) as a 1930s gas-station attendant with a small white peaked cap, a blue-and-white striped shirt and a bow tie"
BUCK = "BUCK BARROW, Clyde's older brother: a lanky man with a long face, flat cap, rolled-up shirt sleeves"
BLAN = "BLANCHE, Buck's young wife: a slim young woman with dark bobbed hair, a light dress and riding jodhpurs"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} standing proudly next to an old red 1930s gas pump at a small roadside station","you"),
 ("a dusty little roadside gas station with an old pump and a handwritten sign; empty dusty road, no people","1932"),
 (f"{FORD} pulling up to an old red gas pump in a cloud of dust"+IN,"a black Ford"),
 (f"{CLY} grinning and pointing a revolver at {YOU}, who raises both hands in shock","hands up"),
 (f"{CLY} scooping a few bills and coins out of an old cash register","the till"),
 ("a few crumpled dollar bills and coins on a wooden counter" + OBJ,"$28"),
 (f"{FORD} speeding away down a dusty road, a tiny blonde woman in a beret visible in the passenger window","gone"),
 (f"{YOU} standing alone with his empty pockets turned out, a little dust cloud drifting past","congratulations"),
 (f"{BON} and {CLY} posing together with smug smiles","Bonnie & Clyde"),
 (f"{YOU} scratching his cap with three thought bubbles above him",""),
 ("a glamorous 1930s Hollywood-style movie poster of a gangster couple with sparkles around it" + OBJ,"glamorous?"),
 ("a big bank building with columns and a vault door, a small question mark above it" + OBJ,"banks?"),
 ("a green Robin Hood hat with a feather and a bow and arrow" + OBJ,"Robin Hood?"),
 ("an old 1930s box camera next to a black-and-white photo of a woman with a cigar" + OBJ,"a photo"),
 ("a big bank building with a big red X over it" + OBJ,"mostly no"),
 ("a green Robin Hood hat with a big red question mark over it" + OBJ,""),
 (f"{YOU} holding up his empty wallet with a sad face","$28"),
]
P[1] = [
 ("an old map of Texas with a dotted path leading back in time" + OBJ,"the beginning"),
 ("a small poor wooden farmhouse with dry cracked fields around it, 1909; no people","1909"),
 ("a dried-up cornfield under a hot sun, cracked earth; no people","crops fail"),
 ("a family's old wooden wagon parked at a dusty campground, laundry on a line, a tent, a little cooking fire; no people","Dallas"),
 ("a hand-painted wooden sign on a post reading exactly 'DEVIL'S BACK PORCH'" + OBJ,""),
 ("CLYDE as a skinny teenage boy of 16 (same face as the reference image, younger, no hat, cap instead), smiling, holding a guitar","loves music"),
 ("CLYDE as a skinny teenage boy of 16 (same face as the reference image, younger), dreamily playing a shiny saxophone","saxophone"),
 ("CLYDE as a skinny teenage boy of 16 (same face as the reference image, younger) tiptoeing away with a sly grin, carrying a sack","stealing"),
 ("a 1920s rental car parked with a small paper tag reading exactly 'RENTED'" + OBJ,"forgot to return"),
 ("two fat turkeys in a wooden crate looking surprised" + OBJ,"turkeys"),
 ("a row of parked 1920s cars on a street, one of them missing, an empty space with tyre marks; no people","then cars"),
]
P[2] = [
 ("a small Texas town main street with a few wooden shops, 1910; no people","1910"),
 (f"{BON} standing next to a tall measuring stick that shows she is very short, smiling","~1.50 m"),
 (f"{BON} as a schoolgirl of 14 (same face, younger, school dress), writing a poem in a notebook, dreaming of stars","poems"),
 (f"{BON} at 15 (same face, younger) in a simple wedding dress holding hands with a young man in a cheap suit","Roy"),
 (f"{BON} at 15 (same face, younger) proudly showing a small heart tattoo with two names on her thigh, just above the knee","tattoo"),
 ("an empty jail cell with a young man's cheap jacket on the bunk; no people","gone"),
 ("a marriage certificate with a small red stamp reading exactly 'STILL MARRIED'" + OBJ,""),
 (f"{BON} as a waitress in a 1930s Dallas café, holding a coffee pot, a notebook of poems in her apron pocket","waitress"),
 (f"{BON} and {CLY} meeting for the first time in a small kitchen, both smiling shyly","Jan 1930"),
 (f"{BON} and {CLY} gazing at each other with little hearts floating between them","love"),
 (f"{CLY} being led away by two 1930s policemen in caps","arrested"),
]
P[3] = [
 (f"{CLYP}, behind the bars of an old jail cell, gripping the bars","Waco"),
 (f"{BON} visiting a jail with an innocent smile, a small pistol peeking out of her coat pocket","smuggled"),
 (f"{CLYP}, climbing out of a barred jail window at night","escape"),
 (f"{CLY} caught again, two policemen holding him by the arms","a week later"),
 ("a bleak prison farm with cotton fields, a wooden watchtower and a barbed wire fence under a harsh sun; no people close up","Eastham"),
 ("a stern prison guard on horseback with a shotgun watching rows of prisoners in white uniforms working in a field, all small and distant","brutal"),
 (f"{CLYP}, scared and angry, backed against a wall","attacked"),
 (f"{CLYP}, exhausted, hoeing a cotton field under a burning sun","the fields"),
 ("a woodcutter's axe stuck in a stump next to a single worn prison boot" + OBJ,"two toes"),
 ("a parole paper with a big stamp reading exactly 'PAROLED'" + OBJ,"parole"),
 (f"{CLYP}, limping out of a prison gate on two wooden crutches, one crutch under each arm","crutches"),
 (f"{CLY} looking back at the prison with a hard, determined face","never again"),
]
P[4] = [
 (f"{CLY} leaning on {FORD}, smirking","1932"),
 (f"{BON} standing next to {FORD}, a closed four-door sedan, one hand on the open front passenger door, laughing, about to get in; the car body, doors and wheels are drawn correctly","Bonnie"),
 (f"{BUCK} and {BLAN} standing next to each other, smiling","Buck & Blanche"),
 ("a big target board with a dart in it" + OBJ,"their target"),
 ("a big bank building with columns and a big red X over it" + OBJ,"not banks"),
 ("a tiny 1930s grocery store with a hand-painted sign reading exactly 'GROCERY'" + OBJ,"grocery stores"),
 ("a dusty roadside gas station with an old red pump; no people","gas stations"),
 ("a tired old shopkeeper in an apron behind a nearly empty counter, counting a few coins","almost as poor"),
 ("a few coins on a wooden counter" + OBJ,"a few dollars"),
 ("a small country bank vault door ajar with only a thin bundle of bills inside" + OBJ,"a few hundred"),
 ("a 1930s police car with a siren light stopped on a dark country road at night, seen from far away; no people visible","every stop"),
 ("a row of nine police caps and badges laid out on a table, a single lily beside them" + OBJ,"9 officers"),
 ("a green Robin Hood hat with a big red X over it" + OBJ,"not Robin Hood"),
]
P[5] = [
 (f"{REP} leaning forward with a big question mark above his head","stars?"),
 ("a small brick apartment over a garage in Joplin, Missouri, at dusk; no people","Joplin 1933"),
 (f"{FORD} speeding away from a garage apartment, dust flying, seen from behind, the backs of two heads (a man in a grey fedora driving and a woman in a dark beret beside him) visible through the rear window","escape"),
 ("an abandoned messy apartment room: an open suitcase, clothes, papers on the floor" + OBJ,"left behind"),
 ("an open suitcase spilling clothes, a few handwritten poem pages and an old revolver" + OBJ,"poems"),
 ("an old 1930s box camera on a table with a big spotlight on it" + OBJ,"a camera"),
 ("a 1930s darkroom with photographs hanging on a string to dry and a red lamp" + OBJ,"the film"),
 (f"a black-and-white photograph of {BON} posing playfully with one foot on the bumper of a car, holding a pistol","photo 1"),
 (f"a black-and-white photograph of {CLY} posing proudly, holding a shotgun pointed down at the ground","photo 2"),
 (f"a black-and-white photograph of {BON} posing with a big cigar in her mouth and one foot on a car bumper","the cigar"),
 (f"{REP} shouting happily and waving a fresh newspaper","front page"),
 ("a stack of 1930s newspapers with the headline reading exactly 'CIGAR SMOKING GUN GIRL'" + OBJ,"famous"),
 (f"{BON} looking at the newspaper headline in disbelief","one problem"),
 (f"{BON} holding a thin cigarette and pushing away a big cigar with disgust","cigarettes only"),
 (f"{CLY} laughing and holding a camera, {BON} rolling her eyes","a joke"),
 (f"{BON} angrily tearing a newspaper in half","furious"),
]
P[6] = [
 (f"{FORD}, a closed four-door sedan with a roof, parked, its front door windows rolled down; inside, CLYDE BARROW (as in reference image) at the steering wheel and BONNIE PARKER (as in reference image) in the front passenger seat, both looking tired and dusty, eating cold beans from cans","not glamorous"),
 (f"{BON} and {CLY} eating cold beans from tin cans by the roadside","cold cans"),
 (f"{FORD} racing along a long dusty road across flat Texas plains"+IN,"hundreds of km"),
 ("a handwritten letter on paper beginning exactly 'Dear Mr. Ford'" + OBJ,"the letter"),
 ("the same letter with a big red question mark over it" + OBJ,"real?"),
 ("a broken wooden bridge over a dry riverbed with a small detour sign at night; no people","June 1933"),
 (f"{FORD} tilted nose-down in a sandy riverbed after a crash, a little smoke, seen from a distance; no people visible","crash"),
 (f"{BON} sitting with a bandaged leg, in pain, {CLY} kneeling beside her worried","burned"),
 (f"{BON} walking with a limp, leaning on a walking stick","limp"),
 (f"{BLAN} being led away by two policemen, looking back sadly","Blanche"),
 (f"{CLY} driving {FORD} at night toward a prison farm with a wooden watchtower in the distance","Eastham raid"),
 ("a map of Texas with a big red sheriff's badge stamped on it" + OBJ,"Texas"),
]
P[7] = [
 (f"{HAM} standing tall with his thumbs in his belt","Frank Hamer"),
 (f"{HAM} with a few small bandage plasters on his face and arm, unbothered","tough"),
 (f"{HAM} studying a big map of the southern United States with pins and red string","3 months"),
 (f"{HAM} pointing at one pin on the map with a sly look","weak spot"),
 ("a family photo of a young man in a cap and his older father in overalls, in a simple frame" + OBJ,"Methvin"),
 (f"{HAM} shaking hands with an old farmer in overalls and a straw hat","the deal"),
 ("a document with a big stamp reading exactly 'PARDON'" + OBJ,"pardon"),
 (f"{BON} writing a poem in a notebook by lamplight, serious and sad","a poem"),
 ("an open notebook with a handwritten poem and a small drawn heart" + OBJ,"together"),
 (f"{BON} handing a folded paper to her mother, an older woman in an apron","her mother"),
]
P[8] = [
 ("a quiet country road through pine trees in early morning mist, Louisiana; no people","23 May 1934"),
 ("an old farm truck parked on the side of a country road with a jacked-up wheel; no people","flat tyre"),
 (f"{FORD} slowing down on a country road next to a parked old truck"+IN,"slowing"),
 ("dense green bushes by a country road with the brims of several hats barely visible in them; no faces","ambush"),
 ("a tall roadside pine tree with many small bullet holes in its bark, a few spent shell casings on the ground" + OBJ,"~130 shots"),
 (f"a small framed portrait of {BON} with a black ribbon across the corner" + OBJ.replace("no people, no faces, no hands","no other people"),"23"),
 (f"a small framed portrait of {CLY} with a black ribbon across the corner" + OBJ.replace("no people, no faces, no hands","no other people"),"25"),
 ("a long line of 1930s townspeople in hats queuing along a small-town street; small figures","crowds"),
 ("a small pair of scissors and a lock of hair on a souvenir card" + OBJ,"souvenirs"),
 ("two separate small gravestones far apart in a cemetery; no people","apart"),
 ("a glamorous 1960s Hollywood movie poster of a beautiful gangster couple in stylish clothes, sparkles around it, no text" + OBJ.replace("no people, no faces, no hands","no real people"),"1967"),
 (f"a 1960s glamorous movie star version of {BON} posing elegantly with a beret, a cigar in her fingers","glamour"),
 (f"{BON} and {CLY} standing side by side, looking at the viewer","really?"),
 ("an empty wallet with moths flying out" + OBJ,"not rich"),
 ("a green Robin Hood hat with a big red X over it" + OBJ,"not Robin Hoods"),
 ("a small country bank vault with only a few coins inside" + OBJ,"bad bank robbers"),
 (f"{BON} and {CLY} as two broke kids sitting on the running board of {FORD} on a dusty road at sunset","two broke kids"),
 (f"{YOU} looking at an old black 1930s car full of holes in a glass display case in a modern casino with slot machines","you again"),
 (f"{YOU} pointing at a big red subscribe-style button with a small fedora on top","subscribe"),
 ("two wooden signs on poles: one with a golden star and the word 'legends', one with handcuffs and the word 'criminals'" + OBJ,"legends or criminals?"),
 (f"{YOU} sitting on an old gas pump island with a notepad and a pencil, waiting","comments"),
]
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct people: every person has exactly two arms, two hands, two legs and five fingers per hand; no extra or floating limbs."
REF = {"BONNIE PARKER (": "bonnie", "CLYDE BARROW (": "clyde", "CLYDE as": "clyde", "1932 Ford V8 sedan (": "ford", "FRANK HAMER (": "hamer",
       "NEWSPAPER REPORTER (": "reporter", "stick-figure 'you'": "you"}
CHAR = {}
import os
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/jobs.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j)}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = (f" Handwritten marker note '{n}' with ONE simple clean arrow (one smooth stroke, one arrowhead, no underline) placed loosely beside "
            f"the thing the note refers to: the arrow points toward it and stops short with a clear gap, never touching or overlapping it." if n else " No handwritten notes.")
    if "stick-figure" in d:
        note += " Stick figure = simple white round-headed stick figure with dot eyes, exactly two arms and two legs; it is the only stick figure."
    else: note += " No stick figures."
    extra = " Only what is described: do not add extra people or objects."
    if refs(i): extra += (" Reference images show the named people: use only their face and hair; he wears the white prison uniform described, not the suit from the reference."
                          if "ignore the clothes" in d else " Reference images show the named people and the car: draw each with exactly that face, hair, clothes and shape.")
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
