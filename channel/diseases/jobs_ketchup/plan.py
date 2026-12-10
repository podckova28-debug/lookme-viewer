"""What Dying From Every Job Disease Felt Like - deadly jobs of the past, ranked 10 -> 1 (mildly embarrassing -> worst), sailors format:
cold open teases the Radium Girls (paid off at #1). Per disease: the job -> how it gets in -> what it does inside -> symptoms -> the 'cure'/what changed.
Almost everyone is a stick figure; running gag: the boss in a top hat who says 'it's perfectly safe'. Rank card = factory time card,
DISEASE NAME BIG, job small. Frames: medium-size sticker vignettes on white. python3 plan.py -> voices/jobs_ketchup/lines.txt + frames.json.
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, bright soft watercolour; "
      "a medium-size illustrated vignette with a few props, filling about the middle two-thirds of the picture, plain white paper all around it; daylight colours. ")
STICK = ("simple hand-drawn stick figure: thin black ink line body, arms and legs, one straight line torso, both arms from the shoulders, both legs from the hips, "
         "a round white head with dot eyes and an expressive mouth, simple white mitten hands, exactly two arms and two legs")
YOU = "one " + STICK + ", wearing a small grey flat cap and a little brown waistcoat, "
GIRL = "one " + STICK + ", a young woman worker with a small red hair bow and a little white apron, "
BOSS = "one " + STICK + " playing the factory boss, wearing a tall black top hat, a small black moustache, a waistcoat with a gold watch chain and a fat cigar, "
DOC = "one " + STICK + " playing a doctor, wearing small round spectacles and a black frock coat, "
def RANK(n, name, job): return (f"an old worn factory clock-in time card, cream card with printed grid lines, standing in a small brass time-clock slot; "
                                f"printed on it in HUGE bold black capital letters '{name}', below it in small black typewriter letters '{job}', and a big red stamped '#{n}' in the corner; objects only. No other text.")
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N = 'N'
L = [
 # ---- a: cold open ----
 ('a01',N,"Nineteen twenty. You just got the best job in town. Good pay, and the work glows in the dark. Literally.", GIRL+"sitting at a small wooden workbench painting tiny numbers on a round watch dial, the paint glowing soft green, a little jar of glowing paint beside her", '1920', 'the glowing paint'),
 ('a02',N,"Your boss promises it's perfectly safe. Remember that line. You'll hear it a lot today.", BOSS+"giving a big thumbs up with a wide confident grin, standing on a small wooden crate", 'perfectly safe!', 'the boss'),
 ('a03',N,"For most of history, your job didn't just pay the bills. It found its own special way to kill you.", "a small row of old workers' tools on a wooden bench: a hatter's felt hat block, a coal miner's pick and lamp, a chimney sweep's round brush, a box of matches and a watch dial; objects only", '', ''),
 ('a04',N,"Some jobs even got diseases named after them. Weaver's bottom. Hatter's shakes. Phossy jaw.", "three small old apothecary labels pinned to a cork board next to a wooden loom shuttle, a top hat and a matchbox; objects only, the labels blank", '', ''),
 ('a05',N,"So let's rank them, from mildly embarrassing, to the absolute worst. And we'll finish the glowing story at number one.", "a row of ten old cream factory time cards hanging on a long string with wooden clothes pegs, getting bigger from left to right; objects only, no letters", '', ''),
 # ---- b: #10 weaver's bottom ----
 ('b01',N,"Number ten. Weaver's bottom.", RANK(10, "WEAVER'S BOTTOM", 'weavers, 1800s'), '', ''),
 ('b02',N,"Yes, that's the real medical name. Weavers sat on hard wooden benches, working the looms twelve hours a day.", YOU+"sitting on a hard wooden bench at a big old wooden weaving loom, looking bored and tired, a small wall clock behind him", '12 hours', 'the clock'),
 ('b03',N,"Under your sit bones there's a tiny cushion of fluid called a bursa. Squash it all day, and it gets angry.", "a cartoon cross-section of a hip bone sitting on a wooden bench, a small water-balloon-like sac between bone and bench with an angry little face; no people", 'bursa', 'the angry sac'),
 ('b04',N,"It swells into a soft, painful lump, right where you sit. So you sit on it. And it gets worse.", YOU+"wincing and sitting very carefully on the edge of the bench, one hand on his bottom, little pain lines", '', ''),
 ('b05',N,"Maids had their own version. Scrubbing floors on their knees all day gave them housemaid's knee.", "one " + STICK + ", a maid with a small white bonnet and apron, kneeling and scrubbing a wooden floor with a brush and a bucket, one knee swollen like a small balloon", '', ''),
 ('b06',N,"The cure? A cushion. A whole industrial revolution, and nobody thought of a cushion.", "a plump embroidered cushion on the hard wooden weaver's bench, glowing with a little halo of light; objects only", '', ''),
 # ---- c: #9 monday fever ----
 ('c01',N,"Number nine. Monday fever.", RANK(9, 'MONDAY FEVER', 'brass founders'), '', ''),
 ('c02',N,"You work in a brass foundry, melting copper and zinc. The zinc boils off as a white smoke, and you breathe it in.", YOU+"pouring glowing molten metal from a crucible with long tongs, a cloud of white smoke rising into his face", 'zinc smoke', 'the white smoke'),
 ('c03',N,"A few hours later, a sweet metal taste in your mouth. Then chills, aching muscles, and a fever. Like the flu.", YOU+"shivering in a blanket at home with a thermometer in his mouth, a small tongue-out face as if tasting something strange", '', ''),
 ('c04',N,"Here's the weird part. By Friday, the fumes barely bother you. Your body gets used to them.", YOU+"happily working at the furnace in the white smoke, whistling, a small wall calendar showing a week with a sun on the last day", '', ''),
 ('c05',N,"But over the weekend, your body forgets. So every Monday, the fever comes right back.", YOU+"in bed with a fever on a Monday morning, an alarm clock ringing, a big calendar page next to the bed with a sad face drawn on it", 'Monday', 'the calendar'),
 ('c06',N,"Some workers swore by a cure: drinking lots of milk. It didn't really work. But at least it was milk.", YOU+"drinking a huge glass of milk with a milk moustache, a milk churn next to him", '', ''),
 # ---- d: #8 mad hatter disease ----
 ('d01',N,"Number eight. Mad hatter disease.", RANK(8, 'MAD HATTER DISEASE', 'hat makers'), '', ''),
 ('d02',N,"In the eighteen hundreds, everyone needed a hat. And fancy hats were made of felt, from rabbit fur.", "a small shelf with three tall felt top hats and a bowler hat, a fluffy cartoon rabbit sitting next to them looking worried; no people", '', ''),
 ('d03',N,"To make the fur stick together, it was brushed with an orange mercury solution. Then heated, and the mercury rose as an invisible vapour.", YOU+"brushing orange liquid onto a pile of rabbit fur on a wooden table, faint wavy grey vapour lines rising from it into his face", 'mercury', 'the orange liquid'),
 ('d04',N,"Your boss says it's perfectly safe. The mercury goes straight to your brain. First, your hands start to shake.", BOSS+"smiling and pointing at " + YOU + "whose hands are shaking so hard he drops a hat, little shake lines around his hands", "hatter's shakes", 'the shaking hands'),
 ('d05',N,"Then the strange part. You get painfully shy. You blush when anyone looks at you, and you snap at people for no reason.", YOU+"blushing bright red and hiding behind a tall top hat, while another stick figure just says hello and waves", '', ''),
 ('d06',N,"Your teeth loosen, your gums bleed. Some say that's where the phrase comes from. Mad as a hatter.", YOU+"with a wild twitchy face and a wobbly tooth, wearing a tall crooked top hat with a price tag on it", '', ''),
 ('d07',N,"Mercury in hat making wasn't banned in most of America until nineteen forty one.", "a big rubber stamp stamping a red 'BANNED' across a little brown bottle of orange liquid next to a felt top hat; objects only", '1941', 'the bottle'),
 # ---- e: #7 the bends ----
 ('e01',N,"Number seven. The bends.", RANK(7, 'THE BENDS', 'bridge builders'), '', ''),
 ('e02',N,"Eighteen seventy. You're building the Brooklyn Bridge. Your job is to dig deep under the river, inside a giant wooden box.", "a cross-section of a river: a giant upside-down wooden box sitting on the riverbed, tiny stick-figure workers digging inside it with shovels by lantern light, a half-built stone bridge tower on top; small figures only", 'caisson', 'the box'),
 ('e03',N,"The box is pumped full of squeezed air to keep the water out. It's hot, it's dark, and the air presses on you like deep water.", YOU+"digging with a shovel inside a cramped wooden chamber lit by a lantern, sweating, big arrows pressing in on him from all sides", '', ''),
 ('e04',N,"Under that pressure, extra nitrogen dissolves into your blood. Like the gas in a closed bottle of soda.", "a closed glass soda bottle next to a cartoon blood vessel with tiny dissolved dots inside; no people", 'nitrogen', 'the tiny dots'),
 ('e05',N,"At the end of the shift, you climb up too fast. Pop. The gas fizzes into bubbles inside your joints and your spine.", "an opened soda bottle fizzing and spraying bubbles, next to " + YOU + "with little fizzing bubbles popping out of his knees and back", '', ''),
 ('e06',N,"The pain in your knees and back bends you over. They called it the Grecian bend, after a silly fashion of the time.", YOU+"walking bent forward with his hands on his lower back, a small fancy lady stick figure with a big bustle bending the same way next to him", '', ''),
 ('e07',N,"Even the chief engineer got it. Washington Roebling was left partly paralysed, and watched the rest of his bridge from a window, through a telescope.", "one " + STICK + " with a small beard sitting in a wheelchair by an open window, looking through a brass telescope at a distant half-built suspension bridge", '', ''),
 ('e08',N,"The fix was simple: come up slowly. It just took everyone a while to figure that out.", YOU+"climbing a ladder very slowly, step by step, with a small snail beside him, a calm smile", '', ''),
 # ---- f: #6 wool-sorter's disease ----
 ('f01',N,"Number six. Wool-sorter's disease.", RANK(6, "WOOL-SORTER'S DISEASE", 'wool sorters'), '', ''),
 ('f02',N,"Bradford, England. The wool capital of the world. Your job: open bales of wool and mohair from far away, and sort them by hand.", YOU+"opening a big bale of fluffy wool with a little shipping tag, more wool bales stacked behind him", '', ''),
 ('f03',N,"Some of that wool came from animals that had died of anthrax. And anthrax spores can survive for years in dry fleece.", "a fluffy pile of wool fleece with many tiny dark rod-shaped cartoon spores hiding in it, peeking out; no people", 'anthrax', 'the spores'),
 ('f04',N,"You shake the fleece, the dust flies up, and you breathe the spores deep into your lungs.", YOU+"shaking a fleece, a cloud of dust and tiny dark rod-shaped spores flying up towards his face", '', ''),
 ('f05',N,"At first, it feels like a mild cold. Then, suddenly, a high fever, crushing chest pain, and you can't breathe.", YOU+"clutching his chest, gasping, with a red feverish face, a small thermometer with the red line shooting out of the top", '', ''),
 ('f06',N,"Before antibiotics, most people with this form of anthrax died. Sometimes within a day or two.", "an old wooden hospital bed with a crumpled blanket and a small calendar showing two days, a vase of wilted flowers; objects only", '', ''),
 ('f07',N,"A local doctor, John Henry Bell, proved the wool was the killer. Bradford brought in rules, and later started disinfecting the wool.", DOC+"pointing proudly at a bale of wool being dipped into a steaming tub of disinfectant", '', ''),
 # ---- g: #5 grinder's asthma ----
 ('g01',N,"Number five. Grinder's asthma.", RANK(5, "GRINDER'S ASTHMA", 'Sheffield grinders'), '', ''),
 ('g02',N,"Sheffield, England. The city of knives and forks. You sit at a spinning sandstone wheel, sharpening steel all day.", YOU+"sitting astride a wooden bench in front of a big spinning grinding wheel, sharpening a fork, sparks flying", '', ''),
 ('g03',N,"Every spark comes with a cloud of fine stone dust. Tiny sharp crystals of silica, too small to see.", "a close-up cartoon cloud of dust with tiny sharp crystal shards like little spiky stars; no people", 'silica', 'the crystals'),
 ('g04',N,"Your lungs try to clean them out, and can't. So they wall them off with scar tissue. Year after year, your lungs turn stiff.", "a pair of cartoon pink lungs with many small grey stiff patches, tiny bricklayer cells building little walls around sharp crystals; no people", 'scar tissue', 'the grey patches'),
 ('g05',N,"You cough. You wheeze. Climbing the stairs feels like running a marathon.", YOU+"halfway up a small wooden staircase, bent over, wheezing and coughing, little sweat drops", '', ''),
 ('g06',N,"Fork grinders, who ground without water, rarely lived past their early thirties. And they knew it.", YOU+"looking at a birthday cake with only a few candles, a sad grim face", '', ''),
 ('g07',N,"Some even fought against fans and dust masks. Safer work meant more workers, and lower pay.", YOU+"pushing away a big ventilation fan with crossed arms, a small coin purse with a worried face beside him", '', ''),
 # ---- h: #4 black lung ----
 ('h01',N,"Number four. Black lung.", RANK(4, 'BLACK LUNG', 'coal miners'), '', ''),
 ('h02',N,"You're a coal miner. Maybe you started young. In the eighteen forties, kids as young as five sat alone in the dark, opening doors for coal carts.", "one very small " + STICK + " with a tiny cap, sitting alone in a dark little tunnel corner next to a wooden trapdoor, holding a string, a tiny candle beside him; the tunnel is a small vignette", 'age 5', 'the small child'),
 ('h03',N,"Down there, the air is thick with coal dust. Every breath leaves a little bit behind.", YOU+"with a lamp on his cap swinging a pickaxe at a coal seam, a cloud of black dust around his face", '', ''),
 ('h04',N,"Over the years, your pink lungs turn black. Literally black, like the coal itself.", "two pairs of cartoon lungs side by side: one healthy pink, one black like coal; no people", '', ''),
 ('h05',N,"The dust scars your lungs, and you slowly run out of breath. With a cough that brings up black spit.", YOU+"coughing into a handkerchief with small black spots on it, sitting on a coal cart", '', ''),
 ('h06',N,"In bad cases, the lungs fill with big hard lumps. Your heart strains to push blood through them, until it gives out.", "a tired cartoon heart with sweat drops pushing a heavy wheelbarrow full of black lumps uphill; no people", '', ''),
 ('h07',N,"And it's not just history. Black lung is still around today. In some places, it's even coming back.", "a modern miner's yellow hard hat with a headlamp sitting on a lump of coal, with a small calendar showing today; objects only", '', ''),
 # ---- i: #3 chimney sweep's cancer ----
 ('i01',N,"Number three. Chimney sweep's cancer.", RANK(3, "CHIMNEY SWEEP'S CANCER", 'climbing boys'), '', ''),
 ('i02',N,"London, the seventeen seventies. Chimneys are narrow. So sweeps send up climbing boys. Some only five years old.", "a cross-section of a narrow brick chimney with one very small " + STICK + " covered in black soot climbing up inside it, and a sweep with a top hat and round brush waiting below by the fireplace", '', ''),
 ('i03',N,"You climb pushing with your knees and elbows. Covered in soot from head to toe. And you almost never wash.", "one small " + STICK + " covered in black soot from head to toe, only the eyes white, with scraped knees and elbows, holding a little brush", '', ''),
 ('i04',N,"The soot gets trapped in the folds of your skin. Year after year. Especially in one very private place.", "one small sooty " + STICK + " standing behind a small wooden barrel that hides his lower body, looking embarrassed, a big pair of underpants drying on a line above", '', ''),
 ('i05',N,"A small wart appears. Sweeps called it the soot wart. Then it grows, and spreads.", "a small round cartoon wart character with a soot-black face and a sly grin, growing bigger in three steps from left to right; no people", 'soot wart', 'the wart'),
 ('i06',N,"In seventeen seventy five, the surgeon Percivall Pott noticed. It was the first time anyone linked a cancer to a job.", DOC+"wearing a small white wig, writing in a big open notebook with a quill, a chimney brush and a soot-covered cap on his desk", '1775', 'the notebook'),
 ('i07',N,"Climbing boys weren't fully banned in Britain until eighteen seventy five. Exactly a hundred years later.", "a little cartoon calendar flipping from 1775 to 1875, next to a chimney brush leaning on a brick fireplace; objects only", '100 years', 'the calendar'),
 # ---- j: #2 phossy jaw ----
 ('j01',N,"Number two. Phossy jaw.", RANK(2, 'PHOSSY JAW', 'match girls'), '', ''),
 ('j02',N,"London, the eighteen hundreds. You work in a match factory, dipping little sticks into white phosphorus.", GIRL+"dipping a frame of wooden matchsticks into a tray of white paste, faint wavy vapour rising, piles of matchboxes on the bench", 'white phosphorus', 'the tray'),
 ('j03',N,"Your boss says it's perfectly safe. But the fumes get into your mouth. Through a bad tooth, the phosphorus reaches the bone of your jaw.", BOSS+"smiling with a thumbs up, next to a big cartoon cross-section of a tooth with a little hole, tiny wavy vapour sneaking down into the jawbone", '', ''),
 ('j04',N,"First, a toothache. Then your gums swell, and the jawbone itself starts to die.", GIRL+"holding her swollen cheek with both hands, a bandage tied around her head and jaw, wincing", '', ''),
 ('j05',N,"It smells terrible. And the dying bone could glow a faint greenish white in the dark.", GIRL+"in a dark little room, her jaw glowing a faint ghostly green, a candle blown out next to her, a mouse running away scared", 'glows', 'the jaw'),
 ('j06',N,"The only real cure was to cut out the jaw. Without that, the infection could spread, and kill you.", DOC+"holding up a pair of old surgical pliers with a nervous smile, a small tray of instruments beside him", '', ''),
 ('j07',N,"In eighteen eighty eight, the matchgirls went on strike, and won. White phosphorus was banned in Britain in nineteen ten.", "a small crowd of stick-figure women with red hair bows marching with a blank banner and raised fists, cheering; small figures only", '1888', 'the crowd'),
 # ---- k: #1 radium jaw ----
 ('k01',N,"Number one. The radium jaw.", RANK(1, 'RADIUM JAW', 'radium girls'), '', ''),
 ('k02',N,"Back to the glowing paint. Nineteen twenty. Radium is the miracle of the age. They even sell it in toothpaste and health drinks.", "an old shop shelf with a tube of toothpaste, a bottle of tonic water and a jar of face cream, all glowing soft green; objects only, no letters", '', ''),
 ('k03',N,"Your job: paint glowing numbers on watch dials. For a fine tip, you shape the brush between your lips. Lip, dip, paint. Hundreds of times a day.", GIRL+"putting a tiny paintbrush to her lips, then dipping it into a little jar of glowing green paint, a watch dial in front of her", 'lip, dip, paint', 'the brush'),
 ('k04',N,"Your boss says radium is perfectly safe. You and your friends even paint your nails and teeth, to glow at parties.", BOSS+"with a thumbs up, next to " + GIRL + "smiling with glowing green teeth and glowing fingernails, a little party streamer above", 'perfectly safe!', 'the boss'),
 ('k05',N,"But your body mistakes radium for calcium, and builds it into your bones. Where it sits, shooting radiation from the inside.", "a cartoon bone with small glowing green specks built into it like bricks, tiny lightning-like zaps coming out; no people", '', ''),
 ('k06',N,"Your teeth fall out. Your jaw crumbles. Your bones get so weak, they can break on their own.", GIRL+"looking at a loose tooth in her mitten hand, her jaw bandaged, sitting on a chair with a walking cane beside her", '', ''),
 ('k07',N,"The women sued their company, and won. Their case helped create safety rules for people who work with radioactive material. Rules still used today.", "a small courtroom vignette: a wooden judge's bench with a gavel, a small group of stick-figure women with red hair bows cheering in front of it; small figures only", '', ''),
 ('k08',N,"And the radium is still in their bones. Their remains will stay radioactive for more than a thousand years.", "a small old grave with a stone and a bunch of flowers, a vintage Geiger counter beside it with its needle swinging; objects only", '1,000+ years', 'the Geiger counter'),
 # ---- l: outro ----
 ('l01',N,"Today, most of these are rare. Thanks to the workers who fought back, went on strike, and went to court.", "a row of small stick-figure workers side by side: a weaver, a hatter in a top hat, a miner with a lamp, a small chimney sweep, a match girl and a radium girl with red bows, all raising their fists proudly", '', ''),
 ('l02',N,"So, which job would you take? Tell me in the comments. And check out what dying from every sailor's disease felt like.", YOU+"waving goodbye, holding a lunch tin, standing in front of a small factory gate", '', ''),
]
if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/jobs_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|NARRATOR|{t}\n")
    frames = [{'id': i, 'line': t, 'prompt': ST + p + ('' if p.startswith('an old worn factory clock-in time card') else '.' + NOTE(n, tg))} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
