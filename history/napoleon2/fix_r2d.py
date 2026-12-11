from shots import *
from edit_shots import apply
H = " All hands are small plain round white circles with no thumbs, no fingers and no mittens."
FIX = {
 106: ("a simple map of Europe with all of France including Brittany one flat plain blue with no symbol, big red arrows from the east, north and south pointing at France; no date card, no text other than the note, no other props" + OBJ, "everyone|the middle of France"),
 108: ("a watercolour map of Italy and the sea west of it showing Corsica, Sardinia south of it, and the small island of Elba between Corsica and the Tuscan coast, Elba circled in red with a tiny golden crown drawn on it; no date card, no other props" + OBJ, None),
 110: (f"{NAPF} standing alone on a small rocky island with one little house, his right forearm clearly bent up from the elbow to the hand at his chin with the sleeve continuous, the other arm hanging at his side." + H, None),
 116: ("four stick-figure soldiers in blue coats and tall black shakos cheering and throwing their shakos in the air." + H, None),
 118: (f"{NAPF}, bareheaded with his short dark hair visible, looking in horror at a hill where three stick-figure Prussian soldiers in black coats and black caps appear, each holding one musket; his only bicorne hat in mid-air beside him", None),
 121: (f"{YOU} at the rail of a sailing ship approaching a tiny steep rock island in a huge ocean, one hand resting on the rail, the other arm hanging at his side." + H, None),
 123: ("only a letter on a plain wooden table, addressed in big handwriting 'General Bonaparte', sealed with plain red wax; no date card, no other props" + OBJ, None),
 126: ("only a plain cloth measuring tape with no numbers, coiled beside an open doctor's notebook with a few illegible lines, on a plain table; no date card, no other props" + OBJ, None),
 127: ("only an open notebook page reading '5 pieds 2 pouces' in neat handwriting, beside two wooden rulers labelled 'FRENCH INCH' and 'ENGLISH INCH', the French one visibly longer; no date card, no other props" + OBJ, None),
 130: ("two stick-figure London gentlemen in top hats laughing, each with one hand on his belly and the other holding a small old broadsheet newspaper with a column reading '5 ft 2'." + H, None),
 134: (f"{YOUO}, his jacket with short sleeves and thin stick forearms as on the sheet, at a wooden tavern table telling a story to two stick-figure men seated on barrels holding mugs (left man green coat and brown hair, right man blue coat and blond hair), one hand held flat and level at his own shoulder height; tavern wall with a lantern." + H, None),
 135: (f"the same tavern scene: {YOUO}, his jacket with short sleeves and thin stick forearms, frowning at the wooden table while the same two men seated on barrels (left green coat and brown hair, right blue coat and blond hair) laugh at him; tavern wall with a lantern." + H, None),
}
apply(FIX); open('qc/redo_r2.txt','a').write(' '.join(map(str,FIX))+' ')
