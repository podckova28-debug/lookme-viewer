from shots import *
from edit_shots import apply
JS86 = "stick-figure STEVE JOBS (as in reference image, but about 32: short dark-brown hair, clean-shaven, no glasses, a plain black crew-neck sweater, no jacket, no bow tie, blue jeans)"
ARM = " Arms are thin single dark ink lines from the sleeves to small SOLID round white hands."
FIX = {
 63: (f"{JOBS84}, with his bow tie, talking passionately to a stick-figure businessman with neat grey hair in a light-grey suit and red tie, pointing at a starry sky; the businessman holds a plain unlabeled clear bottle of fizzy drink in ONE hand and has his other hand on his hip; exactly two hands per person." + H, None),
 69: (f"{JS86} standing in a new empty office with bare white walls and one desk." + H, None),
 70: ("a matte black cube computer on a desk with a bulky 1988 black CRT monitor with a thick case and a period keyboard, no flat screen, no logo" + OBJ, None),
 74: ("the same matte black cube computer (not glossy, sharp edges) on a stand in an empty dusty computer shop with cobwebs, a dark 1990 keyboard, no white keyboard or mouse, no logo" + OBJ, None),
 75: (f"{JS86} signing a paper and shaking hands with a stick-figure film director with a grey beard and no glasses, a film clapperboard on the desk." + H + ARM, None),
 77: (f"{JS86} sitting behind a desk with a growing pile of bills, writing another cheque." + H + ARM, None),
 80: ("a cinema with a long queue of excited stick-figure families in mid-1990s casual clothes (t-shirts, jeans, hoodies, sneakers, baseball caps) holding popcorn, a plain abstract poster on the wall." + H, None),
 81: (f"{JS86} opening a door and being buried in an avalanche of money." + H + ARM, None),
 86: (f"stick-figure STEVE JOBS (as in reference image, but in 1997: short greying dark hair, small round rimless glasses, a dark collarless shirt instead of the turtleneck, jeans) back in a big office, sitting on the edge of a desk, a big wall clock with '90 days' written under it." + H + ARM, None),
 88: (f"stick-figure STEVE JOBS (as in reference image, but in 1997: short greying dark hair, small round rimless glasses, a dark collarless shirt instead of the turtleneck, jeans) shaking hands with a stick-figure man with sandy hair, oval glasses, no beard and a pale sweater, a giant cheque reading '$150,000,000' between them." + H + ARM, "old rival|the cheque"),
}
apply(FIX); open('qc/redo1.txt','a').write(' '.join(map(str,FIX))+' ')
