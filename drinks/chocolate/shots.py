# frame -> (part, line, prompt, note). Several frames per line = fast cuts (the line's time is split between them).
# Style = rum/mead/vodka: watercolour cut out on white, lots of white space, people as stick figures with costume props.
# Warm palette: cacao brown, chili red, gold accent.
# Running gags: the BITTER -> SWEET dial (needle moves with history); prices in cacao beans ("you" pays in beans);
# "the foam is the best part"; Moctezuma's golden cup / fifty jugs.
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm cacao-brown and gold accents "
         "with touches of chili red; cut out on white; the subject is drawn large and fills most of the frame, balanced composition "
         "with a few small supporting details, never a tiny drawing floating in empty space; humorous cartoon tone. ")
SF = "simple white round-headed stick figure with dot eyes"
YOU = "stick-figure 'you' "
YOUA = YOU + "wearing a simple white cotton cloak tied at one shoulder "
MOC = ("stick-figure emperor Moctezuma (a stick figure with a tall fan of long green quetzal feathers on his head, "
       "turquoise ear ornaments and a woven cotton cape with a red border)")
SERV = "a stick-figure Aztec servant in a plain white cotton tunic, bare round head with no headdress and no feathers"
CUP = ("a plain smooth polished golden goblet with a short stem, NO handles and NO patterns (not a teacup), filled with cold dark reddish-brown chocolate drink "
       "with a tall frothy foam top")
BEAN = "brown cacao beans"
POD = "a big ridged yellow-orange cacao pod"
MAYA = "a stick-figure Maya noble with a jade bead necklace and a small feather headdress"
CORTES = "a stick-figure Spanish conquistador (a stick figure with a pointed black beard and a steel morion helmet)"
COLUMBUS = "a stick-figure Columbus (a stick figure with long grey hair, a flat soft dark 15th-century cap (NOT a tricorn) and a long coat)"
ANNE = "a stick-figure princess Anne of Austria (a stick figure with a small gold crown and a wide 17th-century lace gown)"
CARD = "a stick-figure cardinal in a scarlet robe and a wide red cardinal's hat"
VANH = "a stick-figure Dutch chemist Coenraad van Houten (a stick figure with a tall black 1820s hat and a long dark coat)"
DPETER = "a stick-figure Swiss chocolatier Daniel Peter (a stick figure with a big curly moustache and a white apron)"
NESTLE = "a stick-figure Henri Nestle (a stick figure with a long beard and a 19th-century black suit)"
LINDT = "a stick-figure Rodolphe Lindt (a stick figure with a neat moustache and a 1870s waistcoat)"
HERSHEY = "a stick-figure Milton Hershey (a stick figure with a moustache, a 1900s suit and a straw boater hat)"
SOLDIER = "a stick-figure 1940s soldier in a round green helmet and olive uniform (no insignia, no flags)"
CHOCPOT = "a tall 17th-century silver chocolate pot with a wooden whisk handle sticking out of a hole in its lid"
BAR = "a plain dark chocolate bar in squares, half unwrapped from plain brown paper (no logo)"
def DIAL(pos, extra=""):
    return (f"a big hand-drawn round gauge dial with a needle, the left end of the scale labelled 'BITTER' and the right end labelled 'SWEET', "
            f"the needle pointing {pos}{extra}, objects only, no people")

SHOTS = [
 # p0 — cold open at Moctezuma's court (15)
 (0,0,YOUA+"standing at the steps of a grand Aztec palace with painted stone walls and feather banners","you"),
 (0,0,MOC+" sitting on a low throne covered in jaguar skin, surrounded by stick-figure courtiers in white cloaks",""),
 (0,1,"a simple map sketch of a city built on a lake with causeways and temple pyramids, no people","Tenochtitlan, 1519"),
 (0,1,MOC+" on his throne holding out an empty golden cup, looking thirsty, a little dotted line of thirst","thirsty"),
 (0,2,SERV+", walking carefully through an Aztec palace corridor with painted stone walls and pillars, carrying "+CUP+" on a small woven tray",""),
 (0,3,CUP+", close-up, foam spilling slightly over the rim, objects only, no people","cold + frothy"),
 (0,4,CUP+" standing on a small carved stone pedestal, glowing softly like a museum treasure, a few cacao beans scattered at its base, objects only, no people","chocolate"),
 (0,5,YOUA+"in a palace hall with painted walls and a feather banner, lifting "+CUP+" to his mouth with both hands, foam moustache forming",""),
 (0,6,YOUA+"in the palace hall with a scrunched-up sour face, tongue out, after one sip, holding "+CUP+" away at arm's length, a few courtiers in the background watching","bitter!"),
 (0,7,YOUA+"with steam puffing out of his ears and his face turning red, holding "+CUP+", fanning his mouth with one hand, a little chili pepper floating above his head","spicy!"),
 (0,8,"a single bright red chili pepper dropping into "+CUP+" with a splash, a few more dried red chilies lying beside the goblet, objects only, no people","chili"),
 (0,9,"a small clay bowl of loose white sugar crystals with a big red cross over it, next to "+CUP+", objects only, no people","no sugar"),
 (0,10,"a pile of "+BEAN+" on a woven mat, objects only, no people","the beans?"),
 (0,11,"a woven basket of "+BEAN+" with a small price tag hanging from it showing only a drawn bean, objects only, no people","money"),
 (0,12,YOUA+", in an Aztec palace hall with painted walls, staring in shock into "+CUP+", little brown cacao beans floating in the foam (no coins), baskets of cacao beans stacked against the wall behind","drinking cash"),
 (0,13,"split picture: on the left "+CUP+", on the right "+BAR+", a curved arrow from left to right, objects only, no people","how?"),
 (0,13,DIAL("all the way to BITTER"),""),
 (0,14,YOU+"in a white cloak with a small explorer's backpack, stepping onto a winding path that leads from a cacao tree toward a distant chocolate bar on the horizon, pointing forward","let's go"),
 # p1 — the tree, Olmecs, Maya (17)
 (1,0,"a single cacao tree with glossy leaves in a misty rainforest, objects only, no people","it starts here"),
 (1,1,"a dense hot rainforest with tall trees, humid haze and big leaves, a few cacao trees in the shade, no people","hot + wet"),
 (1,2,"close-up of a cacao tree trunk with several big ridged cacao pods growing straight out of the bark, objects only, no people",""),
 (1,3,"a cacao tree trunk with pods sticking out of it at odd angles and a little question mark above it, objects only, no people","branches?"),
 (1,4,POD+" cut open in half showing rows of beans wrapped in white pulp, objects only, no people","30-50 beans"),
 (1,5,"a simple map sketch of South America with a dot on Ecuador and a small cacao pod drawing, no people","5,000+ years ago"),
 (1,6,"a big Olmec stone head sculpture with a small clay cup of chocolate drink in front of it, objects only, no people","Olmecs"),
 (1,7,"a Maya stepped pyramid in the jungle with a cacao tree beside it, no people","the Maya"),
 (1,8,"a stone grinding slab (metate) with a stone roller, a pile of roasted "+BEAN+" turning into dark paste, objects only, no people","paste"),
 (1,9,"a clay bowl of dark cacao paste with water, a red chili and a corn cob next to it, objects only, no people","+ chili + corn"),
 (1,10,MAYA+" pouring a chocolate drink from one clay cup held high into another cup held low, a long brown stream",""),
 (1,11,"a tall cylindrical Maya clay cup with NO handle (not a mug) overflowing with a huge tower of chocolate foam, a few cacao pods and beans beside it (no chocolate bars), objects only, no people","why? foam!"),
 (1,12,MAYA+" in front of a Maya stepped pyramid in the jungle, happily holding a clay cup with a mountain of foam, eyes closed in delight","the best part"),
 (1,13,YOU+"in a white cotton cloak, standing next to a tall clay cup overflowing with a tower of chocolate foam on a carved stone, tapping his temple with one finger, winking","remember that"),
 (1,14,"a painted Maya clay drinking pot with a band of simple Maya glyph symbols around the rim (no Latin letters), objects only, no people",""),
 (1,15,"close-up of a Maya clay pot with a painted band of abstract Maya-style square glyphs made of dots and curls only (no cups, no teacups, no modern objects, no Latin letters) and a little painted cacao pod, objects only, no people","ka-kow"),
 (1,16,"a Maya clay pot with a little paper tag tied on it showing a drawn hand with a stop sign, objects only, no people","hands off!"),
 # p2 — Aztecs and bean money (20)
 (2,0,MOC+" standing proudly in front of a temple pyramid",""),
 (2,1,MOC+" in a palace courtyard, scratching his head next to an empty woven basket, a cacao tree drawing on the wall behind him crossed out","a problem"),
 (2,2,"cold highland mountains with snow on the peaks and a little cacao tree shivering at the bottom wearing a tiny scarf, objects only, no people","too cold"),
 (2,3,"a line of stick-figure porters in white tunics carrying big sacks on their backs up a mountain road toward a city","taxes"),
 (2,4,"a huge heap of woven baskets and cotton bags bursting with "+BEAN+", objects only, no people",""),
 (2,5,"a single cacao bean shining like a gold coin with sparkle lines, objects only, no people","money"),
 (2,6,"an old paper price list with four rows of drawings: a tomato next to exactly ONE bean, an avocado next to exactly THREE beans, a rabbit next to a small heap of beans, a turkey next to a much bigger heap of beans, no words, objects only, no people","1545"),
 (2,7,"one red tomato next to one cacao bean on a woven mat at an Aztec market stall, baskets of fruit and vegetables in the background, objects only, no people","1 bean"),
 (2,8,"one avocado next to three cacao beans on a woven mat at an Aztec market stall, baskets of fruit and vegetables in the background, objects only, no people","3 beans"),
 (2,9,"a brown rabbit sitting next to a pile of cacao beans on a woven mat at an Aztec market stall, baskets of fruit and vegetables in the background, objects only, no people","30 beans"),
 (2,10,"a turkey standing next to a big heap of cacao beans on a woven mat at an Aztec market stall, baskets of fruit and vegetables in the background, objects only, no people","100 beans"),
 (2,11,"a cacao tree with gold coins hanging among its pods, objects only, no people","money tree"),
 (2,12,"a shifty stick figure in a white cloak with a dark eye mask, sneaking with a small sack",""),
 (2,13,"close-up: a cacao bean shell split open showing it is filled with grey mud, a little spoon of mud beside it, objects only, no people","fake!"),
 (2,14,"a fake cacao bean made of mud crumbling apart next to a real shiny cacao bean, a little magnifying lens of polished obsidian beside them, objects only, no people","dirt money"),
 (2,15,"a giant Aztec stone warehouse packed to the ceiling with woven baskets and cotton bags of "+BEAN+", objects only, no people","millions"),
 (2,16,MOC+" sitting on his throne sipping from "+CUP+", woven baskets of cacao beans piled high behind him",""),
 (2,17,"a stick-figure Spanish soldier in a steel morion helmet writing in a small notebook with a quill, peeking around a painted Aztec stone pillar in a palace hall","a witness"),
 (2,18,"a long row of fifty clay jugs of foaming chocolate stretching off into the distance, objects only, no people","50!"),
 (2,19,"one golden cup with a towering crown of foam, frost lines showing it is cold, objects only, no people","cold + bitter"),
 # p3 — Europeans (17)
 (3,0,"a 16th-century sailing ship on rolling ocean waves, sails full, a few seagulls, no people visible, no flags","Europeans"),
 (3,1,"a long wooden canoe loaded with woven baskets of "+BEAN+" floating next to a 16th-century sailing ship, no people visible, no flags","1502"),
 (3,2,COLUMBUS+" on a wooden ship's deck by the mast and coiled ropes, holding a cacao bean up to his eye, puzzled, a question mark above him","?"),
 (3,3,"a sailing ship sailing away from a canoe full of cacao beans, a little dust cloud behind it, no people visible","bye"),
 (3,4,CORTES+" stepping onto a tropical beach with palm trees from a rowing boat, a sailing ship anchored behind him",""),
 (3,4,"a simple map sketch of the Atlantic with an arrow from Spain to Mexico and a tiny ship, no people","1519"),
 (3,5,CORTES+" sniffing a golden cup of chocolate suspiciously",""),
 (3,6,CORTES+" with a disgusted face, pushing the golden cup of chocolate away, wavy stink lines","yuck"),
 (3,7,"an open travel journal with a quill and an ink pot, a small doodle of a pig drinking from a cup, objects only, no people","Benzoni, 1575"),
 (3,7,"a little pink pig in a farmyard with straw and a wooden fence, happily drinking from a cup of chocolate, objects only, no people","a drink for pigs?"),
 (3,8,"a sad cartoon cacao bean with a big sticking plaster on it, sitting on a heap of other cacao beans, objects only, no people","ouch"),
 (3,9,"a stick-figure Spanish friar in a brown robe in a monastery kitchen with a hearth and copper pots, a big sparkling exclamation mark above his head","an idea"),
 (3,10,"a copper pot of chocolate steaming on a monastery kitchen hearth fire, a wooden spoon and a few cacao beans beside it, objects only, no people","hot!"),
 (3,11,"a spoonful of white sugar pouring into a cup of hot chocolate, objects only, no people","+ sugar"),
 (3,11,DIAL("a little to the right of BITTER"),""),
 (3,12,"cinnamon sticks dropping into a cup of hot chocolate, objects only, no people","+ cinnamon"),
 (3,13,"a crowd of stick figures in 16th-century Spanish ruffs and hats cheering and holding up cups of hot chocolate","everybody!"),
 (3,14,"in a Spanish royal hall with tapestries, a stick-figure Spanish prince in a black velvet doublet and white ruff receiving a basket of cacao from "+MAYA,""),
 (3,14,"a basket of "+BEAN+" with a big bow on it, a small tag, objects only, no people","1544"),
 (3,15,"a simple map sketch of Europe with a cacao pod drawn on Spain, no people","Europe"),
 (3,16,"a stick-figure Spanish nobleman in a ruff in a dark wood-panelled Spanish palace room, hugging a big chocolate pot possessively, glancing sideways","mine"),
 # p4 — France, the Church, London (16)
 (4,0,ANNE+" walking toward "+"a stick-figure French king in a long curly wig and a blue robe with gold lilies","1615"),
 (4,1,ANNE+" walking through a French palace corridor with tall windows, carrying a small silver chocolate pot like a precious gift",""),
 (4,2,"in a gilded French palace salon, three stick-figure French courtiers with long natural hair, lace collars and feathered hats (early 17th century, no powdered wigs) sipping from tiny cups and swooning with delight","Versailles"),
 (4,3,CHOCPOT+", objects only, no people","chocolatiere"),
 (4,4,"close-up of a wooden whisk with rings being spun between two hands inside a chocolate pot, foam rising","whisk"),
 (4,5,"a tall porcelain cup of hot chocolate on a saucer with a huge foam crown, next to the silver chocolate pot, objects only, no people","still the best part"),
 (4,6,CARD+" in a church with a stained-glass window, holding up a cup of chocolate and squinting at it suspiciously","hmm"),
 (4,7,"a church calendar page with fasting days marked, and a cup of chocolate with a big question mark next to it, objects only, no people","fast?"),
 (4,8,"in a vaulted stone monastery hall, four stick-figure priests and monks in robes arguing around a long table with a chocolate pot in the middle, speech squiggles","~100 years"),
 (4,9,CARD+" banging a little wooden gavel, a cup of chocolate beside him","1662"),
 (4,9,"a cup of chocolate on a church altar cloth beside a lit candle, a big green tick mark next to it, objects only, no people","liquids are fine"),
 (4,10,"a cup of chocolate wearing a tiny golden halo, on a lace tablecloth beside a prayer book and a candle, objects only, no people","allowed"),
 (4,11,"the outside of a 17th-century London coffee-and-chocolate house with a hanging sign showing a chocolate pot, no people","London, 1657"),
 (4,12,"inside a busy 1650s London chocolate house with wooden benches and a fireplace, three stick figures with long hair, broad-brimmed hats and plain coats around a wooden table with cups of chocolate, one waving a folded news sheet with no readable words, another throwing dice","politics + dice"),
 (4,13,"a cup of chocolate on a red velvet cushion inside a glass display case, a price tag showing only a drawn stack of gold coins, objects only, no people","a fortune"),
 (4,14,"a rich stick figure in a huge curly wig and lace cuffs, seated in a lavish 17th-century drawing room with velvet curtains and a gilded chair, sipping chocolate from a porcelain cup with a raised pinkie","for the rich"),
 (4,15,YOU+"in plain 17th-century clothes inside a 17th-century London chocolate house (the window shows only plain timber-framed houses, no domes, no churches), holding out a palm full of cacao beans to a stick-figure waiter in an apron who frowns, cups of chocolate on the counter behind","still beans?"),
 # p5 — the dark side (serious, no jokes, no cartoon faces) (9)
 (5,0,"a world map sketch with ships' routes drawn as arrows across the Atlantic, objects only, no people, serious tone","more and more"),
 (5,1,"a vast colonial cacao plantation with rows of cacao trees and a large plantation house in the distance, drawn in muted sepia, no people, serious tone",""),
 (5,2,"a pile of heavy rusted iron chains lying on the ground beside empty cacao harvesting baskets and a machete, muted sepia, objects only, no people, serious tone","enslaved people"),
 (5,3,"long rows of empty woven cacao baskets stretching into the distance, muted sepia, objects only, no people, serious tone","hundreds of thousands"),
 (5,4,"a simple map sketch of West Africa with cacao pods drawn on Ivory Coast and Ghana, no people","West Africa"),
 (5,5,"a simple map sketch of West Africa with Ivory Coast and Ghana shaded, a pie chart beside it with the biggest slice coloured, objects only, no people","most of the world's cacao"),
 (5,6,"a small modest farm hut beside cacao trees, a sack of beans by the door, muted watercolour, no people, serious tone","poor"),
 (5,7,"a chocolate bar in a plain brown paper wrapper with no logo and no text, behind a closed shop window, out of reach, muted colours, objects only, no people, serious tone","never tasted"),
 (5,8,"a single cacao pod resting on an open history book, muted colours, objects only, no people, serious tone","part of the story"),
 # p6 — the machines (21)
 (6,0,"a big 19th-century cast-iron machine with gears and levers, objects only, no people","the machines"),
 (6,1,"three vessels of hot chocolate in a row on a long wooden shelf: a handleless Maya clay cup, a silver chocolate pot with a whisk, a porcelain cup on a saucer, objects only, no people","300 years of drinking"),
 (6,2,VANH+" in a cluttered 1820s Dutch workshop with jars and sacks of cacao, proudly standing next to a big iron screw press","1828"),
 (6,3,"close-up of an iron screw press squeezing a block of cacao paste, yellow fat dripping out, objects only, no people","squeeze"),
 (6,4,"a block of pale yellow cocoa butter on a plate on a wooden workbench, the iron press in the background, objects only, no people","cocoa butter"),
 (6,5,"a small mound of fine brown cocoa powder in an open plain tin with no label, a scoop and a few cacao beans beside it on a workbench, objects only, no people","cocoa powder"),
 (6,6,"the outside of a 19th-century English brick chocolate factory with tall chimneys, no people","Fry's, 1847"),
 (6,7,"melted yellow cocoa butter being poured from a small jug back into a big bowl of dark cocoa paste on a factory workbench, objects only, no people","put it back"),
 (6,8,"sugar pouring into a bowl of melted chocolate, objects only, no people","+ sugar"),
 (6,8,DIAL("toward the middle"),""),
 (6,9,"melted chocolate being poured from a copper jug into a rectangular metal mould on a factory workbench, objects only, no people","mould"),
 (6,10,"the very first rough rectangular dark chocolate bar on a plate on a velvet cloth, glowing slightly like a trophy, little sparkles, objects only, no people","the first bar!"),
 (6,11,YOU+"in a Victorian bowler hat on a cobbled 1840s English street with gas lamps, biting into a chocolate bar, delighted","finally"),
 (6,12,DPETER+" in a small Swiss chocolate workshop with a mountain view through the window, pouring milk from a jug into a pot of chocolate, which splatters and sizzles angrily",""),
 (6,13,"on a wooden kitchen table, a big drop of water and a piece of chocolate glaring at each other with angry eyebrows, little lightning bolts between them, a milk jug and a pot in the background, objects only","enemies"),
 (6,14,NESTLE+" holding up a tin can of condensed milk next to "+DPETER+" over a garden fence",""),
 (6,15,DPETER+" and "+NESTLE+" shaking hands, a small tin can of condensed milk between them","problem solved"),
 (6,16,"a creamy light-brown bar of milk chocolate on a wooden board with a little milk splash, a milk jug and a cow bell beside it, objects only, no people","milk chocolate, 1875"),
 (6,16,DIAL("well toward SWEET"),""),
 (6,17,LINDT+" in an 1870s factory hall, standing next to a long stone trough machine with rollers stirring liquid chocolate back and forth","conche"),
 (6,18,"a stone conche machine stirring chocolate in an empty factory at night, a calendar showing Saturday and Sunday crossed off, objects only, no people","oops"),
 (6,19,"a square of chocolate melting into a glossy puddle on a plate, the rest of a smooth chocolate bar beside it, objects only, no people","melts!"),
 (6,20,"a rough gritty old-fashioned chocolate bar crumbling with sandy texture on a plate, crumbs scattered around, objects only, no people","before: gritty"),
 # p7 — America (17)
 (7,0,"a plain chocolate bar in brown paper (no logo) on a 1900s American shop counter with glass candy jars behind, a small price tag showing just a cent sign, objects only, no people","cheap!"),
 (7,1,HERSHEY+" in front of a 1900s brick chocolate factory with chimneys (no signs, no lettering), proudly holding up a plain chocolate bar wrapped in brown paper (no logo)","1900"),
 (7,1,"a few copper coins (plain, no readable lettering) next to a plain chocolate bar on a wooden shop counter, objects only, no people","a few cents"),
 (7,2,"a long line of happy stick figures in 1900s clothes each holding a chocolate bar","everybody"),
 (7,3,YOU+"in a 1900s flat cap outside a small candy shop window full of jars (no lettering), holding a chocolate bar, grinning","even you"),
 (7,4,YOU+"in a flat cap on a 1900s town street, tossing a handful of cacao beans over his shoulder, holding a chocolate bar","no beans needed"),
 (7,5,"a stick-figure army officer in a 1930s olive uniform (no insignia) in a 1930s army office with a wooden desk and filing cabinet, looking at a chalk drawing of a brick-shaped chocolate bar on a blackboard (no words)","emergency bar"),
 (7,6,"a clipboard on a 1930s army desk with a pencil and a mug, the clipboard shows three ticked boxes and doodles of a sun and a potato, no words, objects only, no people","strange rules"),
 (7,7,"a chocolate bar sitting in a desert under a blazing sun, not melting, wearing tiny sunglasses, objects only, no people","heatproof"),
 (7,8,"a boiled potato and a chocolate bar side by side on a metal army mess tray on a wooden table, a little scale showing them nearly equal, objects only, no people","like a potato"),
 (7,9,"a small chocolate bar with a sly face winking, peeking out of an open army ration box on a camp table, objects only","on purpose"),
 (7,10,SOLDIER+" taking one bite of a chocolate bar with a scrunched face and putting it back in his pocket","not a snack"),
 (7,11,SOLDIER+" at a 1940s army camp with canvas tents, holding a chocolate bar at arm's length in one hand and his aching stomach with the other, queasy greenish face, grimacing, NOT smiling, little wavy queasy lines","secret weapon"),
 (7,12,"a pile of small round colourful candies with hard sugar shells, objects only, no people","1941"),
 (7,13,"a stick-figure hand holding several colourful hard-shelled candies, the hand perfectly clean, objects only","not in your hand"),
 (7,14,"a stick-figure 1930s cook in an apron, in a cosy 1930s inn kitchen with an oven and shelves, chopping a chocolate bar into chunks over a bowl of cookie dough","1938"),
 (7,15,"a plate of golden chocolate chip cookies, still warm with steam lines, on a kitchen table beside a cooling rack and a mixing bowl, objects only, no people","cookie!"),
 (7,16,YOU+"in a flat cap in a cosy 1930s kitchen, holding a cookie and giving a thumbs up, crumbs falling, a plate of cookies on the table beside","you're welcome"),
 # p8 — today + callbacks (17)
 (8,0,"a gigantic mountain of cacao bean sacks towering over a tiny modern cargo ship, objects only, no people","~5 million tonnes"),
 (8,1,"a simple map sketch of Switzerland with a huge stack of chocolate bars on it, no people","~10 kg each"),
 (8,2,"a tall wobbly tower of plain chocolate bars (no logos) on a table in a cosy chalet, objects only, no people","a lot"),
 (8,3,YOU+"tapping his temple with one finger, a little thought bubble showing a golden cup","remember"),
 (8,4,CUP+", cold frost lines and a red chili beside it, objects only, no people","cold, bitter, spicy"),
 (8,5,"a golden cup overflowing with a huge crown of foam, objects only, no people","the foam!"),
 (8,6,MOC+" on his throne raising his golden cup",""),
 (8,7,"a hand-drawn palm full of cacao beans, objects only","beans"),
 (8,8,"a sugar bowl, objects only, no people","sugar"),
 (8,9,"an iron screw press, objects only, no people","the press"),
 (8,10,BAR+", objects only, no people","the bar"),
 (8,11,"a milk jug next to a bar of milk chocolate, objects only, no people","milk"),
 (8,12,"a single chocolate chip cookie, objects only, no people","the cookie"),
 (8,12,DIAL("all the way to SWEET"),""),
 (8,13,"a long timeline ribbon from a cacao pod on the left to a chocolate bar on the right, objects only, no people","~5,000 years"),
 (8,14,"in a modern kitchen, "+MOC+" holding out "+CUP+" toward "+YOU+"in a modern hoodie, who hesitates","would you?"),
 (8,15,"three plain chocolate bars side by side on a wooden board: dark, milk and white, with a few broken squares and cacao beans, objects only, no people","dark, milk, white?"),
 (8,16,"a porcelain teapot with steam and a teacup on a wooden crate, an old iron cannonball rolling beside it, objects only, no people","next: TEA"),
]

NEG = " Anatomically correct: every figure has exactly two arms, two hands and two legs; no extra or floating limbs."
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = f" Handwritten black marker note + arrow: '{n}'." if n else " No handwritten notes."
    people = "no people" not in d and "objects only" not in d
    if people:
        note += (f" All people are drawn as {SF}, thin black line bodies, exactly two arms and two legs, with costume props as described; "
                 "no realistic or detailed human figures.")
    extra = " Only what is described: do not add extra people or objects. No brand logos, no flags, no other text."
    return (SERIOUS if p == 5 else STYLE) + d + "." + note + extra + (NEG if people else "")

if __name__ == "__main__":
    from collections import Counter
    c = Counter((p, l) for p, l, d, n in SHOTS)
    print(len(SHOTS), "frames")
    import os
    for p in range(9):
        n = sum(1 for _ in open(f"/home/user/lookme-viewer/drinks/chocolate/vo/p{p}.txt"))
        miss = [l for l in range(n) if (p, l) not in c]; extra = [l for (pp, l) in c if pp == p and l >= n]
        if miss or extra: print("part", p, "missing", miss, "extra", extra)

# The dial gag is drawn once (frame 17, no needle); the needle is drawn in code by choc_motion.py.
_DIAL_IDX = [k for k, s in enumerate(SHOTS, 1) if s[2].startswith("a big hand-drawn round gauge dial")]
DIAL_VALUES = dict(zip(_DIAL_IDX, [0.03, 0.22, 0.5, 0.75, 0.97]))
SKIP_GEN = set(_DIAL_IDX) - {17}

# Finale montage re-uses earlier frames (callbacks; no new generation): frame -> source frame
REUSE = {148: 6, 149: 7, 150: 2, 151: 14, 152: 69, 153: 106, 154: 114, 155: 120, 156: 142}
SKIP_GEN |= set(REUSE)
def src(k): return REUSE.get(k, 17 if k in DIAL_VALUES else k)

# Pre-generation review (18.12): fixes for anachronisms, garbled map/sign text, hand-count risks, wrong dates.
_FIX = {
 24: ("a simple outline map of South America with no labels and no text, one dot on the north-west coast and a small cacao pod drawing beside it, no people", None),
 29: (MAYA + " holding one tall cylindrical clay vessel high above his head and pouring a long brown stream down into a second cylindrical clay vessel standing on the ground at his feet", None),
 35: ("a Maya clay pot with a small bark-paper tag tied on with string, the tag shows a drawn raised open palm, no letters, objects only, no people", None),
 39: ("a line of stick-figure Aztec porters in plain white cotton loincloths and short knotted cloaks (Aztec, not Roman), each carrying a big woven basket of cacao beans on his back held by a strap across the forehead, walking up a mountain road toward a city", None),
 41: ("a single cacao bean shining like gold with sparkle lines, no coin markings, no dollar sign, no symbols, objects only, no people", None),
 47: ("a cacao tree whose pods and beans glitter like gold with sparkle lines, objects only, no people, no coins, no symbols", None),
 48: ("a shifty stick figure in a plain brown cloak with a dark eye mask, tiptoeing at night past Aztec market stalls with a small cloth bag of beans, a crescent moon above", None),
 54: ("a long row of round-bellied Aztec clay jars with no handles and no spouts, each topped with chocolate foam, stretching off into the distance, objects only, no people", None),
 55: (CUP.replace("a tall frothy foam top", "a towering crown of foam") + ", frost lines showing it is cold, a few cacao beans and a dried red chili at its base, objects only, no people", None),
 59: ("a sailing ship sailing away from a canoe full of cacao beans, a white wake and speed lines behind the ship, no people visible", None),
 61: ("a simple outline map of the Gulf of Mexico and the Caribbean with no labels and no text, a tiny ship and a dotted arrow from the island of Cuba to the Mexican coast, no people", None),
 62: (CORTES + " in an Aztec palace hall with painted walls, sniffing suspiciously at " + CUP, None),
 63: (CORTES + " in an Aztec palace hall, with a disgusted face, pushing away with one hand " + CUP + ", wavy stink lines", None),
 64: ("an open travel journal whose pages show only wavy scribble lines (no readable words), a quill and an ink pot, a small doodle of a pig drinking from a cup, objects only, no people", "Benzoni, 1565"),
 69: ("a spoonful of loose white granulated sugar (no cubes) pouring into a small handleless clay bowl of hot chocolate, objects only, no people", None),
 71: ("cinnamon sticks dropping into a small handleless clay bowl of hot chocolate, objects only, no people", None),
 72: ("three stick figures in 16th-century Spanish ruffs and hats cheering in a sunny Spanish courtyard with arches, each holding up one small bowl of hot chocolate", None),
 74: ("a basket of brown cacao beans with a big bow on it, objects only, no people, no text", None),
 75: ("a simple outline map of Europe with no labels, no country names and no text, a cacao pod drawn on the Iberian peninsula, no people", None),
 77: (ANNE + " walking toward a stick-figure young French king with long natural dark hair, a white lace collar and a blue robe with gold fleur-de-lis", None),
 79: (None, "the French court"),
 81: ("close-up of " + CHOCPOT + ", the whisk handle with curved motion lines showing it spinning, foam bubbling up out of the hole, objects only, no hands, no people", None),
 84: ("a plain monastery table with an empty plate on one side and a cup of chocolate on the other, a big question mark above the cup, objects only, no people, no text", None),
 86: (CARD + " in a grand Roman palace hall with marble columns, holding up a rolled parchment decree with a red wax seal, a cup of chocolate beside him", None),
 89: ("the outside of a 17th-century London coffee-and-chocolate house with a hanging sign, the sign shows only a drawn chocolate pot, no lettering, no people", None),
 94: ("a simple outline world map with no labels and no text, ships' routes drawn as arrows across the Atlantic, muted sepia, objects only, no people, serious tone", None),
 98: ("a simple outline map of the West African coast with no labels, no country names and no text, small cacao pods drawn along the southern coast, muted sepia, objects only, no people, serious tone", None),
 99: ("a simple outline map of the West African coast with no labels and no text, two neighbouring coastal countries shaded brown, a pie chart beside it with a slice of a bit more than half coloured brown, no numbers, muted colours, objects only, no people, serious tone", None),
 109: ("the outside of a 19th-century English brick chocolate factory with tall chimneys, no people, no signs, no lettering", None),
 111: ("loose white granulated sugar (no cubes) pouring into a bowl of melted chocolate, objects only, no people", None),
 118: (NESTLE + " holding up a plain unlabelled tin of milk powder next to " + DPETER + " over a wooden garden fence between two Swiss village houses, mountains behind", None),
 119: (DPETER + " and " + NESTLE + " shaking hands in front of a Swiss chalet with mountains behind, a plain unlabelled tin of milk powder on a fence post between them", None),
 123: ("a stone conche machine stirring chocolate in an empty factory at night under moonlight, a wall calendar with two days crossed out with big red X marks, no readable words, objects only, no people", None),
 129: ("five happy stick figures in 1900s clothes standing in a row on a small-town American street with shop fronts (no signs, no lettering), each holding one chocolate bar", None),
 137: (SOLDIER + " at a 1940s army camp with canvas tents, holding a chocolate bar with one bite missing, scrunched disgusted face", None),
 139: ("a big glass candy jar tipped over, small round colourful candies with hard sugar shells spilling onto a table, plain, no letters or logos on them, objects only, no people", None),
 140: ("a big simple stick-figure hand (thin black outline) holding several plain colourful hard-shelled candies (no letters or logos), the hand perfectly clean with sparkle lines, a candy jar in the background, objects only", None),
 145: ("a simple outline map of Switzerland with small snowy Alps, no labels and no text, a huge stack of chocolate bars on it, no people", None),
 147: (YOU + "in a modern hoodie on a sofa in a cosy living room, tapping his temple with one finger, a little thought bubble showing " + CUP, None),
}
for _k, (_d, _n) in _FIX.items():
    _p, _l, d0, n0 = SHOTS[_k - 1]
    SHOTS[_k - 1] = (_p, _l, _d if _d else d0, _n if _n else n0)

SERIOUS = STYLE.replace("humorous cartoon tone. ", "quiet, respectful, serious documentary tone, no jokes, no faces, no cartoon expressions. ")
