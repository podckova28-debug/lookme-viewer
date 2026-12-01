# frame -> (part, line index, prompt, note). One shot per script line. Built to drinks/STYLE.md (ketchup = reference).
# Running gag: the FRANCE : BELGIUM chalk scoreboard with a stick-figure referee (p0, p4, p5, p6, p8).
# Callbacks: the 1918 soldier + paper cone (p0 -> p6, p8), tomato/ketchup (p2, p6), Ray Kroc / hamburger episode (p7).
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft warm watercolour, warm golden and brick-red colour accents (colour only: no tomatoes, no ketchup and no sauces unless described), "
         "playful humorous cartoon tone; the subject is big and fills most of the frame. ")
YOU = "stick-figure 'you' "
PARM = "Antoine Parmentier, a slim 18th-century Frenchman with a grey wig and a dark blue coat"
FRITZ = "Monsieur Fritz, a jolly 1840s Bavarian showman with a big curled moustache, a green felt hat with a feather and a red waistcoat"
def SCORE(f, b, extra=""):
    return (f"a big wooden-framed chalk scoreboard on an easel reading 'FRANCE {f} : BELGIUM {b}'{extra}, next to it a small stick-figure referee "
            f"in a black-and-white striped shirt with a whistle in its mouth, no flags, no other people")
SHOTS = [
 # p0 — the 1918 soldier (the myth)
 (0,0,YOU+"wearing a flat 1918 American soldier's helmet, walking down a cobbled Belgian town street with brick gabled houses","Belgium, 1918"),
 (0,1,YOU+"wearing a flat 1918 soldier's helmet, stomach rumbling with little cartoon rumble lines, staring hungrily at a street stall","starving"),
 (0,2,"a cheerful Belgian woman in a 1918 headscarf and apron at a small wooden street stall, lowering a wire basket of raw potato sticks into a big pot of bubbling fat, steam rising",""),
 (0,3,"a wire basket of golden fried potato sticks lifted out of a pot of bubbling fat, glowing, no people","2 minutes"),
 (0,4,"a paper cone full of golden fries with salt crystals falling onto it from above, no people",""),
 (0,5,"a paper cone of fries with little wavy steam lines, simple, lots of white space, no people","hot"),
 (0,6,"one single golden fry snapping in half with a little crunch star, simple, lots of white space, no people","crispy"),
 (0,7,YOU+"wearing a flat 1918 soldier's helmet eating fries from a paper cone, eyes closed with delight, little hearts floating",""),
 (0,8,"a busy 1918 Belgian street with no date signs and no flags, townspeople in period clothes chatting, speech bubbles reading 'bonjour!' and 'merci!'","French!"),
 (0,9,YOU+"wearing a flat 1918 soldier's helmet on the deck of a ship sailing home, holding up a paper cone of fries with a little paper tag 'FRENCH FRIES'","the name"),
 (0,10,"an open old storybook whose title page reads 'THE STORY OF FRENCH FRIES', paper cones of fries drawn on its pages, no people",""),
 (0,11,"the open old storybook titled 'THE STORY OF FRENCH FRIES' with a big red rubber stamp 'WRONG' across its pages, no people","nope"),
 (0,12,"a gigantic mountain of golden fries towering over a tiny city skyline, no people","every day"),
 (0,13,"a proud French chef with a big curled moustache and a tall white hat, both hands resting on his hips, nodding next to a giant cone of fries","France"),
 (0,14,"a furious Belgian fry-shop man in an apron, red-faced with steam coming out of his ears, both fists resting on his hips, a cone of fries with mayonnaise beside him","Belgium"),
 (0,15,SCORE(0,0),"who's right?"),
 (0,16,"an antique globe with a dotted arrow flying from Europe across the Atlantic to South America, no people","way back"),
 # p1 — the Andes
 (1,0,"the high Andes mountains with snowy peaks above a deep blue lake, green terraced fields and a llama, no people","8,000 years ago"),
 (1,1,"an ancient Andean farmer in a woven striped poncho and wool hat kneeling beside a small wild plant with green leaves, small green berries and tiny knobbly roots, by a lake","Lake Titicaca"),
 (1,2,"a tiny knobbly wild potato root (small green berries on the plant, no red fruit) with a paper warning tag showing a skull and crossbones, simple, lots of white space, no people","bitter + poisonous"),
 (1,3,"ancient Andean farmers of different ages in ponchos tending rows of potato plants on stone terraces","centuries"),
 (1,4,"a single perfect potato under a theatre spotlight like a celebrity, simple, no people","the potato!"),
 (1,5,"an Andean market table piled with hundreds of different potatoes of every colour and shape, no people","hundreds"),
 (1,6,"a woven basket of purple, yellow, red and long finger-shaped potatoes, close-up, no people",""),
 (1,7,"an Inca stone storehouse with rows of baskets full of dark, wrinkled, shrivelled little freeze-dried potatoes (chuño), no people","freeze-dried"),
 (1,8,YOU+"wearing a woven Andean wool hat with ear flaps, stamping on a pile of small potatoes on frosty grass at sunrise, the potatoes flattened with water squeezing out, mountains behind","stamp, stamp"),
 (1,9,"one dried shrivelled potato inside a small glass museum case with a label 'SURVIVAL FOOD', no people",""),
 (1,10,"Spanish galleons with big plain white sails and no flags arriving at a rocky South American coast","1500s"),
 (1,11,"16th-century Spanish soldiers in metal helmets carrying wooden chests overflowing with gold and silver towards a ship","gold & silver"),
 (1,12,"a small burlap sack of potatoes sitting on top of a pile of gold treasure chests in a ship's hold, no people","+ potatoes"),
 (1,13,"a group of 1500s Europeans in big ruff collars staring at a single potato on a table, unimpressed, arms folded","meh"),
 # p2 — Europe is suspicious
 (2,0,"a 1500s European nobleman in a ruff collar holding a potato with long tongs at arm's length, disgusted","suspicious"),
 (2,1,"a cross-section of dark soil with potatoes growing underground among roots and worms, no people","underground"),
 (2,2,"an old Bible open on a wooden lectern with a magnifying glass on it, a small slip of paper reading 'potato?', no people","not in the Bible"),
 (2,3,"a hand-drawn botanical family tree linking a potato plant (green leaves and white flowers only), a deadly nightshade plant with black berries and a tomato plant, no people","one family"),
 (2,4,"a ripe tomato and a potato sitting side by side on a table, the tomato winking, no people","ketchup episode!"),
 (2,5,"an 18th-century doctor in a powdered wig holding a potato away from himself in alarm, a sick man in bed behind him","fever?!"),
 (2,6,"an old printed warning poster on a wall with a drawing of a potato and the word 'LEPROSY?!', no people",""),
 (2,7,"a regional decree on parchment headed 'PARLEMENT DE BESANÇON - 1748' with a crossed-out potato drawing and a red wax seal, no other text, no people","1748: banned"),
 (2,8,"a happy pink pig eating potatoes from a wooden trough on a farm, no people","OK for pigs"),
 (2,9,"a gloomy 18th-century stone prison cell with a wooden bowl of boiled potatoes on a stool, no people","prisoners"),
 (2,10,"a poor 18th-century peasant family in patched clothes sitting around a single pot of potatoes in a dark cottage","the poor"),
 (2,11,"18th-century Prussian soldiers in dark blue coats and black tricorn hats marching in a column across a field, carrying no food, smoke on the horizon","war"),
 (2,12,"King Frederick the Great of Prussia, an old man in a tricorn hat and blue uniform, pointing sternly at a potato field while two peasants bow","Frederick the Great"),
 (2,13,"a split picture: on the left a wheat field trampled and burning; on the right a cross-section of soil with potatoes safe underground, no people","safe!"),
 (2,14,"a French soldier in an 18th-century uniform with no cockade sitting in a Prussian prison yard, looking curiously at a potato","prisoner of war"),
 # p3 — Parmentier
 (3,0,"portrait of "+PARM+", an army pharmacist, among glass jars and brass scales","Antoine Parmentier"),
 (3,1,PARM+" being marched away by two Prussian soldiers in dark blue 18th-century coats and black tricorn hats, five chalk tally marks drawn in the corner","captured ×5"),
 (3,2,PARM+" sitting in a prison cell eating boiled potatoes from a wooden bowl, potatoes piled everywhere",""),
 (3,3,PARM+" in a prison cell nervously eyeing a potato, a thought bubble showing himself sick in bed","uh-oh"),
 (3,4,PARM+" walking home along a country road, healthy, rosy-cheeked and smiling","healthy!"),
 (3,5,PARM+" at a desk covered in potatoes, potato drawings pinned all over the wall behind him, wild-eyed","obsessed"),
 (3,6,PARM+" standing heroically on top of a hill of potatoes, holding one potato up to the sky","the mission"),
 (3,7,"a long 18th-century French dinner table with fine plates, a potato on every plate, no people","make France eat them"),
 (3,8,"a group of Paris doctors in 1772 in black robes and wigs around a document reading 'POTATOES: SAFE'","1772"),
 (3,9,YOU+"yawning next to a notice board with a paper reading 'POTATOES: SAFE' pinned to it","nobody cared"),
 (3,10,PARM+" smiling slyly, holding only a potato, a little sparkle of an idea above his head","a trick"),
 (3,11,"a large field of potato plants just outside 18th-century Paris, the city's rooftops and towers in the distance, no people","the king's field"),
 (3,12,"two French soldiers in black tricorn hats without cockades, with muskets, standing guard at a potato field in bright daylight, very serious","by day"),
 (3,13,"the same potato field at night under a full moon, empty, no guards, no people","at night"),
 (3,14,"two 18th-century peasants seen from the chest up behind a tall hedge, peeking at the potato field and whispering, both their hands hidden behind the hedge","must be valuable!"),
 (3,15,"18th-century peasants sneaking through the potato field by moonlight with sacks, digging up potatoes",""),
 (3,16,PARM+" peeking out from the left side of a tree trunk at night, only his head and shoulders visible, his hands hidden, grinning, potato plants in the field","as planned"),
 (3,17,"an old storybook open at a picture of the moonlit potato field, no people","the legend"),
 # p4 — fashion, the Pont Neuf
 (4,0,PARM+" hosting an elegant dinner for Benjamin Franklin, an old man with round spectacles and long grey hair, at a table full of potato dishes","Benjamin Franklin"),
 (4,1,"a big dinner table covered with potato dishes: soup, gratin, pancakes, mash and roast potatoes, no people","all potato"),
 (4,2,"a round loaf of bread with a potato peeking out of it, simple, no people","even the bread"),
 (4,3,"King Louis the Sixteenth from the chest up in a royal blue coat with ermine, a small purple potato flower pinned to his coat, hands out of frame","potato flower"),
 (4,4,"elegant 1780s Paris aristocrats wearing purple potato flowers in their hair and on their coats, admiring each other","fashion!"),
 (4,5,"a crowd of French revolutionaries in 1789 with red caps, one of them holding a potato up high like a trophy","Revolution"),
 (4,6,"a busy Paris street market around 1800 with baskets of potatoes everywhere","everywhere"),
 (4,7,"the old stone Pont Neuf bridge across the Seine in old Paris, busy with people and little stalls","Pont Neuf"),
 (4,8,"a Paris street seller on the Pont Neuf frying potato sticks in a pan of hot fat over a small brazier, customers waiting",""),
 (4,9,"a paper twist of fried potato sticks sprinkled with salt, a single small copper coin beside it, no people","cheap!"),
 (4,10,SCORE(1,0),"+1 France"),
 (4,11,YOU+"holding one hand up like a policeman saying stop","wait!"),
 (4,12,"an old map of Belgium with a little speech bubble coming out of it reading 'ahem!', no people","Belgium"),
 (4,13,"an old dusty book titled 'THE BELGIAN STORY' with '1600s' on the cover, no people","older!"),
 # p5 — Namur legend, Monsieur Fritz
 (5,0,"an old storybook lying open, showing a small 17th-century town on a river, objects only, no characters, no people","the Belgian legend"),
 (5,1,"the 17th-century town of Namur on the river Meuse with a citadel on the hill, fishermen in small 17th-century wooden rowing boats on the river catching small river fish","Namur, 1600s"),
 (5,2,"the river Meuse frozen solid in winter, a small 17th-century wooden rowing boat stuck in the ice, snow on the roofs, no people","frozen"),
 (5,3,"an empty wicker fish basket with a single fish bone inside, simple, no people","no fish"),
 (5,4,"a 1600s housewife in a white cap cutting potatoes into little fish shapes on a wooden board","potato fish"),
 (5,5,"little golden fried potato pieces shaped like small fish on a plate, no people","the first fry?"),
 (5,6,"the storybook glowing, with little hearts floating out of it, no people","lovely"),
 (5,7,YOU+"raising one finger politely, an 'excuse me' face","one problem"),
 (5,8,"an old map of the Namur region with a big empty dotted outline of a potato and a question mark; no potatoes drawn anywhere except the empty dotted outline, no people","no potatoes!"),
 (5,9,"a modern Belgian historian with glasses at a library desk checking old records with a magnifying glass, a calendar page reading '1735'","≈1735"),
 (5,10,YOU+"scratching its head under a big question mark","so who?"),
 (5,11,FRITZ+" sitting on a horse-drawn fairground wagon","from Bavaria"),
 (5,12,"a colourful 1840s travelling showman's wagon with a painted sign 'FRITES', no people","Frederic Krieger"),
 (5,13,FRITZ+" behind his fry stand, lifting a wire basket of fries out of a pot of fat","Monsieur Fritz"),
 (5,14,"a lively 1840s Belgian fair with "+FRITZ+" at a fry stand and a long queue of people in period clothes, a sign reading 'FRITES - PARIS STYLE'","1840s"),
 (5,15,SCORE(2,0),"France 2"),
 (5,16,YOU+"wearing a black-and-white striped referee shirt, holding a wooden ballot box labelled 'RECOUNT'","recount!"),
 # p6 — Belgium's religion, the name
 (6,0,"a paper cone of fries on a marble pedestal with a golden halo above it, no people","but…"),
 (6,1,"a stained glass church window showing a paper cone of fries with rays of light, no people","a religion"),
 (6,2,"two wire fry baskets side by side labelled '1' and '2': basket 1 holds pale soft uncoloured potato sticks, basket 2 holds golden crispy fries, no sauce, simple, no people","twice"),
 (6,3,"a pot of gently bubbling fat over a small low flame with pale soft potato sticks in a basket, no people","1st: soft"),
 (6,4,"a pot of fiercely bubbling fat over a big flame, golden crispy fries in the basket, no people","2nd: crisp"),
 (6,5,"a pure white solid block of beef tallow in a plain white bowl next to a small wooden cow figure, no people","beef fat"),
 (6,6,"a paper cone of fries with a big dollop of white mayonnaise on top and a little wooden fork, only mayonnaise, no ketchup, no red sauce, no people","mayo!"),
 (6,7,"a ketchup bottle sitting alone in a dark corner looking sad, a jar of mayonnaise in a bright spotlight, no people","not ketchup"),
 (6,8,"a small white Belgian fry shack on a town square with a sign 'FRITKOT', steam rising, a few customers simply queueing, nobody handing anything over","fritkot"),
 (6,9,"a museum room with old fry pans and paper cones in glass cases and a small sign 'FRIES MUSEUM', no people","Bruges"),
 (6,10,SCORE(2,2),"2 : 2"),
 (6,11,YOU+"wearing a flat 1918 soldier's helmet again, holding a paper cone of fries","remember him?"),
 (6,12,"American soldiers in plain 1918 khaki uniforms without flag patches and flat helmets eating fries from paper cones at a Belgian street stall","true"),
 (6,13,"an old paper wall calendar flipping its pages backwards from 1918 to the 1800s, no people","earlier!"),
 (6,14,"Thomas Jefferson in an early 1800s coat with grey hair sitting at an elegant dining table with a plate of thin fried potato sticks, a portrait of the White House on the wall","1802"),
 (6,15,"an old 1800s cookbook open at a page titled 'FRENCH FRIED POTATOES' with a small drawing, no people",""),
 (6,16,"a half-cut potato beside a neat stack of long thin potato strips and a kitchen knife on a wooden board, no faces, no people, no hands","to french = cut thin"),
 (6,17,"an old storybook titled 'THE STORY OF FRENCH FRIES' with a big red stamp 'MYTH' and in small letters '(mostly)', no people","myth"),
 # p7 — chips, frozen fries, Kroc
 (7,0,"a Victorian British street corner with a little shop sign reading 'CHIPS', gas lamps, no people","Britain: chips"),
 (7,1,"a Victorian cook in an apron holding a fried fish on a fork, a little sparkle of an idea above his head","1860s"),
 (7,2,"fried fish and chips wrapped together in a sheet of newspaper, no people","same paper"),
 (7,3,"three Victorian British factory workers in flat caps standing apart side by side outside a brick factory, each holding his own newspaper cone of fish and chips in one hand and a single chip in his other hand, arms not overlapping","fed the workers"),
 (7,4,"a 1940s British ration book next to fish and chips on newspaper with a small sign 'NOT RATIONED', no people","WW2"),
 (7,5,"a 1950s American highway with a roadside diner and big rounded cars, no people","America"),
 (7,6,"J. R. Simplot, a 1950s Idaho potato farmer in a cowboy hat and work clothes, standing proudly in a potato field","J. R. Simplot"),
 (7,7,"an open 1950s chest freezer full of pale frosted frozen raw fries in sealed paper bags, frost and cold air, no people","frozen fries"),
 (7,8,"Simplot in a cowboy hat shaking hands with Ray Kroc in a 1960s grey suit","the handshake"),
 (7,9,"a framed picture hanging on a wall showing a hamburger wearing a tiny crown, no people","hamburger episode"),
 (7,10,"a 1960s fast food counter with a paper tray of fries and a burger, no logos, no people","+ fries"),
 (7,11,"a hamburger and a cone of fries side by side on top of a small globe, travel stickers around them, no people","everywhere"),
 (7,12,"a big vat of melted beef fat at a 1970s fry station with fries in a basket, no people","beef fat"),
 (7,13,"a bottle of vegetable oil next to a calendar page reading '1990', simple, no people","1990"),
 (7,14,"four grumpy fans in plain clothes standing side by side, each holding one protest sign on a stick with both hands, the signs reading 'BRING BACK THE BEEF FAT'","still complaining"),
 # p8 — freedom fries, verdict, teaser
 (8,0,"a paper cone of fries wearing a small red politician's tie, standing at a speaker's podium with microphones, no people","politics"),
 (8,1,"a 2003 newspaper with the headline 'FRANCE SAYS NO', no people","2003"),
 (8,2,"a cafeteria menu board with 'FRENCH FRIES' crossed out and 'FREEDOM FRIES' chalked above it, no people","freedom fries"),
 (8,3,"the same cafeteria menu board with 'FREEDOM' crossed out and 'FRENCH' written back, a small calendar page '2006', no people","changed back"),
 (8,4,YOU+"laughing, leaning back with both hands on its belly, a paper cone of fries on the ground beside it","plot twist"),
 (8,5,SCORE(2,2," with the word 'FINAL' written above"),"final score"),
 (8,6,"the old Pont Neuf in 18th-century Paris at golden hour, a small fry seller in period clothes frying potato sticks in an iron pan over a brazier, no modern objects","France"),
 (8,7,"a Belgian fry shack with a paper cone of fries and a pot of mayonnaise on the counter, glowing, no people","Belgium"),
 (8,8,"fish and chips in newspaper on a seaside wall, seagulls watching, no people","Britain"),
 (8,9,"a bag of frozen fries flying around the globe like a little rocket, no people","America"),
 (8,10,"an ancient Andean farmer in a striped poncho holding up a potato on a mountain at sunrise","where it began"),
 (8,11,YOU+"holding a paper cone of plain salted fries with no sauce, thinking, a question mark above its head","whose?"),
 (8,12,YOU+"proudly holding a paper cone of fries up high in one round mitten hand, the other arm on its hip, little sparkles","yours!"),
 (8,13,"a paper cone of fries between two wooden ballot boxes labelled 'FRANCE' and 'BELGIUM', no people","comments!"),
 (8,14,"a plain cream-coloured cup of thick hot chocolate with steam on a little saucer, no decoration, no people","next: CHOCOLATE"),
 (8,15,"an old Aztec clay cup of frothy chocolate drink next to an open cacao pod with fresh pale beans in white pulp, no people","they drank it"),
]
NEG = " Anatomically correct people: every person has exactly two arms, two hands and five fingers per hand; no extra or floating limbs."
def prompt(i):
    p,l,d,n = SHOTS[i-1]
    import re
    keep = re.search(r"\d", n) or re.match(r"[A-Z][a-z]+ [A-Z]", n) or n.endswith("!") or n.endswith("?")
    if i % 2 == 0 and not keep: n = ""   # notes on ~60% of frames (STYLE.md), not on every one
    note = f" Handwritten marker note + arrow: '{n}'." if n else " No handwritten notes."
    people = "no people" not in d
    if "stick-figure" in d:
        note += " Stick figures = simple white round-headed stick figure with dot eyes, exactly two arms and two straight legs joined at one hip point; it is the only stick figure."
    elif people: note += " No stick figures; all people drawn realistically."
    extra = " Only what is described: do not add extra people or objects. No brand logos."
    return STYLE + d + "." + note + extra + (NEG if people else "")
EXTRA = {}
if __name__ == "__main__":
    import collections
    c = collections.Counter(p for p,_,_,_ in SHOTS)
    L = {p: len(open(f"vo/p{p}.txt").read().strip().splitlines()) for p in range(9)}
    assert all(c[p] == L[p] for p in range(9)), (dict(c), L)
    for p in range(9): assert [l for q,l,_,_ in SHOTS if q==p] == list(range(L[p])), p
    print(len(SHOTS), "stick:", sum("stick-figure" in s[2] for s in SHOTS), "notes:", sum(bool(s[3]) for s in SHOTS), "no-people:", sum("no people" in s[2] for s in SHOTS))
