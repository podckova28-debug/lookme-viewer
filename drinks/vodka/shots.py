# frame -> (part, line, prompt, note). Several frames per line = fast cuts (the line's time is split between them).
# Style = rum/mead: muted watercolour, cut out on white, lots of white space, people as stick figures with costume props.
# Running gags: POLAND : RUSSIA scoreboard + stick referee; the Great Eagle goblet; "no colour, no smell, no taste";
# Peter's 7 kg iron medal; "you" is always late (pocket watch).
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, cool silver-blue accents "
         "with touches of warm amber; cut out on white, lots of white space; humorous cartoon tone. ")
SF = "simple white round-headed stick figure with dot eyes"
YOU = "stick-figure 'you' "
PETER = "stick-figure Peter the Great (a very tall thin stick figure with a tiny black moustache, a dark green 18th-century coat and a black tricorn hat)"
IVAN = "stick-figure Ivan the Terrible (a stick figure with a long pointed black beard, a fur-trimmed golden cap and a heavy red robe)"
EAGLE = "the Great Eagle goblet (a huge ornate silver goblet with a big double-headed eagle engraved on it, brim-full of clear vodka)"
MEDAL = "a huge round cast-iron medal on a thick iron chain"
SMIR = "stick-figure Pyotr Smirnov (a stick figure with a big bushy grey beard and a black 19th-century frock coat)"
VLAD = "stick-figure Vladimir (a stick figure with a neat moustache, a bowler hat and a battered suitcase)"
MARTIN = "stick-figure salesman John Martin (a 1940s stick figure with a fedora hat, a bow tie and a big grin)"
WATCH = "a big brass pocket watch"
def SCORE(p, r, extra=""):
    return (f"a big wooden-framed chalk scoreboard on an easel reading 'POLAND {p} : RUSSIA {r}'{extra}, next to it a stick-figure referee "
            f"in a black-and-white striped shirt with a whistle; no flags, no other figures")
BOTTLE = "a plain clear glass bottle of vodka with a blank paper label, frosty"
SHOTS = [
 # p0 — the Great Eagle
 (0,0,YOU+"in a powdered wig too big for him, standing at the doors of a grand 18th-century palace ballroom with chandeliers","you"),
 (0,0,"a long banquet table in a candle-lit palace hall, rows of stick-figure guests in wigs and tricorn hats raising glasses, "+PETER+" at the head",""),
 (0,1,"a simple map sketch of the Baltic coast with a dot marked Saint Petersburg, no people","St Petersburg, 1722"),
 (0,1,YOU+"in a powdered wig running through a palace corridor, holding "+WATCH+", sweat drops flying","late!"),
 (0,2,YOU+"in a powdered wig frozen in a doorway while every stick-figure guest at a banquet table turns to stare at him, silence lines","uh-oh"),
 (0,3,"a stick-figure servant in a long red livery coat carrying "+EAGLE+" on a silver tray, walking proudly",""),
 (0,3,EAGLE+", huge, gleaming, close-up, objects only, no people","the Great Eagle"),
 (0,4,"clear vodka sloshing at the very brim of "+EAGLE+", a few drops spilling, objects only, no people","vodka"),
 (0,5,"a cartoon measuring chart: "+EAGLE+" next to a row of three ordinary drinking glasses, it is as big as all of them together, objects only, no people","1.5 litres?!"),
 (0,6,YOU+"in a powdered wig holding "+EAGLE+" with both hands, staring down into it in horror",""),
 (0,7,"a row of stick-figure guests in powdered wigs all shaking their heads nervously and backing away from "+EAGLE+" on a table","no thanks"),
 (0,8,PETER+" leaning forward on a throne, watching intently with one raised eyebrow, a big grin","watching"),
 (0,9,YOU+"in a powdered wig standing in front of "+EAGLE+" on a table, sweating, eyes wide, swallowing nervously with a big comic gulp line at the throat, not drinking","gulp"),
 (0,10,BOTTLE+" standing alone, glowing softly like a museum exhibit, objects only, no people","vodka"),
 (0,11,"a glass of perfectly clear vodka with three crossed-out icons beside it: a paint palette, a nose, a tongue, objects only, no people","no colour, no smell, no taste"),
 (0,12,BOTTLE+" wearing a tiny golden imperial crown, sitting on a red velvet cushion, objects only, no people","an empire"),
 (0,13,"three things in a row: a cannon, a domed palace, a small submarine, each with a small paper tag on a string showing only a little drawing of a vodka bottle (no numbers, no money symbols), objects only, no people",""),
 (0,13,"a small grey submarine with a vodka bottle tied to its periscope like a gift bow, objects only, no people","a navy?!"),
 (0,14,"a gigantic pyramid of vodka bottles towering over a tiny city skyline, objects only, no people","billions"),
 (0,15,YOU+"scratching his head next to a big glass of vodka, a thought bubble with a question mark","from where?"),
 (0,16,"a stick figure in a square-topped red-and-white Polish noble's hat (konfederatka) pointing proudly at itself",""),
 (0,17,"a stick figure in a tall fur ushanka hat pointing proudly at itself",""),
 (0,17,"the two stick figures, one in a konfederatka hat and one in an ushanka hat, glaring at each other nose to nose, little lightning bolts between them",""),
 (0,18,SCORE(0,0),"who's right?"),
 # p1 — alchemists
 (1,0,"a winding road sign pointing back in time with 'MIDDLE AGES' written on it, a medieval castle on a hill behind, no people","way back"),
 (1,1,"a cluttered medieval alchemist's workshop with bubbling glass flasks, coiled tubes and a furnace, a stick-figure alchemist in a pointy hat and long robe stirring",""),
 (1,1,"a copper pot of red wine boiling over a small fire, steam rising into a curly glass tube, objects only, no people","boiling wine"),
 (1,2,"steam travelling through a coiled glass tube cooled in a bucket of water, clear drops dripping out of the end into a small glass, objects only, no people","drip... drip..."),
 (1,3,"a small glass of clear liquid with a little blue flame dancing on top, objects only, no people","it burns!"),
 (1,4,"a small glass of clear liquid next to a crossed-out paint palette, objects only, no people",""),
 (1,4,"a small glass of clear liquid next to a crossed-out nose, objects only, no people",""),
 (1,4,"a small glass of clear liquid next to a crossed-out tongue, objects only, no people","no taste"),
 (1,5,YOU+"tapping his temple with one finger, winking","remember that"),
 (1,6,"an old parchment scroll with the words 'aqua vitae' written in fancy gothic letters, a little glowing heart beside it, objects only, no people","water of life"),
 (1,7,"a medieval apothecary shelf with labelled glass bottles and a little bottle marked 'aqua vitae', objects only, no people","medicine"),
 (1,8,"a stick figure with a bandaged arm wincing while a stick-figure monk dabs clear liquid on it",""),
 (1,8,"a stick figure in a nightcap swallowing a spoonful of clear liquid, its eyes popping wide","for your stomach"),
 (1,9,"an old leather-bound court record book from Sandomierz, Poland, open; the left page heading reads 'SANDOMIERZ' and '1405'; the pages are covered in illegible faded medieval scribble lines (no readable words) except one clearly written word circled in red: 'wódka', objects only, no people","1405"),
 (1,10,"a tiny cute drop of water with dot eyes, wearing a little crown, objects only","'little water'"),
 (1,11,SCORE(1,0),"Poland +1"),
 (1,12,"a stick-figure monk in a black robe and tall black hood working a small copper still in a stone monastery cellar, candles",""),
 (1,12,"a Moscow monastery with onion domes and white walls under snow, no people","legend: 1430"),
 (1,13,"a blank parchment with a big magnifying glass over it, finding nothing, objects only, no people","no proof"),
 (1,14,SCORE(1,1),"Russia +1 (anyway)"),
 (1,15,"a snowy northern landscape with pine forests, a little wooden village, no people","up north"),
 (1,16,"a bare frozen grapevine with icicles and a sad face, objects only, no people","no grapes"),
 (1,17,"golden sheaves of rye and wheat tied in bundles, objects only, no people","rye + wheat"),
 (1,17,"a sack of grain being poured into a copper still, objects only, no people",""),
 (1,18,"a single lumpy potato wearing a tiny party hat, objects only, no people","later: potatoes"),
 (1,19,"a paper cone of golden French fries next to the potato in a party hat, the potato winking, objects only, no people","fries episode!"),
 # p2 — Ivan and the kabak
 (2,0,"a fast-forward arrow made of calendar pages flying, objects only, no people","1550s"),
 (2,1,IVAN+" sitting on a carved wooden throne, scowling",""),
 (2,2,IVAN+" narrowing his eyes, one hand stroking his long beard, a light bulb above his head","hmm"),
 (2,3,"a row of happy stick-figure peasants in fur hats raising little cups of clear spirit and singing, music notes",""),
 (2,4,"a cosy wooden tavern log cabin in the snow with smoke from the chimney and a painted sign over the door reading 'KABAK', no people","kabak"),
 (2,4,"inside a crowded wooden tavern: stick figures in fur hats at long benches drinking from little cups, a big barrel",""),
 (2,5,"a wax-sealed scroll with the tsar's seal reading 'ONLY THE TSAR', objects only, no people",""),
 (2,6,"a little cup of clear spirit being poured, and a stream of gold coins flowing out of it into a big chest, objects only, no people","ka-ching"),
 (2,6,IVAN+" counting a big pile of gold coins with a greedy smile",""),
 (2,7,"a stick-figure tavern keeper in an apron standing nervously next to a chalk chart with a big target line, objects around",""),
 (2,8,"a stick-figure tavern keeper in an apron gulping as "+IVAN+" points at a chalk chart with a line far below the target","not enough!"),
 (2,9,"in front of the same snowy Russian log-cabin tavern with a painted sign reading 'KABAK' over the wooden door: a stick-figure tavern keeper in an apron cheerfully steering a sleepy stick-figure peasant in a fur hat back in through the open door, both with normal stick-figure hands","stay!"),
 (2,10,YOU+"in a fur hat arriving at the wooden door of the same snowy Russian log-cabin tavern with a painted sign reading 'KABAK', holding "+WATCH+", and the stick-figure tavern keeper in an apron cheering with open arms in the doorway","late? great!"),
 (2,11,"a big crossed-out word 'VODKA' written on a wooden board, objects only, no people","not yet"),
 (2,12,"a loaf of rye bread next to a bottle of clear spirit, the bread holding the bottle like a friend, objects only, no people","'bread wine'"),
 (2,13,"a Polish manor house with white columns and a red roof among fields, no people","Poland"),
 (2,13,"a stick-figure Polish nobleman with a long curled moustache, a konfederatka hat and a sash, holding up a parchment charter proudly",""),
 (2,14,"a small copper still in a manor outbuilding, steam puffing, a cat sleeping beside it, objects only, no people","every manor"),
 (2,15,SCORE(2,1),"Poland +1"),
 # p3 — Peter the Great
 (3,0,PETER+" striding forward, huge, confident",""),
 (3,1,PETER+" standing next to a door frame, his head almost touching the top, a measuring tape beside him","2 m!"),
 (3,1,PETER+" dancing on a banquet table with a glass of vodka raised, music notes",""),
 (3,2,"a group of stick figures in silly paper crowns and robes sitting around a table full of bottles, "+PETER+" at the head, a banner overhead",""),
 (3,2,"a hand-drawn club badge reading 'ALL-DRUNKEN SYNOD' with crossed bottles on it, objects only, no people","real name!"),
 (3,3,"an old leather minutes book of a club meeting lying open, its pages full of wild scribbles, doodles, a toppled inkpot and ink splashes, a feather quill, objects only, no people","wild"),
 (3,4,PETER+" with a glowing light bulb above his tricorn hat, pointing a finger up","another idea"),
 (3,5,"a stick-figure drunk in ragged clothes sprawled on the ground hugging an empty bottle, snoring",""),
 (3,5,PETER+" holding up "+MEDAL+" with a wicked grin","a medal!"),
 (3,6,MEDAL+", close-up, dull and heavy, objects only, no people","cast iron"),
 (3,7,MEDAL+" on an old weighing scale, the scale tipped all the way down, objects only, no people","~7 kg!"),
 (3,8,"a stick-figure drunk bent almost double under "+MEDAL+" hanging around his neck",""),
 (3,8,"a calendar showing seven days crossed off one by one, "+MEDAL+" hanging from the calendar, objects only, no people","1 week"),
 (3,9,EAGLE+" spinning back into view with sparkles, objects only, no people","remember me?"),
 (3,10,PETER+" holding "+EAGLE+" and winking","also Peter"),
 (3,11,YOU+"in a powdered wig with "+WATCH+", sweating, as "+PETER+" holds out "+MEDAL+" to him","late x2"),
 (3,12,PETER+" happily sipping a glass of vodka",""),
 (3,13,PETER+" wagging his finger at a staggering stick-figure drunk","not you!"),
 # p4 — empire money, Mendeleev, Smirnov
 (4,0,"a Russian imperial palace with golden domes standing on top of a huge pile of vodka bottles like a foundation, no people","1800s"),
 (4,1,"a stick-figure official in a green uniform handing a big rolled licence to a stick-figure merchant in a top hat",""),
 (4,2,"a stick-figure merchant in a top hat sitting in a bathtub full of gold coins","rich"),
 (4,2,"the same stick-figure merchant in a top hat juggling bags of money","very rich"),
 (4,3,"a big pie chart drawn on paper, one third of it shaped like a vodka bottle, objects only, no people","~1/3 of the budget"),
 (4,4,"a little cannon with a paper tag on a string showing only a small drawing of a vodka bottle (no numbers, no money symbols), objects only, no people","armies"),
 (4,4,"a 19th-century steam train with a paper tag on a string showing only a small drawing of a vodka bottle (no numbers, no money symbols), objects only, no people","railways"),
 (4,4,"a domed palace with a paper tag on a string showing only a small drawing of a vodka bottle (no numbers, no money symbols), objects only, no people","palaces"),
 (4,5,"a single small glass of vodka with a tiny pile of coins next to it, objects only, no people","one glass at a time"),
 (4,6,"a stick-figure scientist (Dmitri Mendeleyev) with long wild hair and a long wild beard, holding a glass of vodka with a big '40%' label",""),
 (4,7,"a big hand-drawn chart of the periodic table of the elements (simple grid of boxes with element symbols), objects only, no people","periodic table"),
 (4,8,"a stick-figure scientist with long wild hair and a beard receiving a big gold trophy shaped like a vodka bottle, confetti","great story"),
 (4,9,"the stick-figure scientist with long wild hair and a long wild beard holding a big gold trophy shaped like a vodka bottle, with a big red rubber stamp 'MYTH' stamped across the trophy, he looks embarrassed","not true"),
 (4,10,"an old printed 19th-century thesis booklet whose cover reads exactly 'ON THE COMBINATION OF ALCOHOL WITH WATER' and '1865', with two small flasks labelled 'alcohol' and 'water' drawn on the cover, no other words, objects only, no people","1865"),
 (4,10,"a glass laboratory jug pouring clear water into a glass flask of clear alcohol on a lab bench, a measuring scale on the flask, a pair of round 19th-century spectacles lying beside it, objects only, no people","alcohol + water"),
 (4,11,"a tax collector's ledger with a stamp '40%' and a pile of coins, objects only, no people","tax rules"),
 (4,12,"the stick-figure scientist with wild hair and beard shrugging sadly","sorry, Dmitri"),
 (4,13,MEDAL+" being pulled away out of frame on its chain, objects only, no people","no medal"),
 (4,14,SMIR+" sweeping the floor in plain peasant clothes",""),
 (4,14,SMIR+" proudly opening the shutters of a small Moscow shop with shelves of vodka bottles","1860s"),
 (4,15,"a golden imperial banquet table set with crystal, one vodka bottle with a blank label in the centre, objects only, no people","the tsar's table"),
 (4,16,SMIR+" in a top hat standing on a mountain of gold coins","serf to rich"),
 (4,17,SCORE(2,2),"Russia +1"),
 # p5 — prohibition, revolution, Smirnoff
 (5,0,"a WWI-era calendar page reading '1914' with a cannon drawn beside it, objects only, no people","1914"),
 (5,1,"stick-figure Tsar Nicholas the Second (a stick figure with a neat short beard, a military cap and a uniform with epaulettes) slamming a fist on a desk",""),
 (5,2,"a vodka bottle wrapped in chains with a big padlock, objects only, no people","banned!"),
 (5,2,"a shop door with a hanging sign 'CLOSED' and shelves of bottles behind it, no people",""),
 (5,3,"a row of stick-figure soldiers in WWI caps standing very straight, drinking glasses of milk","sober!"),
 (5,4,MEDAL+" hanging on a hook on a wall with a little 'RETIRED' tag and cobwebs, objects only, no people","retired"),
 (5,5,"a treasury chest with an empty bottom and a single moth flying out, objects only, no people","empty"),
 (5,6,"a stick figure in a fur hat secretly making spirit in a bathtub with a home-made copper tube, looking over his shoulder",""),
 (5,6,"a stick figure in a fur hat hiding a bottle behind his back, whistling innocently","secret"),
 (5,7,"a calendar page reading '1917' with a red flag-shaped ribbon on it, objects only, no people","1917"),
 (5,7,"an empty imperial throne with a crown left on the seat, objects only, no people","gone"),
 (5,8,"a stick-figure Bolshevik in a leather jacket and peaked cap stamping 'STATE PROPERTY' on everything: a house, a cart, a barrel",""),
 (5,9,"a 19th-century brick vodka factory with chimneys and a big red stamp 'STATE PROPERTY' on the gate, no people",""),
 (5,10,VLAD+" behind iron bars, looking glum","arrested"),
 (5,11,VLAD+" climbing out of a window on a rope of knotted bedsheets at night",""),
 (5,11,VLAD+" running across a snowy field with his suitcase, footprints behind him","escape"),
 (5,12,VLAD+" standing alone in front of the Eiffel Tower holding a nearly empty suitcase","Paris"),
 (5,13,"a wooden hanging sign with the word 'SMIRNOV' painted on it; the final letter V is struck through with one red line and the letters 'FF' are written in red ink just above it; a fountain pen beside it, objects only, no people",""),
 (5,14,"the sign now reading 'SMIRNOFF' with a little shine, objects only, no people","Smirnoff"),
 (5,15,VLAD+" wearing a beret, holding a baguette, smiling politely","très French"),
 (5,16,VLAD+" turning out his empty pockets, a moth flying out","broke"),
 (5,17,VLAD+" shaking hands with a stick figure in a 1930s American suit and hat, a document between them","1933"),
 # p6 — America
 (6,0,"a 1930s American bar with a long wooden counter and shelves, one lonely vodka bottle with cobwebs on it, no people","nobody"),
 (6,1,"a stick-figure cowboy at a bar counter holding a glass of brown whiskey, looking suspiciously at a vodka bottle","whiskey!"),
 (6,2,"a 1939 price tag on a string reading '$14,000' tied to a crate of vodka bottles, objects only, no people","1939"),
 (6,3,MARTIN+" holding a vodka bottle and scratching his head",""),
 (6,4,"a stick-figure American in a 1940s hat sniffing a glass of vodka with a puzzled face, question marks","weird"),
 (6,5,MARTIN+" rubbing his hands together with a sly grin","sneaky"),
 (6,6,"a bottle labelled 'WHITE WHISKEY' in plain hand-lettering, with a fake moustache stuck on it, objects only, no people",""),
 (6,7,"a vodka glass next to a crossed-out nose and a crossed-out tongue, objects only, no people","no smell, no taste"),
 (6,8,"plain stick-figure 'you' with no hat and no costume, raising an eyebrow at the viewer and pointing at a crossed-out nose and a crossed-out tongue","sound familiar?"),
 (6,9,"a 1940s Los Angeles bar with palm trees outside the window, no people","LA"),
 (6,9,"a stick-figure bar owner in a white shirt sitting on a towering stack of ginger beer bottle crates, looking fed up","too much ginger beer"),
 (6,10,"a stick-figure woman with a 1940s headscarf pulling a cart overflowing with shiny copper mugs","too many mugs"),
 (6,11,"vodka, ginger beer and a slice of lime pouring together into a shiny copper mug, objects only, no people",""),
 (6,12,"a frosty copper mug with a lime wedge, glowing, a little party popper beside it, objects only, no people","Moscow Mule!"),
 (6,13,"the small copper mug standing next to "+EAGLE+", which towers over it, objects only, no people","close-ish"),
 (6,14,MARTIN+" walking down a street with a boxy 1940s camera around his neck",""),
 (6,15,"a stick-figure bartender in a waistcoat holding a copper mug and smiling stiffly for a photo, a camera flash","click!"),
 (6,16,MARTIN+" showing a photo to another stick-figure bartender, who looks jealous",""),
 (6,17,"a bar shelf now packed with copper mugs and vodka bottles, objects only, no people","it works"),
 (6,18,"a 1960s cocktail party: stick figures in suits and dresses holding martini glasses","1960s"),
 (6,19,"a stick figure in a black tuxedo and bow tie holding a martini glass with an olive, very cool","vodka martini"),
 (6,20,"a cocktail shaker mid-shake with motion lines, a spoon with a crossed-out circle beside it, objects only, no people","shaken, not stirred"),
 # p7 — Soviet Union
 (7,0,"a vodka bottle with a blank label stamped with a big red star, objects only, no people","the state"),
 (7,1,"a 1920s document with a red seal reading 'STATE MONOPOLY', objects only, no people","1920s"),
 (7,2,"a factory with smoking chimneys built out of stacked vodka bottles, objects only, no people","factories"),
 (7,3,"a stick-figure soldier in a WWII Soviet side cap and greatcoat in a snowy trench",""),
 (7,4,"a small dented metal cup with a measuring line marked '100 g', objects only, no people","100 g"),
 (7,5,"a calendar page reading '1972', objects only, no people","1972"),
 (7,6,"a glass bottle of brown cola with a blank label and a bottle cap standing in front of a snowy Moscow Kremlin tower with a red star on top, objects only, no people","cola"),
 (7,7,"a pile of Soviet rouble coins with a sad face, a crossed-out globe beside it, objects only, no people","useless abroad"),
 (7,8,"a cola bottle and a vodka bottle shaking hands, objects only, no people","deal"),
 (7,9,"a cargo ship full of vodka bottles sailing west and a cargo ship full of cola bottles sailing east, passing each other, objects only, no people",""),
 (7,10,"a calendar page reading '1989', objects only, no people","1989"),
 (7,11,"a row of seventeen small grey old submarines lined up like toys, objects only, no people","17 submarines"),
 (7,11,"an old grey cruiser, frigate and destroyer in a row, each with a paper tag on a string reading only 'cruiser', 'frigate' and 'destroyer' (no numbers, no prices), objects only, no people","+ 3 warships"),
 (7,12,"a cola bottle wearing a tiny admiral's hat standing proudly on the deck of a grey warship, objects only, no people","admiral cola"),
 (7,13,"a scrapyard with a submarine cut into pieces, no people","scrap"),
 (7,14,"stick-figure Mikhail Gorbachev (a bald stick figure with a small birthmark on his head, in a grey 1980s suit) holding a big rubber stamp over a vodka bottle","1985"),
 (7,15,"a paper price tag on a vodka bottle: '4 roubles' crossed out and '10 roubles' written below it, no dollar signs, objects only, no people","prices up"),
 (7,15,"a vineyard with rows of vines chopped down to stumps, no people","vineyards cut"),
 (7,16,"the bald stick figure with a small birthmark, in a grey suit, raising a glass of fizzy mineral water","Mineral Water Secretary"),
 (7,17,PETER+" in a portrait frame on a wall, looking horrified at a glass of mineral water","not approved"),
 (7,18,"a very long queue of stick figures in winter coats and fur hats snaking around a city block to a small shop",""),
 (7,19,"a treasury safe with its door open and empty, a single coin rolling away, objects only, no people","billions lost"),
 # p8 — today
 (8,0,"a modern bar shelf with many plain vodka bottles with blank labels, glowing, objects only, no people","best-sellers"),
 (8,1,"a simple hand-drawn map of northern and eastern Europe with little vodka bottle icons on Poland, Russia, Ukraine, Sweden and Finland, no people",""),
 (8,2,"the same map with a big belt and buckle drawn across the northern countries, objects only, no people","the vodka belt"),
 (8,3,"the stick figure in a konfederatka hat and the stick figure in an ushanka hat arguing, speech bubbles full of scribbles","still arguing"),
 (8,4,"an official certificate with a blue ribbon seal reading 'POLISH VODKA - PROTECTED NAME', objects only, no people","EU"),
 (8,5,"a sheaf of grain and a potato standing side by side like guards, objects only, no people","grain or potatoes"),
 (8,6,SCORE(2,2),"so...?"),
 (8,7,"the stick-figure referee in a striped shirt squinting at a chalk scoreboard 'POLAND 2 : RUSSIA 2' through a magnifying glass; no flags","hmm"),
 (8,8,"the stick-figure referee in a striped shirt shrugging with both hands up next to the scoreboard","nobody knows"),
 (8,9,"an old leather-bound Polish court record book open, the page heading reads 'SANDOMIERZ 1405'; the pages are covered in illegible faded medieval scribble lines (no readable words) except one clearly written word circled in red: 'wódka'; a small square-topped crimson Polish konfederatka cap with a white feather sits on its corner, objects only, no people","written: Poland"),
 (8,10,"a Moscow monastery with onion domes and a little ushanka hat floating above it, no people","legend: Russia"),
 (8,11,"the medieval alchemist's copper still with boiling wine and dripping clear drops, objects only, no people","alchemists"),
 (8,12,"a glass of perfectly clear vodka next to three separate small icons, each with its own red X: a paint palette, a nose, a tongue, objects only, no people","no colour, no smell, no taste"),
 (8,12,"a very long scroll of an argument unrolling off into the distance, objects only, no people","...and a long argument"),
 (8,13,"an 18th-century invitation card with gold edges and a red wax seal with a double-headed eagle, reading 'You are invited' in elegant script, objects only, no people","invitation"),
 (8,14,PETER+" grinning on his throne, raising a glass","remember Peter"),
 (8,15,YOU+"sprinting with "+WATCH+", sweat drops flying","don't be late!"),
 (8,16,SCORE("?","?", extra=" and a piece of chalk lying on the easel ledge"),"your call"),
 (8,17,"a carved Aztec stone tablet with cacao pods and a cup of frothy chocolate, cacao beans scattered like coins, objects only, no people","next: CHOCOLATE"),
]
NEG = " Anatomically correct: every figure has exactly two arms, two hands and two legs; no extra or floating limbs."
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = f" Handwritten black marker note + arrow: '{n}'." if n else " No handwritten notes."
    people = "no people" not in d
    if people:
        note += (f" All people are drawn as {SF}, thin black line bodies, exactly two arms and two legs, with costume props as described; "
                 "no realistic or detailed human figures.")
    extra = " Only what is described: do not add extra people or objects. No brand logos, no flags."
    return STYLE + d + "." + note + extra + (NEG if people else "")
if __name__ == "__main__":
    import collections
    L = {p: len(open(f"vo/p{p}.txt").read().strip().splitlines()) for p in range(9)}
    for p in range(9):
        ls = sorted(set(l for q, l, _, _ in SHOTS if q == p))
        assert ls == list(range(L[p])), (p, ls, L[p])
    print(len(SHOTS), "frames; stick:", sum("stick-figure" in s[2] for s in SHOTS), "objects-only:", sum("no people" in s[2] for s in SHOTS))
