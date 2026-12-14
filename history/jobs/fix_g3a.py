from shots import *
from edit_shots import apply
TEEN = "stick-figure teenage STEVE JOBS (as in reference image, but 16 years old: long dark hair, NO beard, no glasses, jeans and a plain t-shirt)"
FIX = {
 3: (f"{JOBS} standing on a small hill pointing at the horizon with a straight stick arm ending in a plain round white hand (no fingers), where a glowing phone, a music player and a computer float like a sunrise." + H, None),
 6: (f"{JOBS} standing with arms crossed, both hands tucked out of sight, a big red question mark above his head", None),
 12: (f"{JOBS84} scratching his head with a plain round white hand (no fingers), his other plain round hand on his hip, beside a big red question mark." + H, None),
 15: (f"{DAD} and {MUM} smiling in front of a small suburban house: the mother holds a swaddled baby with both of her own arms visible, the father has two thin stick arms, one hand on his hip and one hand resting on the mother's shoulder." + H, None),
 17: (f"{DAD} in a garage working on an old car, holding a wrench with ONE hand and resting his other hand on the car's fender, exactly two hands; {KID} watching." + H, None),
 23: (f"{TEEN} and {WOZ}, younger, shaking hands in a suburban street: two separate small round white hands touching, both with thin stick arms." + H, "1971|the two boys"),
 24: (f"{WOZ} as a teenager in a messy teenage bedroom, holding a hand-wired electronics board high above his head with pride; no computer, no monitor, no keyboard in the room." + H, None),
 30: (f"{WOZ} speaking into a telephone with a fake serious face at a workbench with the small blue box and wires, a speech bubble with a cartoon globe and the word 'VATICAN', {JOBS75} trying not to laugh; no computer, no monitor, no keyboard." + H, None),
}
apply(FIX); open('qc/redo1.txt','a').write(' '.join(map(str,FIX))+' ')
