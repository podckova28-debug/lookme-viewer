from shots import *
from edit_shots import apply
H = " All hands are small plain round white circles with no thumbs, no fingers and no mittens."
FIX = {
 34: (f"{NAPY}, plain coat with no epaulettes, at a small desk writing with a quill; on the desk a parchment with the word 'Buonaparte' spelled correctly with one bold horizontal line through its middle" + H, "new name|the crossed-out word"),
 36: (f"{NAPY} on a hilltop holding a brass spyglass with one visible hand, the other arm at his side, looking at a harbour far below; behind him two different old stick-figure French generals in dark-blue coats (one tall and thin with a grey wig, one short and round with a white wig), each with two legs and two black boots, standing behind a drum with a map on it, both hands flat on the map." + H, None),
 38: ("sailing warships with no flags or pennants leaving a harbour in a hurry, small puffs of cannon smoke from French guns on a bare hilltop; no date card, no books, no map, no other objects" + OBJ, None),
 43: (f"a ballroom with a candelabra: {JOS} with exactly two hands, one holding a fan and the other resting at her waist, smiling; {NAPY} turned towards her, staring at her open-mouthed and smitten." + H, None),
 44: (f"{JOS} smiling sweetly; her right arm, a thin line running from her shoulder straight into a round white hand, grips the top edge of a very long unrolled paper bill from the front; the bill trails onto the floor." + H, None),
 50: (f"{NAPY}, with gold epaulettes and a plain round head with no ears, riding away on a brown horse waving his hat, {JOS} waving a handkerchief from a doorway, a small hand-lettered parchment card 'MARCH 1796'", None),
 53: ("a plain wooden cart loaded with gold coins, a framed landscape painting and a fully clothed white marble Roman statue of an emperor in a toga with both arms" + OBJ, None),
 55: (f"{JOS} lounging on a sofa reading a plain book with exactly two hands, one on each side of the book, each attached to a thin arm line; a big pile of unopened letters on the floor beside her." + H, None),
 59: ("an old watercolour map of the Mediterranean with only the labels 'FRANCE' and 'EGYPT' and exactly one dotted line from France to Egypt with two small sailing ships on it; a small hand-lettered parchment card '1798'; nothing else on the page" + OBJ, "1798|the middle of the dotted line"),
 63: ("sailing warships with bare mastheads (no flags, no pennants) in a bay at dusk, several burning and sinking with big splashes and smoke, other ships intact in the background; no date card" + OBJ, None),
 64: (f"{NAPY} sitting on a sand dune with his chin on one hand and the other hand resting flat on his knee, legs from the hips into the boots, a camel standing beside him." + H, None),
 65: ("two plain stick-figure soldiers in blue coats with white crossbelts and no epaulettes, each with two thin ink-line arms from his own shoulders and two round white hands gripping the near edges of a big dark stone slab, lifting it out of the sand; the slab has three bands: little hieroglyph pictures on top, squiggly script in the middle, Greek letters at the bottom", None),
 69: (f"{NAPY} in a small sailing boat waving goodbye; on the beach two plain stick-figure soldiers in blue coats and plain black bicornes, no epaulettes, stare with open mouths, each with exactly two arms: one hand at his mouth, the other at his side." + H, "bye|the boat"),
 70: (f"{NAPY} striding through the open doors of a grand government hall with complete columns; a small hand-lettered parchment card 'NOV 1799' on the wall; no white patches", "takeover|Napoleon's coat"),
}
apply(FIX); open('qc/redo_r3.txt','w').write(' '.join(map(str,FIX)))
