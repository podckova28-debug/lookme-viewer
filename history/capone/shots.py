# Al Capone in the channel's Food & Drinks style (stick figures, jokes): frame -> (part, line, prompt, note).
# "You" = stick-figure Treasury accountant (green visor, glasses, ledger) who finds the notebook; callback at the end ("that's you").
# Running gags: Capone was a bookkeeper too; the business card "second hand furniture dealer"; the empty vault.
# Rules: no gore, no blood, no bodies; guns mostly off-screen (violence implied); arrows point toward the named thing and stop short;
# no real-celebrity likeness (the 1986 TV host is a generic stick figure); clothes fit the place (prison uniform in prison).
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, sepia, cream, money green and deep red accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. United States 1899 to 1947 (and one TV studio in 1986): "
         "no modern objects outside 1986, no gore, no blood, no wounds, no dead bodies. ")
YOU = "stick-figure 'you' (as in reference image): accountant stick figure with round glasses, a green visor, white shirt with sleeve garters and a tie"
AL = ("stick-figure AL (as in reference image): chubby round-headed stick figure with a smug grin, three short scar lines on his left cheek, "
      "white fedora, cigar, light grey pinstripe double-breasted suit")
ALY = ("stick-figure young AL (as in reference image, but as a skinny teenager without scars, cigar or fedora, in a cheap brown jacket and flat cap)")
ALS = ("stick-figure young AL (as in reference image, but younger and skinnier, with the three scar lines on his left cheek, in a black bouncer's suit, no fedora, no cigar)")
ALP = ("stick-figure AL (as in reference image, but in a grey prison uniform with a number, no hat, no cigar, the three scar lines on his left cheek)")
ALO = ("stick-figure AL (as in reference image, but older, tired and confused, in a striped bathrobe and slippers, no hat, no cigar, the three scar lines on his left cheek)")
NESS = "a stick-figure young federal agent in a beige trench coat and brown fedora holding up a badge"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} sitting at a desk piled with paper files in a 1930s government office with a sign 'U.S. TREASURY'", "you"),
 (f"{YOU} looking at a newspaper with the headline 'PUBLIC ENEMY No. 1' and a cartoon of a man in a white fedora", "1930"),
 (f"{YOU} buried under an avalanche of paper files, only his visor and glasses sticking out", "harder than it sounds"),
 ("an empty bank ledger page with a big zero, a house deed with an empty name line, and a pen lying unused" + OBJ, "nothing"),
 ("a tax form with the name 'AL CAPONE' and the income line showing '$0'" + OBJ, "$0"),
 (f"{YOU} holding a candle in a dusty storeroom full of boxes, pulling an old notebook out of a box", "the notebook"),
 ("an old open notebook with handwritten columns of numbers and dollar amounts and one entry reading 'Al'" + OBJ, "Al"),
 (f"{YOU} raising the notebook triumphantly above his head", "congratulations"),
 (f"{YOU} with a pencil pointing at a big desk adding machine with a long paper tape, a jail-cell door drawn on the paper tape", "arithmetic"),
 ("three small empty picture frames on a wall: one with a soldier's helmet, one with a police badge, one with a bank vault door" + OBJ, "3 things"),
 (f"{AL} pointing proudly at the scars on his cheek while wearing a First World War helmet", "war wound?"),
 (f"{NESS} standing heroically like a movie poster", "the Untouchables?"),
 ("a huge round steel bank vault door with gold coins spilling out from behind it" + OBJ, "secret fortune?"),
 ("the soldier's helmet picture with a big red stamp 'LIE'" + OBJ, "lie"),
 ("an old Hollywood film reel and a director's clapperboard" + OBJ, "Hollywood"),
 ("the round steel vault door, closed, with a big question mark on it" + OBJ, "later"),
]
P[1] = [
 ("a busy Brooklyn street in 1899 with brick tenements, laundry lines and a horse cart, a small calendar '1899'; no people", "Brooklyn"),
 ("a crowded small apartment with nine little stick-figure children in a row by height, a mother and father behind them", "9 kids"),
 ("a small barber shop with a striped barber pole and a sewing machine in the back room" + OBJ, "barber"),
 (f"{ALY} at 14 in a classroom, a stick-figure teacher with a ruler looking furious, chalkboard behind", "14"),
 (f"{ALY} walking out of a school door with his hands in his pockets, a sign on the door 'EXPELLED'", "expelled"),
 (f"{ALY} carrying a heavy tray of bowling pins, three small job signs behind him: 'CANDY', 'BOWLING', 'FACTORY'", "odd jobs"),
 (f"{ALS} standing by the door of a noisy Coney Island bar with a striped awning", "bouncer"),
 (f"{ALS} leaning toward a stick-figure young woman at a bar table, grinning rudely, she looks offended", "big mistake"),
 (f"{ALS} holding his cheek with a shocked face, three red scratch lines on his cheek, an angry stick-figure young man in the background walking away; no blood", "3 scars"),
 ("a newspaper front page with the headline 'SCARFACE' and a cartoon of a scarred cheek" + OBJ, "Scarface"),
 (f"{AL} telling a heroic story with big gestures to two impressed stick figures, a thought bubble above him showing soldiers in trenches", "war hero?"),
 ("an army enlistment record card with the name 'A. CAPONE' and a big red stamp 'NEVER SERVED'" + OBJ, "busted"),
]
P[2] = [
 (f"{ALS} in a wedding suit next to a stick-figure bride in a white veil holding a small baby", "Mae & Sonny"),
 (f"{ALS} sitting at an office desk writing neatly in a ledger with a pencil, wearing sleeve garters", "bookkeeper"),
 ("a neat ledger page with perfectly aligned columns and a gold star sticker" + OBJ, "remember this"),
 (f"{ALS} at a desk answering an old candlestick telephone, eyebrows raised, a train ticket to Chicago on the desk", "the offer"),
 ("a newspaper with the headline 'NATION GOES DRY' and a whisky bottle crossed out" + OBJ, "Prohibition"),
 ("three stick figures in 1920s clothes secretly sipping from teacups in a back room, a bottle hidden under the table", "still drinking"),
 ("a small wooden door in a Chicago alley with a tiny sliding peephole, a sign 'PASSWORD?'; no people", "speakeasy"),
 ("a stick-figure 1920s boss with a thin moustache and a black bowler hat sitting at a desk with a map of Chicago showing little barrels and dice", "Johnny Torrio"),
 (f"{AL} in a cheaper grey suit taking notes next to beer barrels and crates", "fast learner"),
 ("the stick-figure boss with the thin moustache and black bowler hat with an arm in a sling, holding a suitcase and a ticket 'ITALY'", "retired"),
 (f"the stick-figure boss with the thin moustache and black bowler hat handing a big ring of keys to {AL}", "26"),
]
P[3] = [
 ("a small business card reading 'AL CAPONE - SECOND HAND FURNITURE DEALER'" + OBJ, "his card"),
 ("piles of cash and money bags stacked high with a tag '$100,000,000 / YEAR'" + OBJ, "$100 million"),
 (f"{AL} handing money envelopes to a stick-figure policeman, a stick-figure judge and a stick-figure mayor in a top hat standing in a line", "bought"),
 (f"{AL} admiring his diamond ring in a tall mirror", "style"),
 (f"{AL} handing a hundred dollar bill to an astonished stick-figure waiter", "$100 tip"),
 (f"{AL} sitting at a desk surrounded by stick-figure reporters with notepads and flash cameras", "businessman"),
 (f"{AL} spreading his arms wide with a big grin, a speech bubble showing a beer mug", "giving the public what it wants"),
 ("four stick figures in 1920s clothes cheering at a passing shiny black 1920s car, each with exactly two thin stick arms raised (one waves a hat in one hand), feet on the ground, well spaced, not overlapping", "fans"),
 ("a long queue of stick figures in 1930s coats outside a soup kitchen with a sign 'FREE SOUP, COFFEE AND DOUGHNUTS'", "soup kitchen"),
 ("a dark Chicago street at night with a newspaper on the pavement headlined 'ANOTHER GANG KILLING'; no people", "the dark side"),
]
P[4] = [
 ("a red Valentine's heart card lying in the snow with the date 'FEB 14, 1929'" + OBJ, "Valentine's Day"),
 ("the outside of a plain brick garage on a snowy Chicago street with a sign 'S-M-C CARTAGE CO.'; no people", "the garage"),
 ("a black 1920s car pulling up in the snow outside the brick garage, two stick figures in police uniforms with caps getting out, seen from behind", "fake police"),
 ("", ""),
 ("the closed garage door in the snow with a big black comic sound word 'RAT-A-TAT' above it; no people", "massacre"),
 ("newspapers with huge headlines 'MASSACRE!' and '7 SLAIN' flying out of a printing press" + OBJ, "shock"),
 ("the newspaper headline 'WHO DID IT?' with a cartoon of a white fedora and a question mark" + OBJ, "Capone?"),
 (f"{AL} in Florida relaxing on a beach chair under a palm tree in a striped swimsuit and the white fedora, holding a cocktail", "alibi"),
 ("a court file folder with a big stamp 'NO CONVICTION'" + OBJ, "nobody"),
 ("a 1929 White House desk with a telephone and a note reading 'GET CAPONE'" + OBJ, "the President"),
]
P[5] = [
 ("the three small picture frames on the wall: the soldier's helmet crossed out with a red X, the police badge in the middle under a bright spotlight with a big red question mark next to it, and the vault door"+OBJ, "myth #2"),
 (f"a simple outline map of the USA with two red arrows from Washington to Chicago, one labelled 'AGENTS' and one labelled 'ACCOUNTANTS'; only the labels CHICAGO and WASHINGTON, no title, no dates, no other text, nothing else" + OBJ, "2 teams"),
 (f"{NESS} with four stick-figure agents in trench coats standing in a row with arms crossed", "the Untouchables"),
 (f"{NESS} (a small badge pinned on his coat) swinging an axe with both hands at a big beer barrel that bursts with foam, a stick-figure photographer with a flash camera", "headlines"),
 (f"{AL} laughing in his office, feet on the desk", "still free"),
 (f"{YOU} and two other accountant stick figures with visors sitting at desks with adding machines", "you"),
 ("a Supreme Court document with the words 'ILLEGAL INCOME IS STILL INCOME' and a gavel" + OBJ, "1927"),
 ("two tax forms side by side: one labelled 'MURDER' crossed out, one labelled 'TAX FORM' circled in red" + OBJ, "the real question"),
 ("a blank, unsigned tax form with cobwebs on it" + OBJ, "he did not"),
 ("an old bank safe-deposit drawer labelled 'EVIDENCE' holding the red notebook, open on a page where the name 'Al' is circled in red"+OBJ, "the notebook"),
]
P[6] = [
 ("the outside of a 1931 federal courthouse with stone columns and a small crowd of five stick-figure reporters in hats holding notepads; small calendar 'OCTOBER 1931'", "the trial"),
 (f"{AL} whispering with two stick-figure lawyers in suits, one holding a fat envelope of money", "the plan"),
 ("a stick-figure judge in a plain black robe (no wig, short hair) at his desk at night with a sly smile, his two hands each holding one of two jury list folders labelled 'LIST A' and 'LIST B' as if swapping them", "jury swap"),
 ("a courtroom chalkboard listing 'HORSES $', 'SILK SHIRTS $', 'DIAMONDS $' and 'TAX PAID: $0'" + OBJ, "income"),
 (f"{AL} in the dock with a shocked face, a stick-figure judge banging a gavel, a sign 'GUILTY - 11 YEARS'", "guilty"),
 (f"{YOU} proudly holding the notebook and a desk calculator side by side", "notebook + calculator"),
 (f"{ALP} relaxing in a comfortable prison cell with a rug, a radio and a stack of cigars", "Atlanta"),
 ("Alcatraz island with its prison buildings and lighthouse in San Francisco Bay, choppy water; no people", "Alcatraz"),
 (f"{ALP} mopping a prison floor, then sitting on a bunk playing a banjo", "banjo"),
 (f"{ALP} sitting on his bunk looking worried, holding his head", "sick"),
]
P[7] = [
 ("an old doctor's medical chart with the word 'SYPHILIS' circled and 'UNTREATED'" + OBJ, "untreated"),
 ("a cartoon diagram of a head with little tangled scribbles inside the brain area" + OBJ, "his brain"),
 (f"{ALP} talking to an empty chair in his cell, the chair has a dotted outline of a person", "confused"),
 (f"{ALO} walking out of a prison gate holding a small suitcase", "1939"),
 ("a big white Mediterranean-style mansion with palm trees on an island in Florida; no people", "Florida"),
 (f"{ALO} sitting on a wooden dock with a fishing rod, chatting to the empty air beside him", "fishing"),
 ("a white lily and a simple candle next to a small calendar '25 JANUARY 1947'" + OBJ, "48"),
 ("an empty wallet and a few coins on a table" + OBJ, "almost nothing"),
 ("piles of money with a huge question mark over them" + OBJ, "where?"),
]
P[8] = [
 ("an old Chicago hotel building in 1986 with a TV van with a satellite dish parked outside; no people", "1986"),
 ("a TV studio set in a dark basement: bright lights, cameras pointed at a concrete wall with a sign 'CAPONE'S VAULT'; no people", "the vault"),
 ("a 1980s living room TV showing a concrete wall and the words 'LIVE', with a counter '30,000,000 VIEWERS'" + OBJ, "30 million"),
 (f"{YOU} next to two other stick figures in suits holding briefcases labelled 'IRS', waiting by the wall", "tax agents"),
 ("a stick-figure medical examiner in a white coat holding a clipboard, standing nervously by the concrete wall", "just in case"),
 ("a generic stick-figure 1980s TV host with short neat flat-top hair, round glasses, no moustache and a microphone in front of a concrete wall with a drill, sparks and dust; not resembling any real person", "2 hours"),
 ("a hole in a concrete wall revealing a dusty empty room with dirt and two empty glass bottles" + OBJ, "dirt & bottles"),
 ("the steel vault door picture with a big red stamp 'EMPTY'" + OBJ, "myth #3"),
 ("the generic stick-figure 1980s TV host with short flat-top hair, round glasses and no moustache shrugging awkwardly and walking off stage, a 'LIVE' sign behind him", "failure"),
 ("the three small picture frames on the wall: soldier's helmet, police badge and vault door, each crossed out with a red X" + OBJ, "3 things"),
 ("", ""),
 ("an old brass balance scale: on the heavy, lowered side one small yellow pencil, on the raised light side a 1920s tommy gun, a fedora and a pile of cash"+OBJ, "a bookkeeper"),
 (f"{YOU} leaning back in his office chair with his feet up on a tall stack of ledgers, a pencil in his mouth like a cigar, grinning", "that's you"),
]

REUSE = {53: 52, 99: 98}
REUSE.update({4: 5, 8: 6, 14: 10, 16: 13, 26: 25, 31: 30, 34: 35, 37: 36, 46: 45, 56: 55, 81: 80, 87: 88, 96: 95})   # cost rule: ~85 frames
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
SHOTS = [(p, l, "" if i in REUSE else d, "" if i in REUSE else n) for i, (p, l, d, n) in enumerate(SHOTS, 1)]
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure 'you'": "you", "stick-figure AL (": "al", "stick-figure young AL (": "al"}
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
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face and look, and the clothes unless the text says otherwise."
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
