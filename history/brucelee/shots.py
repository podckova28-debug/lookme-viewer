# Bruce Lee in the Jobs / Cleopatra stick-figure applique format (gpt_image_2_6): frame -> (part, line, prompt, note|arrow target). One shot per line.
# Hook: "fastest man alive, never lost, born a hero - that's the legend"; 'you' = a young Hong Kong stuntman, 1972, whose job is to get kicked (line 8); callback at the end (the bruise nobody believes).
# Running gags: the cha-cha; the one-inch punch; getting kicked "again and again"; the notebooks. His death is told briefly and gently: no body, no jokes.
#
# STORY BIBLE (user 16.12: minimum rework; same look and logic as Jobs)
#  Bruce Lee 1970s: lean and muscular, neat short black hair with a side fringe, calm confident face, black short-sleeved kung fu shirt with white frog buttons, black trousers, black cloth kung fu slippers.
#  Bruce kid (~10): short black hair, white shirt, dark shorts. Teen (16-18): slicked-back black hair, white short-sleeved shirt, dark trousers.
#  Bruce 1960s USA: short black hair, white shirt, thin dark tie or grey cardigan. Kato: black chauffeur uniform and cap, small black eye mask.
#  Linda: 1960s, short wavy blonde hair, simple blue dress. Yip Man: older, thin, short grey hair, long grey Chinese robe.
#  'You': young Hong Kong stuntman, 1972: messy black hair, plain white vest, black trousers, a white plaster on his forehead.
#  Recurring objects word for word: SLIPPERS, NUNCHAKU (only in 1970s scenes), WOODEN DUMMY, CAR (Kato's car: a long black 1960s car with no badges).
#  Period 1940-1973, San Francisco / Hong Kong / Seattle / Oakland / Los Angeles: no phones in pockets, no computers, no logos or brand names, no film titles written on anything,
#  no blood. Real living people (fighters, actors) are drawn only as generic stick figures, never as portraits.
#  Dates from the script: born 27 Nov 1940; cha-cha 1958; sent to the USA at 18 with about $100; married 1964; Long Beach 1964; TV 1966; The Big Boss 1971; died 20 July 1973 aged 32.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm beige, black, white, a little red and gold accent, "
         "playful humorous cartoon tone; cut out on white. Detailed clothes with folds and fabric textures. "
         "1940 to 1973, Hong Kong and the USA: clothes and objects of the year of the scene; no logos, no brand names, no film titles; no gore, no blood, no dead bodies. "
         "Even night or indoor scenes keep the background pure white paper. Only if the description mentions a card, sign or label with words, write exactly those words; otherwise no writing. "
         "Draw ONLY the people named in the description: no extra people or onlookers unless described. Keep the setting simple and uncluttered: a few props of the period, the main action clearly readable. "
         "Every person, including people on screens, posters and photos, is a stick figure, never a realistic portrait. Any writing is minimal and spelled exactly as given. ")
BRUCE = ("stick-figure BRUCE LEE (as in reference image): lean and muscular, neat short black hair with a side fringe, calm confident face, "
         "a black short-sleeved kung fu shirt with white frog buttons, black trousers, black cloth kung fu slippers")
BRUCE60 = ("stick-figure young BRUCE LEE (as in reference image, but in the 1960s: short black hair, a white shirt and a thin dark tie)")
TEEN = ("stick-figure teenage BRUCE LEE (as in reference image, but 17: slicked-back black hair, a white short-sleeved shirt, dark trousers)")
KID = ("stick-figure little BRUCE LEE (as in reference image, but a skinny 10-year-old boy: short black hair, white shirt, dark shorts)")
KATO = ("stick-figure BRUCE LEE as KATO (as in reference image, but in a black chauffeur uniform and cap and a small black eye mask)")
YOU = ("stick-figure 'you' (as in reference image): young Hong Kong stuntman with messy black hair, a plain white vest, black trousers, a white plaster on his forehead")
LINDA = "a stick-figure young woman with short wavy blonde hair in a simple 1960s blue dress"
YIPMAN = "a stick-figure thin older kung fu master with short grey hair and a long grey Chinese robe"
DAD = "a stick-figure Chinese opera singer father with neat black hair in a dark 1940s suit"
MUM = "a stick-figure mother with short dark hair in a 1940s floral qipao dress"
SLIPPERS = "a pair of black cloth kung fu slippers"
DUMMY = "a wooden kung fu training dummy with three wooden arms"
CAR = "a long shiny black 1960s car with no badges"
OBJ = "; still life, objects only: no people, no faces, no hands"
H = (" All hands are small SOLID plain WHITE round balls with a thin dark outline, no fingers, no thumbs, no lines inside the ball; every arm is ONE thin black ink line along its WHOLE length "
     "(never a fat white or skin-coloured tube, even below a sleeve) from its own shoulder or sleeve to ONE hand; no extra ball at the cuff, no arm coming out of the chest; "
     "two hands never merge into one ball and are never joined by a bar; every ball hand sits at the end of a visible arm.")
P = {}
P[0] = [
 (f"{BRUCE} in a fast kung fu pose with motion lines, one leg raised in a high side kick." + H, 'the legend|Bruce Lee'),
 (f"{BRUCE} standing on a small winners' podium with hands on hips, a tiny gold cup beside him." + H, 'never lost?|Bruce Lee'),
 (f"{BRUCE} standing heroically on a rock with hands on hips, a big golden sunrise behind him." + H, 'born a hero|Bruce Lee'),
 (f"{BRUCE} shrugging with a small smile, hands open at his sides, two big question marks floating above him." + H, "that's the legend|the question marks"),
 (f"{DAD} in an opera costume with a painted face holding a swaddled baby, a red paper lantern and a small Chinatown street with a Chinese gate behind." + H, 'San Francisco|the baby'),
 ("three small picture frames in a row: an old film camera, a pair of shiny dancing shoes, a small suitcase with a ship ticket" + OBJ, 'by eighteen|the picture frames'),
 (f"{BRUCE} frowning and scratching his head with one ball hand, a crossed-out lightning bolt beside him." + H, 'the fight|Bruce Lee'),
 (f"{YOU} waving at the viewer with a nervous grin." + H, 'you|the stuntman'),
 (f"{YOU} standing on a 1970s Hong Kong film set beside a big old film camera on a tripod and a director's chair, hands on hips." + H, '1972|the stuntman'),
 (f"{BRUCE} doing a high side kick toward {YOU}, who leans back with big eyes; a soft cushion mat on the floor." + H, 'your job|the stuntman'),
 (f"{YOU} lying flat on a soft cushion mat with little stars circling his head, weakly waving one ball hand." + H, 'again|the stuntman'),
 (f"{TEEN} doing a cha-cha dance step in polished dancing shoes, one arm raised, a small gold dance trophy on a stand beside him." + H, 'how?|Bruce'),
]
P[1] = [
 ("an old 1940s calendar page showing NOVEMBER 1940 pinned to a wall, a red paper lantern beside it" + OBJ, 'the beginning|the calendar'),
 (f"a 1940s San Francisco Chinatown street with a hospital entrance, red paper lanterns and a cable car, a tiny swaddled baby in a basket by the door" + OBJ.replace("no faces, ", ""), '1940|the baby'),
 (f"{DAD} singing on a small theatre stage in a bright Cantonese opera costume, a painted backdrop behind him." + H, 'opera star|the father'),
 ("a baby blanket with a small embroidered name tag reading 'Lee Jun-fan' in a cradle" + OBJ.replace("no faces, ", ""), 'his name|the name tag'),
 ("a stick-figure 1940s American nurse in a white uniform and cap holding a clipboard, pointing at a name card reading 'BRUCE'." + H, 'Bruce|the name card'),
 (f"{MUM} and {DAD} carrying a baby up the gangway of a large ocean steamship." + H, 'Hong Kong|the ship'),
 ("a tiny stick-figure baby sitting in front of an old 1940s film camera on a tripod, a small clapperboard on the floor." + H, 'working|the baby'),
 ("an old black-and-white film strip with a tiny stick-figure baby in each frame" + OBJ.replace("no faces, ", ""), 'first film|the film strip'),
 (f"{KID} grinning in front of a small 1950s cinema poster board showing a stick-figure boy." + H, 'child star|the boy'),
 (f"{KID} on a film set acting tough with fists raised, a film camera on a tripod pointed at him." + H, 'on screen|the boy'),
 (f"{KID} in a narrow Hong Kong alley with fists raised, a dusty shirt with a small tear (no wounds, no red marks), two other boys running away." + H, 'off screen|the boy'),
 (f"{KID} squinting hard at a sign he cannot read, hands on hips." + H, 'short sighted|the boy'),
 (f"{MUM} sitting at a kitchen table with her head in one ball hand, the other hand holding a pile of torn school shirts." + H, 'tired|the mother'),
]
P[2] = [
 (f"{TEEN} sitting on a kerb with a black eye and a sore face, his arms resting on his knees." + H, 'lost|Bruce'),
 (f"{TEEN} walking up a narrow Hong Kong staircase with a small hand-painted sign reading 'KUNG FU'." + H, 'a teacher|the sign'),
 (f"{YIPMAN} standing beside {DUMMY}, one ball hand on the dummy's arm." + H, 'Yip Man|the master'),
 (f"{TEEN} practising on {DUMMY}, sweat drops flying, a small window showing the moon." + H, 'every day|Bruce'),
 (f"{TEEN} practising dance steps alone in a small room with a gramophone record player." + H, 'dancing|the gramophone'),
 (f"{TEEN} in a white jacket dancing the cha-cha with a stick-figure girl in a 1950s polka-dot dress, a small gold trophy on a table beside them." + H, '1958|the trophy'),
 (f"{TEEN} holding a small gold dance trophy proudly above his head with both arms." + H, 'the cha-cha|the trophy'),
 (f"{TEEN} in a back alley facing two scowling stick-figure teenage boys, fists raised." + H, 'more fights|Bruce'),
 ("a stick-figure 1950s Hong Kong police officer in a khaki uniform and cap knocking on a wooden apartment door." + H, 'police|the officer'),
 ("two scowling stick-figure men in dark suits and sunglasses leaning on a wall in a dim alley, arms crossed with hands tucked away." , 'dangerous friends|the men'),
 (f"{DAD} at home with a serious face, pointing at a world map on the wall." + H, 'a decision|the father'),
 (f"{TEEN} with a small suitcase on a ship deck, waving goodbye to the Hong Kong harbour." + H, 'America|Bruce'),
 (f"{TEEN} holding up one single dollar bill and looking at it, a small suitcase at his feet." + H, '$100|the dollar'),
]
P[3] = [
 (f"{BRUCE60} with a small suitcase looking up at the Golden Gate Bridge in fog." + H, 'San Francisco|the bridge'),
 (f"{BRUCE60} with his sleeves rolled up washing a big stack of plates in a small restaurant kitchen." + H, 'dishes|the plates'),
 (f"{BRUCE60} at a desk in a university library with a stack of philosophy books and a lamp, at night." + H, 'philosophy|the books'),
 (f"{BRUCE60} teaching kung fu to three stick-figure students in a car park between parked 1960s cars." + H, 'the parking lot|Bruce'),
 (f"a mixed group of five stick-figure students of all kinds in 1960s clothes lined up in a car park, Bruce in front of them." + H, 'anyone|the students'),
 (f"{BRUCE60} and {LINDA} smiling at each other in a car park, a kung fu class behind them." + H, 'Linda|Linda'),
 (f"{BRUCE60} in a dark suit and {LINDA} in a short white 1960s wedding dress coming out of a small chapel." + H, '1964|the couple'),
 (f"{BRUCE60} in a white kung fu outfit on a karate tournament stage, a big banner reading 'LONG BEACH'." + H, 'the demo|Bruce'),
 (f"{BRUCE60} in a white kung fu outfit doing a push-up on two fingers of one hand, the other arm behind his back." , 'two fingers|Bruce'),
 (f"{BRUCE60} in a white kung fu outfit doing a one-inch punch that sends a big stick-figure man flying back into a chair, a small ruler showing '1 inch'." + H, '1 inch|the ruler'),
 ("a crowd of stick-figure spectators on tournament benches with open mouths, completely silent." + H, 'silence|the crowd'),
 ("a stick-figure 1960s Hollywood hair stylist with a neat quiff and a smart suit watching from the front row, his chin on one ball hand." + H, 'watching|the stylist'),
 ("the same stick-figure hair stylist talking on a 1960s rotary telephone in a phone box, grinning." + H, 'the call|the telephone'),
]
P[4] = [
 (f"{BRUCE60} in a white kung fu outfit standing in an empty training hall, fists ready." + H, 'the fight|Bruce'),
 ("three stick-figure older kung fu teachers in long robes frowning in a row, arms crossed with hands tucked away.", 'not happy|the teachers'),
 ("a stick-figure challenger in a white kung fu outfit walking into a small training hall, a scroll in one ball hand." + H, 'the challenger|the challenger'),
 (f"{BRUCE60} in a white kung fu outfit with one fist raised, the challenger sitting on the floor." + H, 'won|Bruce'),
 (f"{BRUCE60} in a white kung fu outfit, out of breath and angry, a big wall clock behind him showing three minutes passed." + H, '3 minutes|the clock'),
 (f"{BRUCE60} kicking an old wall clock off the wall, annoyed." + H, 'too long|the clock'),
 ("an old dusty kung fu manual with a big snail sitting on it" + OBJ, 'too slow|the snail'),
 (f"{BRUCE60} at a desk writing in a notebook, crumpled pages around him, an idea spark above his head." + H, 'his own|Bruce'),
 (f"{BRUCE} standing in front of a hand-painted wall sign reading 'JEET KUNE DO', hands on hips." + H, 'the name|the sign'),
 ("two baskets: one labelled 'WORKS' full of neat tools, one labelled 'NO' full of broken old wooden swords" + OBJ, 'keep / throw away|the baskets'),
 (f"{BRUCE} running along a beach at dawn with motion lines." + H, 'training|Bruce'),
 (f"{BRUCE} in a small garage gym with dumbbells and a homemade wooden punching machine with padded arms." + H, 'the garage|the machine'),
]
P[5] = [
 ("an old 1960s rotary telephone ringing on a small table, motion lines around it" + OBJ, 'the call|the telephone'),
 ("a 1960s TV studio with a big old studio camera and lights, a director's chair" + OBJ, '1966|the camera'),
 (f"{KATO} standing beside {CAR}, one ball hand on the car door." + H, 'Kato|Kato'),
 ("a stick-figure 1960s masked hero in a green overcoat and green hat standing proudly with hands on hips beside the same long shiny black car." + H, 'the hero|the hero'),
 (f"{KATO} doing a high kick that knocks over two stick-figure thugs in suits, while the stick-figure masked hero in a green overcoat watches." + H, 'all the fighting|Kato'),
 ("an old Hong Kong street with a hand-painted cinema sign reading 'THE KATO SHOW'" + OBJ, 'Hong Kong|the sign'),
 ("an old 1960s television set with a big red 'CANCELLED' stamp on the screen" + OBJ, 'cancelled|the TV'),
 (f"{BRUCE60} teaching a private kung fu lesson in a sunny Hollywood garden to a stick-figure student in a polo shirt." + H, 'the bills|Bruce'),
 ("three stick-figure students lined up in a Hollywood garden: a man with sunglasses and a leather jacket, a tall man with grey hair, and a very tall basketball player in a vest." + H, 'famous students|the students'),
 (f"{BRUCE60} in a vest bending over to lift a barbell, a red lightning flash at his lower back." + H, 'his back|the barbell'),
 ("a stick-figure 1970s doctor in a white coat shaking his head and pointing at a spine X-ray on a lightbox." + H, 'never kick?|the doctor'),
 (f"{BRUCE60} lying in bed with a back brace, looking at the ceiling." + H, 'months|Bruce'),
 (f"{BRUCE60} sitting up in bed writing in a pile of notebooks, pencils everywhere." + H, 'notebooks|the notebooks'),
]
P[6] = [
 (f"{BRUCE} doing a perfect high side kick in a sunny garden, smiling." + H, 'he kicks!|Bruce'),
 ("a closed studio door with a small sign reading 'NOT READY', a sad stick-figure Asian actor in a suit standing outside, hands in pockets.", 'not ready|the sign'),
 (f"{BRUCE} on the deck of a plane stairway waving, with a small bag, a Hong Kong skyline far behind." + H, 'Hong Kong|Bruce'),
 (f"{YOU} pointing at himself with a surprised face." + H, 'you!|the stuntman'),
 (f"{BRUCE} on a 1970s Hong Kong film set in a simple white vest, fists ready, a film camera on a tripod pointed at him." + H, '1971|Bruce'),
 ("a 1970s Hong Kong cinema with a huge queue of stick-figure people around the block." + H, 'records|the queue'),
 ("an even longer queue of stick-figure people outside the same cinema, under a sign reading 'SOLD OUT'." + H, 'again|the sign'),
 (f"{BRUCE} sitting in a director's chair holding a script and a megaphone, a film camera beside him." + H, 'writer / director|Bruce'),
 (f"{BRUCE} facing a stick-figure American karate fighter with reddish hair and a beard in a white karate outfit, in the ruins of the Colosseum in Rome." + H, 'the Colosseum|the Colosseum'),
 (f"{BRUCE} on set showing {YOU} how to fall, both on a soft cushion mat." + H, 'real|Bruce'),
 (f"{YOU} flying gently backwards onto a soft cushion mat after a kick, with a small star near his head, one ball hand raised to say he is fine." + H, 'mostly|the stuntman'),
]
P[7] = [
 ("an old 1970s telephone ringing on a desk with a small airmail envelope beside it" + OBJ, 'Hollywood|the telephone'),
 ("a film clapperboard on a table, with no writing on it, next to a script" + OBJ, 'the film|the clapperboard'),
 ("two wooden signposts side by side, one labelled 'HOLLYWOOD' and one labelled 'HONG KONG', joined by a ribbon of film" + OBJ, 'together|the signposts'),
 (f"{BRUCE} training hard with {SLIPPERS} on his feet, punching a padded wall bag, sweat drops flying." + H, 'harder|Bruce'),
 (f"{BRUCE} doing a lightning-fast punch, his arm a blur of motion lines, a film camera beside him." + H, 'fast|Bruce'),
 ("a stick-figure 1970s cameraman scratching his head beside a big film camera, a tiny blur of motion lines in the frame of his viewfinder." + H, 'legend says|the cameraman'),
 ("a stack of round metal film cans tied with a ribbon, a small card reading 'FINISHED'" + OBJ, 'spring 1973|the film cans'),
 ("a small 1970s screening room with a projector beam and three stick-figure film people cheering." + H, 'huge|the screen'),
 (f"{BRUCE} standing calmly on a small hill at sunset, hands on hips, a big world globe beside him." + H, 'a world star|Bruce'),
 (f"{SLIPPERS} placed neatly side by side on a wooden floor in an empty quiet training room, a single candle beside them; calm, no people" + OBJ, '20 July 1973|the slippers'),
 ("a single white lily in a small vase on a plain wooden table" + OBJ, 'sudden|the lily'),
 ("a small framed photo of a stick-figure man in a black kung fu shirt, with a black ribbon on the corner of the frame" + OBJ.replace("no faces, ", ""), '32|the photo'),
 ("a 1970s cinema front with lights and a long queue of stick-figure people, a sign reading 'PREMIERE'" + H, 'six days later|the sign'),
]
P[8] = [
 ("a big pile of round film cans and a small gold trophy on top, sparkles around it" + OBJ, 'a hit|the trophy'),
 (f"an empty cinema seat in the front row with {SLIPPERS} placed on it; calm" + OBJ, 'never saw it|the seat'),
 ("a world map with small stick figures in many different countries all doing the same kung fu pose" + H, 'everywhere|the map'),
 (f"{BRUCE} next to a stopwatch with a question mark on its face, hands on hips." + H, 'fastest?|the stopwatch'),
 (f"{TEEN} with a black eye and a plaster on his nose, grinning at the viewer." + H, 'never lost?|Bruce'),
 (f"{BRUCE} tapping his temple with one ball hand, smiling knowingly." + H, 'the point|Bruce'),
 ("three small picture frames in a row: a boy with a black eye, a young man at a wooden dummy, a man in a black kung fu shirt in a confident pose" + OBJ.replace("no faces, ", ""), 'changed|the picture frames'),
 ("the two baskets again: one labelled 'WORKS' and one labelled 'NO'" + OBJ, 'keep / throw away|the baskets'),
 (f"{BRUCE} standing calmly by a quiet lake, one ball hand raised, ripples on the water." + H, 'be water|the lake'),
 ("water poured into three shapes: a cup, a teapot and a bottle, each perfectly filled" + OBJ, 'any shape|the water'),
 ("four film reels in a row and a small stick-figure statue of a man in a kung fu pose on a plinth" + OBJ.replace("no faces, ", ""), '4 films|the film reels'),
 (f"{YOU} older, with a little grey in his hair, showing a small bruise on his arm." + H, 'you|the bruise'),
 (f"{YOU} older, telling a story with big gestures to two stick-figure friends at a Hong Kong noodle stall." + H, 'the story|the stuntman'),
 (f"{YOU} older, alone at the noodle stall with both friends walking away laughing." + H, 'nobody believes|the friends'),
 (f"{BRUCE} on a small stage between two wooden signs reading 'FIGHTER?' and 'SHOWMAN?'." + H, 'comments|the signs'),
 ("(reused: Cleopatra character reference from history/cleopatra2/chars/cleo.jpg; ending points to Cleopatra, user 18.12)", 'next time|Cleopatra'),
]
REUSE = {}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure BRUCE LEE (": "bruce", "stick-figure young BRUCE LEE (": "bruce", "stick-figure teenage BRUCE LEE (": "bruce", "stick-figure little BRUCE LEE (": "bruce",
       "stick-figure BRUCE LEE as KATO (": "bruce", "stick-figure 'you'": "you"}
JOAN_STYLE = "ff7be593-ec68-4574-9c34-16db87fc0e8b"
CHAR = {}
_j = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chars/bruce.txt")
if os.path.exists(_j): CHAR = {l.split()[0]: l.split()[1] for l in open(_j) if l.strip() and not l.startswith("#")}
def refs(i):
    d = SHOTS[i - 1][2]; return list(dict.fromkeys(v for k, v in REF.items() if k in d))
def is_people(i):
    d = SHOTS[i - 1][2]; return ("stick-figure" in d or "stick figure" in d) and "objects only" not in d
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    n, _, tgt = n.partition("|"); tgt = tgt or "the thing the note refers to"
    note = (f" Handwritten black-ink marker note '{n}' with exactly ONE simple clean arrow (one smooth stroke, one arrowhead, no underline, no second arrow) placed in open white space; "
            f"the arrow points directly at {tgt} and stops just short of it with a small gap, never touching or overlapping anything." if n else " No handwritten notes.")
    if is_people(i):
        note += (" Every person here is a simple white round-headed stick figure with a simple ink face and thin black ink limbs, small round white hands, "
                 "exactly two arms, two hands and two legs, every hand attached to its own arm, dressed as described; draw exactly the stick figures described and no others.")
    elif "objects only" in d: note += " No living people."
    extra = " Only what is described: do not add extra people or objects. Keep the background pure white."
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and clothes unless the text says otherwise."
    return STYLE + d + "." + note + extra + (NEG if is_people(i) else "")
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
    print(len(SHOTS), "lines")
PAPER_COLOR = (222, 184, 96)   # ochre paper, the whole video (user 17.12)
STAMPS = {}
DROP_NOTES = {17: "all"}   # 78: note+arrow erased in the picture (sign already says NOT READY)
   # 17: card already says BRUCE (user 17.12: note where it's not needed)
FORCE_NOTES = {15, 73, 109, 12, 106,   # arrow glued to the scene: without the note it points at nothing
               25, 27, 28, 34, 54, 66, 67, 72, 85}   # user 17.12: every character is labelled the first time they appear (mother, teacher, Yip Man, police, challenger, Kato, Green Hornet, famous students, Chuck Norris)
