from shots import *
from edit_shots import apply
FIX = {
 14: (f"{NAPF}, with a short DARK-BROWN hair lock on the forehead exactly as in the previous frame (no grey or white hair, no cheek lines, no wrinkles), small round belly under the white waistcoat, shrugging with both palms up, each hand attached to its own sleeve, puzzled face, a big red question mark floating beside him", None),
 19: ("STILL LIFE WITH NO PEOPLE AT ALL (no mother, no father, no adults): only a plain wooden cradle (no eagle, no emblem) with a grumpy stick-figure baby with a round white head inside, and a name board on the cradle reading 'NAPOLEONE DI BUONAPARTE'", None),
 28: (f"{TEEN}, with gold epaulettes on his artillery coat, shrugging with both hands as small FILLED plain white round circles (not rings), beside a long list of French surnames (Dupont, Lefevre, Moreau, Martin...) pinned to a board, the name 'Buonaparte' circled with four names below it", None),
 33: (f"{MUM} in a black dress with no shawl, and two stick-figure children: a boy in a dark-green coat, bareheaded with curly brown hair, and a girl in a cream bonnet with a red ribbon, a cream floral shawl and a red skirt; all three standing on a stone quay looking lost, each holding a cloth bundle from below with both arms wrapped around it", None),
}
apply(FIX); open('qc/redo_v26.txt','a').write(' '.join(map(str,FIX))+' ')
