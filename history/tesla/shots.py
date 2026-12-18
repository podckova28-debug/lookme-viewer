# Nikola Tesla storyboard (old Legends Retold comic format, rules in qc/PIPELINE_COMIC.md): (part, line, frac, description).
# Rules learned on Blackbeard: the hero is in most frames, characters move from frame to frame, close and medium shots,
# wide shots only to open a scene, one map at most per chapter, every line shows an action or an emotion.
# A frame starts at `frac` of its line. Recurring people are named "(as in the sheet)" -> their reference image.
import re, os
T = "Nikola Tesla (as in the sheet)"            # 1882-1915, age 26-59
TO = "old Nikola Tesla (as in the sheet)"       # 1920s-1943
TY = "teenage Nikola Tesla (as in the sheet)"   # 1873-1878, age 17-22
ED = "Thomas Edison (as in the sheet)"
WH = "George Westinghouse (as in the sheet)"
JPM = "J.P. Morgan (as in the sheet)"
FATHER = "his father Milutin, a Serbian Orthodox priest of about 45 with a long dark beard, black cassock and round black priest's hat"
MOTHER = "his mother Djuka, a woman of about 40 in a dark peasant dress and a white headscarf"
BOY = "seven-year-old Nikola, a thin boy with black hair parted in the middle"
MARCONI = "Guglielmo Marconi, a slim clean-shaven man of 27 with neatly combed dark hair and a light grey suit"
MAID = "a hotel maid of about 30 in a black dress and white apron"
S = [
 # c00 cold open: room 3327, January 1943
 ("c00",0,0,f"a hotel corridor in 1943 with patterned carpet, a maid in a black dress and white apron walking toward a door numbered '3327' with a key in her hand"),
 ("c00",1,0,f"close-up of {MAID} opening the door '3327' slowly, a worried look on her face"),
 ("c00",1,.55,f"{MAID} standing in the doorway of a dim hotel room, frozen, hand on her mouth, looking at a bed out of frame"),
 ("c00",2,0,f"{TO} lying peacefully in a hotel bed in pyjamas under a white blanket, eyes closed, hands folded, heavy curtains half drawn, winter light, calm, no illness shown"),
 ("c00",3,0,"close-up of an unpaid hotel bill on a bedside table next to round wire spectacles and a black bowler hat"),
 ("c00",4,0,"a row of grey pigeons and one white pigeon sitting on a snowy hotel windowsill, looking in through the glass"),
 ("c00",5,0,"two men in long dark overcoats and fedora hats carrying boxes of papers and notebooks out of a hotel room"),
 ("c00",5,.55,"close-up of a gloved hand closing a cardboard box full of yellowed notebooks with diagrams of coils"),
 ("c00",6,0,f"{T} standing in his laboratory holding up a glowing wireless lamp in his bare hand, his face lit by its light, calm and proud"),
 ("c00",7,0,f"{T} sitting calmly in a chair reading a notebook while giant blue electric sparks arc over his head from a huge coil"),
 ("c00",7,.55,f"{T} standing at the foot of a thundering waterfall, looking up at it, his coat blowing in the spray"),
 ("c00",8,0,f"{TO} alone on a park bench in winter feeding pigeons from a paper bag, his coat too big for him"),
 ("c00",9,0,f"heroic portrait of {T} in front of a dark sky full of electric lightning, looking straight at the viewer"),
 # c01 the storm: 1856-1875
 ("c01",0,0,"a small mountain village at night in 1856, a church and wooden houses, a summer thunderstorm with lightning over the peaks"),
 ("c01",1,0,"a midwife holding a newborn baby wrapped in white cloth in a candlelit village room, lightning flashing in the window"),
 ("c01",2,0,f"{FATHER} standing at a church lectern reading from a large book, candlelight"),
 ("c01",2,.55,f"{FATHER} placing his hand on the head of {BOY}, the boy looking down unhappily"),
 ("c01",3,0,f"{MOTHER} at a wooden table carving a small wooden kitchen tool with a knife, {BOY} watching her hands with fascination"),
 ("c01",3,.6,f"{MOTHER} sitting by the fire telling a story from memory, eyes closed, {BOY} listening beside her"),
 ("c01",4,0,f"a smiling boy of about 12 with dark hair, Dane, riding a beautiful grey Arabian horse, {BOY} watching him from the fence with admiration"),
 ("c01",5,0,f"{FATHER} and {MOTHER} standing at a small grave with a wooden cross on a green hillside, {BOY} between them holding his mother's hand, all heads bowed"),
 ("c01",6,0,f"close-up of {BOY} in a dark bedroom, eyes wide open, bright white flashes of light floating in front of his face"),
 ("c01",6,.55,f"{BOY} reaching out a hand toward a glowing imaginary machine made of light floating in the dark room"),
 ("c01",7,0,f"{TY} lying pale and sweating in a narrow bed under a blanket, eyes half closed, a candle on the chair"),
 ("c01",8,0,f"{TY} in bed weakly holding the hand of {FATHER} who sits beside him"),
 ("c01",8,.6,f"close-up of {TY} in bed whispering with determination, looking up at his father"),
 ("c01",9,0,f"close-up of {FATHER} with tears in his eyes, nodding slowly"),
 ("c01",10,0,f"{TY} standing by an open window in morning sunshine, healthy again, breathing deeply, smiling"),
 # c02 the vision: Graz 1875 - Budapest 1882
 ("c02",0,0,f"{TY} walking through the arched entrance of a grand stone polytechnic school in 1875, carrying books, looking up at the building"),
 ("c02",1,0,f"{TY} studying at a desk piled with books by candlelight in a small student room, a clock on the wall showing three o'clock"),
 ("c02",1,.6,f"{TY} still at the same desk late at night, exhausted, rubbing his eyes, the candle almost burnt down"),
 ("c02",2,0,"a stern bearded professor of about 50 writing a letter at his desk, frowning"),
 ("c02",3,0,f"{TY} in a lecture hall pointing at a direct current machine on the demonstration table that throws bright sparks from its brushes"),
 ("c02",4,0,"the stern bearded professor of about 50 at the blackboard turning to the class with a mocking smile, one finger raised"),
 ("c02",4,.5,f"close-up of {TY} sitting in the lecture hall, jaw clenched, staring back at the professor with quiet determination"),
 ("c02",5,0,f"{TY} at a smoky café table playing cards with older men, a pile of coins in the middle, his face tense"),
 ("c02",5,.55,f"{TY} walking away down a road alone with a small suitcase, head down, the school behind him"),
 ("c02",6,0,f"{T} in a telegraph office in Budapest working at a switchboard full of wires, 1882"),
 ("c02",7,0,f"{T} walking in a city park at sunset with a friend, a young man in a brown suit and bowler hat, trees and a path"),
 ("c02",7,.5,f"{T} reciting a poem with an open hand raised to the sunset, his friend listening"),
 ("c02",8,0,f"close-up of {T} stopping suddenly on the park path, eyes wide, frozen"),
 ("c02",8,.5,f"{T} crouching and drawing a motor diagram in the sand of the path with a stick, his friend bending over to look"),
 ("c02",9,0,"close-up of a drawing in the sand of a round motor with coils and curved arrows showing rotation, a stick resting on it"),
 ("c02",9,.55,f"close-up of {T}'s face lit from below by a glowing ring of rotating blue light, ecstatic"),
 ("c02",10,0,f"{T} standing up in the park holding the stick, smiling at his friend with burning eyes"),
 # c03 the four cents: New York 1884, Edison
 ("c03",0,0,f"{T} standing at the rail of a steamship in 1884, looking at the approaching Manhattan skyline, holding his hat"),
 ("c03",1,0,f"{T} on a busy New York pier emptying his pockets, a few coins, a small book of poems and an envelope in his open palms"),
 ("c03",2,0,f"close-up of {T} holding a letter in an envelope, the name 'EDISON' written on it"),
 ("c03",3,0,f"{ED} in his workshop surrounded by direct current dynamos and light bulbs, arms crossed, looking sceptical"),
 ("c03",3,.55,f"{ED} shaking his head while {T} gestures eagerly with a drawing of a motor"),
 ("c03",4,0,f"{ED} pointing at a broken dynamo on the workshop floor while {T} rolls up his sleeves"),
 ("c03",5,0,f"{T} working on a big dynamo by lamplight at night, sleeves rolled up, oil on his hands, focused"),
 ("c03",5,.55,f"{T} asleep for a moment on a workbench among tools, the workshop dark"),
 ("c03",6,0,f"{ED} leaning on a dynamo and saying something to {T} with a sly grin, holding up five fingers"),
 ("c03",7,0,f"{T} pulling a lever, the dynamo humming and light bulbs glowing brightly around him, proud"),
 ("c03",8,0,f"{T} standing in front of {ED}'s desk with his hand open, {ED} leaning back in his chair laughing loudly"),
 ("c03",8,.55,f"close-up of {T}'s face, cold and offended, the laughing Edison blurred behind him"),
 ("c03",9,0,f"{T} putting on his hat and walking out of the workshop door without looking back, {ED} watching him go"),
 # c04 the ditch: 1885-1888, Westinghouse
 ("c04",0,0,f"{T} in a small rented workshop proudly showing a glowing arc lamp to two businessmen in top hats"),
 ("c04",1,0,f"the two businessmen in top hats pointing to the door, {T} standing between them holding an empty pay envelope"),
 ("c04",2,0,f"{T} in a worn coat digging a ditch with a pick in a snowy New York street, other workers around him, 1886"),
 ("c04",2,.6,f"close-up of {T}'s cold hands gripping the pick handle, his breath steaming"),
 ("c04",3,0,f"{T} sitting on the edge of the ditch at dusk, exhausted, staring at his blistered palms"),
 ("c04",4,0,f"a stocky foreman with a red beard and a flat cap listening to {T} who draws a motor in the snow with his finger"),
 ("c04",4,.55,f"{T} in a clean suit shaking hands with two investors in an office, the foreman smiling behind them"),
 ("c04",5,0,f"{T} on a lecture stage in 1888 beside a working alternating current motor with spinning copper parts, speaking to a hall of engineers"),
 ("c04",6,0,f"{WH} arriving at the door of {T}'s laboratory, hat in hand, looking with great interest at a spinning motor on the workbench"),
 ("c04",7,0,f"{WH} and {T} shaking hands across a desk covered with patent drawings, both smiling"),
 ("c04",7,.5,f"close-up of {WH} pushing a signed contract and a cheque across the desk toward {T}"),
 ("c04",8,0,f"{T} in an elegant new tailcoat and top hat dining alone in a luxurious restaurant, white tablecloth, a waiter bowing"),
 ("c04",9,0,f"{ED} in his workshop reading a newspaper, crumpling it angrily"),
 # c05 the war of the currents: 1888-1893
 ("c05",0,0,f"{ED} and {T} on opposite sides of the frame facing each other, a crackling line of electricity between them"),
 ("c05",1,0,f"{ED} standing beside a direct current dynamo, a row of short street lamps behind him"),
 ("c05",1,.55,f"{WH} and {T} standing together beside an alternating current generator, long power lines behind them"),
 ("c05",2,0,f"{ED} at a podium in front of a crowd, pointing at a poster with a lightning bolt and a skull"),
 ("c05",3,0,"a crowd of men in bowler hats in a lecture hall recoiling in shock, faces only, the stage is out of frame"),
 ("c05",4,0,"an empty wooden chair with leather straps and wires in a bare prison room, seen from the doorway, nobody in it"),
 ("c05",5,0,f"{T} walking onto a stage in a white tie and tailcoat, a huge coil behind him, the audience leaning forward"),
 ("c05",6,0,f"{T} on stage with bright electric sparks dancing over his body and clothes, calm and smiling"),
 ("c05",6,.55,f"close-up of {T} holding a glowing light bulb in his bare hand, no wires attached, the audience gasping behind him"),
 ("c05",7,0,f"{WH} and {T} studying blueprints of a grand exhibition with white palaces, 1893"),
 ("c05",8,0,f"{WH} shaking hands with a fair official while {T} stands smiling beside them"),
 ("c05",8,.5,"a white palace of the 1893 World's Fair at night, glowing with thousands of light bulbs, reflected in a lagoon"),
 ("c05",9,0,f"{T} and {WH} standing among a happy crowd in 1890s clothes at night under strings of light bulbs, looking up"),
 ("c05",10,0,f"{ED} alone in his dark workshop, a single lamp, looking at a defeated chess board"),
 ("c05",11,0,f"{TO} alone in a dark hotel room by the window at night, looking out, a pigeon on the sill"),
 # c06 the falls: 1895-1897
 ("c06",0,0,f"{T} at a drawing table covered with plans of a power plant, engineers around him listening"),
 ("c06",1,0,f"{T} standing on a rock at Niagara Falls with engineers, pointing at the water, spray in the air"),
 ("c06",1,.55,"inside a power house of 1895: a row of huge round generators with workers standing beside them"),
 ("c06",2,0,f"close-up of {T}'s hand pulling a big lever on a switchboard, a gauge needle jumping"),
 ("c06",2,.5,"a city street of 1896 at night, people looking up as the street lamps light up one after another"),
 ("c06",3,0,f"{T} and {WH} on a balcony at night looking at a city full of lights, satisfied"),
 ("c06",4,0,"a brick laboratory building on fire at night, flames in all windows, firemen with a horse-drawn fire engine"),
 ("c06",4,.5,f"{T} running toward the burning building in his coat, his face lit by the flames"),
 ("c06",5,0,f"{T} standing in the ruins of his laboratory at dawn, ash falling, holding a burnt notebook"),
 ("c06",6,0,f"{WH} at his office desk, worried, a pile of bills and a newspaper with a falling graph"),
 ("c06",7,0,f"{WH} with his head in his hands, bankers in black coats arguing around his desk"),
 ("c06",8,0,f"{WH} knocking on the door of {T}'s small laboratory, hat in hand"),
 ("c06",8,.55,f"{WH} and {T} sitting face to face at a table, {WH} talking seriously, {T} listening"),
 ("c06",9,0,f"close-up of {T}'s hands tearing a long contract in two"),
 ("c06",10,0,f"{T} signing a sale document at a desk, a lawyer in a black coat holding out the pen, a small cheque on the table"),
 # c07 the lightning: 1898-1900
 ("c07",0,0,f"{T} working in a new laboratory full of coils and glass tubes, energetic, writing on a blackboard"),
 ("c07",1,0,f"{T} on the edge of a large indoor pool holding a small control box, a model boat with no one on board moving across the water, 1898"),
 ("c07",2,0,f"close-up of {T}'s hands turning a dial on a wooden control box with antennas"),
 ("c07",2,.5,"close-up of the model boat turning sharply in the water, its little lights flashing"),
 ("c07",3,0,f"a man in the audience whispering to his wife and pointing at the boat, suspicious, {T} watching them with amusement"),
 ("c07",4,0,f"{T} standing in front of a big wooden barn with a tall pole on its roof on a wide plain, mountains behind, 1899"),
 ("c07",4,.5,f"{T} inside the barn checking a gigantic copper coil as tall as a house, assistants on ladders"),
 ("c07",5,0,"gigantic artificial lightning bolts shooting out of a huge coil inside a wooden barn at night"),
 ("c07",5,.55,f"{T} sitting calmly in a chair at the side of the barn, writing in a notebook while lightning crackles above him"),
 ("c07",6,0,"a small 1899 power station with sparks flying from its machines and a worker running out of the door"),
 ("c07",7,0,f"{T} alone at night in the barn wearing headphones, bent over a receiver, listening intently"),
 ("c07",8,0,f"close-up of {T} looking up at a starry sky through the barn window, a small red planet among the stars, his face full of wonder"),
 ("c07",9,0,f"{T} reading a newspaper with his own portrait on the front page, smiling"),
 ("c07",9,.5,"three bearded scientists in a club armchair laughing over a newspaper"),
 # c08 the tower: 1900-1917
 ("c08",0,0,f"{T} in his office drawing a sketch of a tall tower sending waves around a globe, inspired"),
 ("c08",1,0,f"{JPM} in his dark wood-panelled office signing a cheque, {T} standing before the desk"),
 ("c08",1,.55,f"{JPM} and {T} shaking hands over the desk, {JPM} serious, {T} radiant"),
 ("c08",2,0,f"{T} standing in front of a tall wooden tower with a big round dome on top, workers on scaffolding, a brick laboratory beside it"),
 ("c08",3,0,f"{MARCONI} in a wooden hut on a cliff wearing headphones, smiling as he hears a signal, December 1901"),
 ("c08",4,0,f"close-up of {MARCONI}'s simple radio receiver with a coil and a kite string going out of the window"),
 ("c08",4,.6,f"{T} reading a newspaper about Marconi in his office, his face hardening"),
 ("c08",5,0,f"{T} writing a long letter at night at his desk, several crumpled drafts around him"),
 ("c08",6,0,f"{JPM} reading a letter at his desk and putting it aside, unmoved"),
 ("c08",7,0,f"{T} standing alone in front of the empty tower, the workers gone, grass growing around it"),
 ("c08",7,.55,"the tall wooden tower with the dome collapsing in a cloud of dust and smoke, 1917, seen from a field"),
 ("c08",8,0,f"close-up of {T} with grey streaks in his hair sitting alone in his empty office, shoulders slumped, staring at the floor"),
 # c09 the pigeon: 1917-1943
 ("c09",0,0,f"{TO} carrying a small suitcase out of a grand hotel lobby, a hotel manager holding out a bill"),
 ("c09",1,0,f"{TO} at a restaurant table carefully wiping a plate with a napkin, a pile of used napkins beside it, a waiter watching"),
 ("c09",1,.55,f"{TO} walking around the outside of a hotel building, his head down, people turning to look at him"),
 ("c09",2,0,f"{TO} sitting alone at a table set for one in a hotel dining room"),
 ("c09",3,0,f"{TO} in a park in Manhattan scattering seeds to a crowd of pigeons around his feet, smiling"),
 ("c09",4,0,f"{TO} in his hotel room gently holding a white pigeon in his hands, looking at it tenderly"),
 ("c09",5,0,f"{TO} at a hotel dining table in front of reporters with notebooks, raising one finger, very serious"),
 ("c09",5,.55,"a newspaper on a table with a headline 'DEATH RAY' and a drawing of a beam"),
 ("c09",6,0,"an empty wooden laboratory table with dust on it, a few loose papers and no machine"),
 ("c09",7,0,f"{TO} lying in bed in a dim hotel room with the window open, a white pigeon on the windowsill, calm"),
 ("c09",8,0,"a grand courtroom of 1943 with nine judges in black robes seated at the bench"),
 ("c09",8,.6,"close-up of a judge's hand signing a decision with a fountain pen"),
 ("c09",9,0,"a physics classroom of today with '1 T' written on a blackboard next to a drawing of a magnet"),
 ("c09",10,0,"close-up of a wall socket in a modern home with a lamp plugged in, warm light"),
 ("c09",11,0,"a modern street at dusk with electric cars charging and city lights, no logos, no text"),
 ("c09",12,0,f"{T} standing in a vast dark laboratory under a giant coil throwing lightning, looking calmly at the viewer"),
]

# G3 review fixes (frame -> corrected description)
FIXES = {
 61: f"{T} in a worn coat digging a ditch with a pick in a snowy 1886 street of low brick buildings, other workers in flat caps digging around him, a horse cart passing",
 101: f"{T} signing a sale document at a desk in a windowless wood-panelled 1897 office, a lawyer in a black coat holding out the pen, a small cheque on the table, bookshelves behind",
 52: f"{T} working on a big dynamo by lamplight at night, sleeves rolled up, oil on his hands, focused, heavy curtains behind",
 57: f"close-up of {T}'s face, cold and offended, {ED} laughing behind him, slightly out of focus",
 58: f"{T} putting on his hat and walking out of the workshop door without looking back, {ED} watching him from the doorway, an 1884 street with a horse cart and low brick buildings",
 60: f"the two businessmen in top hats pointing to the door of a small workshop, {T} standing between them holding an empty pay envelope",
 63: f"{T} in a worn coat sitting on the edge of a snowy ditch in a city street at dusk, exhausted, staring at his blistered palms, a pick beside him",
 65: f"{T} in a clean suit shaking hands with two investors in top hats and frock coats in an 1887 office, the stocky foreman with a red beard and flat cap smiling behind them, heavy curtains",
 70: f"{T} in an elegant tailcoat dining alone in a luxurious gaslit 1888 restaurant, white tablecloth, a waiter bowing, heavy velvet curtains",
 74: f"{WH} and {T} standing together beside an alternating current generator, long power lines on wooden poles behind them across open country",
 82: f"{WH} shaking hands with a fair official in a top hat while {T} stands smiling beside them, a white neoclassical 1893 exhibition palace behind, horse carriages",
 91: "a city street of 1896 at night with low brick buildings and horse carriages, people in 1890s clothes looking up as the street lamps light up one after another",
 92: f"{T} and {WH} on a balcony at night looking at an 1896 city of low brick buildings full of little electric lights, satisfied",
 94: f"{T} running toward a burning brick building in his coat, his face lit by the flames, firemen and a horse-drawn red fire engine behind",
 95: f"{T} standing in the ruins of his laboratory at dawn, ash falling, holding a burnt notebook, brick chimneys behind",
 96: f"{WH} at his office desk, worried, a pile of bills and a newspaper with a falling graph, heavy curtains behind",
 9: f"{T} standing in his 1890s laboratory full of coils, holding up a glowing glass tube lamp with no socket and no wires in his bare hand, his face lit by its light, calm and proud",
 23: f"{BOY} reaching out a hand toward a glowing imaginary machine of golden light made only of wheels, gears and coils, floating in a dark wooden village room, dark mountains in the window",
 26: f"close-up of {TY} in bed whispering with determination, looking up at {FATHER} who leans over him, a simple village room with an oil lamp",
 28: f"{TY} standing by an open window in morning sunshine, healthy again, breathing deeply, smiling, green mountains and the wooden houses of a village outside",
 32: "a stern bearded professor of about 50 writing a letter at his desk by an oil lamp, frowning, old tiled rooftops and a clock tower outside the window",
 36: f"{TY} at a smoky 1878 café table lit by oil lamps, playing cards with older men, a pile of coins in the middle, his face tense",
 37: f"{TY} walking away alone down a cobbled 1878 Austrian street with a small suitcase, head down, a stone school building behind him, a horse cart in the distance",
 39: f"{T} walking in a Budapest city park at sunset in 1882 with a friend, a young man in a brown suit and bowler hat, trees, a path and low old buildings with domes",
 40: f"{T} reciting a poem with an open hand raised to the sunset over the Danube river and low old Budapest roofs, his friend, a young man in a brown suit and bowler hat, listening",
 41: f"close-up of {T} stopping suddenly on a park path, eyes wide, frozen, trees behind him",
 42: f"{T} crouching and drawing a motor diagram in the sand of a park path with a stick, his friend, a young man in a brown suit and bowler hat, bending over to look, trees behind",
 45: f"{T} standing up in a park holding a plain wooden stick, smiling with burning eyes at his friend, a young man in a brown suit and bowler hat, trees behind",
 46: f"{T} standing at the rail of an 1884 steamship holding his hat, looking at a low harbour city of brick buildings and church steeples with the stone towers of a suspension bridge",
 47: f"{T} on a busy 1884 wooden pier emptying his pockets, a few coins, a small book of poems and an envelope in his open palms, sailing ships and low brick warehouses behind",
 48: f"close-up of {T} holding a letter in an envelope with the name 'EDISON' written on it, on an 1884 street of brick buildings with gas lamps and a horse carriage",
 103: f"{T} at the edge of a large indoor pool in a crowded 1898 exhibition hall, holding a small wooden control box with a short antenna and no cables, a small model boat with no one on board moving across the water, spectators in Victorian clothes behind railings",
 105: "close-up of a small model boat about one metre long with a tiny mast and little lights flashing, turning sharply in the water of an indoor exhibition pool in 1898, gas lamps reflected in the water",
 106: f"inside an 1898 exhibition hall, a man in a Victorian frock coat and bowler hat whispering to his wife in a long 1890s dress and pointing suspiciously at a small model boat in an indoor pool, {T} beside them watching with amusement",
 109: f"gigantic artificial lightning bolts shooting out of a huge copper coil inside a wooden barn at night, {T} small at the side watching calmly",
 110: f"{T} sitting calmly in a wooden chair inside a wooden barn beside a gigantic copper coil, writing in a notebook while huge artificial lightning bolts crackle from the coil above his head",
 114: f"{T} at a café table reading a newspaper with his own portrait on the front page, smiling, an 1899 street behind with horse-drawn carriages, gas lamps and low brick buildings, no cars",
 115: "three bearded scientists in Victorian suits in club armchairs laughing over a newspaper in a wood-panelled 1899 gentlemen's club, heavy curtains drawn",
 117: f"{JPM} in his dark wood-panelled 1900 office signing a cheque, {T} standing before the desk, heavy curtains behind",
 118: f"{JPM} and {T} shaking hands over the desk in a wood-panelled 1900 office, Morgan serious, Tesla radiant, bookshelves behind",
 121: "close-up of a simple radio receiver with a coil on a rough wooden table in a cliff-top hut in winter 1901, a kite string going out of the window into a grey sky over the sea",
 122: f"{T} reading a newspaper with a picture of a radio mast in his 1901 office, his face hardening, heavy curtains behind",
 124: f"{JPM} reading a letter at his desk in a dark wood-panelled 1902 office and putting it aside, unmoved, heavy curtains, no statues",
 125: f"{T} standing alone in front of a tall wooden lattice tower with a big round solid dome on top and a brick laboratory beside it, the workers gone, tall grass around it",
 138: "a grand 1943 courtroom with nine elderly male judges in black robes seated at the bench, red curtains and marble columns behind",
 142: "a modern city street of today at dusk with sleek modern electric cars plugged into charging stations, people in present-day clothes, glass towers and city lights, no logos, no text",
}
for _k, _v in FIXES.items(): S[_k - 1] = S[_k - 1][:3] + (_v,)
# minor people who appear in several frames: one fixed description each (no sheet), never drawn like the hero
PREF = {"Nikola Tesla": "96bd9852-6cbb-4dd0-a099-7c623426dd56", "old Nikola Tesla": "9d538466-6a17-49c3-b862-b01d1b722b07",
        "teenage Nikola Tesla": "a9547705-6e93-4238-8343-595c19282d7f", "Thomas Edison": "6d0f5e85-d2d4-4985-8bd1-016a6346a1f1",
        "George Westinghouse": "12624e65-66df-43a0-84bb-77a9af333de3", "J.P. Morgan": "f4093b80-38b2-4727-9277-d6f98702fc75"}
LOOK = {"Nikola Tesla": "very tall and very thin man of 26 to 59, long narrow face, deep-set light grey-blue eyes, black hair parted in the middle, thin neat black moustache, clean-shaven chin, dark charcoal three-piece suit, high white wing collar",
        "old Nikola Tesla": "very tall, very thin, slightly stooped man of about 80, gaunt face, white hair parted in the middle, thin white moustache, worn dark grey suit",
        "teenage Nikola Tesla": "tall thin teenager of 17 to 22, long narrow face, black hair parted in the middle, no moustache, dark grey student jacket",
        "Thomas Edison": "solid man of about 40, round clean-shaven face, short dark brown hair with a lock on the forehead, dark grey waistcoat, white shirt with rolled sleeves, black bow tie",
        "George Westinghouse": "big broad-shouldered man of about 45, large brown walrus moustache, brown tweed three-piece suit with a gold watch chain",
        "J.P. Morgan": "heavy-set man of about 64, large red nose, thick grey moustache, black frock coat, white wing collar"}
STYLE_REFS = ["5d5f0d40-6d72-4644-b3e1-0f824c81becb", "8e1e1260-e11b-4083-a4d6-5f15a0a4008c"]
STYLE = ("Use reference images 1 and 2 ONLY for drawing style: clean editorial comic illustration, even medium-weight black outlines, "
         "flat muted colours, minimal cel shading, calm simple backgrounds. Do not copy any person or scene from them. ")
RULES = ("Period accuracy: the story is set between 1856 and 1943 in Austria-Hungary and the United States; clothes, lamps, machines, "
         "streets and vehicles must match the year in the scene. No flags, no logos, no modern objects (no plastic, no smartphones, no LED screens) "
         "unless the scene says 'today'. Electric light bulbs only after 1880. Before 1880 only candles and oil lamps. "
         "Every person has exactly two arms, two hands and two legs; hands attached to arms; no extra fingers. "
         "Nobody except the named characters may look like them; unnamed men must not have a thin black moustache with black hair parted in the middle. "
         "Towns and cities look like the 19th century: low brick and stone buildings, church steeples, gas lamps, horse-drawn carriages. Indoor scenes show heavy curtains or plain walls instead of a view through the window. "
         "Power lines hang on simple wooden poles. Light bulbs are small pear-shaped carbon-filament bulbs. "
         "No gore, no blood, no dead bodies shown as dead, no animals being hurt. ")
def request(i):
    p, l, frac, desc = S[i - 1]
    medias = [{"role": "image_references", "value": v} for v in STYLE_REFS]
    char = ""
    for n in PREF:
        if re.search(r"(?<!old )(?<!teenage )" + re.escape(n) + r" \(as in the sheet\)", desc):
            medias.append({"role": "image_references", "value": PREF[n]})
            char += f"Reference image {len(medias)} shows {n} ({LOOK[n]}): draw him with exactly that face, hair and clothes. "
    if char: char += "Each named person appears ONCE; nobody else in the scene may look like them. "
    suffix = "Any words or numbers written in the scene must be exactly as given." if re.search(r"'[A-Z0-9][^']*'", desc) else "No text, no captions, no title, no letters anywhere."
    return {"index": i, "params": {"model": "gpt_image_2_5", "variant": "flare", "quality": "low", "aspect_ratio": "16:9", "use_unlim": False, "medias": medias,
            "prompt": STYLE + char + RULES + "SCENE (16:9): " + desc + ". " + suffix}}
if __name__ == "__main__":
    D = os.path.dirname(os.path.abspath(__file__))
    for p in sorted({x[0] for x in S}):
        n = len([l for l in open(f"{D}/vo/{p}.txt") if l.strip()])
        have = {x[1] for x in S if x[0] == p}
        assert have == set(range(n)), (p, set(range(n)) - have, have - set(range(n)))
    print(len(S), "frames OK")
