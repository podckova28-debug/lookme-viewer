"""If Diseases Were Villains - ranked 10 -> 1 by 'villain power'. Each villain: rank card -> villain's own line (own voice) ->
superpower (how it gets in) -> what it does inside -> symptoms -> weakness (the cure). Villains are cartoon germ-creatures in costumes
(not realistic people); 'you' = stick figure in a red beanie. Frames: medium-size sticker scenes on white (user: more details, not full frame).
python3 plan.py -> voices/villains_ketchup/lines.txt + frames.json.
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, bright soft watercolour; "
      "a medium-size illustrated vignette with a few props, filling about the middle two-thirds of the picture, plain white paper all around it; daylight colours. ")
STICK = ("simple hand-drawn stick figure: thin black ink line body, arms and legs, one straight line torso, both arms from the shoulders, both legs from the hips, "
         "a round white head with dot eyes and an expressive mouth, simple white mitten hands, exactly two arms and two legs")
YOU = "one " + STICK + ", wearing a small red knitted beanie, "
LIMBS = "thin black stick arms and legs with white mitten hands, exactly two arms and two legs"
V = {
 'COLD': "the Common Cold as a cartoon villain: a small round lime-green germ blob with little bumps, a jester's hat with bells, a red runny nose, dot eyes and a cheeky grin, " + LIMBS + ", ",
 'TET':  "Tetanus as a cartoon villain: a small rod-shaped brown germ with a round knob on one end like a drumstick, wearing a black artist's beret and a small sculptor's apron, dot eyes and a thin creepy smile, " + LIMBS + ", ",
 'SCU':  "Scurvy as a cartoon villain: a skinny pale grey-green little goblin of an old sailor with swollen purple gums and missing teeth, purple bruise spots, a black burglar eye-mask, a striped shirt, " + LIMBS + ", ",
 'RAB':  "Rabies as a cartoon villain: a small bullet-shaped dark-red virus with tiny spikes, narrow yellow eyes and a sly smile, wearing a short puppeteer's cape, " + LIMBS + ", ",
 'CHO':  "Cholera as a cartoon villain: a small comma-shaped pale blue germ with a long whip-like tail, a thin pencil moustache and a sneaky smile, wearing a black bow tie and a white waiter's apron, " + LIMBS + ", ",
 'TYP':  "Typhus as a cartoon villain: a small round red germ with a grim face and a big moustache, wearing a dark blue military greatcoat with gold epaulettes and a black bicorne hat, " + LIMBS + ", ",
 'MAL':  "Malaria as a cartoon villain: a small red crescent-shaped parasite with a pale face, two little fangs and slicked-back hair, wearing a tall-collared black vampire cape with red lining, " + LIMBS + ", ",
 'SMA':  "Smallpox as a cartoon villain: a round pink germ blob covered in small red spots, wearing a tall curly white powdered wig, a monocle, two black beauty patches and a lace collar, smug face, " + LIMBS + ", ",
 'TB':   "Tuberculosis as a cartoon villain, the White Lady: a slim pale rod-shaped bacterium with a pale face, red feverish cheeks and a calm cold smile, wearing a long white lace dress and a white veil, " + LIMBS + ", ",
 'PLA':  "the Plague as a cartoon villain, the Boss: a round charcoal-grey spiky germ with a small gold crown, a purple royal cloak, narrow red eyes and a big wicked grin, " + LIMBS + ", ",
}
VOICE = {'COLD': 'JESTER', 'TET': 'STATUE', 'SCU': 'SCURVY', 'RAB': 'RABIES', 'CHO': 'CHOLERA', 'TYP': 'GENERAL', 'MAL': 'VAMPIRE', 'SMA': 'ARISTO', 'TB': 'LADY', 'PLA': 'BOSS'}
def RANK(n, title, name): return (f"a comic-book villain file card: an aged cream paper card pinned with a red pushpin, a big red rubber stamp '#{n}' in the corner, "
                                  f"a big bold black title '{title}' and below it in smaller black letters '{name}'; objects only. No other text.")
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N = 'N'
L = [
 # ---- a: intro ----
 ('a01',N,"Imagine every disease in history was a supervillain.", "a police line-up wall with height lines, ten small different cartoon germ-monster villains in costumes standing in a row: a jester hat, a beret, a burglar mask, a cape, a bow tie, a general's bicorne, a vampire cape, a powdered wig, a white veil, a gold crown", '', ''),
 ('a02',N,"Each one has a superpower. A secret lair. A body count. And one weakness.", "a detective's desk corner with a cork board pinned with small photos of cartoon germ-monster villains in costumes (a jester hat, a vampire cape, a powdered wig, a gold crown) connected by red string, a magnifying glass and a cup of coffee; no human faces anywhere", '', ''),
 ('a03',N,"And you, my friend, are the city they all want to break into.", YOU+"standing nervously in front of a small cartoon castle gate, holding a saucepan lid as a shield", 'you', 'the stick figure'),
 ('a04',N,"So let's rank them. From the most annoying, to the absolute boss of death.", "a row of ten old cream paper file cards pinned on a long string with red pushpins, getting bigger from left to right; objects only, no letters", '', ''),
 # ---- b: #10 the common cold ----
 ('b01',N,"Number ten. The Annoyance. The common cold.", RANK(10, 'THE ANNOYANCE', 'common cold'), '', ''),
 ('b02','COLD',"Hello again! Did you miss me? You never really get rid of me.", V['COLD']+"waving cheerfully and holding a box of tissues, standing on a little doormat", '', ''),
 ('b03',N,"His superpower? Disguises. There are more than a hundred and sixty kinds of rhinovirus.", V['COLD']+"standing proudly in front of a clothes rack full of tiny masks, fake moustaches and hats", '160+', 'the masks'),
 ('b04',N,"Beat one, and the next one walks right in. That's why there's still no vaccine.", YOU+"swatting one small green germ with a rolled newspaper while an identical green germ in a fake moustache walks in through a little door behind him", '', ''),
 ('b05',N,"He sneaks in through your nose, and sets up camp in the cells lining it.", "a big cartoon cross-section of a human nose drawn like a cosy cave, a tiny lime-green jester germ pitching a little tent inside it; no people", '', ''),
 ('b06',N,"Funny thing. Most of the misery, the stuffy nose and the sore throat, is your own body overreacting.", YOU+"with a red nose, wrapped in a blanket, sneezing, a pile of used tissues and a mug of tea next to him", '', ''),
 ('b07',N,"His weakness? Time. About a week later, he gets bored and leaves. For now.", V['COLD']+"walking away with a small suitcase and waving goodbye, a wall calendar with seven days crossed out next to him", '', ''),
 # ---- c: #9 tetanus ----
 ('c01',N,"Number nine. The Statue Maker. Tetanus.", RANK(9, 'THE STATUE MAKER', 'tetanus'), '', ''),
 ('c02','TET',"I don't need a big door. One tiny scratch will do.", V['TET']+"holding a small chisel and grinning, sitting on the handle of a garden spade stuck in a patch of soil", '', ''),
 ('c03',N,"He lives in soil and dust, as tough little spores. A rusty nail is just his taxi. Any dirty wound will do.", "a rusty nail drawn as a tiny taxi car with wheels, a small brown drumstick-shaped germ in a beret riding on it, a little patch of garden soil; no people", '', ''),
 ('c04',N,"Inside, he makes one of the strongest poisons known. It stops your nerves from telling your muscles to relax.", "a cartoon red muscle drawn as a tight coiled spring, locked with a small padlock, a tiny drumstick-shaped germ in a beret holding the key; no people", 'toxin', 'the padlock'),
 ('c05',N,"First, your jaw locks shut. That's why they call it lockjaw.", YOU+"with his jaw clenched tight, teeth gritted, eyes wide, both mitten hands on his cheeks", 'lockjaw', 'the jaw'),
 ('c06',N,"Then every muscle cramps. Your back arches like a bow, and your face freezes in a creepy grin.", YOU+"stiff as a board and bent backwards like a bow, with a frozen wide grin, standing next to a sculptor's turntable; " + V['TET'] + "admiring him like a statue", '', ''),
 ('c07',N,"His weakness? A booster shot every ten years. Yes, it might be time to check yours.", "a vaccine vial and a syringe with a big check mark, a small drumstick-shaped germ in a beret running away scared; no people", '10 years', 'the vial'),
 # ---- d: #8 scurvy ----
 ('d01',N,"Number eight. The Thief. Scurvy.", RANK(8, 'THE THIEF', 'scurvy'), '', ''),
 ('d02','SCU',"I don't break anything. I just take things. Very small things.", V['SCU']+"tiptoeing away with a small sack over his shoulder, a lemon peeking out of the sack", '', ''),
 ('d03',N,"He's the only villain here who isn't a germ. He's a missing ingredient. Vitamin C.", "a small wooden kitchen shelf with jars and fruit, one empty dust-outlined spot where a lemon used to be; objects only", '', ''),
 ('d04',N,"Your body uses it to make collagen. The glue that holds your gums, skin and blood vessels together.", "a cartoon wall of pink brick-like cells held together with glue from a big glue bottle; no people", 'collagen', 'the glue'),
 ('d05',N,"No vitamin C, no glue. Your gums turn purple, your teeth wobble, and you bruise at the lightest touch.", YOU+"with swollen purple gums and one wobbly tooth, bruise spots on his legs, looking into a small hand mirror", '', ''),
 ('d06',N,"The creepiest part? Old wounds you healed years ago can open up again.", YOU+"staring in shock at an old scar on his arm that is opening up again, a tiny stitched-up patch coming loose", '', ''),
 ('d07',N,"His weakness? A lemon. Just a lemon. It took the navy about forty years to believe it.", V['SCU']+"screaming in horror at a smug bright yellow cartoon lemon with dot eyes and thin stick arms on its hips", '', ''),
 # ---- e: #7 rabies ----
 ('e01',N,"Number seven. The Puppet Master. Rabies.", RANK(7, 'THE PUPPET MASTER', 'rabies'), '', ''),
 ('e02','RAB',"Why break down the door, when I can take over the whole house?", V['RAB']+"holding a wooden puppet control bar with strings, grinning", '', ''),
 ('e03',N,"He's shaped like a tiny bullet, and he rides in on a bite. From a dog, a fox, or a bat.", "a small bullet-shaped dark-red virus with a cape riding on the back of a little cartoon bat in flight, a fox and a dog sitting below; no people", '', ''),
 ('e04',N,"Then he climbs your nerves, slowly, all the way to the brain. It can take weeks, or even months.", "a cartoon nerve drawn as a long rope ladder going up to a big pink cartoon brain, a small bullet-shaped red virus with a cape climbing it with a tiny backpack; no people", '', ''),
 ('e05',N,"Then he pulls the strings. Fear. Rage. And a terror of water, because swallowing feels like choking.", YOU+"recoiling in horror from a glass of water, thin puppet strings attached to his arms and head going up out of the frame", '', ''),
 ('e06',N,"Making you bite is part of the plan. That's how he moves into the next house.", "a scruffy cartoon dog with a foamy mouth and thin puppet strings on its legs, a small bullet-shaped red virus in a cape sitting on its head holding the strings; no people", '', ''),
 ('e07',N,"Once symptoms start, he almost never loses. His weakness? A vaccine right after the bite, before he reaches the brain.", "a vaccine vial with little arms cutting puppet strings with big scissors, a small bullet-shaped red virus falling off in surprise; no people", '', ''),
 # ---- f: #6 cholera ----
 ('f01',N,"Number six. The Poisoner. Cholera.", RANK(6, 'THE POISONER', 'cholera'), '', ''),
 ('f02','CHO',"One sip. That's all I ask. One little sip.", V['CHO']+"bowing politely and offering a glass of cloudy water on a silver tray", '', ''),
 ('f03',N,"He's shaped like a comma, and he waits in dirty water. A well, a river, a pump.", "an old village water pump with a wooden bucket, many tiny comma-shaped blue germs swimming in the bucket and waving; no people", '', ''),
 ('f04',N,"In your gut, he releases a toxin that turns your intestines into an open tap.", "a cartoon pink intestine with a big brass tap on it, water gushing out, a small comma-shaped blue germ with a bow tie turning the tap handle; no people", '', ''),
 ('f05',N,"You can lose more than ten litres of fluid in a single day. Pale and watery, like rice water.", YOU+"looking pale and exhausted, standing next to a long row of wooden buckets", '10+ litres', 'the buckets'),
 ('f06',N,"Your blood thickens, your skin wrinkles like a raisin, and your lips turn blue. Within hours.", YOU+"shrivelled and wrinkled like a raisin, with blue lips, sitting on a stool, holding a raisin and comparing", '', ''),
 ('f07',N,"His weakness? Clean water, with a pinch of salt and sugar. That simple drink has saved millions of lives.", "a glass of clean water, a salt shaker and a small bowl of sugar cubes, a small comma-shaped blue germ in a bow tie melting into a puddle next to them; no people", '', ''),
 # ---- g: #5 typhus ----
 ('g01',N,"Number five. The General. Typhus.", RANK(5, 'THE GENERAL', 'typhus'), '', ''),
 ('g02','GEN',"Battles? I don't fight battles. I win wars.", V['TYP']+"standing on a small rock pointing a sabre forward, a tiny flag behind him", '', ''),
 ('g03',N,"His army is lice. They live in dirty clothes, in camps, prisons, and trenches.", "a row of tiny cartoon lice marching like soldiers in formation along the seam of an old wool coat, one louse in front with a tiny drum; no people", '', ''),
 ('g04',N,"The louse poops out his germs. You scratch the itchy bite, and rub them straight in.", YOU+"scratching his arm with a relieved face, two tiny cartoon lice on his arm laughing", '', ''),
 ('g05',N,"Then a burning fever, a rash all over, and a confusion so heavy people called it a fog.", YOU+"lying in a simple wooden bed with red rash spots, a little grey fog cloud around his head, a thermometer in his mouth", '', ''),
 ('g06',N,"In eighteen twelve, Napoleon marched into Russia with an enormous army. Lice and typhus helped destroy it.", "a long line of tiny stick-figure soldiers in bicorne hats trudging through snow, a giant cartoon louse in a general's bicorne riding at the front like a horse; small figures only", '1812', 'the soldiers'),
 ('g07',N,"His weakness? Soap and hot water. Later, bug spray and antibiotics.", "a wooden washtub full of soap bubbles with a bar of soap, tiny cartoon lice fleeing from it in panic; no people", '', ''),
 # ---- h: #4 malaria ----
 ('h01',N,"Number four. The Vampire. Malaria.", RANK(4, 'THE VAMPIRE', 'malaria'), '', ''),
 ('h02','MAL',"Good evening. I only come out at night. And I always bring a friend.", V['MAL']+"bowing elegantly, a large cartoon mosquito standing beside him like a butler", '', ''),
 ('h03',N,"His friend is the mosquito. She bites at night, and slips him into your blood.", "a cartoon mosquito with a long nose, a tiny red crescent-shaped parasite in a vampire cape riding on her back like a passenger; no people", '', ''),
 ('h04',N,"First, he hides in your liver, multiplying. Then he invades your red blood cells.", "a big cartoon liver drawn like a castle, tiny red crescent parasites in capes marching out of it towards round red blood cells; no people", 'liver', 'the castle'),
 ('h05',N,"Every two or three days, they burst out together. Chills, then burning fever, then soaking sweat. Again and again.", YOU+"shivering under a blanket with a thermometer in his mouth, half of him frosty blue and half of him red and sweating", '', ''),
 ('h06',N,"He still kills over half a million people every year. Most of them small children.", "a small globe of the Earth on a wooden stand, many tiny cartoon mosquitoes buzzing around it; objects only", '', ''),
 ('h07',N,"His weakness? A bed net. Medicines like quinine, from the bark of a tree. And now, finally, vaccines.", YOU+"sleeping peacefully under a white mosquito net, small mosquitoes bouncing off it, a piece of tree bark and a vaccine vial on a small table", '', ''),
 # ---- i: #3 smallpox ----
 ('i01',N,"Number three. The Aristocrat. Smallpox.", RANK(3, 'THE ARISTOCRAT', 'smallpox'), '', ''),
 ('i02','SMA',"Kings, queens, peasants. I never cared about rank.", V['SMA']+"sipping from a tiny teacup, a small toppled crown at his feet", '', ''),
 ('i03',N,"He travels through the air, and on blankets and clothes. Then come the spots.", V['SMA']+"sliding down a folded wool blanket like a slide, laughing", '', ''),
 ('i04',N,"Small blisters cover your face, your hands and your feet, then the whole body.", YOU+"covered in small round red spots from head to toe, looking at his spotty hands in horror", '', ''),
 ('i05',N,"About three in ten people who caught him died. Many survivors were left scarred, and some went blind.", "ten small wooden peg figures standing in a row, three of them tipped over; objects only", '3 in 10', 'the tipped pegs'),
 ('i06',N,"In the twentieth century alone, he killed around three hundred million people.", "a huge pile of hundreds of tiny tipped-over wooden peg figures; objects only", '300 million', 'the pile'),
 ('i07',N,"His weakness? A cow. The very first vaccine came from cowpox.", "a smug cartoon dairy cow with a little bell kicking a small pink spotted germ in a powdered wig out of a barn door; no people", '', ''),
 ('i08',N,"And in nineteen eighty, smallpox became the only human disease we've ever wiped out completely. Villain retired.", V['SMA']+"sitting sulking inside a glass museum display case on a pedestal, a velvet rope in front", 'retired', 'the case'),
 # ---- j: #2 tuberculosis ----
 ('j01',N,"Number two. The White Lady. Tuberculosis.", RANK(2, 'THE WHITE LADY', 'tuberculosis'), '', ''),
 ('j02','TB',"I'm patient, darling. I can wait for years.", V['TB']+"sitting in an elegant armchair with a lace handkerchief, a small clock beside her", '', ''),
 ('j03',N,"She floats through the air in a cough, and settles deep in your lungs.", YOU+"coughing into his elbow, a little cough cloud with tiny pale rod-shaped germs floating out of it", '', ''),
 ('j04',N,"Her armour is a thick waxy coat. Your immune cells can barely get through it, and most drugs can't either.", "a tiny pale rod-shaped bacterium in a shiny yellow waxy raincoat, a round white immune cell bouncing off it; no people", 'wax armour', 'the raincoat'),
 ('j05',N,"She can sleep inside you for decades. About a quarter of all people on Earth carry her right now.", "a pair of cartoon pink lungs, a tiny pale rod-shaped bacterium in a veil asleep in a little hammock inside them; no people", '1 in 4', 'the lungs'),
 ('j06',N,"When she wakes up, it's months of coughing, fever, night sweats, and weight that just melts away.", YOU+"very thin, coughing into a handkerchief, his belt pulled to the last hole, a pillow wet with sweat behind him", '', ''),
 ('j07',N,"She's still the deadliest infectious killer on Earth. Over a million people every year.", V['TB']+"standing calmly on top of a small globe of the Earth", '', ''),
 ('j08',N,"Her weakness? Months of antibiotics, every single day. Skip them, and she comes back stronger.", "a weekly pill organiser box full of pills and a big wall calendar with every day ticked; objects only, no letters", '', ''),
 # ---- k: #1 the plague ----
 ('k01',N,"Number one. The Boss. The Plague.", RANK(1, 'THE BOSS', 'the plague'), '', ''),
 ('k02','PLA',"You know my name. Everyone knows my name.", V['PLA']+"sitting on a small throne made of cheese, a fat brown cartoon rat at his side like a guard dog", '', ''),
 ('k03',N,"His henchmen are fleas, and his ride is the rat. When the rats die, the hungry fleas jump onto you.", "a fat brown cartoon rat lying on its back, tiny cartoon fleas leaping off it towards a bare stick-figure leg; small", '', ''),
 ('k04',N,"The germs flood into your lymph nodes. They swell into hot, painful lumps called buboes.", YOU+"raising one arm in panic, a big round purple swelling in his armpit", 'bubo', 'the swelling'),
 ('k05',N,"If he reaches the lungs, you cough him onto everyone around you. Untreated, that version kills almost everyone.", YOU+"coughing, a cloud of tiny grey spiky germs with crowns flying out towards a small crowd of scared stick figures", '', ''),
 ('k06',N,"In the thirteen forties, the Black Death killed about a third of Europe. Maybe even half.", "a small medieval town of little houses, every third house with a painted red cross on the door, a crow on a roof; no people", '1347', 'the town'),
 ('k07',N,"And he isn't gone. Hundreds of people still catch the plague every year.", V['PLA']+"peeking out of a modern city drain with a sly grin", '', ''),
 ('k08',N,"His weakness? Cheap, ordinary antibiotics. The boss of death, beaten by a pill.", V['PLA']+"running away in panic from one small white pill that is chasing him", '', ''),
 # ---- l: outro ----
 ('l01',N,"So, who's your favourite villain? Or the one you'd never want to meet?", "a police line-up wall with height lines, ten small different cartoon germ-monster villains in costumes standing in a row and waving: a jester hat, a beret, a burglar mask, a cape, a bow tie, a general's bicorne, a vampire cape, a powdered wig, a white veil, a gold crown", '', ''),
 ('l02',N,"Tell me in the comments. And check out what dying from every medieval disease felt like.", YOU+"waving goodbye, holding a saucepan lid as a shield, a little bar of soap and a lemon at his feet", '', ''),
]
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/villains_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|{'NARRATOR' if r == N else VOICE.get(r, r)}|{t}\n")
    frames = [{'id': i, 'line': t, 'prompt': ST + p + ('' if p.startswith('a comic-book villain file card') else '.' + NOTE(n, tg))} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
