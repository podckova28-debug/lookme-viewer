from shots import *
from edit_shots import apply
FIX = {
 78: (f"inside a gothic cathedral with tall pointed arches: {POPE} with a gentle, kind face (soft round eyes, relaxed eyebrows, small warm smile), both hands hidden inside his wide white sleeves folded at his chest, a small golden cross on his chest; a small hand-lettered parchment card 'DEC 2 1804'", "Notre Dame|the pope"),
 85: (f"{GIL} grinning, standing with both hands on his hips beside a cartoon sheet pinned flat to the wall; the sheet shows a tiny stick-figure man in a huge bicorne carving a globe-shaped pudding", "still tiny|the tiny man on the sheet"),
 95: (f"{NAP} standing proudly next to {ML}, with a soft neutral face, not touching; behind them a middle-aged stick-figure emperor with grey powdered hair in a white coat, with both hands clasped behind his back, raising his eyebrows", None),
 108: ("a watercolour map of Italy and the sea west of it showing Corsica, Sardinia south of it, and the small island of Elba between Corsica and the Tuscan coast, Elba circled in red with a tiny golden crown drawn on it; the note is written at the top right over Italy; no date card, no other props" + OBJ, "Elba|the red circle around Elba, coming from the upper right"),
 130: ("two stick-figure London gentlemen in top hats laughing with their heads thrown back and both hands clasped behind their backs, a small old broadsheet newspaper lying on a table between them with one column reading exactly '5 ft 2' and nothing on the line below", "5 ft 2!|the newspaper"),
}
apply(FIX); open('qc/redo_r4.txt','w').write(' '.join(map(str,FIX))+' ')
