"""What Dying From Every Wild West Disease Felt Like - same format as medieval_ketchup, ranked from 'bad' to 'worst'.
One line = one VO clip = one frame. Narrator only (George). 'You' = stick-figure emigrant in a small brown cowboy hat.
Running gag: the frontier doctor's cure (whiskey, and calomel = mercury) comes back for every disease; rank = a WANTED poster.
python3 plan.py -> voices/wildwest_ketchup/lines.txt + frames.json. Images: gpt_image_2_6, 16:9.
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "the whole subject is fully visible, cut out on white with lots of white space around it, like a sticker. ")
PEOPLE = ("Anatomy: every person has exactly one head, two arms attached at the shoulders, two hands with five fingers each, two legs; "
          "hands simple and clearly drawn; people stand apart, not overlapping. ")
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small brown cowboy hat and a small red neckerchief, ")
DOC = "a frontier doctor in a long black frock coat and a black wide-brimmed hat, a grey moustache, "
def RANK(n, name): return (f"an old Wild West wanted poster on yellowed paper nailed to a plank with two nails, at the top the word 'WANTED', "
                           f"in the middle in big bold black letters the rank '#{n}', and below it the words '{name}'; objects only. No other text.")
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N = 'N'
L = [
 # ---- a: intro ----
 ('a01',N,"It's eighteen forty nine. You've sold your farm, bought a wagon, and joined the rush west.", YOU+"proudly standing next to a covered wagon with white canvas, thumbs up", 'Ohio, 1849', 'him'),
 ('a02',N,"Two thousand miles of prairie, rivers and mountains. Four to six months on foot.", "a long winding dirt trail across prairie towards distant snowy mountains, a tiny covered wagon pulled by two small oxen on it; no people, no signature, no scribbles", '2,000 miles', 'the trail'),
 ('a03',N,"You're worried about rattlesnakes, river crossings and outlaws.", "a coiled rattlesnake, a fast river and an outlaw's black hat with a bandana, arranged side by side; objects only", '', ''),
 ('a04',N,"But the thing that will most likely kill you is much smaller.", "a tiny round cartoon germ with a smug face, a tiny cowboy hat, exactly two little arms with fists on its hips and two little legs, nothing else sticking out of it, under a big magnifying glass; objects only", '', ''),
 ('a05',N,"And the frontier doctor has the same two cures for almost everything. Whiskey. And mercury.", PEOPLE+DOC+"proudly holding up a bottle of whiskey in one hand and a small glass jar of white powder in the other", 'the cure', 'the bottle'),
 ('a06',N,"So, let's rank them. From bad, to the absolute worst.", "a row of ten wanted posters nailed to a long wooden fence, getting bigger from left to right; objects only, no letters", '', ''),

 # ---- b: #10 Rocky Mountain spotted fever ----
 ('b01',N,"Number ten. Rocky Mountain spotted fever.", RANK(10, 'SPOTTED FEVER'), '', ''),
 ('b02',N,"You make camp in the mountains. A tiny tick crawls into your hair, and bites.", YOU+"sleeping by a small campfire under a pine tree, a tiny tick on his hat", '', ''),
 ('b03',N,"A week later: a burning fever, a pounding headache, and muscles that ache like you've been trampled.", YOU+"lying on a bedroll by a dead campfire, red-faced, holding his head with both mitten hands", '', ''),
 ('b04',N,"Then the spots. They start on your wrists and ankles, and creep inwards. Even onto your palms.", "a simple anatomy-book drawing of one open human hand and wrist with exactly five fingers, covered in small red spots, more on the wrist; objects only, not gory", '', ''),
 ('b05',N,"Inside, the germ is attacking the walls of your tiny blood vessels. They leak, everywhere.", "a simple anatomy-book drawing of a small blood vessel cut open with little red drops leaking out through its wall; objects only", 'leaks', 'the drops'),
 ('b06',N,"In Montana's Bitterroot Valley, it killed most of the people who caught it.", "a beautiful mountain valley with a river and pine forests, a few log cabins, small wooden crosses in a little graveyard; no people", 'Bitterroot Valley', 'the valley'),
 ('b07',N,"The doctor's advice? Whiskey. Lots of it.", PEOPLE+DOC+"pouring whiskey into a tin cup with a serious face", '', ''),

 # ---- c: #9 dysentery ----
 ('c01',N,"Number nine. Dysentery.", RANK(9, 'DYSENTERY'), '', ''),
 ('c02',N,"Yes, the one from the old computer game. It was real, and it was everywhere.", "an old beige 1980s computer with a chunky green screen showing a tiny pixel covered wagon; objects only, no letters", '', ''),
 ('c03',N,"The wagon train drinks from the same streams that hundreds of oxen just walked through.", "a muddy stream with oxen standing in it and a tin cup dipping water downstream; no people", 'dinner', 'the cup'),
 ('c04',N,"Then the cramps start. And you run behind the wagon. Again. And again.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; running desperately after a covered wagon, both arms bent with both mitten hands pressed on his belly, motion lines", '', ''),
 ('c05',N,"Bacteria eat into the lining of your gut. There's blood. You lose water faster than you can drink it.", "a simple anatomy-book drawing of a short section of intestine cut open, with a few small red sores on its inner wall; objects only, not gory", 'sores', 'the red spots'),
 ('c06',N,"The doctor's cure? Calomel. A white powder made of mercury, that made you even sicker.", "a small old glass apothecary jar of white powder with a skull-shaped cork; objects only, no letters", 'mercury', 'the jar'),

 # ---- d: #8 typhoid ----
 ('d01',N,"Number eight. Typhoid fever.", RANK(8, 'TYPHOID'), '', ''),
 ('d02',N,"It starts slowly. A headache. Feeling tired. A fever that climbs a little higher every day.", "a simple thermometer drawn next to a staircase with five steps going up, each step a little higher; objects only, no letters", '', ''),
 ('d03',N,"By the second week, you're burning hot. Little pink spots appear on your belly.", YOU+"lying in a camp bed under a blanket, red-faced, lifting his shirt to look at a few small pink spots on his belly", '', ''),
 ('d04',N,"You stop making sense. You stare, you mumble, you pick at the blanket. Doctors called it the typhoid state.", YOU+"lying in bed staring blankly into space with spiral eyes, picking at the blanket", '', ''),
 ('d05',N,"In the third week, the germ can punch a hole right through your gut.", "a simple anatomy-book drawing of a section of intestine with one small hole in it, circled; objects only, not gory", 'a hole', 'the circle'),
 ('d06',N,"Before antibiotics, about one in seven people who caught it died.", "seven small simple wooden figures standing in a row, one of them tipped over; objects only", '1 in 7', 'the fallen figure'),

 # ---- e: #7 syphilis ----
 ('e01',N,"Number seven. Syphilis.", RANK(7, 'SYPHILIS'), '', ''),
 ('e02',N,"Mining towns had more saloons than churches. And upstairs, there was syphilis.", "a wooden Wild West saloon building with swinging doors and a balcony, next to a tiny wooden church; no people", '', ''),
 ('e03',N,"First, a painless sore. It heals by itself. You forget about it.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; shrugging happily with both arms out and palms up, whistling, a strip of plain white cloth tied around one wrist", '', ''),
 ('e04',N,"Then a rash, even on the palms of your hands and the soles of your feet. Then that goes away too.", YOU+"looking at the palms of his mitten hands, covered in small pink spots, confused", '', ''),
 ('e05',N,"Years later, it comes back. In your bones, your heart, your brain. Some lost their minds.", "a simple anatomy-book drawing of a human brain with a few small dark spots, a little cartoon question mark above it; objects only", '', ''),
 ('e06',N,"The cure? Mercury again. A night with Venus, they said, and a lifetime with Mercury.", PEOPLE+DOC+"proudly holding up a small jar of mercury ointment, a planet Venus and a planet Mercury drawn as little cartoon planets above him", '', ''),
 ('e07',N,"The mercury made you drool pints of spit a day. Your gums swelled. Your teeth fell out.", YOU+"drooling into a tin bucket, one tooth falling out, holding his cheek, not gory", '', ''),

 # ---- f: #6 tuberculosis ----
 ('f01',N,"Number six. Tuberculosis. They called it consumption.", RANK(6, 'TUBERCULOSIS'), '', ''),
 ('f02',N,"A cough that won't go away. Then blood in your handkerchief. Night sweats. You get thinner and thinner.", YOU+"coughing into a white handkerchief with a few small red spots, looking thin and tired", '', ''),
 ('f03',N,"The germ eats holes in your lungs, slowly, over years. Like it's consuming you from the inside.", "a simple anatomy-book drawing of a pair of human lungs with a few small dark holes in them; objects only", 'holes', 'the dark spots'),
 ('f04',N,"Doctors told patients to go west. Dry air, high mountains.", "a sunny dry Colorado mountain town with a big white wooden sanatorium building with long porches; no people", 'Colorado', 'the building'),
 ('f05',N,"So many sick people moved to Colorado, it got a nickname. The world's sanatorium.", "a row of empty wooden rocking chairs on a long porch with a mountain view, a few blankets on them; objects only", '', ''),
 ('f06',N,"The most famous one was a dentist. Doc Holliday. Yes, that Doc Holliday.", PEOPLE+"a thin pale 1880s gentleman gunslinger in a grey suit and a grey hat, a thin blond moustache, coughing into a handkerchief, a revolver in a holster", 'Doc Holliday', 'him'),
 ('f07',N,"He survived the gunfight at the O.K. Corral. Tuberculosis got him at thirty six.", "a simple wooden grave marker on a hill with a small cowboy hat hanging on it; objects only, no letters", '', ''),

 # ---- g: #5 diphtheria ----
 ('g01',N,"Number five. Diphtheria.", RANK(5, 'DIPHTHERIA'), '', ''),
 ('g02',N,"It hit children hardest. Families could lose three or four kids in a single week.", "a small log cabin on the prairie with a lantern in the window, four tiny pairs of children's shoes by the door; no people", '', ''),
 ('g03',N,"A sore throat, then a fever. Then a grey, leathery skin grows across the back of your throat.", "a simple anatomy-book drawing of an open mouth and throat with a grey patch at the back; objects only, not gory", 'membrane', 'the grey patch'),
 ('g04',N,"It slowly closes your airway. Your neck swells up, thick like a bull's.", YOU+"clutching his swollen neck with both mitten hands, struggling to breathe", '', ''),
 ('g05',N,"People called it the strangling angel of children.", "a small dark storm cloud shaped like a pair of wings over a little cradle; objects only, not scary", '', ''),
 ('g06',N,"And the poison it makes can also stop your heart, weeks after your throat clears.", "a simple anatomy-book drawing of a human heart with a small red warning lightning bolt beside it; objects only", '', ''),

 # ---- h: #4 tetanus ----
 ('h01',N,"Number four. Lockjaw.", RANK(4, 'LOCKJAW'), '', ''),
 ('h02',N,"The West ran on horses. And horse manure is full of tetanus spores.", "a horse standing in a muddy corral next to a pile of manure with tiny cartoon spores floating above it; no people", 'spores', 'the dots'),
 ('h03',N,"You step on a nail in the stable. A small wound. You barely notice.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; hopping on one leg, both legs wearing brown cowboy boots, one bent leg lifted and grabbed at the boot with one mitten hand, the other arm flung out with an open mitten hand, a single iron nail lying on the ground", '', ''),
 ('h04',N,"A week later, your jaw goes stiff. You can't open your mouth.", YOU+"pointing at his own tightly clenched jaw, eyes wide, unable to speak", '', ''),
 ('h05',N,"Then your face freezes into a horrible grin.", YOU+"with a stiff frozen wide grin and worried eyebrows, standing stiffly", 'the grin', 'his face'),
 ('h06',N,"Then the spasms. Your back arches so hard, it can break your own bones. And you're awake for all of it.", YOU+"lying on a bed with his back arched up in a stiff curve, eyes wide open, not gory", '', ''),
 ('h07',N,"The poison blocks the signal that tells your muscles to relax. So every muscle pulls at once.", "a simple anatomy-book drawing of a flexed arm muscle with tight lines and little lightning bolts; objects only", '', ''),

 # ---- i: #3 smallpox ----
 ('i01',N,"Number three. Small pox.", RANK(3, 'SMALLPOX'), '', ''),
 ('i02',N,"Fever, backache, then blisters everywhere. Your face, your mouth, your palms.", YOU+"in bed with many small red spots on his round head and arms, miserable, a wet cloth on his forehead", '', ''),
 ('i03',N,"In eighteen thirty seven, a steamboat carried it up the Missouri River.", "an 1830s paddle steamboat with a tall smokestack on a wide river; no people", '1837', 'the steamboat'),
 ('i04',N,"The Mandan people had no immunity. Within months, about nine in ten of them were dead.", "ten small simple wooden figures in a row, nine of them tipped over, one still standing; objects only", '9 in 10', 'the fallen figures'),
 ('i05',N,"A vaccine already existed. It just never reached them in time.", "a small old glass vaccine vial and a lancet lying on a wooden table; objects only, no letters", '', ''),

 # ---- j: #2 rabies ----
 ('j01',N,"Number two. Rabies. Out west, they called it hydrophobia.", RANK(2, 'RABIES'), '', ''),
 ('j02',N,"A skunk wanders into camp at night. It doesn't run. It bites you.", "a cartoon skunk with wild eyes and four legs standing next to a rolled bedroll and a small campfire, no sky, no night background, only white around them; objects only", '', ''),
 ('j03',N,"Weeks pass. Then the bite starts to tingle and burn. A fever. You can't sleep.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; sitting up in a bedroll, holding one mitten hand up in front of him and scratching it with the other mitten hand, eyes wide and tired, a small candle lantern beside him; no sky, no moon, only white around", '', ''),
 ('j04',N,"Then the strangest part. You're desperately thirsty, but when you try to drink, your throat locks shut.", YOU+"holding a tin cup of water, recoiling from it in terror, sweating", '', ''),
 ('j05',N,"Soon, even the sight of water sends you into spasms. That's why they called it fear of water.", "a simple tin cup of water on a table, with frightened cartoon motion lines around it; objects only", '', ''),
 ('j06',N,"The folk cure was a madstone. A hairball from a deer's stomach, pressed onto the bite.", "a small round hairy brown stone in an old wooden box lined with cloth, like a treasure; objects only", 'madstone', 'the stone'),
 ('j07',N,"It never worked. Once symptoms start, rabies is almost always fatal. Even today.", "a medieval sand hourglass with the last grains falling; objects only", '', ''),
 ('j08',N,"The vaccine came in eighteen eighty five. It works, but only if you get it before the symptoms.", PEOPLE+"a French scientist with a short grey beard and a black skullcap holding up a small glass flask in a laboratory", 'Pasteur, 1885', 'him'),

 # ---- k: #1 cholera ----
 ('k01',N,"And number one. The worst of them all. Cholera.", RANK(1, 'CHOLERA'), '', ''),
 ('k02',N,"Eighteen forty nine. Cholera rides the wagon trains west, through shared water and shared camps.", "a long line of covered wagons along a river, a faint green cloud drifting over the camp; no people", '', ''),
 ('k03',N,"In the morning, you feel fine. By noon, the diarrhoea starts. It's pale, like rice water. Gallons of it.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; sitting on the ground leaning against a wagon wheel, both legs stretched out in front of him from the hips, both mitten hands on his stomach, pale, a small sun above him", '', ''),
 ('k04',N,"You can lose a fifth of your body's water in a day. Your blood thickens like syrup.", "a simple glass jar of water with one fifth of it drained away, a drop falling; objects only", '', ''),
 ('k05',N,"Your eyes sink. Your skin turns blue-grey. Your fingers wrinkle like a washerwoman's. Your voice is just a whisper.", YOU+"with sunken eyes and a pale blue-grey face, holding up wrinkled mitten hands, whispering", '', ''),
 ('k06',N,"And then cramps. So violent, they twist your whole body.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; thin black stick limbs, curled up on his side on the ground with knees pulled to his chest and arms around his knees, shaking with motion lines, not gory", '', ''),
 ('k07',N,"Healthy in the morning. Buried by nightfall.", "a single simple wooden grave marker beside a trail at sunset, a small cowboy hat on top; objects only, no letters", '', ''),
 ('k08',N,"By some estimates, there's a grave for every hundred yards of the Oregon Trail.", "a long dusty trail with many small wooden grave markers along its side, stretching into the distance; no people", '', ''),
 ('k09',N,"The real cure was simple. Clean water, with a little salt and sugar. Nobody knew.", "a glass of water with a small pinch of salt and a spoon of sugar beside it; objects only", '', ''),

 # ---- l: outro ----
 ('l01',N,"So, that's ten ways to die on the frontier. Not a single bullet.", YOU+"the stick figure has one straight line torso from the neck to the hips, both arms start at the shoulders, both legs start at the hips; standing next to his covered wagon, one arm resting on the wagon wheel, the other arm hanging down, exhausted but smiling", '', ''),
 ('l02',N,"Today, almost all of them are prevented or cured. Clean water, vaccines, and antibiotics.", "a glass of clean water, a vaccine vial and a small pill bottle in a neat row; objects only, no letters", '', ''),
 ('l03',N,"And the whiskey? Turns out, that one didn't cure anything either.", PEOPLE+DOC+"looking sheepishly at his empty whiskey bottle", '', ''),
 ('l04',N,"So, which one would you pick? Tell me in the comments. And check out our video on medieval diseases next.", YOU+"tipping his cowboy hat to the viewer with a big smile", '', ''),
]

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/wildwest_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|NARRATOR|{t}\n")
    def has_people(p): return not ('objects only' in p or 'no people' in p.lower() or p.startswith('an old Wild West wanted poster'))
    frames = [{'id': i, 'line': t, 'prompt': ST + (PEOPLE if has_people(p) and not p.startswith(PEOPLE) else '') + p + ('' if p.startswith('an old Wild West wanted poster') else '.' + NOTE(n, tg))} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
