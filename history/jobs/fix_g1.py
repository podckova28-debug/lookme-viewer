from shots import *
from edit_shots import apply
JOBS97 = "stick-figure STEVE JOBS (as in reference image, but in 1997: short greying dark hair, small round rimless glasses, a dark collarless shirt instead of the turtleneck, jeans)"
TEEN = "stick-figure teenage STEVE JOBS (as in reference image, but 16 years old: long dark hair, NO beard, no glasses, jeans and a plain t-shirt)"
YOUP = "stick-figure 'you' (as in reference image: short ginger hair, same face) wearing striped pyjamas, no badge"
YOUPO = "stick-figure 'you' (as in reference image, but older with greying ginger hair) wearing a plain blue dressing gown, no badge"
J79 = JOBS75.replace("about 20: long straight dark-brown hair to the shoulders, a short beard,", "about 24: shorter dark-brown hair, no beard,")
FIX = {
 7: ("four small picture frames in a row: a baby rattle, an old telephone, a cardboard box being carried out of an office, a small white pocket music player" + OBJ, "the story|the picture frames"),
 10: (f"{YOUP}, sleepily answering a ringing beige 1980s desk phone at night in a small bedroom, an alarm clock showing 2:00, a small lit lamp." + H, "2 a.m.|the alarm clock"),
 11: (f"{JOBS84} standing in a corporate hallway while two grey-haired stick-figure businessmen in light-grey suits whisper behind his back." + H, None),
 23: (f"{TEEN} shaking hands with {WOZ}, younger, in a suburban street." + H, None),
 31: ("a big old-fashioned bedroom at night with a white papal skullcap hanging on the bedpost, slippers by the bed, a little 'Zzz' cloud, a telephone ringing on the bedside table" + OBJ, None),
 36: (f"{JOBS75} at a busy 1970s video game workbench among unbranded arcade cabinets with blank marquees, holding a screwdriver." + H, "Atari|Steve Jobs"),
 37: (f"{JOBS75} alone at the workbench at night under a single lamp, a little green stink cloud around him, a crescent moon in a small window, a coworker leaving and holding his nose." + H, "night shift|the stink cloud"),
 45: (f"{JOBS75} handing car keys to a buyer next to an old orange-and-white camper van with no emblem or badge on the front, {WOZ} handing over a pocket calculator." + H, None),
 46: (f"{JOBS75} holding a whole round red apple, NOT bitten, no leaf, smiling, apple trees behind him." + H, None),
 53: (f"{JOBS75}, with shorter hair and no beard, walking barefoot through a 1980 office with beige terminals and swivel chairs, coworkers staring at his bare feet." + H, None),
 54: (f"{J79} arriving at a low 1970s concrete research building with a plain sign 'RESEARCH LAB', a date card '1979'." + H, None),
 55: ("a 1970s computer with a screen showing little picture icons and windows, and a small rectangular mouse on a cord" + OBJ, None),
 56: (f"{J79} staring at a computer screen with his mouth wide open, little sparkles around his head." + H, None),
 58: (f"{J79} running out of the building clutching a notebook full of sketches of windows and a mouse." + H, None),
 60: ("a small beige all-in-one computer with a built-in screen showing a simple sketch of a little house, a mouse next to it, a big price tag, no logo" + OBJ, None),
 62: ("a stick-figure businessman with neat grey hair, a light-grey suit and a red tie standing next to a soft drinks crate full of plain unlabeled bottles." + H, None),
 63: (f"{JOBS84}, with his bow tie, talking passionately to a stick-figure businessman with neat grey hair in a light-grey suit and red tie, pointing at a starry sky; the businessman holds a plain bottle of fizzy drink." + H, None),
 64: (f"a stick-figure businessman with neat grey hair in a light-grey suit and red tie shaking hands with {JOBS84}, who wears his bow tie, both smiling." + H, None),
 65: (f"a stick-figure businessman with neat grey hair in a light-grey suit and three stick-figure board members around a long table, all looking stern at {JOBS84} standing alone." + H, None),
 68: (f"{YOU} at an office window watching sadly, one hand on the glass; far below in the car park a small {JOBS84} walks away carrying a cardboard box." + H, "you|the engineer"),
 69: (f"{JOBS84}, now in a black sweater instead of the suit, standing in a new empty office with bare white walls and one desk." + H, "Next|the empty desk"),
 75: (f"{JOBS84}, in a black sweater, signing a paper and shaking hands with a stick-figure film director with a grey beard and no glasses, a film clapperboard on the desk." + H, None),
 76: ("a small studio building with a plain sign showing a simple film reel, no lamp, no characters" + OBJ, "Pixar|the sign"),
 85: (f"{JOBS97} stepping out of the black cube box like a jack-in-the-box, grinning." + H, None),
 86: (f"{JOBS97} back in a big office, sitting on the edge of a desk, a big wall clock with '90 days' written under it." + H, None),
 87: (f"{JOBS97} drawing a simple grid of four squares on a whiteboard and crossing out a long list of other products." + H, None),
 88: (f"{JOBS97} shaking hands with a stick-figure man with sandy hair, oval glasses, no beard and a pale sweater, a giant cheque reading '$150,000,000' between them." + H, None),
 96: (f"{YOUPO} answering a ringing cordless phone at night in a different room with a sofa, an alarm clock showing 2:00." + H, "2 a.m. (again)|the alarm clock"),
 99: ("a small white music player with a round scroll wheel and four small buttons around it, white earphones, no logo" + OBJ, None),
 117: ("a computer mouse, an old phone and a small portable cassette player on a table, each with a little tag reading 'not him'" + OBJ, None),
}
apply(FIX)
