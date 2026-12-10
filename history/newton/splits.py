# Extra frames for pace (user: "добавь ещё кадров для динамики"): every narration line longer than ~3 s gets a second picture.
# k -> (anchor word, occurrence, pre, description, note). The cut happens at the start of the anchor word (found with
# word timestamps). pre=False: the original frame shows first and the new one from the anchor on; pre=True: the new frame
# shows first and the original takes over at the anchor. Files: frames/fNNNb.png.
from shots import *


S = {
1: ("it's", 1, False, f"{YOU} sneaking down a narrow London street of timber houses at night with a lantern, a small wooden sign '1698' on a wall", "1698"),
2: ("half", 1, False, "a balance scale: one pan with a small pile of good silver coins, the other with a much bigger pile of fake and clipped coins marked with little red crosses" + OBJ, "half!"),
4: ("and", 1, False, "a stick-figure judge in a long white judge's wig and red robe squinting at a coin held upside down, very confused, a question mark above his head", "judges"),
6: ("he", 2, False, f"{NEWTON} in a silly disguise (big fake black beard and a floppy sailor hat) sitting in a tavern corner with a mug, secretly listening; a small hanging tavern sign", "taverns"),
7: ("and", 1, False, "a thick open notebook full of tiny neat handwriting, a quill and an inkpot, a candle" + OBJ, "everything"),
9: ("and", 1, False, f"{YOU} frozen at his workbench, looking over his shoulder in fear at a big grey shadow of a man in a long curly wig on the wall", "uh-oh"),
11: ("and", 1, False, f"{NEWTON} sitting under an apple tree with a thought bubble above his head containing the word 'GRAVITY!' and a falling apple", "eureka?"),
12: ("rational", 1, False, "a perfectly balanced brass scale next to a neat stack of books and a single candle" + OBJ, "rational?"),
15: ("or", 1, True, f"{NEWTON} laughing so hard he holds his belly with both hands, tears of laughter", "laugh?"),
16: ("started", 1, False, f"{NEWTON} and {LEIB} duelling with two giant feather quills like swords, ink drops flying", "nastiest"),
17: ("woolsthorpe", 1, True, "a sprig of holly, a lit Christmas candle and a small parchment reading '25 Dec 1642'" + OBJ, "Christmas"),
18: ("his", 1, True, "a tiny newborn stick-figure baby wrapped in a white cloth lying in a big old wooden cradle that is far too big for him", "tiny"),
20: ("he", 1, False, "a small old stone headstone reading 'OCT 1642' with a few wild flowers in front of it" + OBJ, "3 months"),
21: ("his", 1, True, f"{BOY} aged three standing in a farmyard holding a small wooden toy horse", "age 3"),
25: ("threatening", 1, False, f"{TEEN} with a furious face and clenched round fists, a thought bubble above his head showing a tiny house with little flames", "angry"),
26: ("and", 1, False, f"{BOY} kneeling at a little workbench hammering together a small wooden cart, tools and wood shavings around him", "building"),
28: ("that", 1, True, f"{BOY} at dusk tying a small glowing paper lantern to the tail of a big paper kite", "his kite"),
30: ("the", 1, False, "a few sheep wandering out through an open farm gate and down a country lane" + OBJ, "the sheep"),
33: ("by", 1, True, f"{TEEN} in a Cambridge courtyard looking worried at three small coins in his round white palm", "poor"),
35: ("and", 1, False, f"{TEEN} sitting happily between tall stacks of books with labels 'GALILEO', 'DESCARTES', 'KEPLER', reading", "everything"),
36: ("to", 2, False, "an open notebook with a simple drawing of an eye in profile and three small coloured rings next to it, a quill" + OBJ, "circles!"),
38: ("the", 1, False, "a stick-figure plague doctor in a long black coat and a beaked mask walking alone down an empty street with closed shutters", "the plague"),
40: ("he", 1, True, "an hourglass next to a calendar with many months crossed out, '18 MONTHS' written on it" + OBJ, "18 months"),
44: ("and", 1, False, f"{NEWTONY} sitting on a garden bench watching a red apple fall from a tree a few steps away, his head untouched", "watching"),
47: ("when", 1, False, f"{NEWTON} looking very old, wearing a small laurel wreath on his wig, admirers' letters and medals piled around him", "famous"),
48: ("and", 1, False, f"{NEWTONY} under the apple tree smiling, a red apple lying on the grass beside him, a little crossed-out drawing of a bump", "no bump"),
49: ("he", 1, True, "the stone gatehouse of Trinity College, Cambridge, with towers and a coat of arms" + OBJ, "Cambridge"),
50: ("with", 1, False, "a simple cut-away diagram of a short reflecting telescope: a curved mirror at the bottom of the tube, light rays bouncing to a small flat mirror and out to a side eyepiece" + OBJ, "mirror"),
52: ("sometimes", 1, True, f"{NEWTONY} lecturing in front of a big sheet covered in tangled diagrams, words flying out of his mouth, looking pleased", "too hard"),
56: ("he", 1, True, "a letter titled 'CRITICISM' covered in red ink corrections, crumpled at the edges" + OBJ, "criticism"),
57: ("a", 1, False, "the meeting room of the Royal Society: a long table with a brass air pump, a globe and scientific instruments, a mace on the table" + OBJ, "Royal Society"),
58: ("until", 1, False, f"{NEWTONY} sitting on a locked wooden chest labelled 'OPTICKS', arms crossed, tapping his foot, an hourglass beside him", "waiting"),
60: ("the", 1, True, "a night sky drawn in ink on white paper: a bright comet with a long tail, a few stars, a small parchment '1684'" + OBJ, "1684"),
62: ("i've", 1, False, f"{NEWTONY} pulling an old dusty sheet of calculations out of a messy drawer with a smug face", "already done"),
63: ("newton", 1, False, f"{NEWTONY} writing furiously by candlelight, many melted candle stubs and towers of pages around him", "writing"),
65: ("for", 1, True, "a thick old book with the title 'PRINCIPIA' and '1687' on the cover, lying open" + OBJ, "Principia"),
70: ("a", 1, True, f"{NEWTONY} secretly writing in a notebook full of strange alchemy symbols by candlelight", "secret notes"),
71: ("and", 1, False, "a glowing red stone on a small velvet cushion with little sparkles" + OBJ, "the stone"),
72: ("and", 1, False, "an old globe with a small parchment label 'THE END?' and a candle burning low" + OBJ, "the end?"),
75: ("it's", 1, False, "a small glass flask labelled 'Hg' with shiny silver drops of mercury beside it" + OBJ, "mercury"),
78: ("myth", 1, True, "an alchemist's brick furnace with a bubbling flask giving off green smoke" + OBJ, "rational?"),
79: ("he", 1, False, "the Tower of London by the River Thames with small boats, old London houses behind; no dome" + OBJ, "London"),
80: ("warden", 1, False, "the stone gateway of the Royal Mint with a wooden sign 'ROYAL MINT' and a pile of silver coins" + OBJ, "the Mint"),
81: ("nobody", 1, False, "two stick-figure gentlemen in short brown wigs sipping tea and laughing, one pointing at an empty desk with a sign 'WARDEN'", "nobody"),
84: ("and", 1, False, "a small iron pot of molten silver pouring into a bar mould, a little fire under it" + OBJ, "melted"),
85: ("and", 1, False, "a horse cart loaded with sacks of shiny new silver coins rolling out of a stone gateway" + OBJ, "every coin"),
88: ("he", 2, False, f"{NEWTON} in disguise (big fake black beard, floppy sailor hat) sneaking in through a tavern door under a hanging sign", "taverns"),
89: ("and", 1, False, f"{NEWTON} sitting across a small table from a nervous stick-figure suspect in a stone cell, pointing a quill at him", "questions"),
91: ("he", 1, True, "a stack of arrest warrants with red wax seals and a quill" + OBJ, "2 years"),
94: ("and", 1, False, f"{CHAL} smugly holding up a paper 'I CAN RUN IT BETTER', thumb pointing at himself", "run it better"),
96: ("witnesses", 1, False, "three nervous stick-figure witnesses in plain coats standing in a row holding their hats", "witnesses"),
97: ("begging", 1, False, "a folded letter with a broken wax seal and the visible words 'Dear Sir, have mercy'" + OBJ, "mercy"),
99: ("and", 1, False, "an empty wooden gallows on a bare hill at dawn, crows in the sky; no people" + OBJ, "sentenced"),
101: ("and", 1, True, "a candle just snuffed out next to a small paper with the words 'R. HOOKE 1703'" + OBJ, "Hooke dies"),
102: ("he", 1, True, "a wooden printing press printing pages that show a prism and a rainbow" + OBJ, "printing"),
103: ("sir", 1, False, f"{NEWTON} standing proudly under a ribbon banner 'SIR ISAAC NEWTON', chin up, smiling", "Sir"),
105: ("a", 1, True, "a German town with half-timbered houses, a church spire and a small wooden sign 'GERMANY'" + OBJ, "Germany"),
106: ("says", 2, False, f"{LEIB} proudly pointing at a page dated '1675' with a big grin", "first!"),
108: ("they", 1, True, "a tall stack of history books with bookmarks and a magnifying glass" + OBJ, "historians"),
109: ("is", 1, False, f"{LEIB} smiling and holding up a page with 'dy/dx' written large", "his"),
110: ("the", 1, True, "a parchment with a wax seal reading 'ROYAL SOCIETY 1712'" + OBJ, "1712"),
112: ("isaac", 1, True, "a printed report titled 'COMMERCIUM EPISTOLICUM' with the line 'Author: ?'" + OBJ, "the report"),
113: ("and", 1, True, f"{NEWTON} smiling, handing a bag of gold coins to a stick-figure clerk at a counter with a sign 'SOUTH SEA COMPANY'", "invests"),
116: ("he's", 1, False, "an empty armchair by a cold fireplace with a long light-grey periwig resting on its seat, a candle just blown out" + OBJ, "the end"),
121: ("he", 2, False, f"{NEWTON} whispering behind his hand to three stick-figure committee men in short brown wigs, winking", "made sure"),
122: ("how", 1, False, "a simple diagram of the Sun with planets on elliptical orbits, the Moon around the Earth, an apple falling" + OBJ, "orbits"),
123: ("hunting", 1, False, f"{YOU} running away down a narrow alley in panic, looking back over his shoulder, coins falling from his pocket", "run!"),
}


def request_b(k, model="gpt_image_2_5", quality="low"):
    """Same prompt machinery as shots.request, with the split frame's description and note (note in black ink)."""
    import shots
    anchor, occ, pre, d, n = S[k]
    p, l, _, _ = shots.SHOTS[k - 1]
    shots.SHOTS[k - 1] = (p, l, d, n)
    try:
        r = shots.request(k, model=model, quality=quality)
    finally:
        shots.SHOTS[k - 1] = (p, l, ORIG[k][0], ORIG[k][1])
    r["params"]["prompt"] = r["params"]["prompt"].replace("Handwritten marker note", "Handwritten black-ink marker note")
    return r


import shots as _s
ORIG = {k: (_s.SHOTS[k - 1][2], _s.SHOTS[k - 1][3]) for k in S}

if __name__ == "__main__":
    import json
    print(len(S), "split frames")
    json.dump({"reqs": [request_b(k) for k in sorted(S)]}, open("/tmp/claude-0/-home-user-lookme-viewer/affc662e-abb6-58d9-acf8-69d7acdec6d3/scratchpad/nwt/splits.json", "w"))
