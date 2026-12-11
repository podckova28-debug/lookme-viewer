from shots import *
from edit_shots import apply
H = " All hands are small plain round white circles with no thumbs and no fingers."
FIX = {
 71: (f"{NAPY} with exactly two arms raised defensively, being pushed backwards by two angry stick-figure politicians in long red robes who both stand on his left side, each politician with two thin arms both reaching forward." + H + " His hat is crooked", None),
 75: ("ONLY a small schoolhouse with a bell on the left and a straight new road with plain milestones numbered 12, 24, 36, 48 on the right; nothing else: no ship, no globe, no books, no compass, no maps, no date card" + OBJ, None),
 78: (f"inside a gothic cathedral with tall pointed arches: {POPE} with a gentle, kind face (soft round eyes, relaxed eyebrows, small warm smile, no frown) raising one hand in blessing; a small hand-lettered parchment card 'DEC 2 1804'", None),
 80: ("a huge simplified painting in a gold frame on a museum wall, drawn with small stick figures: inside a cathedral a standing stick-figure Napoleon in a laurel wreath raises a small crown over a kneeling stick-figure Josephine in white, the pope sits behind; robes and drapes plain; in a balcony in the centre an older stick-figure woman in black sits smiling; a measuring tape along the bottom edge reading '10 m'" + OBJ.replace("no faces, ", ""), None),
 84: ("a sheet of paper lying flat, with a crude cartoon in black ink and watercolour: a very tiny stick-figure man, only knee-high to a huge globe-shaped Christmas pudding, with two thin legs and two boots, in an enormous bicorne hat, carving the pudding with a big knife" + OBJ.replace("no faces, ", ""), None),
 85: (f"{GIL} grinning, his left hand gripping the left edge of a cartoon sheet with the thin arm clearly visible from his sleeve to the hand, the other hand holding a quill; exactly two hands; the sheet shows a tiny stick-figure man in a huge bicorne carving a globe-shaped pudding", None),
 87: (None, None), 90: (None, None),
 94: (None, "divorce|Napoleon's parchment"),
 95: (f"{NAP} standing proudly next to {ML}, with a soft neutral face, not touching; behind them a middle-aged stick-figure emperor with grey powdered hair in a white coat, shrugging with both hands out." + H, None),
}
apply(FIX); open('qc/redo_r2.txt','a').write(' '.join(map(str,FIX))+' ')
