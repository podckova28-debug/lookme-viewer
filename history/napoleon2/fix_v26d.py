from shots import *
from edit_shots import apply
HAIR = ", with short DARK-BROWN hair (no grey or white hair, no whisker lines, no wrinkles)"
FIX = {
 103: (f"{NAPF}{HAIR}, sitting at a table, one hand resting on the table with small motion lines showing drumming, the other arm resting flat on the table; small plain round white hands with no fingers; a clock on the wall, an empty letter tray", None),
 110: (f"{NAPF}{HAIR}, hands clasped behind his back, inspecting a row of five small short-haired goats with curved horns and little beards (clearly goats, not llamas) lined up like soldiers, and three small stick-figure island villagers in simple peasant clothes watching from beside a little house", None),
 111: (f"{NAPF}{HAIR}, tapping his foot next to a plain wall calendar hanging on a wall, ten torn-off pages lying on the floor", None),
 113: ("ONLY four stick-figure soldiers in blue coats and tall black shakos standing in a row, no other people; every soldier holds his musket upright with both small solid round white hands, no pointing fingers; serious faces", "stop him!|the row of soldiers"),
 116: ("four bareheaded stick-figure soldiers in blue coats cheering with arms raised, exactly four shakos flying in the air above them; all hands are small SOLID filled white round circles (not rings)", "switched|the cheering soldiers"),
 134: (f"{YOUO}, his jacket with short sleeves and thin stick forearms, standing behind the centre of a wooden tavern table telling a story, one hand held flat and level at his own shoulder height; on the left a seated man in a green coat with brown hair and on the right a seated man in a blue coat with blond hair, each sitting on a barrel with exactly two hands: one holding a mug, the other resting on his knee; tavern wall with a lantern. All hands are small solid round white circles with no fingers", None),
 135: (f"the same tavern scene: {YOUO}, his jacket with short sleeves and thin stick forearms, standing behind the centre of the wooden table, frowning; on the left the seated man in a green coat with brown hair and on the right the seated man in a blue coat with blond hair (no wig), both on barrels, laughing at him, each holding a mug with one hand and the other hand on his knee; tavern wall with a lantern. All hands are small solid round white circles with no fingers, not rings", None),
}
apply(FIX); open('qc/redo_v26.txt','a').write(' '.join(map(str,FIX))+' ')
