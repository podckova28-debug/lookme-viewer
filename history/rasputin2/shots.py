# Rasputin in the channel's Food & Drinks style: frame -> (part, line index, prompt, note). One shot per script line.
# Running gags: stick-figure palace cook "you" who baked the pink cakes; "never a monk"; the cakes (no poison found).
# Rules: arrows point toward the named thing and stop short with a gap; no gore (stabbing/shooting implied, no blood, no bodies);
# no real-celebrity likeness; prisoners/peasants dressed for their place; people visible in moving vehicles.
import os
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, sepia, deep crimson, imperial gold and icy-blue accents, "
         "playful humorous cartoon tone; cut out on white, lots of white space. Russian Empire 1870s to 1918: no modern objects, no plastic, "
         "no gore, no blood, no wounds, no dead bodies. ")
RAS = ("GRIGORI RASPUTIN (as in reference image): tall lanky Siberian peasant, long dark hair parted in the middle, long dark shaggy beard, "
       "intense pale eyes, black long peasant tunic with a cord belt, tall black boots")
RASY = ("young GRIGORI RASPUTIN (as in reference image, younger, about 20): long dark hair, short dark beard, plain grey peasant shirt with a belt, boots")
ALX = "EMPRESS ALEXANDRA (as in reference image): tall slim woman, auburn hair piled up, sad serious eyes, long white lace dress, pearls"
NIC = "TSAR NICHOLAS II (as in reference image): short neat light-brown beard and moustache, khaki military tunic with medals, tall black boots"
ALE = "little ALEXEI (as in reference image): slim pale boy of about 8, short light-brown hair, white sailor suit"
YUS = ("PRINCE FELIX YUSUPOV (as in reference image): slender elegant young aristocrat, clean-shaven, slicked dark hair, smug smile, "
       "black evening tailcoat and white bow tie")
YOU = ("stick-figure 'you' (as in reference image) as a palace cook with a tall white chef's toque hat and a small white apron")
CAKES = "a silver plate of small pink iced cakes"
OBJ = "; still life, objects only: no people, no faces, no hands"
P = {}
P[0] = [
 (f"{YOU} standing proudly in a grand palace kitchen with copper pots, a window showing snowy Saint Petersburg roofs", "you"),
 ("a snowy Saint Petersburg street at night in winter, a yellow palace beside a frozen canal, a thermometer on a lamp post showing well below zero; no people", "December 1916"),
 (f"{YUS} handing a small paper note with a drawing of a cake to {YOU}", "the boss"),
 (f"{YOU} holding up {CAKES}, beaming with pride, little sparkles around the cakes", "best cakes ever"),
 ("a hand in a white glove sprinkling white powder from a small brown bottle with a skull label onto " + CAKES + "; only the gloved hand, no face", "poison"),
 (f"{RAS} walking down a narrow stone staircase into a candle-lit palace basement, holding a fur hat", "the guest"),
 (f"{RAS} sitting at a small table in a candle-lit basement, calmly eating a small pink cake", "cake"),
 (f"{RAS} at the basement table drinking from a glass of dark red wine", "wine"),
 (f"{RAS} at the basement table holding up an empty plate and smiling, asking for more", "more?"),
 (f"{YOU} in the kitchen doorway, jaw dropped, holding an empty silver plate", "congratulations"),
 (f"{YOU} scratching his toque, three small thought bubbles above him", ""),
 (f"{RAS} wearing a dramatic black monk's hood and robe like a movie villain, wild eyes, a big red question mark beside him", "mad monk?"),
 (f"{RAS} and {ALX} standing far apart in a palace room, a big red question mark between them", "lover?"),
 (f"{RAS} standing calmly while small icons of a pink cake, a pistol and an ice hole float around him like in a comic", "unkillable?"),
 (f"{RAS} in his plain peasant tunic, a small black monk's hood crossed out with a red X next to him", "wrong"),
 ("a dusty old court folder with an empty page and a magnifying glass on it" + OBJ, "no proof"),
 (f"{YOU} holding {CAKES}, raising one eyebrow", "your cakes"),
]
P[1] = [
 ("an old wall calendar page reading exactly '1869' pinned on a log wall" + OBJ, "the beginning"),
 ("a tiny Siberian village of wooden log houses on a wide river, birch trees and a small onion-dome church, snow on the ground; no people", "1869"),
 ("a Russian peasant father with a big beard and a fur hat driving a horse-drawn cart on a muddy road", "coachman"),
 ("a small peasant boy with long dark hair looking out of a wooden hut window at a distant schoolhouse", "no school"),
 (f"{RASY} frowning at an open book upside down", "reading?"),
 (f"{RASY} at a rough wooden tavern table with a bottle, a black eye, villagers pointing at a horse behind him", "trouble"),
 (f"{RASY} at a simple village wedding in front of a wooden church with a young bride in a red headscarf", "Praskovia"),
 ("a peasant mother in a headscarf with three small children in front of a log house", "3 survive"),
 ("many identical small peasants with sickles in a wide flat wheat field under a pale sky", "1 of 1000"),
 (f"{RASY} with a walking stick and a cloth bag on his back, walking away from the village down a long road at dawn", "28"),
 ("an empty wooden village bench by a log house, an empty pair of boots marks in the mud leading away, a calendar with months torn off" + OBJ, "months"),
]
P[2] = [
 ("a long winding forest road to a white monastery with golden onion domes on a hill", "the monastery"),
 (f"{RAS} walking back into his village, villagers staring at him in surprise", "different"),
 (f"{RAS} pushing away a bottle of vodka and a plate of sausages, holding only a piece of bread", "no vodka"),
 (f"{RAS} kneeling in prayer in front of icons and candles in a dark wooden hut, talking villagers gathered around", "God"),
 (f"{RAS} with his hands raised in a 'wait' gesture, looking at the viewer", "here's the thing"),
 (f"{RAS} next to a monk's black hood and a priest's tall hat, both crossed out with a big red X", "never a monk"),
 (f"{RAS} walking with a long staff across a huge map of Russia, a dotted footpath line behind him", "1000s of km"),
 (f"{RAS} surrounded by bowing peasant women with candles", "holy man"),
 (f"{RAS} putting his hand on the head of a sick peasant boy lying on a bench, the boy smiling", "healer?"),
 (f"{RAS} drawn like a comic superhero with a small cape over his peasant tunic, peasants cheering", "superpower"),
 ("a long road leading from a tiny village hut to a huge golden imperial palace on the horizon", "to the palace"),
]
P[3] = [
 (f"{RAS} arriving alone on foot on the snowy embankment in front of the Winter Palace in Saint Petersburg, a cloth bag over his shoulder, looking up at the palace; no other people", "1904"),
 (f"{RAS} in a grand salon with a few small black flies circling his head, and two elegant ladies in ball gowns at a distance, each pinching her nose with one gloved hand while the other hand holds a closed fan at her side", "smelly"),
 (f"{RAS} surrounded by delighted aristocratic ladies in fancy hats taking tea", "loved"),
 (f"{RAS} bowing in front of {NIC} and {ALX} in a palace room", "1905"),
 ("an open leather-bound diary with handwriting and a fountain pen on a desk" + OBJ, "'a man of God'"),
 ("a big golden palace door with a heavy padlock and a 'TOP SECRET' wax seal", "a secret"),
 (f"{ALE} playing with a toy sailboat", "Alexei"),
 ("a medical diagram of a small bruise spreading, drawn like an old textbook page" + OBJ, "no clotting"),
 (f"{ALE} sitting on the floor next to a small wooden toy horse, rubbing his knee, a doctor in a white coat rushing in", "danger"),
 ("a thick folder stamped 'STATE SECRET' tied with a red ribbon on a desk" + OBJ, "secret"),
 ("three ministers with big moustaches in uniforms shrugging, a closed door behind them", "nobody knows"),
 (f"{ALX} alone in a dark room, sitting by a window with a candle, hands clasped", "alone"),
 (f"{RAS} sitting on a chair beside {ALE} who lies in a bed, Rasputin praying calmly", "it stops"),
]
P[4] = [
 ("a hunting lodge in a Polish forest in autumn, a carriage on the road" + "; no people visible close up", "1912"),
 (f"{ALE} lying in bed holding his stomach, pale and miserable", "pain"),
 ("three doctors in black coats shaking their heads around an empty chair, medical bag closed", "they give up"),
 ("an Orthodox priest in black robes and a tall hat holding a small cross and a book next to a bed", "last rites"),
 (f"{ALX} handing a telegram paper to a telegraph operator at a brass telegraph machine, the telegraph wire running out of the window toward a distant tiny Siberian village on the horizon", "telegram to Siberia"),
 (f"{RAS} in his village, reading a telegram, a telegraph wire stretching to the horizon", "3000 km"),
 ("a telegram paper with the printed words 'THE LITTLE ONE WILL NOT DIE'" + OBJ, "the answer"),
 (f"{ALE} sitting up in bed, smiling weakly, holding a toy", "next day"),
 ("two doctors arguing in front of a blackboard covered with question marks and three small chalk drawings: a four-leaf clover, a teacup and a crossed-out doctor's bag", "why?"),
 ("three small hand-drawn icons in a row: a four-leaf clover, a calm cup of tea, and a crossed-out doctor's bag" + OBJ, "theories"),
 (f"{ALX} holding a framed photo of Rasputin to her heart", "no argument"),
 (f"{ALX} standing protectively in front of {RAS}, arms spread, facing a crowd of angry courtiers", "defend him"),
]
P[5] = [
 (f"{RAS} walking down a muddy village street, a woman in a black shawl approaching him from behind holding a small kitchen knife low at her side; no blood", "1914"),
 ("a woman's hand in a black shawl sleeve holding a small kitchen knife, seen close up; no blood" + "; no face", "knife"),
 (f"{RAS} running away down the village street clutching his stomach, villagers shouting; no blood visible", "he survives"),
 (f"{YOU} holding up one finger and a tally sheet with one mark", "attempt #1"),
 ("a map of Europe in 1914 with crossed swords icons over it" + OBJ, "war"),
 (f"{RAS} in a hospital bed dictating a telegram to a nurse, worried", "don't fight"),
 (f"{NIC} at his desk tossing a telegram reading 'DON'T FIGHT' into a wastepaper basket", "ignored"),
 ("long rows of small Russian soldier helmets in the snow stretching to the horizon, no people" + OBJ, "millions"),
 (f"{NIC} in a military tent with a map table, officers pointing at the map", "the front"),
 (f"{ALX} sitting at a big desk covered with government papers and stamps", "the Empress"),
 (f"{RAS} whispering into the ear of {ALX} who sits at a big desk covered with government papers and stamps", "listens"),
 ("a minister in uniform carrying a box of his things out through a palace door, a 'FIRED' stamp on the box", "fired"),
 ("four small portraits of different moustached prime ministers on a wall in a row, three crossed out, an empty nail where a fifth hangs" + OBJ, "4 PMs"),
]
P[6] = [
 (f"{RAS} walking through a crowded street, people pointing at him and whispering behind their hands", "hated"),
 (f"{RAS} drawn as a puppet master pulling strings attached to a crown", "control?"),
 ("a cheap gossip pamphlet with a big red heart and question mark on the cover" + OBJ, "lover?"),
 ("a German spiked helmet next to a Russian imperial crown with a question mark between them" + OBJ, "spies?"),
 ("an empty evidence box with a magnifying glass" + OBJ, "no proof"),
 (f"a satirical cartoon poster on a street wall showing {RAS} as a giant holding tiny {NIC} and {ALX} as puppets on strings, a small crowd in winter coats pointing at it and nodding", "cartoons"),
 ("a crowd of people in winter coats laughing and pointing at a cartoon poster on a wall", "they believe it"),
 ("three rich men in fur coats and top hats huddled together in a dark palace room, whispering", "the plotters"),
 (f"{YUS} standing in a palace hall full of gold furniture", "Felix"),
 ("an elegant young Grand Duke in a guards uniform with a sword, generic invented face", "the Grand Duke"),
 (f"a loud bald politician with a goatee shouting, and {YOU} holding {CAKES} in the corner, looking worried", "your cakes"),
]
P[7] = [
 ("the Yusupov palace on the Moika canal at night in heavy snow, one basement window glowing", "29 Dec 1916"),
 (f"{YUS} smiling and gesturing toward an empty elegant armchair under a lady's portrait, talking to {RAS} in a fur coat", "his wife?"),
 ("an empty elegant armchair with a lady's portrait above it, a calendar showing she is away" + OBJ, "not even there"),
 (f"{CAKES} and a bottle of red wine on a lace table in a candle-lit vaulted basement" + OBJ, "waiting"),
 (f"{RAS} eating a pink cake and drinking wine, a clock on the wall", "2 hours"),
 (f"{RAS} singing with his arms spread wide at the basement table with an empty cake plate and wine glass, perfectly healthy, a wall clock behind him", "nothing"),
 ("a brass gramophone with a big horn on a table upstairs, little music notes repeating in a loop" + OBJ, "same song"),
 (f"{YUS} standing on the basement stairs holding a small pistol, seen from behind, a flash implied only by a small comic 'BANG' word; no blood", "bang"),
 (f"{YUS} jumping back in terror as {RAS} grabs his shoulder, eyes wide open; no blood", "the dead man?"),
 ("footprints in the snow of a courtyard at night leading to a gate, a small comic 'BANG' in the air" + OBJ, "again"),
 ("a dark car on a snowy bridge at night, two men in fur coats leaning over the railing above a black hole in the river ice; no body visible", "the river"),
 ("two policemen in long winter coats standing on the ice of a frozen river, looking down at a hole", "2 days later"),
 ("a 1917 autopsy report paper with the number 3 circled in red, a fountain pen beside it" + OBJ, "3 shots"),
 (f"{CAKES} with a big green check mark and the words 'NO POISON' stamped on the paper doily under it" + OBJ, "no poison"),
]
P[8] = [
 (f"{YOU} happily eating one of the pink cakes, perfectly fine", "just cakes"),
 (f"{YUS} as an old man telling a story by a fireplace, a stack of his own books titled 'MY STORY' on the table, an audience of ladies listening", "one man"),
 ("a tall stack of books with the title 'MY STORY' and a gramophone record" + OBJ, "forever"),
 ("a gravestone in the snow with a big question mark above it" + OBJ, "back from the dead?"),
 ("a police report paper with three small x marks and a big red 'CASE CLOSED' stamp" + OBJ, "3 shots, that's it"),
 (f"{YUS} and the two other plotters holding out their hands for medals that are not there, looking confused", "thanks?"),
 ("crowds with red flags marching down a wide snowy Saint Petersburg street in 1917", "revolution"),
 (f"{NIC} sadly taking off his crown and putting it on a table", "the throne"),
 ("a small bonfire in a snowy forest at night with soldiers in long coats standing around it, seen from far away", "burned"),
 ("an empty cellar room with peeling wallpaper and a single bare light bulb" + OBJ, "1918"),
 (f"an old faded family photograph in a cracked frame: {NIC}, {ALX}, four young daughters in white dresses and {ALE} in his sailor suit", "1918"),
 (f"{YUS} as an older man with a cane on a Paris street with the Eiffel Tower in the distance", "Paris"),
 ("a 1970s vinyl record with a glittering disco ball next to it" + OBJ, "1978"),
 (f"{RAS} standing in his peasant tunic, next to three small icons: a monk's hood, a red heart and a pink cake, all crossed out", "myths"),
 (f"{RAS} standing small in front of a huge golden imperial palace", "too close"),
 (f"{YOU} pointing at a big red 'SUBSCRIBE' button with a small pink cake on top of it", "subscribe"),
 (f"{YOU} sitting on a kitchen stool writing on a notepad, a pink cake next to him", "comments"),
]

# Frames reused for a neighbouring line (same scene; the note fits both lines) - saves generations.
REUSE = {58: 57, 62: 61, 63: 64, 66: 65, 70: 71, 74: 75, 76: 77, 82: 16, 84: 83, 91: 90, 93: 94, 105: 104, 106: 107, 112: 113}
SHOTS = [(p, l, d, n) for p in range(9) for l, (d, n) in enumerate(P[p])]
NEG = " Anatomically correct people: every person has exactly two arms, two hands, two legs and five fingers per hand; no extra or floating limbs."
REF = {"GRIGORI RASPUTIN (": "rasputin", "EMPRESS ALEXANDRA (": "alexandra", "TSAR NICHOLAS II (": "nicholas", "ALEXEI (": "alexei",
       "PRINCE FELIX YUSUPOV (": "yusupov", "stick-figure 'you'": "you"}
CHAR = {}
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
    if refs(i): extra += " Reference images show the named people: draw each with exactly that face, hair and clothes (younger where described)."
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
