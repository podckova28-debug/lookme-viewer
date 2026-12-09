"""What Dying From Every Sailor's Disease Felt Like - Age of Sail, ranked 10 -> 1, built like the mead video:
cold open with a mystery (Anson's voyage: ~1,400 dead, 4 killed by the enemy - what killed the rest?), every disease is a
'suspect', the answer pays off at #1. Per disease: how you catch it -> what it does inside the body -> symptoms -> the 'cure'.
Almost everyone is a stick figure (you, shipmates, the surgeon, Franklin, Takaki...), few realistic people, more jokes.
Running gags: the surgeon's two tools (rum and a saw); the burial in a hammock (last stitch through the nose) as the outro.
Rank = a carved wooden ship's nameboard. python3 plan.py -> voices/sailors_ketchup/lines.txt + frames.json.
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "the whole subject is fully visible, cut out on white with lots of white space around it, like a sticker; plain white paper all around. ")
STICK = ("simple hand-drawn stick figure: thin black ink line body, arms and legs, one straight line torso, both arms from the shoulders, both legs from the hips, "
         "a round white head with dot eyes and an expressive mouth, simple white mitten hands, exactly two arms and two legs")
YOU = "one " + STICK + ", wearing a small blue knitted sailor's cap and a red-and-white striped neckerchief, bare feet, "
MATE = STICK + " wearing a small knitted sailor's cap"
DOC = "one " + STICK + " playing the ship's surgeon, wearing a tiny white tied-back wig and a small dark blue coat with brass buttons, "
def RANK(n, name): return (f"an old weathered wooden ship's nameboard with a rope border and two small brass corners, carved and painted in big bold gold letters the rank '#{n}' "
                           f"and below it the words '{name}'; objects only. No other text.")
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N = 'N'
L = [
 # ---- a: cold open - the mystery ----
 ('a01',N,"Seventeen forty. A British squadron sets out to sail around the world. Nearly two thousand men on board.", "a small fleet of six 18th-century sailing warships with white sails on a little patch of calm sea, seen from the side; no people", '1740', 'the ships'),
 ('a02',N,"Four years later, only one ship makes it all the way home. About fourteen hundred men are dead.", "one battered 18th-century sailing warship with torn sails on a little patch of sea; no people", '', ''),
 ('a03',N,"The enemy killed four of them. Four.", "four tiny simple wooden figures standing next to a huge pile of many tipped-over wooden figures; objects only", '4', 'the four figures'),
 ('a04',N,"So what killed the rest? Not storms. Not cannonballs. Something that came along for the ride.", "a big question mark drawn with a coil of ship's rope, a tiny cartoon germ wearing a sailor's cap sitting on top of it and waving; objects only", '', ''),
 ('a05',N,"Today, that's your world. A press gang grabbed you outside a tavern. You're in the navy now. Congratulations.", YOU+"being carried off under the arm of a much bigger " + MATE + " with a club, a tavern sign with a painted anchor behind them, little shocked lines", 'press gang', 'the big one'),
 ('a06',N,"And the ship's surgeon has two tools for almost everything. A bottle of rum. And a saw.", DOC+"proudly holding up a bottle of rum in one mitten hand and a big bone saw in the other", 'the cure', 'the saw'),
 ('a07',N,"So let's rank every way the sea could kill you. And at number one, we'll find out what really emptied those ships.", "a row of ten wooden ship's nameboards hanging on a long rope between two posts, getting bigger from left to right; objects only, no letters", '', ''),

 # ---- b: #10 calenture ----
 ('b01',N,"Number ten. Calenture.", RANK(10, 'CALENTURE'), '', ''),
 ('b02',N,"You're near the equator. No shade, wool clothes, and work all day in the sun. Your body can't get rid of the heat.", YOU+"hauling a rope on a wooden deck, red-faced and dripping sweat, a huge blazing cartoon sun with a smug face above him", '', ''),
 ('b03',N,"Your brain overheats, or a fever cooks it from the inside. And an overheated brain starts making things up.", "a simple anatomy-book drawing of a human brain with a little cartoon thermometer stuck in it, steam rising; objects only", '', ''),
 ('b04',N,"The sea turns into green meadows. Fields of flowers, right next to the ship. So cool. So soft.", "the side of a wooden ship's rail, and beyond it, instead of water, a bright green meadow full of flowers and a little cow; objects only, dreamy", '', ''),
 ('b05',N,"Sailors with calenture would climb over the rail, to go for a walk.", YOU+"smiling dreamily, stepping over a ship's wooden rail with one leg over, holding a little flower", '', ''),
 ('b06',N,"So their shipmates tied them into their hammocks, until the fever broke. Romantic.", YOU+"tied snugly into a canvas hammock with ropes, looking grumpy, only his head poking out, a little heart-shaped flower stuck in his cap", '', ''),

 # ---- c: #9 dry gripes ----
 ('c01',N,"Number nine. The dry gripes.", RANK(9, 'DRY GRIPES'), '', ''),
 ('c02',N,"Your daily rum came from the West Indies. Some of it was distilled through pipes made of lead.", "an old copper still with a coiled grey lead pipe dripping rum into a small wooden barrel; objects only", 'lead', 'the pipe'),
 ('c03',N,"Your body thinks lead is calcium. So it happily builds it into your bones, your nerves and your gut.", "a simple anatomy-book drawing of a bone with a few grey cartoon blocks of lead stuck in it, a tiny lead block wearing a fake moustache disguise; objects only", 'not calcium', 'the disguised block'),
 ('c04',N,"Then the cramps. Your gut muscles lock up so hard you fold in half. And nothing moves. For days.", YOU+"bent over holding his belly with both mitten hands, gritting his teeth, little zigzag pain lines", '', ''),
 ('c05',N,"Next, the lead attacks the nerves in your arms. Your wrists go limp. Doctors called it wrist drop.", YOU+"holding both arms out in front of him with both hands hanging down limply from the wrists, staring at them in confusion", 'wrist drop', 'the hands'),
 ('c06',N,"And a thin blue-black line appears on your gums. That's lead, coming out to say hello.", "a simple anatomy-book drawing of a smiling mouth showing the gums with a thin blue-black line along them; objects only, not gory", 'lead line', 'the gums'),
 ('c07',N,"Benjamin Franklin figured it out. He blamed the lead. Almost nobody listened.", "one " + STICK + " playing Benjamin Franklin, with long grey hair and tiny round glasses, pointing at a grey lead pipe, while three small stick figures behind him happily drink rum and ignore him", 'Ben Franklin', 'him'),

 # ---- d: #8 beriberi ----
 ('d01',N,"Number eight. Beriberi.", RANK(8, 'BERIBERI'), '', ''),
 ('d02',N,"Eighteen eighty two. A Japanese navy ship sails for nine months, living on white polished rice.", "a 19th-century steam-and-sail training warship on a little patch of sea, a huge bowl of white rice drawn beside it, bigger than the ship; no people", '', ''),
 ('d03',N,"Your body needs vitamin B1 to turn food into energy. Polishing the rice threw that vitamin away, with the husk.", "a pile of white polished rice next to a pile of brown rice husks in a bin, a little cartoon vitamin pill with a sad face sitting in the bin; objects only", 'vitamin B1', 'the sad pill'),
 ('d04',N,"The hungriest parts of you run out first. Your nerves and your heart.", "a simple anatomy-book drawing of a tired human heart with droopy eyes, next to a nerve drawn as a frayed wire with a little low-battery symbol; objects only", '', ''),
 ('d05',N,"First your feet go numb. You stumble. The name beriberi is said to mean I can't, I can't.", YOU+"stumbling on a wooden deck, his legs wobbly like noodles, looking down at them in alarm", "I can't!", 'him'),
 ('d06',N,"Then your legs swell up with water, and your heart gives out. Nearly half the crew got it.", "ten small simple wooden figures in a row, four of them tipped over; objects only", '', ''),
 ('d07',N,"A navy doctor, Takaki Kanehiro, tried something crazy. Change the menu. Add meat, beans and barley.", "one " + STICK + " playing a Japanese navy doctor, wearing a small dark naval cap and a tiny moustache, holding up a bowl of barley and a plate of meat like trophies", 'Takaki', 'him'),
 ('d08',N,"The next ship sailed the same route. Almost no beriberi. The sailors probably complained about the food.", YOU+"sitting at a little wooden table, healthy, frowning at a bowl of barley with a spoon", '', ''),

 # ---- e: #7 dysentery ----
 ('e01',N,"Number seven. Dysentery. Sailors called it the bloody flux.", RANK(7, 'DYSENTERY'), '', ''),
 ('e02',N,"The toilet on a warship was a plank with a hole, at the very front of the ship, right over the waves. It was called the head.", "the bow of an old wooden sailing ship with a small wooden plank seat with a hole, hanging over the splashing waves; no people", 'the head', 'the plank'),
 ('e03',N,"Five hundred men, one water supply, and no soap. The germs travel from hands, to food, to you.", "a wooden ship's water barrel and a ship's biscuit, with little cartoon germs with sailor caps walking in a line from a dirty hand print to the biscuit; objects only", '', ''),
 ('e04',N,"The bacteria burrow into the lining of your gut, and leave it raw and full of sores. That's where the blood comes from.", "a simple anatomy-book drawing of a short section of intestine cut open with a few small red sores on its inner wall; objects only, not gory", 'sores', 'the red spots'),
 ('e05',N,"You lose water faster than you can drink it. Cramps, fever, and a very long queue for that plank.", YOU+"at the end of a queue of four other small " + MATE + " figures, all clutching their bellies, everyone standing apart", '', ''),
 ('e06',N,"The surgeon's cure? A tot of rum, and a hopeful look.", DOC+"pouring a tiny tot of rum into a tin cup, smiling hopefully", '', ''),

 # ---- f: #6 ship fever ----
 ('f01',N,"Number six. Ship fever. Today we call it typhus.", RANK(6, 'SHIP FEVER'), '', ''),
 ('f02',N,"Below deck, hundreds of men sleep in hammocks, so packed they touch. Perfect for lice.", "a row of canvas hammocks hanging close together under a wooden ceiling beam, with tiny cartoon lice holding little suitcases hopping between them; objects only", 'lice', 'the tiny bugs'),
 ('f03',N,"Here's the disgusting part. The louse doesn't give you typhus by biting. It's in the louse's poop.", "a tiny cartoon louse looking embarrassed, with a few tiny dots behind it; objects only", '', ''),
 ('f04',N,"The bite itches. You scratch. And you rub the germs straight into your own skin.", YOU+"scratching his arm furiously with one mitten hand, eyes closed in bliss", '', ''),
 ('f05',N,"The germs attack the lining of your blood vessels. They leak. A rash spreads over your body. Your brain swells.", "a simple anatomy-book drawing of a small blood vessel with its wall leaking little red drops; objects only", '', ''),
 ('f06',N,"You sink into a fog, mumbling, staring. The word typhus comes from the Greek for smoke.", YOU+"lying in a hammock covered in small red spots, staring blankly with spiral eyes, little grey smoke swirls around his head", 'typhos = smoke', 'the smoke'),
 ('f07',N,"In eighteen forty seven, ships taking Irish families away from the famine were so full of it, people called them coffin ships.", "an old 19th-century sailing ship low in the water on a little patch of sea, small and lonely; no people", 'coffin ships', 'the ship'),

 # ---- g: #5 Walcheren fever ----
 ('g01',N,"Number five. Walcheren fever.", RANK(5, 'WALCHEREN FEVER'), '', ''),
 ('g02',N,"Eighteen oh nine. Britain ships forty thousand men to a Dutch island called Walcheren. A brilliant plan.", "a line of sailing ships next to a flat green island with windmills; no people", '1809', 'the island'),
 ('g03',N,"There's just one problem. The island is a swamp. And it's August. Mosquito season.", "a flat marshy island with reeds and a windmill, a cloud of cartoon mosquitoes wearing tiny party hats; no people", '', ''),
 ('g04',N,"A mosquito bites. A parasite hides in your liver, multiplies, then bursts out into your red blood cells.", "a simple anatomy-book drawing of a few round red blood cells, one of them bursting open with tiny dots spilling out; objects only, not gory", 'malaria', 'the burst cell'),
 ('g05',N,"Every time they burst together, you get the attack. Freezing, then burning, then soaked in sweat. Then again.", YOU+"wrapped in a blanket and shivering hard, teeth chattering, wearing a small red soldier's coat", '', ''),
 ('g06',N,"Thousands of men went down at once. Around four thousand died of fever. About a hundred in battle.", "an old brass balance scale tipping heavily: on the low side a big pile of tiny wooden figures, on the high side a tiny pile; objects only", '', ''),
 ('g07',N,"The mosquitoes won Walcheren. The army sailed home.", "a cartoon mosquito with exactly six legs and one pair of wings, wearing a tiny bicorne hat and planting a little flag on a tiny island; objects only", '', ''),

 # ---- h: #4 gangrene ----
 ('h01',N,"Number four. Gangrene.", RANK(4, 'GANGRENE'), '', ''),
 ('h02',N,"A cannonball smashes the side of the ship. Oak splinters fly like spears. One hits your leg.", YOU+"jumping in shock on a wooden deck, a cartoon cannonball flying past, little wooden splinters in the air, a small bandage on his leg", '', ''),
 ('h03',N,"You're carried below to the surgeon. No painkillers. Just a leather strap to bite on, and some rum.", YOU+"lying on a wooden table, biting a brown leather strap, eyes wide, a lantern hanging above, a rum bottle on a stool", '', ''),
 ('h04',N,"A good surgeon could take off a leg in about a minute. He did not wash his hands. Or the saw.", DOC+"holding up a pocket watch in one mitten hand and a bone saw in the other, looking proud, a little cartoon fly buzzing around the saw", '1 minute', 'the watch'),
 ('h05',N,"Dirt in the wound carries bacteria that hate air. Deep in damaged flesh, with no blood flow, they feast.", "a few small cartoon germs having a feast at a tiny table inside a cut-open slice of meat; objects only, not gory", '', ''),
 ('h06',N,"The flesh turns black and starts to stink. Some bacteria make gas, so the skin crackles when you touch it.", "a simple old medical woodcut-style drawing of a lower leg in a bandage with dark discoloured skin, little cartoon smell lines and tiny bubbles; not gory, objects only", '', ''),
 ('h07',N,"It creeps up the limb, and poisons your blood. The surgeon's answer? Saw higher.", DOC+"holding his bone saw and pointing higher up with a hopeful shrug", '', ''),

 # ---- i: #3 plague ship ----
 ('i01',N,"Number three. The plague ship.", RANK(3, 'PLAGUE SHIP'), '', ''),
 ('i02',N,"Seventeen twenty. A merchant ship sails into Marseille, packed with expensive silk and cotton.", "an 18th-century merchant sailing ship with bales of silk and cotton stacked on its deck, on a little patch of sea; no people", 'Marseille, 1720', 'the ship'),
 ('i03',N,"Several of the crew have already died at sea. By the rules, the ship should stay in quarantine.", "a small rocky quarantine island with a stone tower and a yellow flag, a ship anchored next to it; no people", '', ''),
 ('i04',N,"But the cargo is worth a fortune, and a big fair is coming. So the rules get, let's say, flexible.", "one " + STICK + " playing a rich merchant, wearing a tiny white wig and a red coat, holding a bag of coins and winking, a bale of silk beside him", '', ''),
 ('i05',N,"Fleas hiding in the cloth carry the plague bacteria into the city.", "a bale of silk cloth with tiny cartoon fleas jumping out of it wearing tiny berets; objects only", 'fleas', 'the tiny bugs'),
 ('i06',N,"The germs flood your lymph nodes, your body's filters. They swell into hot, black lumps called buboes.", YOU+"lifting one arm and staring in horror at a big round swelling in his armpit, the size of an egg, not gory", 'bubo', 'the swelling'),
 ('i07',N,"About half of Marseille died. Around fifty thousand people. For one shipment of cloth.", "ten small simple wooden figures in a row, five of them tipped over, next to a small bale of silk; objects only", '1 in 2', 'the fallen figures'),

 # ---- j: #2 yellow fever ----
 ('j01',N,"Number two. Yellow fever. Sailors called it Yellow Jack.", RANK(2, 'YELLOW JACK'), '', ''),
 ('j02',N,"The mosquito that carries it lays its eggs in still water. Like a ship's water barrel. So ships carried their own mosquitoes, across the ocean.", "an open wooden ship's water barrel with tiny cartoon mosquitoes relaxing in it like a hot tub, one wearing sunglasses; objects only", 'free cruise', 'the mosquitoes'),
 ('j03',N,"A sudden fever, a backache, chills. Then, after three days, you feel better. That's the trap.", YOU+"sitting up in a hammock smiling with relief and giving a thumbs up", '', ''),
 ('j04',N,"For some, the virus comes back and attacks the liver. Your skin and eyes turn yellow.", YOU+"with a bright yellow face and yellow eyes, looking at himself in a small hand mirror in shock", '', ''),
 ('j05',N,"Your liver also makes the stuff that clots your blood. Without it, you bleed from your gums and nose.", "a simple anatomy-book drawing of a human liver with a sad face and a little broken gear beside it; objects only", '', ''),
 ('j06',N,"And blood that leaks into your stomach turns black. Hence the famous black vomit.", YOU+"looking very sick and green, clutching his stomach, leaning over a wooden bucket, not gory", '', ''),
 ('j07',N,"In eighteen oh two, Napoleon sent an army to Haiti. Yellow fever destroyed most of it.", "a French general's black bicorne hat lying on a small tropical beach next to a palm tree, a few cartoon mosquitoes above it high-fiving; objects only", '', ''),
 ('j08',N,"A year later, Napoleon sold Louisiana to the United States. Some historians say a mosquito helped draw the map of America.", "a cartoon mosquito with six legs proudly holding a quill pen over an old parchment map of North America; objects only, no letters", '', ''),

 # ---- k: #1 scurvy (the answer) ----
 ('k01',N,"And number one. The worst of them all. Scurvy.", RANK(1, 'SCURVY'), '', ''),
 ('k02',N,"Fun fact. Most animals make their own vitamin C. Dogs, cats, rats. Humans lost that ability millions of years ago.", "a cartoon dog, cat and rat each proudly holding a little orange vitamin C pill, next to a sad empty-handed stick figure; objects only", '', ''),
 ('k03',N,"So after about six weeks of hard biscuits and salt meat, you run out.", "a wooden ship's barrel of hard biscuits and salted meat, a tiny cartoon weevil waving from a biscuit, no fruit anywhere; objects only", '', ''),
 ('k04',N,"Your body needs vitamin C to make collagen. The glue that holds your skin, gums, blood vessels and bones together.", "a cartoon tube of glue with a sad face, squeezed empty; objects only", 'collagen', 'the glue'),
 ('k05',N,"And your body replaces that glue all the time. Without vitamin C, the new glue just doesn't stick.", "two little cartoon puzzle pieces trying to stick together and failing, little sweat drops; objects only", '', ''),
 ('k06',N,"Your gums swell, turn purple and bleed. Your teeth start to wobble. Tiny bruises bloom all over your legs.", YOU+"looking exhausted, holding his cheek, one tooth wobbling with little motion lines, small purple spots on his legs, not gory", '', ''),
 ('k07',N,"Then the strangest part. Old scars open up again. Bones that healed years ago come apart.", "a simple anatomy-book drawing of a lower arm bone with an old healed crack line opening up again; objects only", '', ''),
 ('k08',N,"Remember that voyage? Fourteen hundred dead. Four killed by the enemy. Most of the rest, by scurvy.", "the same battered 18th-century sailing warship with torn sails on a little patch of sea, with a big smug cartoon lemon floating above it; no people", 'the answer', 'the lemon'),
 ('k09',N,"The cure was a lemon. We have a whole video about why it took so long to believe that.", "a bright yellow lemon with a smug cartoon face wearing a tiny captain's hat; objects only", '', ''),

 # ---- l: outro - the hammock ----
 ('l01',N,"And if you died at sea, the sailmaker sewed you into your own hammock, with a cannonball at your feet.", "a rolled canvas hammock tied with rope on a wooden plank next to a cannonball, a big needle and thread lying beside it; objects only, not gory", '', ''),
 ('l02',N,"Tradition says the last stitch went through your nose. Just to make sure you were really dead.", YOU+"sitting bolt upright in a hammock with wide eyes, holding his nose, a big sail needle beside him", '', ''),
 ('l03',N,"Today, almost all of these are preventable. Clean water, vaccines, antibiotics, and a lemon.", "a glass of clean water, a vaccine vial, a small pill bottle and a lemon in a neat row; objects only, no letters", '', ''),
 ('l04',N,"So, which one would you pick? Tell me in the comments. And check out our Wild West diseases next.", YOU+"waving goodbye from the deck of a small sailing boat, smiling", '', ''),
]

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/sailors_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|NARRATOR|{t}\n")
    def has_people(p): return not ('objects only' in p or 'no people' in p.lower() or p.startswith('an old weathered wooden ship'))
    frames = [{'id': i, 'line': t, 'prompt': ST + p + ('' if p.startswith('an old weathered wooden ship') else '.' + NOTE(n, tg))} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
