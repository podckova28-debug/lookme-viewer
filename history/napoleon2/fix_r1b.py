from shots import *
from edit_shots import apply
CRADLE = "a golden imperial cradle with a pale-blue silk canopy and small golden bees on it, no fleur-de-lis"
FIX = {
 69: (f"{NAPY} in a small sailing boat waving goodbye; on the beach two plain stick-figure soldiers in blue coats stare with open mouths, each with exactly two arms: one hand at his mouth, the other at his side", "bye|the boat"),
 70: (f"{NAPY} striding through the open doors of a grand government hall with complete columns; a small hand-lettered parchment card 'NOV 1799' on the wall", "takeover|Napoleon"),
 71: (f"{NAPY} with exactly two arms raised defensively, being pushed backwards by two angry stick-figure politicians in long red robes who both stand on the same side, his hat crooked", "shoved|Napoleon"),
 72: (f"{NAPY}, but wearing a red velvet consul's coat with gold embroidery instead of his blue coat, standing proudly beside a plain wooden sign 'CONSUL'", "age 30|Napoleon"),
 74: ("a classical stone building with columns and the words 'BANQUE DE FRANCE', plain money bags marked 'F' at the door" + OBJ, "1800|the building"),
 75: ("a small schoolhouse with a bell and a new straight road with plain milestones numbered 12, 24, 36, 48 leading away" + OBJ, "schools, roads|the road"),
 76: ("a thick leather book with a plain cover titled 'CODE CIVIL' on a wooden reading stand" + OBJ, "Civil Code|the book cover"),
 77: (f"{NAP} looking unimpressed at a sign 'FIRST CONSUL', a thought bubble with a golden laurel wreath", "not enough|the thought bubble"),
 78: (f"inside a gothic cathedral with tall pointed arches: {POPE} with a gentle smiling face raising one hand in blessing; a small hand-lettered parchment card 'DEC 2 1804'", "Notre Dame|the pope"),
 79: (f"{NAP}, but bareheaded with no hat (his bicorne on a cushion beside him), placing a golden laurel crown on his own head with both hands; {POPE} with thin ink arms and hands clasped at his chest, watching with a surprised face", "himself!|the laurel crown"),
 80: ("a huge simplified painting in a gold frame on a museum wall, drawn with small stick figures: a coronation in a cathedral, and in a balcony in the centre one older stick-figure woman in black sitting and smiling; a measuring tape along the bottom edge reading '10 m'" + OBJ.replace("no faces, ", ""), "his mum's in it|the woman in the balcony"),
 81: (f"{MUM} sitting in an armchair with arms crossed (each hand tucked at the opposite elbow, exactly two hands), unimpressed face, a small signpost 'ROMA' beside her", "in Rome|the mother"),
 82: ("two lines of sailing warships with no flags firing at sea, white cannon smoke, a small hand-lettered parchment card '1805'" + OBJ, "Trafalgar|the ships"),
 84: ("a sheet of paper with a crude cartoon drawn in black ink and watercolour: a tiny stick-figure man in a huge bicorne hat carving a globe-shaped Christmas pudding with a big knife" + OBJ.replace("no faces, ", ""), "1805|the tiny man"),
 85: (f"{GIL} grinning and holding up by its edge, with a visible hand, the same cartoon sheet showing a tiny stick-figure man in a huge bicorne carving a globe-shaped pudding; quill tucked behind his ear", "still tiny|the tiny man in the cartoon"),
 87: ("a big wooden crate with its lid open and dozens of fluffy white cartoon rabbits hopping out" + OBJ.replace("no faces, ", ""), "tame!|the nearest rabbit"),
 89: (f"{NAP} running in panic with an open-mouthed scared face toward a plain dark-green carriage with no emblem, his hat flying off, a few white cartoon rabbits hopping after him", "retreat|the carriage"),
 90: ("a black bicorne hat lying on the grass surrounded by curious fluffy white cartoon rabbits sniffing it" + OBJ.replace("no faces, ", ""), "bunnies 1, emperor 0|the hat"),
 92: (CRADLE + ", empty" + OBJ, "no heir|the empty cradle"),
 93: (f"{JOS} looking sad beside {CRADLE}, empty", "no child|the empty cradle"),
 94: (f"exactly two people: {NAP} at one end of a long table and ONE {JOS} at the other end, both signing parchments, Josephine sad, dabbing one eye with a handkerchief", "divorce|the parchments"),
 95: (f"{NAP} standing proudly next to {ML}, with a soft neutral face, not touching; behind them a middle-aged stick-figure emperor with grey powdered hair in a white coat, shrugging", "age 18|Marie Louise"),
 96: (f"{NAP} beaming beside {CRADLE}, with a baby with a round white head wearing a tiny crown", "King of Rome|the baby"),
 97: ("a big red wooden sign 'MISTAKE' with an arrow pointing at a map of Europe and western Russia, Russia coloured green" + OBJ, "uh-oh|Russia on the map"),
 98: (f"{NAP} on a white horse at the head of a very long column of small stick-figure soldiers in shakos marching to the right toward a signpost 'RUSSIA' on the right; Napoleon nearest the signpost", "600,000|the long column"),
 102: ("the Moscow skyline of colourful onion domes and towers with plain gold tops, a big orange glow and smoke clouds behind it" + OBJ, "fire|the glow"),
}
apply(FIX); print(len(FIX))
