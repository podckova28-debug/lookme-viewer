"""What Dying From Every Medieval Disease Felt Like - food-and-drinks (ketchup) format, ranked from 'annoying' to 'worst'.
One line = one VO clip = one frame. Narrator only (George). 'You' = stick-figure medieval peasant in a brown hood.
Running gag: the medieval doctor's cure (bloodletting) keeps coming back for every disease; the rank card (#10 ... #1).
python3 plan.py -> voices/medieval_ketchup/lines.txt + frames.json. Images: gpt_image_2_6, default quality.
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "the whole subject is fully visible, cut out on white with lots of white space around it, like a sticker. ")
PEOPLE = ("Anatomy: every person has exactly one head, two arms attached at the shoulders, two hands with five fingers each, two legs; "
          "hands simple and clearly drawn; people stand apart, not overlapping. ")
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small brown medieval peasant hood with a short point, ")
DOC = "a medieval physician in a long dark red robe and a round red cap, a grey beard, "
def RANK(n, name): return (f"a big old parchment card with a plain round red wax seal stamped with a simple cross, on it in big bold black brush-pen letters the rank '#{n}' and below it the word '{name}'; "
                           "objects only. No other text.")
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N = 'N'
L = [
 # ---- a: intro ----
 ('a01',N,"It's the year thirteen hundred. You're a peasant in England. Congratulations. You've already survived childhood.", YOU+"standing proudly in a muddy medieval village lane with thatched cottages, hands on hips", 'England, 1300', 'him'),
 ('a02',N,"That's harder than it sounds. A huge share of children didn't.", "a tiny wooden cradle next to a small wooden cross; objects only, gentle, not sad-gory", '', ''),
 ('a03',N,"But now the real problems start. Because the Middle Ages had a lot of ways to get sick.", "an old wooden medieval apothecary shelf crowded with mysterious jars, dried herbs, a skull and a leech jar; objects only", '', ''),
 ('a04',N,"And almost every one of them came with the same cure.", PEOPLE+DOC+"proudly holding up a small knife and a brass bowl, ready to let blood", 'the cure', 'the knife'),
 ('a05',N,"Bloodletting. Feeling ill? Lose some blood. Feeling worse? Lose some more.", YOU+"sitting on a stool with one arm held out over a brass bowl, looking doubtful, a tiny trickle of red, not gory", '', ''),
 ('a06',N,"So let's go through them. From the merely miserable, to the absolute worst.", "a long wooden ladder with ten rungs leaning on nothing, the bottom rung small and the top rung marked with a tiny skull; objects only", '', ''),

 # ---- b: #10 ague (malaria) ----
 ('b01',N,"Number ten. Malaria. Back then, they called it the ague.", RANK(10, 'MALARIA'), '', ''),
 ('b02',N,"You live near the marshes of eastern England. Lovely and flat. And full of mosquitoes.", "a misty flat English marsh with reeds, a tiny thatched hut, and clouds of small mosquitoes; no people", 'the Fens', 'the marsh'),
 ('b03',N,"One day you start shaking with cold. Your teeth chatter so hard you can't speak.", YOU+"wrapped in a blanket, shivering violently with motion lines, teeth chattering, icicles on his hood", '', ''),
 ('b04',N,"Then the fire. A burning fever. Then sweat. Then you feel almost fine.", YOU+"lying on a straw mattress, red-faced and sweating, steam rising from him", '', ''),
 ('b05',N,"And two days later, it all starts again. Like clockwork. For months.", "a hand-drawn medieval calendar wheel with every third day marked with a little shivering face; objects only, no letters", '', ''),
 ('b05b',N,"Inside you, a tiny parasite is bursting your red blood cells. Millions of them, all at the same moment. That's the shaking.", "a simple anatomy-book drawing of a few round red blood cells, one of them bursting open with tiny dots spilling out; objects only, not gory", '', ''),
 ('b05c',N,"After months of this, you're pale and weak. And your spleen swells up, like a sponge full of water.", YOU+"looking pale and tired, holding his slightly swollen left side with one mitten hand", 'spleen', 'his side'),
 ('b06',N,"And yes, England really had malaria, until the nineteenth century.", "a cartoon mosquito with exactly six thin legs, all six attached to the middle of its body, one pair of wings, a long thin nose, wearing a tiny medieval crown, standing on a reed; objects only", 'malaria', 'the mosquito'),
 ('b07',N,"One folk cure was wearing a live spider inside a nutshell, around your neck.", YOU+"looking down nervously at a walnut shell on a string around his neck, a tiny spider leg poking out of it", '', ''),
 ('b08',N,"It didn't work. But at least you weren't lonely.", "a cute tiny spider sitting in half a walnut shell, waving one leg; objects only", '', ''),

 # ---- c: #9 bloody flux (dysentery) ----
 ('c01',N,"Number nine. Dysentery. Back then, the bloody flux.", RANK(9, 'DYSENTERY'), '', ''),
 ('c02',N,"It starts with a cramp. Then you need the latrine. Then again. And again. Twenty times a day.", YOU+"running desperately towards a small wooden medieval outhouse, a long queue of tally marks scratched on its door", '', ''),
 ('c03',N,"Soon there's blood. You can't keep water in. You shrink, like a grape turning into a raisin.", "one single small round juicy green grape berry (no stem, no leaf) next to one single small shrivelled dark brown raisin, both with tiny worried cartoon faces; objects only", '', ''),
 ('c04',N,"The cause? Bacteria, from dirty water and dirty hands.", "a medieval village well right next to a pigsty and a dung heap, flies buzzing; no people", 'the problem', 'the well'),
 ('c04b',N,"They eat into the lining of your gut, and leave it full of sores. That's where the blood comes from.", "a simple anatomy-book drawing of a short section of intestine cut open, with a few small red sores on its inner wall; objects only, not gory", 'sores', 'the red spots'),
 ('c05',N,"It loved armies. Thousands of men camped together, with no idea what a sewer was.", "a medieval army camp of many small canvas tents in a muddy field, banners, smoke; seen from far away", '', ''),
 ('c06',N,"It killed more soldiers than swords. It probably killed Henry the Fifth, the hero of Agincourt.", PEOPLE+"a medieval English king in armour with a gold crown, lying pale and weak on a camp bed in a tent", 'Henry V', 'the king'),
 ('c07',N,"The cure? Bloodletting. On a man who's already lost all his fluids.", PEOPLE+DOC+"cheerfully approaching a cot, holding a small knife and an empty brass bowl; on the cot lies one simple hand-drawn stick figure with a round white head, dot eyes and a horrified mouth, white mitten hands, exactly two arms and two legs, wearing a small brown medieval peasant hood", '', ''),
 ('c08',N,"Bold choice.", YOU+"lying on a cot, giving a weak thumbs down with one mitten hand", '', ''),

 # ---- d: #8 St Anthony's fire ----
 ('d01',N,"Number eight. Ergot poisoning. They called it Saint Anthony's fire.", RANK(8, "ERGOT POISONING"), '', ''),
 ('d02',N,"It's a wet summer. The rye in the fields has strange black spurs growing on it.", "a close-up of rye ears in a field with several dark purple-black horn-shaped spurs growing out of the grains; objects only", 'ergot', 'the black spurs'),
 ('d03',N,"You bake it into bread anyway. It's all you have.", YOU+"pulling a dark loaf of rye bread out of a stone oven with a wooden peel, smiling innocently", '', ''),
 ('d04',N,"A few weeks later, your hands and feet start to burn. Like they're on fire from the inside.", YOU+"hopping on one leg, little cartoon flames coming out of his hands and feet, eyes wide", '', ''),
 ('d05',N,"Then they go cold, and numb, and dark. And in the worst cases, they simply fall off.", "a simple medieval wooden peg leg (a plain carved wooden stump with a leather strap) lying on the floor next to one old medieval leather turnshoe with no laces; objects only, not gory", '', ''),
 ('d06',N,"Others got the other version. Fits, twitching, and wild visions.", YOU+"staring wide-eyed at floating swirly cartoon visions of dancing fish and a giant eye above him, dizzy spirals", '', ''),
 ('d07',N,"It was a fungus called ergot. It squeezes your blood vessels shut. A chemical in it is a cousin of LSD.", "a simple medieval iron balance scale with a beam and two hanging pans, one pan holding dark ergot spurs and the other pan with a small weight, with tiny psychedelic rainbow swirls rising from it; objects only", '', ''),
 ('d08',N,"Monks of the Order of Saint Anthony ran hospitals for the victims. And many got better there.", PEOPLE+"a kind medieval monk in a black robe with a blue T-shaped cross on it, handing a white loaf of bread to a sick peasant in a plain tunic who reaches for it with both open hands, in a simple stone hospital", 'Antonine monks', 'the monk'),
 ('d09',N,"Their secret? Probably the good wheat bread they served instead of rye.", "a white wheat loaf with a tiny golden halo above it; objects only", 'the miracle', 'the loaf'),

 # ---- e: #7 king's evil ----
 ('e01',N,"Number seven. Tuberculosis of the neck. They called it the king's evil.", RANK(7, "NECK TUBERCULOSIS"), '', ''),
 ('e02',N,"Lumps appear on your neck. They grow, they swell, and some of them burst.", YOU+"touching big round swollen lumps on the side of his neck with a worried face, not gory", '', ''),
 ('e02b',N,"Then they don't heal. They leak pus through little holes in your skin, for months. Sometimes for years.", YOU+"with a cloth bandage wrapped around his neck, a few small yellow damp spots on the cloth, sighing, not gory", '', ''),
 ('e02c',N,"When they finally close, they leave thick, puckered scars. Everyone can see you had it.", YOU+"holding up a small round polished metal hand mirror and looking at a few pale scar lines on his neck, unhappy", '', ''),
 ('e03',N,"It's the same germ that attacks the lungs. Here, it settles in the glands of your neck.", "a simple anatomy-book drawing of a human neck with a few swollen glands circled; objects only", 'tuberculosis', 'the glands'),
 ('e04',N,"And the cure was the king. English and French kings were believed to heal it, just by touching you.", PEOPLE+"a medieval king in a red robe and gold crown gently touching the neck of a kneeling peasant, a queue of peasants waiting", "the king's touch", 'the king'),
 ('e05',N,"You'd even get a gold coin to wear around your neck.", "an old medieval English gold coin showing a tiny angel with wings, with a small hole near its edge and a white ribbon threaded through the hole; objects only", '', ''),
 ('e06',N,"The tradition lasted for centuries. One king, Charles the Second, touched nearly a hundred thousand people.", PEOPLE+"a 17th-century English king with a long black curly wig, looking exhausted, his hand raised, a huge endless queue behind him", '100,000', 'the queue'),
 ('e07',N,"It didn't cure anyone. But the free gold was nice.", YOU+"biting a gold coin to test it, pleased", '', ''),

 # ---- f: #6 leprosy ----
 ('f01',N,"Number six. Leprosy.", RANK(6, 'LEPROSY'), '', ''),
 ('f02',N,"It begins with a pale patch on your skin. You touch it. You feel nothing.", YOU+"poking a pale patch on his own stick arm with one finger, confused question mark above his head", '', ''),
 ('f03',N,"The germ attacks your nerves. So you stop feeling pain in your hands and feet.", "a simple anatomy-book drawing of a hand with its nerves drawn as thin lines, some lines fading away; objects only", 'nerves', 'the fading lines'),
 ('f04',N,"That sounds nice. It isn't. You burn yourself and don't notice. You cut yourself and don't notice.", YOU+"cheerfully holding his hand over a candle flame, totally unbothered, while a friend beside him screams", '', ''),
 ('f05',N,"Over years, those injuries pile up. That's what damaged fingers and toes. They didn't just drop off.", "an old leather boot with a small hole worn through the sole; objects only", '', ''),
 ('f05b',N,"In the worst form, the skin on your face thickens into lumps. Your eyebrows fall out. The bridge of your nose can collapse.", "an old medieval medical woodcut-style drawing of a calm man's head in profile, with a few smooth lumps on his forehead and cheek and no eyebrows; objects only, not gory", '', ''),
 ('f06',N,"People thought it was a punishment from God. Lepers lived outside towns, in special houses.", "a lonely small stone leper house with a little chapel outside a medieval town wall, on a hill; no people", '', ''),
 ('f07',N,"In some places, a leper carried a wooden clapper, to warn others that he was coming.", "a medieval wooden clapper rattle with three wooden boards on a handle; objects only", '', ''),
 ('f08',N,"The irony? Leprosy is one of the hardest diseases to catch. Most people are naturally immune.", YOU+"standing next to a leper in a grey cloak, both waving hello, a small green tick mark above them", '95% immune', 'him'),
 ('f09',N,"Today it's cured with a few months of pills.", "a simple blister pack of pills; objects only, no letters", '', ''),

 # ---- g: #5 dancing mania ----
 ('g01',N,"Number five is the strangest one. The dancing plague.", RANK(5, 'DANCING PLAGUE'), '', ''),
 ('g02',N,"Strasbourg, fifteen eighteen. A woman steps into the street, and starts to dance.", PEOPLE+"a medieval woman in a long brown dress and white headscarf dancing alone in a cobbled street, arms up, eyes closed", 'Strasbourg, 1518', 'her'),
 ('g03',N,"She can't stop. She dances for days.", "a pair of worn-out leather shoes with holes in the soles and little motion lines, still tapping on their own; objects only", '', ''),
 ('g04',N,"Then others join her. Within weeks, dozens of people are dancing in the streets.", PEOPLE+"a crowd of ten medieval townspeople dancing wildly in a town square, all spread apart, exhausted faces", '', ''),
 ('g04b',N,"Imagine what that does to a body. Your feet blister, then bleed. Your shoes fill with blood. And you keep going.", "two sore bare feet with red blisters, loosely wrapped in strips of cloth, with little motion lines as if still dancing; objects only, not gory", '', ''),
 ('g04c',N,"No water, no rest, no sleep. Your muscles start to break down. Your heart races, for days.", YOU+"still dancing, completely exhausted, a cartoon red heart pounding out of his chest with motion lines", '', ''),
 ('g05',N,"The city council had a brilliant idea. More dancing. They hired musicians and built a stage.", PEOPLE+"three medieval musicians playing a lute, a flute and a bagpipe playing on a small wooden stage, a council man in a fur-trimmed robe nodding approvingly", '', ''),
 ('g06',N,"It did not help.", YOU+"dancing on the stage, sweating and exhausted, looking at the viewer desperately", '', ''),
 ('g07',N,"Some reports say dancers died of exhaustion. Nobody knows what caused it. Mass panic and stress are the main suspects.", "a big hand-drawn question mark made of a dotted trail of plain oval shoe-sole prints, without toes; objects only", '?', 'the question mark'),

 # ---- h: #4 sweating sickness ----
 ('h01',N,"Number four. The sweating sickness.", RANK(4, 'SWEATING SICKNESS'), '', ''),
 ('h02',N,"England, fourteen eighty five. A new disease appears, and it's fast. Terrifyingly fast.", "a medieval sand hourglass with the sand running out extremely fast, motion lines; objects only", '', ''),
 ('h03',N,"First a sense of dread. Then chills, a headache, and pain everywhere.", YOU+"sitting at a dinner table, suddenly frozen with a look of dread, a spoon in his hand", '', ''),
 ('h04',N,"Then the sweating. Buckets of it. A raging thirst. And a deep urge to sleep.", YOU+"lying in bed soaked, a puddle on the floor, eyelids drooping, a jug of water in hand", '', ''),
 ('h04b',N,"Your heart pounds. Your lungs struggle. And all that sweat drains the water and salt out of your body, in just a few hours.", "a simple anatomy-book drawing of a human heart with fast motion lines and little sweat drops flying off it; objects only", '', ''),
 ('h05',N,"People said you could be merry at dinner, and dead by supper.", "a medieval dinner table with a half-eaten roast, a fallen goblet and an empty chair; objects only", 'dinner', 'the chair'),
 ('h06',N,"Strangely, it hit healthy young men, and the rich, hardest. Henry the Eighth was so scared, he kept moving house.", PEOPLE+"a large Tudor king in a feathered cap and padded doublet hurrying out through a Tudor palace gate on foot, servants carrying chests", 'Henry VIII', 'the king'),
 ('h07',N,"After fifteen fifty one, it vanished. Forever. Nobody knows what it was.", "an empty medieval stone doorway with a faint dotted outline of a ghostly figure in a long hooded medieval tunic walking away into it; no other objects; objects only", 'gone', 'the outline'),

 # ---- i: #3 smallpox ----
 ('i01',N,"Number three. Smallpox.", RANK(3, 'SMALLPOX'), '', ''),
 ('i02',N,"A high fever, a terrible backache. Then red spots, everywhere, that fill with fluid.", YOU+"in bed with many small red spots on his round head and arms, miserable, a wet cloth on his forehead", '', ''),
 ('i02b',N,"And they're not just on your skin. They're in your mouth and throat too. Swallowing feels like eating glass.", YOU+"holding his throat with one mitten hand and wincing, trying to sip from a small wooden cup in the other hand", '', ''),
 ('i02c',N,"The blisters pack together on your face, your arms, even the palms of your hands and the soles of your feet.", "a simple anatomy-book drawing of one open human hand, palm up, with exactly five fingers, covered in small round firm blisters; objects only, not gory", '', ''),
 ('i02d',N,"After about two weeks, they crust over, and fall off as scabs. The scars stay for life.", YOU+"holding up a small round polished metal hand mirror and sadly looking at small pale pockmarks on his round face", '', ''),
 ('i03',N,"It killed around three in ten. Survivors were left scarred, some blind.", "ten small simple wooden figures in a row, three of them tipped over; objects only", '3 in 10', 'the fallen figures'),
 ('i04',N,"The medieval cure was colour therapy. Wrap the patient in red. Red curtains, red blankets, everything red.", YOU+"sitting in a bed where everything is red: red blankets, red curtains, red pillow, looking unconvinced", '', ''),
 ('i05',N,"We have a whole video on how a cow finally beat it.", "a brown and white cow winking, a small play-button icon next to it; no letters", 'see: smallpox', 'the cow'),

 # ---- j: #2 bubonic plague ----
 ('j01',N,"Number two. Bubonic plague. The Black Death.", RANK(2, 'BUBONIC PLAGUE'), '', ''),
 ('j02',N,"Thirteen forty eight. Ships arrive from the east, carrying rats, and the rats carry fleas.", "a medieval wooden cog ship at a harbour, small rats running down the mooring rope; no people", '', ''),
 ('j03',N,"A flea bites you. A few days later, the fever hits.", "a big cartoon flea seen from the side with a smug face and a tiny hood, exactly six jointed legs, three on each side, all clearly visible; objects only", '', ''),
 ('j04',N,"Then the buboes. Painful swellings in your groin, your armpit or your neck, as big as an egg.", YOU+"lifting one arm and looking in horror at a big round swelling in his armpit, the size of an egg, not gory", 'bubo', 'the swelling'),
 ('j04b',N,"A bubo is a lymph node. Your body's germ filter. It traps the plague bacteria, and they multiply inside it, until it swells up and turns dark.", "a simple anatomy-book drawing of a human armpit and upper arm with the small lymph nodes shown as beads, one of them swollen and dark; objects only, not gory", 'lymph node', 'the dark bead'),
 ('j05',N,"Your fingers and toes can turn black. Within about a week, around half of victims are dead.", "a simple drawing of a hand with the fingertips darkened, drawn like an old medical woodcut; objects only, not gory", '', ''),
 ('j05b',N,"If the plague gets into your blood, tiny clots block the vessels in your fingers and toes. The flesh dies. That's the black.", "a simple anatomy-book drawing of a blood vessel cut open, with small dark clots blocking it; objects only", 'clots', 'the dark lumps'),
 ('j06',N,"In four years, it killed a third to a half of everyone in Europe.", "a map of medieval Europe drawn on old parchment, with a dark shadow spreading across it from the east; no letters", '1/3 to 1/2', 'the shadow'),
 ('j07',N,"The cures? Bloodletting, of course. Cutting open the buboes. Or putting a dried toad on them.", PEOPLE+DOC+"holding up a dried flat toad with tweezers, examining it seriously", '', ''),
 ('j08',N,"The Pope's doctor told him to sit between two huge fires all day. And actually, the Pope survived.", PEOPLE+"a medieval pope in white robes and a tall white mitre sitting on a chair between two big bonfires, sweating", 'the Pope', 'him'),
 ('j09',N,"And the famous plague doctor with the bird mask? He shows up three hundred years later. Wrong century.", "a 17th-century plague doctor's beak mask and black hat lying on a table with a big red cross drawn through it; objects only", 'wrong century', 'the mask'),

 # ---- k: #1 pneumonic plague ----
 ('k01',N,"And number one. The worst of them all. The same plague, in your lungs.", RANK(1, 'PNEUMONIC PLAGUE'), '', ''),
 ('k02',N,"If the plague reaches your lungs, you start coughing. And every cough spreads it, straight through the air.", YOU+"coughing hard, a cartoon cough cloud full of small dark dots spreading towards the viewer", '', ''),
 ('k03',N,"You cough up blood. You struggle to breathe.", YOU+"lying in bed under a blanket pulled up to his chest, both arms resting on top of the blanket, one mitten hand on his chest, pale; on the bedside stool a white cloth with a few small red spots, not gory", '', ''),
 ('k04',N,"No buboes, no warning. Untreated, it killed almost everyone who caught it, within two or three days.", "a medieval hourglass almost empty next to a single candle that has just gone out, a thin wisp of smoke; objects only", '2 days', 'the hourglass'),
 ('k05',N,"In the worst towns, there weren't enough living people left to bury the dead.", "an empty medieval village street with open doors, a lone cart, crows on a roof; no people", '', ''),
 ('k06',N,"Today, one course of antibiotics cures it.", "a modern glass medicine bottle of pills and a glass of water; objects only, no letters", '', ''),

 # ---- l: outro ----
 ('l01',N,"So, that's ten ways to die in the Middle Ages.", YOU+"standing at the bottom of the ten-rung wooden ladder, looking up at it, overwhelmed", '', ''),
 ('l02',N,"Almost all of them are curable today. Clean water, antibiotics, vaccines, and decent bread.", "a glass of clean water, a pill bottle, a vaccine vial and a white loaf of bread in a neat row; objects only, no letters", '', ''),
 ('l03',N,"Except one. Malaria, the gentle number ten, still kills about six hundred thousand people a year.", "a cartoon mosquito with exactly six thin legs, only one pair of wings (two wing shapes in total) and a long thin nose, wearing a tiny crown, standing with all six legs on top of a modern globe, smug; objects only", 'still here', 'the mosquito'),
 ('l04',N,"And one thing never changed. Bloodletting was used for over two thousand years.", PEOPLE+DOC+"proudly holding up his knife and bowl again, beaming", '', ''),
 ('l05',N,"So, which one would you pick? Tell me in the comments. Personally, I'd take the spider in the nutshell.", YOU+"holding up a walnut shell, the little spider waving from it, both smiling at the viewer", '', ''),
]

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/medieval_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|NARRATOR|{t}\n")
    def has_people(p): return not ('objects only' in p or 'no people' in p.lower() or p.startswith('a big old parchment card'))
    frames = [{'id': i, 'line': t, 'prompt': ST + (PEOPLE if has_people(p) and not p.startswith(PEOPLE) else '') + p + ('' if p.startswith('a big old parchment card') else '.' + NOTE(n, tg))} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
