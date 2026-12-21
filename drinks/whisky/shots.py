# frame -> (part, line, prompt, note). Several frames per line = fast cuts.
# Style = vodka/chocolate: watercolour cut out on white, big filled subjects, stick figures with costume props.
# Palette: amber whisky, oak brown, peat-smoke grey, touches of tartan green and red.
# Running gags: the little letter "e" character (whisky vs whiskey); the angels' share (tiny angels sipping from barrels);
# "you" = a monk at the start; callbacks to "water of life" (vodka episode) and "remember the colour".
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber, oak-brown and "
         "peat-smoke grey tones with touches of tartan green and red; cut out on white; the subject is drawn large and fills most "
         "of the frame, balanced composition with a few small supporting details, never a tiny drawing floating in empty space; "
         "humorous cartoon tone. ")
SF = "simple white round-headed stick figure with dot eyes"
YOU = "stick-figure 'you' "
MONK = YOU + "as a monk in a plain brown hooded robe with a rope belt "
KING = "a stick-figure King James IV of Scotland (a stick figure with a small gold crown, a red velvet robe and a short dark beard)"
E = ("a little cartoon lowercase letter 'e' character drawn in thick black ink, with tiny stick arms and legs and a cheeky face "
     "(the only letter in the picture)")
ANGELS = "three tiny chubby stick-figure angels with small white wings and gold halos"
SMITH = "a stick-figure George Smith of Glenlivet (a stick figure with big dark sideburns, a tweed coat and two flintlock pistols in his belt)"
GAUGER = "a stick-figure tax man (a stick figure in a dark 18th-century coat and a black tricorn hat, holding a notebook)"
SMUG = "a stick-figure Highland smuggler in a blue tam o'shanter bonnet and a tartan plaid"
WASH = ("a stick-figure George Washington (a stick figure with white hair tied back, a blue Continental Army coat "
        "with buff facings and a black tricorn hat)")
FARMER = "a stick-figure 1790s Pennsylvania farmer in a broad-brimmed hat and a homespun shirt"
COFFEY = "a stick-figure Aeneas Coffey (a stick figure with grey side whiskers, a dark 1830s frock coat and a top hat)"
TAKE = "a stick-figure young Masataka Taketsuru (a stick figure with neat side-parted dark hair, a 1910s three-piece suit and a small notebook)"
RITA = "a stick-figure Rita (a young woman stick figure with long wavy hair pinned up and a long coat)"
DOC = "a stick-figure 1920s doctor with round spectacles, a white coat and a stethoscope"
STILL = "a big round copper pot still with a long swan neck"
BARREL = "an oak whisky barrel with iron hoops"
GLASS = "a short heavy glass of golden whisky"

SHOTS = [
 # p0 — the monk and the King's order (14)
 (0,0,MONK+"standing in front of a medieval Scottish stone abbey with green hills behind","you"),
 (0,1,"a simple outline map of Scotland with no labels and no text, one dot in the east and a tiny abbey drawing, no people","1494"),
 (0,2,KING+" on a throne in a stone castle hall, holding out a rolled royal order with a red wax seal",""),
 (0,2,MONK+"in an abbey courtyard receiving a rolled parchment from a royal messenger in a tabard, looking puzzled","a strange order"),
 (0,3,"a big heap of sacks of barley in a stone abbey storeroom, objects only, no people","8 bolls of malt"),
 (0,4,"a huge mountain of golden barley grain next to a tiny stone abbey door for scale, objects only, no people","~half a tonne"),
 (0,5,"an unrolled parchment note with a red wax seal on an abbey writing desk with a quill and a candle, the note shows only a tiny drawing of a copper still and a drop, no words, objects only, no people","make aqua vitae"),
 (0,6,MONK+"at a candle-lit writing desk in the abbey, staring at the parchment order, scratching his hood, a small copper still in the corner","oldest record of Scotch"),
 (0,7,"a long row of amber whisky bottles with plain blank labels zooming past on a conveyor belt with speed lines, objects only, no people","dozens per second"),
 (0,8,"three small pictures in a row: a pile of gold coins, an old musket, and an old pharmacy medicine bottle, objects only, no people","fortunes, rebels, medicine"),
 (0,9,"two stick figures in kilts arguing nose to nose with little lightning bolts between them, in a cosy pub with wooden beams and barrels","a fight"),
 (0,10,"a tall amber whisky bottle with a blank label on a wooden bar counter, a big question mark above it, objects only, no people","whisky?"),
 (0,11,"a tall amber whisky bottle with a blank label on a wooden bar counter with "+E+" hopping onto the label, objects only, no people","whiskey?"),
 (0,12,E+" standing on a wooden barrel in a whisky warehouse, shrugging, a tiny question mark above it, objects only","E or no E?"),
 (0,13,MONK+"with a lantern opening the heavy wooden door of the abbey stillroom, warm light inside","let's go"),
 # p1 — monks, water of life, barley, malt (18)
 (1,0,"a group of three stick-figure monks in brown hooded robes working around "+STILL+" in a stone abbey cellar","monks again"),
 (1,1,"a little framed picture on an abbey wall showing a frosty glass of clear vodka next to a medieval parchment scroll, objects only, no people","remember?"),
 (1,2,"an old parchment scroll with the words 'aqua vitae' in fancy gothic letters and a little glowing heart, on an abbey table with a candle, objects only, no people","water of life"),
 (1,3,"a stone Celtic cross on a misty green Scottish hillside, a small abbey below, no people","water of life"),
 (1,4,MONK+"saying a word very fast, a long speech squiggle coming out of his mouth, in a stone cloister","say it fast"),
 (1,5,"a speech bubble with wavy lines over a misty glen with a small stone abbey, objects only, no people","ooshkuh..."),
 (1,6,"a speech bubble getting smaller over a misty glen with a small stone abbey, objects only, no people","ooshky..."),
 (1,7,"a tall amber whisky bottle with a blank label standing on a mossy rock in a misty Scottish glen, objects only, no people","whisky!"),
 (1,8,"a rainy Scottish hillside with a crossed-out grapevine and a field of golden barley, objects only, no people","no grapes"),
 (1,9,MONK+"in a golden barley field beside the abbey, holding up a big bundle of barley proudly","barley"),
 (1,10,"barley grains soaking in a wooden tub of water on the left, and on the right sprouted barley spread on a slatted floor over a small peat fire with grey smoke rising, in a stone abbey malt house, objects only, no people","soak, sprout, dry"),
 (1,11,"a big heap of malted barley on a wooden floor with a wooden shovel stuck in it, objects only, no people","malt"),
 (1,12,"a wooden tub of foamy brown barley beer next to "+STILL+" over a fire in an abbey cellar, objects only, no people","beer -> still"),
 (1,13,"a clear liquid dripping from the end of a copper still's pipe into a small wooden cup, objects only, no people","what comes out?"),
 (1,14,MONK+"taking a tiny sip from a small wooden cup and coughing, eyes watering, steam puffing from his hood, in the abbey cellar","harsh!"),
 (1,15,"a glass of perfectly clear spirit next to a glass of golden whisky, a big red cross over the golden one, on an abbey table, objects only, no people","not golden"),
 (1,16,"a small wooden cup of clear spirit next to a closed oak barrel with a big brass hourglass standing on top of it, objects only, no people","later..."),
 (1,17,MONK+"in the abbey cellar tapping his temple with one finger, winking, a barrel behind him","remember that"),
 # p2 — Ireland vs Scotland, the letter E (13)
 (2,0,"a stick figure in a green Irish cap and a stick figure in a tam o'shanter bonnet and kilt standing back to back with arms crossed, on a rocky coast","who was first?"),
 (2,1,"a stick figure in a green Irish cap standing on a green Irish hill with a stone round tower, a small monastery and grazing sheep behind, pointing proudly at itself","Ireland"),
 (2,2,"a stick-figure Irish monk in a white robe sailing a small leather boat across the sea carrying a tiny copper still","maybe earlier..."),
 (2,3,"a stick figure in a tam o'shanter bonnet and kilt holding up a long parchment scroll with a red wax seal, in front of a stone castle","show me the paper"),
 (2,4,"a simple outline map of Ireland and Scotland with no labels and no text, a dot on the north coast of Ireland with a tiny distillery drawing, no people","1608"),
 (2,5,"a small 17th-century stone farmhouse with a thatched roof beside a river and a water mill in green Irish countryside, a small copper pot still visible through the open door, no signs, no lettering, no people","Bushmills"),
 (2,6,"a quill pen and an inkpot on an old parchment, "+E+" peeking out from behind the inkpot, objects only","the spelling"),
 (2,7,"a tall amber whisky bottle with a blank label on a Scottish rock with heather, "+E+" being kicked off it by a little tartan boot, objects only","Scotland: no E"),
 (2,8,"a tall amber whiskey bottle with a blank label on a green Irish rock with wildflowers, "+E+" sitting happily on top of it, objects only","Ireland: E"),
 (2,9,E+" sitting on a wooden barrel stamped with a simple star, in front of an American log cabin with a rail fence, objects only","America: E"),
 (2,10,"a snowy Canadian pine forest with a maple leaf on a barrel on the left and a Japanese torii gate with cherry blossom on the right, no letter e anywhere, objects only, no people","Canada + Japan: no E"),
 (2,11,"a stick figure in a green Irish cap and a stick figure in a kilt playing tug-of-war with a giant letter e as the rope's prize, on a grassy cliff","one letter"),
 (2,12,"a big brass hourglass beside the giant letter e lying in the grass, objects only, no people","still arguing"),
 # p3 — taxes, smugglers, gaugers, George Smith (16)
 (3,0,"a stick-figure 17th-century tax official in a black coat and tall hat holding a big ledger, peering at a barrel in a Scottish village street","the government"),
 (3,1,"a wooden barrel with a big paper tax notice nailed to it showing only a drawn coin, in a stone-walled storeroom, objects only, no people","1644: first tax"),
 (3,2,"a rising stack of paper tax notices piling up on a desk next to a quill and an ink pot, objects only, no people","more taxes"),
 (3,3,SMUG+" winking, tapping the side of his nose, in a misty Highland glen","so..."),
 (3,4,"two stick-figure Highland smugglers in blue bonnets and plaids hiking up a misty heather mountain path carrying small wooden kegs on their backs","into the hills"),
 (3,5,"a small copper still hidden inside a rocky cave with peat smoke curling out of the entrance, in a misty Highland glen, objects only, no people","thousands"),
 (3,6,"at night under a full moon, "+SMUG+" leading a pony loaded with small kegs along a dark heather path, a lantern covered with a cloth","night run"),
 (3,7,"a wooden coffin in a stone churchyard at night, its lid slightly open showing small whisky kegs inside, objects only, no people","legend: coffins"),
 (3,8,"inside a small stone kirk, a wooden pulpit with a hidden compartment open at the bottom, small whisky kegs inside, objects only, no people","under the pulpit"),
 (3,9,GAUGER+" peering suspiciously through a spyglass across a Highland glen","gaugers"),
 (3,10,GAUGER+" walking alone down a Highland village street while stick-figure villagers in bonnets close their wooden shutters and doors","not popular"),
 (3,11,"a stick-figure government official in an 1820s top hat waving a small white flag of surrender at his desk","1823"),
 (3,12,"a parchment licence with a red wax seal and a small price tag showing a single small coin, on a desk, no readable words, objects only, no people","a cheap licence"),
 (3,13,SMITH+" proudly standing in front of a small stone distillery in a green Highland valley (no signs, no lettering)","Glenlivet"),
 (3,14,"three angry stick-figure Highland smugglers in blue bonnets glaring over a stone wall with their fists clenched","furious"),
 (3,15,SMITH+" walking through a heather glen with a hand resting on each of the two pistols in his belt, looking around carefully","two pistols"),
 # p4 — barrels, colour, the angels' share (15)
 (4,0,MONK+"in a whisky warehouse, tapping his temple with one finger, a glass of clear spirit and a glass of golden whisky on a barrel beside him","remember?"),
 (4,1,"a glass of perfectly clear new spirit on top of a closed oak barrel in a stone warehouse, objects only, no people","clear"),
 (4,2,"long rows of oak whisky barrels stacked on wooden racks in a dim stone warehouse, objects only, no people","barrels everywhere"),
 (4,3,"a cutaway oak barrel showing clear spirit at the top slowly turning golden toward the bottom, a sun and a moon arcing over it several times, objects only, no people","years pass"),
 (4,4,"golden whisky being poured from a barrel tap into a glass in a warm warehouse, the glass glowing amber, objects only, no people","golden!"),
 (4,5,"a smooth golden river of whisky flowing gently out of an oak barrel, objects only, no people","smoother"),
 (4,6,"a glass of golden whisky surrounded by a vanilla pod, pieces of toffee and an oak chip, objects only, no people","vanilla, toffee, wood"),
 (4,7,"a stack of old sherry barrels standing on a Scottish harbour quay beside a moored sailing ship, a rope hoist lowering one more barrel, no people visible, no flags","sherry casks"),
 (4,8,"an oak barrel in a stone warehouse with a small question mark above it, objects only, no people","a problem"),
 (4,9,"a cutaway oak barrel showing the whisky level slightly lower than a dotted line marked inside, objects only, no people","it disappears"),
 (4,10,"thin wisps of golden vapour rising from the wooden staves of an oak barrel into the air of a dim warehouse, objects only, no people","into the air"),
 (4,11,"a cutaway oak barrel with a small slice of the whisky marked with a dotted outline floating upward, objects only, no people","~2% a year"),
 (4,12,"an old Scottish stillman stick figure in a flat cap and apron pointing up at the warehouse ceiling with a knowing smile","a name for it"),
 (4,13,ANGELS+" sitting on top of the oak barrels in a dim warehouse, sipping golden vapour through tiny straws","the angels' share"),
 (4,14,"a stone whisky warehouse roof at dusk with "+ANGELS+" floating above it, smiling, little golden vapour wisps rising to them","happy angels"),
 # p5 — America, Whiskey Rebellion, Washington, bourbon (15)
 (5,0,"a simple outline map of the east coast of North America with no labels and no text, a few small farm and barrel drawings, no people","meanwhile"),
 (5,1,"a stick-figure 1790s American official in a tricorn hat counting a few coins at a desk with a nearly empty money box","1791"),
 (5,2,"a wooden barrel on a farm wagon with a big paper tax notice nailed to it showing only a drawn coin, objects only, no people","a whiskey tax"),
 (5,3,"three angry stick-figure 1790s Pennsylvania farmers in broad-brimmed hats and homespun shirts standing in front of a log cabin and a small copper still, arms crossed","not amused"),
 (5,4,"a stick-figure tax collector in a long coat running away down a dirt road covered in black tar and white feathers, two stick-figure 1790s Pennsylvania farmers in broad-brimmed hats and homespun shirts shaking fists behind him","tar + feathers"),
 (5,5,"five stick-figure 1790s Pennsylvania farmers in broad-brimmed hats and homespun shirts marching along a country road past barrels, each holding one pitchfork (no flags, no guns)","the Whiskey Rebellion"),
 (5,6,WASH+" on a white horse at the front, followed by a short column of six stick-figure militia soldiers in tricorn hats, a long dust cloud behind them suggesting many more (no flags)","~13,000 militia"),
 (5,7,"a deserted country crossroads with a few dropped pitchforks and an abandoned barrel, two crows sitting on a fence, objects only, no people","no real battle"),
 (5,8,WASH+" with a sly smile holding a small barrel behind his back, in front of a stone mill building","plot twist"),
 (5,9,"the stone distillery at Mount Vernon with several copper stills inside, seen through big open doors, no signs, no people","1797"),
 (5,10,"a long row of barrels in front of a big stone distillery building with smoke rising from its chimney, no signs, no people","one of the biggest"),
 (5,11,"a golden field of tall American corn with a small log cabin and a copper still beside it, objects only, no people","corn"),
 (5,12,"the inside of a new oak barrel being charred black by flames, a small fire inside it, objects only, no people","charred oak"),
 (5,13,"a glass of deep amber bourbon next to an ear of corn and a charred oak stave, on a wooden table on a farmhouse porch, objects only, no people","bourbon"),
 (5,14,E+" tipping a tiny straw farmer's hat, sitting on a bourbon barrel on the farmhouse porch, objects only","with an E"),
 # p6 — Coffey still, blends, phylloxera, Ireland's fall (20)
 (6,0,"back in Scotland: a misty Highland glen with a stone distillery with a tall smoking chimney, no signs, no people","back in Scotland"),
 (6,1,COFFEY+" proudly presenting a drawing of a tall column still on a big sheet of paper in an 1830s workshop","1830"),
 (6,2,"a tall column still made of copper and wood, two columns joined by pipes, steam rising, inside an industrial building, objects only, no people","a column still"),
 (6,3,"a tall column still with a steady stream of pale clear spirit flowing out of a pipe into a big vat, a pile of wheat and corn beside it, objects only, no people","light + cheap"),
 (6,4,"a stick figure in a green Irish cap in a distillery, turning its back on the column still with arms crossed","no thanks"),
 (6,5,"a stick figure in a tam o'shanter bonnet and kilt hugging the tall column still happily","yes please"),
 (6,6,"two glasses of whisky, one pale and one dark amber, being poured together into a big glass blending jug on a table, objects only, no people","mix"),
 (6,7,"a tall amber bottle with a blank label marked only with a tiny drawn tartan ribbon, next to the blending jug, objects only, no people","blended Scotch"),
 (6,8,"a tiny cartoon aphid bug with big eyes sitting on a grapevine leaf, objects only, no people","then... a bug"),
 (6,9,"a French vineyard with withered dead vines and a few tiny cartoon bugs crawling on them, a chateau in the distance, objects only, no people","1860s"),
 (6,10,"an empty brandy barrel lying on its side in a French cellar with cobwebs, objects only, no people","no brandy"),
 (6,11,"two stick-figure Victorian gentlemen in top hats in a gentlemen's club with leather armchairs, holding empty glasses and looking puzzled","what now?"),
 (6,12,"a bottle of Scotch with a blank label wearing a tiny tartan bow, standing proudly on a silver tray in the gentlemen's club, objects only, no people","Scotch!"),
 (6,13,E+" waving from a shelf of whiskey bottles in an Irish pub, objects only","remember E?"),
 (6,14,"a world map outline with no labels and no text and lots of tiny whiskey barrels sailing from Ireland in every direction, objects only, no people","#1 in the world"),
 (6,15,"a ship loaded with Irish whiskey barrels turned away from an American harbour, a big padlock and chain on the harbour gate, objects only, no people","Prohibition"),
 (6,16,"a stick figure in a green Irish cap and a stick figure in a British bowler hat pulling a rope tug-of-war over a pile of whiskey barrels","trade war"),
 (6,17,"a stick figure in a green Irish cap with arms folded standing beside a big round copper pot still, frowning at a tall column still on the other side of the room","no machines"),
 (6,18,"a lonely Irish valley with many abandoned distilleries with broken windows and just two distilleries still smoking, no signs, no people","just two left"),
 (6,19,E+" proudly standing on a shiny new Irish whiskey barrel in front of a busy reopened distillery with smoking chimneys, objects only","back!"),
 # p7 — Prohibition medicine, Japan (15)
 (7,0,"a 1920s American city street with a closed saloon whose windows are boarded up, objects only, no people","1920"),
 (7,1,"a big padlock and chains wrapped around a whiskey barrel on a city pavement, objects only, no people","Prohibition"),
 (7,2,"a single whiskey bottle with a blank label peeking out from behind the padlocked barrel, objects only, no people","well, almost"),
 (7,3,DOC+" in his office writing on a small prescription pad, a medicine bottle on his desk","medicine"),
 (7,4,"a small blank paper prescription and a pint bottle with a blank pharmacy label on a doctor's desk next to a row of ten small pebbles with the tenth one golden, no readable words, objects only, no people","1 pint / 10 days"),
 (7,5,"four stick figures in 1920s hats and coats queuing outside a doctor's door, each with one hand pressed to their forehead dramatically","suddenly sick"),
 (7,6,"a busy 1920s pharmacy counter with shelves of medicine bottles with blank labels, a stick-figure pharmacist in a white apron smiling, no signs, no lettering","good business"),
 (7,7,"the padlock on the whiskey barrel springing open with a pop, streamers and confetti flying, objects only, no people","1933"),
 (7,8,TAKE+" standing on the deck of an ocean liner, looking out at the horizon, in 1918","a young man"),
 (7,9,TAKE+" arriving in a Scottish town with a suitcase, stone houses and a distillery chimney behind him","1918"),
 (7,10,TAKE+" writing busily in his notebook next to a copper pot still in a Scottish distillery, a stillman in a flat cap pointing at the still","notes"),
 (7,11,TAKE+" and "+RITA+" standing together on a ship's deck, he holds a fat notebook and a suitcase, she waves goodbye to Scotland","+ Rita"),
 (7,12,"a Japanese distillery with copper pot stills, wooden buildings and a snowy mountain behind, no signs, no people","Japanese whisky"),
 (7,13,"a gold trophy cup next to a glass of whisky on a podium with confetti, objects only, no people","best in the world"),
 (7,14,E+" sitting sulkily with a tiny suitcase outside the wooden door of a Japanese distillery, objects only","no E"),
 # p8 — today + callbacks (17)
 (8,0,"a world map outline with no labels and no text and tiny copper stills drawn on many countries, objects only, no people","everywhere"),
 (8,1,"a long row of amber whisky bottles with plain blank labels zooming along a conveyor belt with speed lines, objects only, no people","dozens per second"),
 (8,2,ANGELS+" floating above a modern warehouse, still sipping golden vapour with tiny straws, waving","still sipping"),
 (8,3,YOU+"in a modern hoodie tapping his temple with one finger, a thought bubble showing a monk with a parchment","remember"),
 (8,4,MONK+"holding the royal parchment in the abbey courtyard, smiling at the viewer","a monk"),
 (8,5,"a huge mountain of golden barley grain next to a tiny stone abbey door for scale, objects only, no people","barley"),
 (8,6,"an old parchment scroll with the words 'aqua vitae' in fancy gothic letters and a little glowing heart, objects only, no people","water of life"),
 (8,7,SMUG+" leading a pony loaded with kegs at night","smugglers"),
 (8,8,"long rows of oak whisky barrels in a dim stone warehouse, objects only, no people","barrels"),
 (8,9,WASH+" on a white horse","rebels"),
 (8,10,"a tall copper and wood column still, objects only, no people","the column"),
 (8,11,"a 1920s pharmacy counter with medicine bottles, objects only, no people","pharmacies"),
 (8,12,TAKE+" writing in his notebook","a notebook"),
 (8,13,"two tall amber bottles with blank labels side by side, one with "+E+" sitting on top and one without, objects only","still can't spell it"),
 (8,14,YOU+"in a modern hoodie holding up two hand-made signs, one showing a big letter e and one showing a crossed-out letter e","team E?"),
 (8,15,"a big speech bubble full of tiny letter e characters and crossed-out e's, objects only, no people","comments!"),
 (8,16,"a bunch of purple grapes, a clay amphora and a cuneiform clay tablet on a stone table, objects only, no people","next: WINE"),
]

# Finale montage re-uses earlier frames (callbacks; no new generation): frame -> source frame
NEG = " Anatomically correct: every figure has exactly two arms, two hands and two legs; no extra or floating limbs."
def prompt(i):
    p, l, d, n = SHOTS[i - 1]
    note = f" Handwritten black marker note + arrow: '{n}'." if n else " No handwritten notes."
    people = "no people" not in d and "objects only" not in d
    if people:
        note += (f" All people are drawn as {SF}, thin black line bodies, exactly two arms and two legs, with costume props as described; "
                 "no realistic or detailed human figures.")
    extra = " Only what is described: do not add extra people or objects. No brand logos, no flags, no other text."
    return STYLE + d + "." + note + extra + (NEG if people else "")

def _find(part, line, k=0):
    ks = [i for i, s in enumerate(SHOTS, 1) if s[0] == part and s[1] == line]
    return ks[k]
REUSE = {}
SKIP_GEN = set()
def _setup_reuse():
    R = {(8, 4): (0, 2, 1), (8, 5): (0, 4, 0), (8, 6): (1, 2, 0), (8, 7): (3, 6, 0), (8, 8): (4, 2, 0),
         (8, 9): (5, 6, 0), (8, 10): (6, 2, 0), (8, 11): (7, 6, 0), (8, 12): (7, 10, 0), (8, 1): (0, 7, 0)}
    for (p, l), (sp, sl, k) in R.items():
        REUSE[_find(p, l)] = _find(sp, sl, k)
    SKIP_GEN.update(REUSE)
_setup_reuse()

if __name__ == "__main__":
    from collections import Counter
    c = Counter((p, l) for p, l, d, n in SHOTS)
    print(len(SHOTS), "frames,", len(SHOTS) - len(SKIP_GEN), "to generate; frames/line", round(len(SHOTS) / len(c), 2))
    for p in range(9):
        n = sum(1 for _ in open(f"/home/user/lookme-viewer/drinks/whisky/vo/p{p}.txt"))
        miss = [l for l in range(n) if (p, l) not in c]; extra = [l for (pp, l) in c if pp == p and l >= n]
        if miss or extra: print("part", p, "missing", miss, "extra", extra)
    print("reuse", REUSE)
