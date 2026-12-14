from shots import *
from edit_shots import apply
J80 = JOBS75.replace("about 20: long straight dark-brown hair to the shoulders, a short beard,", "about 25: short dark-brown hair above the ears, clean-shaven, no beard,")
FIX = {
 36: (f"{JOBS75} at a busy 1974 video game workbench, holding a screwdriver, with exactly two arms, each a single unbranched line from its own shoulder to one hand; unbranded arcade cabinets with blank marquees whose screens show only a simple paddle-and-ball game or a plain blank screen." + H, None),
 42: ("a small hand-lettered date card '1976' leaning on a workbench covered with loose electronic parts" + OBJ, "1976|the date card"),
 43: (f"{WOZ} showing a bare computer board to three excited hobbyists at a club table covered only with loose boards and parts (no finished computers); the hobbyists: a boy in a cap, a bald man in a vest, a woman with a ponytail, each with two thin arms from the shoulders." + H, None),
 47: ("a 1970s electronics shop counter with an order slip reading '50 computers', shelves of radios and electronic kits behind it, a stick-figure shop owner in a short-sleeved shirt pointing at the slip with a plain round white hand; no signature." + H, None),
 50: ("five large stick-figure customers in 1977 clothes happily carrying plain brown boxes out of a store, each with thin ink-line arms and SOLID round white hands, no logos." + H, None),
 53: (f"{J80} walking barefoot through a 1980 office with beige terminals and swivel chairs, coworkers staring at his bare feet." + H, None),
 57: ("two stick-figure researchers in lab coats with small SOLID filled white round hands, shrugging next to a 1970s research computer with a tall portrait-shaped screen, a separate low keyboard and a small box mouse." + H, None),
 60: ("a small upright beige computer box with a tall narrow front, a small built-in square screen showing a simple sketch of a little house and a thin floppy slot below it, a separate keyboard and a mouse, a big price tag '$2,495', no logo" + OBJ, None),
}
apply(FIX); open('qc/redo1.txt','a').write(' '.join(map(str,FIX))+' ')
