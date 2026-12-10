# Hitler in the channel's Food & Drinks style (stick figures, jokes only at his expense): frame -> (part, line, prompt, note).
# "You" = stick-figure art professor at the Vienna Academy (1907) who wrote "few heads"; callback at the end.
# Rules: NO swastikas or Nazi symbols anywhere (plain red armbands, plain flags); no gore, no bodies, no victims shown:
# the Holocaust and the war deaths are shown only symbolically (empty rail tracks, candles, memorial); serious tone from p7.
# Arrows point toward the named thing and stop short; clothes fit the place; no extra people.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, sepia, grey, muted red and dark green accents, "
         "satirical humorous cartoon tone; cut out on white, lots of white space. Austria and Germany 1889 to 1945: no modern objects, "
         "no symbols or emblems of any kind on flags, armbands or clothes, "
         "no gore, no blood, no wounds, no dead bodies. ")
YOU = ("stick-figure 'you' (as in reference image): old art professor stick figure with small round spectacles, a white goatee and a black frock coat")
HY = ("stick-figure young ADOLF (as in reference image): grumpy stick figure with dark side-parted hair combed over the forehead, "
      "a tiny dark square moustache, shabby dark brown suit")
HK = ("stick-figure little ADOLF (as in reference image, but as a 12-year-old boy without a moustache, in a grey school jacket and short trousers)")
HS = ("stick-figure young ADOLF (as in reference image, but ignore the reference's clothes): dark side-parted hair, tiny dark square moustache, "
      "grey First World War German soldier's uniform with a round grey field cap")
H = ("stick-figure ADOLF (as in reference image, a bit older): stick figure with short dark side-parted hair, a tiny dark square moustache, "
     "a plain brown jacket with a belt, dark trousers")
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} sitting at a heavy wooden desk in a grand old art academy hall with tall windows and plaster statues", "you"),
 ("a carved stone sign 'AKADEMIE DER BILDENDEN KÜNSTE WIEN' on a grand neo-classical building, a small parchment calendar 'OCTOBER 1907' pinned beside the door; no people", "exam day"),
 (f"{HY} as a pale 18-year-old handing a thick folder of drawings across the desk to {YOU}", "the applicant"),
 ("a neat pencil drawing of a grand Viennese church and a palace with many windows, on a sheet of drawing paper" + OBJ, "quite good"),
 ("a drawing on paper of three stiff wooden-looking people like puppets, badly proportioned" + OBJ, "...people?"),
 (f"{YOU} writing with a pen on a paper file; the file shows the handwritten words 'FEW HEADS'", "few heads"),
 ("a paper file stamped with a big red stamp 'REJECTED'" + OBJ, "rejected"),
 (f"{HY} stomping his foot in a rage, steam coming out of his ears, folder of drawings under his arm", "genius?"),
 (f"{YOU} looking shocked, holding the paper file, sweat drop on his forehead", "congratulations"),
 ("three small empty wooden picture frames on a wall: one with a painter's palette and brush, one with a ballot box, one with a little map of South America" + OBJ, "3 things"),
 (f"{HY} sitting happily at an easel painting a landscape, wearing a beret, a peaceful smile", "harmless?"),
 ("a ballot box with many paper ballots flying into it" + OBJ, "elected?"),
 ("a little map of South America with Argentina highlighted and a tiny palm tree" + OBJ, "Argentina?"),
 ("", ""),
 ("a ballot box crossed out with a big red X" + OBJ, "false"),
 ("the little map of South America crossed out with a big red X" + OBJ, "false"),
]
P[1] = [
 ("a small Austrian town on a river with a stone bridge, church tower and pastel houses, a signpost 'BRAUNAU' and a small calendar '1889'; no people", "1889"),
 ("a wooden cradle with a tiny stick-figure baby with a dark tuft of hair; no moustache" , "Austrian"),
 ("a stern stick-figure father with huge mutton-chop whiskers in an Austrian customs officer uniform with a peaked cap, pointing at a desk covered in paperwork", "Alois"),
 (f"{HK} holding a paintbrush and palette, arguing with the stern stick-figure father with mutton-chop whiskers in a customs uniform who holds a ledger", "constant fights"),
 (f"{HK} slouching at a school desk with a report card covered in red marks", "fails a year"),
 (f"{HK} standing alone with a paintbrush, looking relieved, a black-framed portrait of the whiskered father on the wall behind", "free"),
 (f"{HY} as a 16-year-old lying on a sofa reading a book, an easel and an opera ticket beside him", "no diploma"),
 (f"a kind stick-figure mother in a dark dress and headscarf handing a plate of cakes to {HY} as a teenager lounging in a chair", "spoiled"),
 ("the paper file stamped 'REJECTED' lying on the floor next to a small vase of wilted flowers" + OBJ, "1907"),
 ("a single lit candle beside a small framed portrait of a kind woman in a headscarf, a sprig of Christmas fir" + OBJ, "his mother"),
 (f"{HY} as an 18-year-old standing alone in a big empty street with a suitcase, arms crossed, sulking", "the world owes me"),
]
P[2] = [
 ("a grand academy door closed with a sign 'NO ENTRY'" + OBJ, "again"),
 (f"{HY} sleeping on a park bench under a thin coat, a few falling leaves", "broke"),
 ("", ""),
 (f"{HY} sitting at a small table in a hostel painting a little watercolour postcard of a church; a stack of such postcards beside him, none with people", "still no people"),
 ("a small watercolour postcard of a Viennese church with a price tag reading '3 KRONEN'" + OBJ, "mediocre"),
 ("a busy Vienna street in 1910 with trams and shop signs, a stick-figure politician on a soapbox shouting angrily at a small crowd", "loud haters"),
 (f"{HY} reading a pile of cheap pamphlets in a dim room, eyes narrowed", "soaking it up"),
 ("a Munich street with a beer hall and a church with two onion domes, a tiny signpost 'MÜNCHEN 1913'; no people", "Munich"),
 (f"{HY} standing on a doctor's scale while a stick-figure Austrian army doctor writes on a clipboard, a sign on the wall 'TOO WEAK'", "too weak"),
 ("", ""),
]
P[3] = [
 ("a huge cheering crowd of stick figures in 1914 clothes waving hats in a big Munich square in front of a columned hall", "August 1914"),
 (f"{HS} saluting proudly in front of a Bavarian army recruiting office", "volunteer"),
 (f"{HS} running across a muddy First World War battlefield with barbed wire, holding a message envelope", "messenger"),
 (f"{HS} lecturing three bored stick-figure soldiers in a trench who are drinking beer and rolling their eyes", "odd"),
 ("an Iron Cross medal on a black-white ribbon on a small cushion" + OBJ, "rare medal"),
 ("a stick-figure First World War German lieutenant with glasses and a field cap, holding a paper with a recommendation", "Hugo Gutmann"),
 (f"{HS} with a cloth bandage over his eyes, groping his way forward with outstretched arms through a faint yellowish mist", "gassed"),
 (f"{HS} lying in a military hospital bed with bandaged eyes, a stick-figure nurse holding a newspaper with the headline 'ARMISTICE'", "lost"),
 (f"{HS} with his face buried in a pillow in the hospital bed, shoulders shaking", "wept"),
 ("an old newspaper with a cartoon drawing of a dagger in a soldier's back and the headline 'STABBED IN THE BACK?' with a big red label 'LIE'" + OBJ, "the lie"),
 (f"{HY} in a demobbed grey soldier's coat standing on a soapbox, pointing his finger upward", "politician"),
]
P[4] = [
 (f"{HY} in a grey soldier's coat peeking around a door into a small smoky back room with a few stick figures at a table, holding a notepad", "the spy"),
 (f"{HY} signing a small membership card at the table while a few surprised stick figures watch", "joins"),
 (f"{H} standing at a lectern, mouth open, a small speech bubble with jagged lines", "talent"),
 (f"{H} screaming at a lectern, sweating, waving both arms, while a crowd of stick figures in a beer hall raise their beer mugs", "screaming"),
 ("a small paper party membership card with a big number '1' and the word 'LEADER', no symbols" + OBJ, "Nazis"),
 ("the inside of a huge Munich beer hall with long wooden tables, beer mugs and a calendar 'NOVEMBER 1923' on a pillar; no people", "a beer hall?"),
 (f"{H} standing on a beer hall table firing a pistol at the ceiling, plaster dust falling, stick figures ducking under tables", "revolution!"),
 (f"{H} marching at the front of a column of stick-figure men in plain brown jackets, toward a line of stick-figure police in green uniforms", "the march"),
 (f"{H} running away down a cobbled street, hat flying off, comic dust cloud", "runs away"),
 ("a deflated party balloon lying on the ground with a little sign 'PUTSCH'" + OBJ, "total flop"),
]
P[5] = [
 (f"{H} giving a dramatic speech in a courtroom while three stick-figure judges in robes smile and nod", "friendly judges"),
 ("a prison calendar with '5 YEARS' crossed out and '9 MONTHS' circled" + OBJ, "9 months"),
 (f"{H} relaxing in a comfortable prison cell with a window view, flowers in a vase and a pile of gift parcels", "comfy cell"),
 (f"{H} pacing in the cell dictating while a stick-figure secretary types on an old typewriter", "Mein Kampf"),
 ("a thick, heavy, dull grey book with a plain cover and a big red warning label 'HE MEANT IT'" + OBJ, "badly written"),
 ("", ""),
 (f"{H} walking out of a prison gate in a raincoat, tearing up a paper labelled 'PUTSCH'", "new plan"),
 ("a bar chart on paper with one tiny bar labelled '1928' and '2.6%'" + OBJ, "less than 3%"),
 ("a long queue of sad stick figures in 1930s coats outside a closed factory with a sign 'NO JOBS'", "6 million"),
 (f"{H} shouting simple slogans from a platform to a growing crowd of stick figures", "simple answers"),
]
P[6] = [
 ("a ballot box with a big red question mark over it" + OBJ, "myth #2"),
 ("a pie chart on paper showing a slice of 37% in brown and 63% in grey" + OBJ, "37%"),
 ("", ""),
 ("a cigar-smoke-filled back room with a closed door and a small sign 'PRIVATE'; no people", "backroom deal"),
 (f"three snooty stick-figure aristocrats in top hats and monocles around a table, one holding a small puppet on strings that looks like {H}", "we'll control him"),
 ("one snooty stick-figure aristocrat in a top hat and monocle laughing and pointing at a tiny mouse in a corner", "he'll squeak"),
 (f"a very old stick-figure president with a huge white walrus moustache and a spiked helmet handing a document to {H}", "30 January 1933"),
 (f"the three stick-figure aristocrats in top hats now tangled in the puppet strings while {H} stands free and smirking", "oops"),
 ("a large domed parliament building on fire at night, flames from the dome, no people", "fire"),
 (f"{H} stamping a document reading 'LAW' with a huge rubber stamp, an empty parliament hall behind him", "his own laws"),
 ("a padlocked door of a parliament hall and a padlocked trade union office, a barbed wire fence and watchtower in the distance; no people", "Dachau"),
 (f"{H} sitting on a giant throne-like chair alone, an empty chair with a spiked helmet beside him", "Führer"),
]
P[7] = [
 ("a single plain black background card with a small white candle", ""),
 ("a shop window with a sign 'CLOSED' and a school door with a sign 'NOT ALLOWED', a torn citizenship document lying on the pavement; no people", "1935"),
 ("rows of tanks and cannons in a factory yard; on one side, a tiny stick-figure British diplomat with an umbrella shaking hands and smiling nervously", "giving in"),
 ("a map of Central Europe with Austria and part of Czechoslovakia shaded dark grey, swallowed by a dark grey Germany" + OBJ, "1938"),
 ("a map of Europe with a thick dark grey arrow going from Germany into Poland, a calendar '1 SEPTEMBER 1939'" + OBJ, "World War II"),
 ("two calendar pages: 'POLAND: 5 WEEKS' and 'FRANCE: 6 WEEKS'" + OBJ, "fast"),
 ("a map of Europe with huge dark grey arrows pushing east into the Soviet Union, a calendar '1941'" + OBJ, "biggest invasion"),
 ("empty railway tracks leading to a dark gate under a grey sky, bare winter trees; no people", ""),
 ("a long row of small lit memorial candles in front of a plain stone memorial wall with the number '6,000,000'" + OBJ, ""),
 ("a snowy ruined city skyline in winter with a broken grey tank half buried in snow; no people", "Stalingrad"),
 ("a map of Europe with arrows closing in on Germany from the west (labelled 'D-DAY 1944') and from the east" + OBJ, "closing in"),
]
P[8] = [
 ("a ruined Berlin street in 1945 with broken buildings and smoke, the Brandenburg Gate in the distance; no people", "Berlin, 1945"),
 ("a cross-section of a gloomy concrete bunker deep underground, small lit rooms with a desk and a map; no people", "the bunker"),
 (f"{H} as a stooped, tired old man pushing little toy army pieces around on a map table, the pieces are empty outlines", "armies that don't exist"),
 ("a small plain wedding certificate on a bunker desk next to a single wilting flower" + OBJ, "29 April"),
 ("a bunker door closed, a clock on the wall showing half past three; no people", "30 April"),
 ("a ruined garden behind a bombed building with a column of smoke rising; no people", ""),
 ("the little map of South America crossed out with a big red X" + OBJ, "myth #3"),
 ("a dentist's record card with a drawing of teeth, next to a magnifying glass and a stamp 'IDENTIFIED'" + OBJ, "dental records"),
 ("a newspaper with the headline 'GERMANY SURRENDERS' and the date 'MAY 8, 1945'" + OBJ, "8 May"),
 ("a vast field of small white memorial crosses and stones under a grey sky, receding to the horizon" + OBJ, "70-85 million"),
 (f"{YOU} sitting at his old desk, holding the old paper file with the handwritten words 'FEW HEADS'", "few heads"),
 (f"{H} looking at a huge map covered in arrows, with a crowd of identical stick figures in uniforms behind him drawn as faceless outlines", "only crowds"),
 (f"{YOU} closing the old file on the desk with a sad face", ""),
]

REUSE = {14: 10, 30: 31, 37: 36, 64: 63, 71: 70}
# more neighbouring lines that share a picture (cost rule: ~90 frames)
REUSE.update({25: 7, 34: 33, 46: 45, 50: 49, 53: 52, 72: 73, 86: 85, 97: 96, 104: 102})
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
SHOTS = [(p, l, "" if i in REUSE else d, "" if i in REUSE else n) for i, (p, l, d, n) in enumerate(SHOTS, 1)]
NEG = " Anatomically correct: every person has exactly two arms, two hands and two legs; no extra or floating limbs."
REF = {"stick-figure 'you'": "you", "stick-figure young ADOLF (": "hy", "stick-figure little ADOLF (": "hy", "stick-figure ADOLF (": "h"}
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
    if refs(i): extra += " Reference images show the named characters: draw each with exactly that face, hair and moustache, and the clothes unless the text says otherwise."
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
