from shots import *
from edit_shots import apply
IMAC = "a rounded all-in-one computer with a see-through translucent bright blue bubble-shaped case (insides visible), built-in screen, no logo"
FIX = {
 100: (f"{JOBS} at a meeting table with three stick-figure music executives in suits holding records, a price tag '99¢' in the middle; Jobs's arms are thin single dark ink lines, one arm raised in an open gesture." + H, None),
 102: (f"{JOBS} on stage holding up ONE arm with ONE small solid round white hand (no fingers), three big tally marks '| | |' floating beside it; the big screen behind him shows only three blank panels with question marks, no phone." + H, "three products?|the three marks"),
 116: (f"{WOZ} smiling and holding up the bare circuit board, {JOBS} next to him stretching one arm toward Woz, ending in a plain small solid round white hand with no finger and no thumb." + H, None),
 120: (f"{YOUO} in a garage next to {IMAC}, proudly patting it." + H, None),
 121: (f"{YOUO} in the garage pointing at the same {IMAC}, talking to two stick-figure neighbours who look unconvinced." + H, None),
}
apply(FIX); open('qc/redo1.txt','a').write(' '.join(map(str,FIX))+' ')
