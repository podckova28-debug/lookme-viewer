from shots import *
from edit_shots import apply
FIX = {
 4: (f"{NAP} standing beside a tall old wooden measuring rod that has one single clear horizontal tick mark labelled '169' exactly level with the top of his head (under the hat), the top of the rod only a little above it; next to a moustached French grenadier stick figure in a tall bearskin hat and blue coat with white crossbelts, no bicorne, exactly the same height", "169 cm|the tick mark labelled 169"),
 13: (f"{NAPF} sitting gloomily on a wooden crate in a bare room with a small window: thighs as single thin ink lines from the hips forward to bent knees, each lower leg ONE single thin ink line from the knee straight down into the boot top, both hands resting on top of the knees, sad face; a small grey rat on the floor looking up at him", None),
 22: (f"{BOY} looking out of the window of a small horse coach with exactly two hands: his right arm raised waving, his left hand resting on the window sill, no other hands; the coach driven by a stick-figure coachman in a brown coat and a low brown tricorne hat; a signpost 'BRIENNE'", None),
 33: (f"{MUM} and two stick-figure children standing on a stone quay looking lost; each person holds a cloth bundle from below with both arms wrapped around it, the hands at the far left and right sides of the bundle, far apart; same clothes as in the boat", None),
 50: (f"{NAPY}, with gold epaulettes and a plain round head with no ears, bareheaded with his long hair visible, riding away on a brown horse waving his only bicorne hat high in his raised hand, {JOS} waving a handkerchief from a doorway, a small hand-lettered parchment card 'MARCH 1796'", None),
 55: (f"{JOS} lounging on a sofa reading a plain book; her right arm and her left arm are both thin ink lines clearly visible over the dress, each bent at the elbow and ending in a small round white hand on one side of the book; a big pile of unopened letters on the floor beside her", None),
}
apply(FIX); open('qc/redo_r4.txt','a').write(' '.join(map(str,FIX)))
