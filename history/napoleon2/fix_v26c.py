from shots import *
from edit_shots import apply
FIX = {
 84: ("a sheet of paper lying flat, with a crude cartoon in black ink and watercolour: a very tiny stick-figure Napoleon in a green coat and a huge black bicorne with a tricolour cockade, only knee-high to a huge pudding that is a GLOBE (round, with beige continents Europe, Africa and the Americas drawn on it, holly on top), carving it with a big knife" + OBJ.replace("no faces, ", ""), None),
 89: (f"{NAP}, flat waistcoat with no belly, both thin ink legs starting at the bottom hem of the coat, running in panic with an open-mouthed scared face toward a plain dark-green carriage with no emblem, his hat flying off, a few white cartoon rabbits hopping after him", None),
 98: (f"on a warm summer day with green grass and a dusty road, no snow and no ice: {NAP} on a white horse at the head of a very long column of small stick-figure soldiers in shakos marching to the right toward a signpost 'RUSSIA' on the right; Napoleon nearest the signpost", None),
 99: ("ONLY three stick-figure Russian soldiers in long green coats and tall shakos walking away with their backs turned, no other people; summer fields with no snow, grey smoke rising from distant burning barns behind them", None),
}
apply(FIX); open('qc/redo_v26.txt','a').write(' '.join(map(str,FIX))+' ')
