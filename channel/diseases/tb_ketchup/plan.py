"""The Entire History of TUBERCULOSIS - food-and-drinks (ketchup/rum) format, like smallpox_ketchup and scurvy_ketchup.
One line = one VO clip = one frame. Roles: N narrator (George), L the White Lady (tuberculosis, role_tb_emma_low, same as the old TB video).
Running gag: ROD - a little rod-shaped bacterium in a yellow waxy raincoat that nothing can get through (b05 -> b09 -> f04 -> g06 -> h03 -> h08 -> j07).
Callbacks: the clerk's cough (a01 -> j08), the cow (BCG: h10, link to the smallpox video).
Frame = (prompt, note, note_target). python3 plan.py -> voices/tb_ketchup/lines.txt + frames.json
Images: gpt_image_2_6, default quality (the food channel's settings).
"""
import json, os
ST = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, warm amber accents; "
      "the whole subject is fully visible, cut out on white with lots of white space around it, like a sticker. ")
PEOPLE = "Anatomy: every person has exactly one head, two arms attached at the shoulders, two hands with five fingers each, two legs; hands simple and clearly drawn. "
YOU = ("one simple hand-drawn stick figure: thin black ink line body, arms and legs, a round white head with dot eyes and an expressive mouth, "
       "simple white mitten hands, exactly two arms and two legs, wearing a small black top hat, ")
ROD = ("Rod the bacterium: one small cute rod-shaped pale pink bacterium character, like a short sausage, with dot eyes and a smug little mouth, "
       "wearing a shiny yellow waxy raincoat with the hood up, tiny stick arms with white mitten hands, ")
LADY = ("the White Lady (tuberculosis as a villain): a gaunt ghostly Victorian woman, waxy grey-white skin, hollow cheeks with red feverish blotches, "
        "sunken dark-ringed eyes, pale bluish lips, long unkempt dark hair, a tattered white high-collared nightgown and a grey knitted shawl, ")
LUNGS = "a pair of cartoon pink human lungs drawn like a simple anatomy-book illustration, "
def NOTE(n, tgt): return (f" Big bold black brush-pen handwritten note on the white space: '{n}', with a thick hand-drawn arrow from the note to {tgt}. No other text."
                          if n else " No text anywhere.")
N, L_ = 'N', 'L'
L = [
 # ---- a: cold open ----
 ('a01',N,"It's eighteen fifty. You're twenty years old, a clerk in London. And you have a little cough.", YOU+"sitting at a tall wooden 1850s office desk with a quill and a ledger, coughing into one hand", 'London, 1850', 'him'),
 ('a02',N,"It doesn't go away. Weeks. Then months.", "a stack of 1850 wall calendar pages, the month names replaced by small drawings of a coughing face; objects only", '', ''),
 ('a03',N,"You get thinner. Your skin goes pale. And two bright pink spots appear on your cheeks.", YOU+"looking into a small oval mirror, his round face pale with two bright pink spots on the cheeks, worried", 'pink spots', 'his cheeks'),
 ('a04',N,"At night you wake up soaked in sweat.", YOU+"sitting up in a narrow iron bed at night in a long white nightshirt, sweat drops flying off him, the sheet soaked", '', ''),
 ('a05',N,"And here's the strange part. People start telling you that you look beautiful.", "two elegant 1850s ladies in crinoline dresses whispering behind lace fans and pointing admiringly at a pale thin stick figure in a small black top hat standing beside them, little hearts above them", 'so pale!', 'the ladies'),
 ('a06',N,"Then one morning, you cough into your handkerchief, and there's blood.", "a white lace handkerchief with a few small red spots on it, lying on a wooden table; objects only, not gory", '', ''),
 ('a07',L_,"Hello, darling. Don't worry. I'll make you very, very interesting.", LADY+"leaning over a velvet armchair and smiling sweetly at the viewer, one bony hand raised in a little wave", 'Tuberculosis', 'her'),
 ('a08',N,"Consumption. In the eighteen hundreds, it caused about one in every four deaths in Europe.", "four small identical wooden coffins in a row, the last one tinted dark grey and slightly bigger; objects only", '1 in 4', 'the grey coffin'),
 ('a09',N,"Poets wrote about it. Doctors argued about it. And in America, people dug up their dead relatives because of it.", "an old leather-bound poetry book, a doctor's black bag and a rusty spade lying side by side; objects only", '', ''),
 ('a10',N,"And it's not over. Today, tuberculosis still kills more people than any other infection.", "a modern globe on a stand with a small red warning triangle sticker on it; objects only", 'still #1', 'the globe'),

 # ---- b: what it is ----
 ('b01',N,"So what is it? It's a bacterium. Mycobacterium tuberculosis.", "a big brass Victorian microscope with a glowing round lens; objects only", '', ''),
 ('b02',N,"It spreads through the air. Someone sick coughs, and tiny droplets float around the room for hours.", "one simple stick figure in a small black top hat coughing on the left, a big cartoon puff of cough cloud full of tiny floating dots drifting from his mouth across the white space to the right", 'hours', 'the floating dots'),
 ('b03',N,"You breathe them in. And the bacteria settle deep in your lungs.", LUNGS+"with a few tiny pink rod shapes settling in the lower parts; objects only", 'here', 'the rods'),
 ('b04',N,"Your immune system attacks. But this germ has a trick.", "a small army of round white blood cells with tiny helmets and spears charging forward; objects only", '', ''),
 ('b05',N,"Its outer wall is made of wax. Thick, greasy wax. Most weapons just slide off.", ROD+"standing proudly while tiny arrows and spears bounce off his yellow waxy raincoat", 'wax coat', 'the raincoat'),
 ('b06',N,"So your body does the next best thing. It builds a wall around it, and locks it up.", "a tiny round stone prison tower built of white blood cells with a little barred window, a small pink rod peeking through the bars; objects only", 'locked up', 'the tower'),
 ('b07',N,"And most of the time, that's the end of it. The germ just sits there, asleep. For years. Sometimes forever.", "the same tiny stone prison tower with a cobweb on it and a small 'zzz' cloud above it; objects only", '', ''),
 ('b08',N,"About one in four people on Earth today carry it like this. Sleeping. Harmless. For now.", "a crowd of fifty tiny simple stick figures standing in rows, every fourth one with a tiny sleeping pink rod drawn on its chest", '1 in 4', 'the marked figures'),
 ('b09',N,"But if your body gets weak, from hunger, another illness, or old age, the guards fall asleep.", ROD+"tiptoeing out of the open door of the tiny prison tower while two round white blood cell guards snore beside it", '', ''),
 ('b10',N,"And the bacteria break out. They eat away your lung tissue, and leave holes behind.", LUNGS+"with two dark ragged holes in the upper parts and tiny pink rods around them; objects only, not gory", 'holes', 'the dark holes'),
 ('b11',N,"Fever. Night sweats. Coughing up blood. And you lose weight, week after week.", YOU+"standing on an old brass weighing scale, very thin, the needle pointing low, sad face", '', ''),
 ('b12',N,"Your body is being eaten from the inside. That's why they called it consumption.", "an old dictionary page drawn as a picture: a big empty plate with a knife and fork, a pair of tiny lungs on the plate; objects only", 'consumption', 'the plate'),
 ('b13',L_,"I'm not in a hurry. I can take years. I like to savour things.", LADY+"sitting at a small table with a napkin tucked in her collar, holding a knife and fork, smiling politely", '', ''),

 # ---- c: ancient ----
 ('c01',N,"Tuberculosis is old. Very old.", "a dusty old skull and a few bones half buried in sand with a small archaeologist's brush; objects only", '', ''),
 ('c02',N,"It's been found in skeletons nine thousand years old, from a village now under the sea off the coast of Israel.", "a few low round prehistoric stone hut foundations and a simple stone-lined grave on a sandy sea floor, fish swimming past, a small skeleton lying in the grave, no columns, no arches", '9,000 years', 'the skeleton'),
 ('c03',N,"Egyptian mummies have it too. It can attack the spine, and some mummies have a hunched back from it.", "an Egyptian mummy in a painted sarcophagus, its wrapped body slightly hunched, a small dotted circle around the spine", 'spine', 'the dotted circle'),
 ('c04',N,"The ancient Greeks called it phthisis. Hippocrates said it was the most common disease of his time.", PEOPLE+"an ancient Greek doctor with a white beard in a white toga writing on a wax tablet under an olive tree", 'Hippocrates', 'him'),
 ('c05',N,"He also told doctors not to visit late-stage patients. Their deaths would hurt the doctor's reputation.", "an ancient Greek doctor, bald with a long white beard, in a white toga, quickly tiptoeing away from a simple whitewashed ancient Greek house with an open doorway, looking guilty", 'nope', 'the doctor'),
 ('c06',N,"In the Middle Ages, in England and France, people believed a king's touch could cure a related form, scrofula.", PEOPLE+"a medieval king in a crown and red robe gently touching the neck of a kneeling peasant, a small queue of peasants waiting", "the king's touch", 'the king'),
 ('c07',N,"Spoiler. It didn't.", YOU+"standing beside a medieval throne, shaking his head with a flat unimpressed face", '', ''),

 # ---- d: the romantic disease ----
 ('d01',N,"By the eighteen hundreds, cities were crowded, dark and damp. Perfect for a germ that travels by cough.", "a foggy crowded Victorian London street with tall dark brick houses, chimneys and laundry lines, seen from a distance, small figures in coats and top hats far away, no faces close up", '', ''),
 ('d02',N,"Factory workers, maids, clerks, families of ten in one room.", "a tiny damp one-room Victorian home with a family of many stick figures squeezed inside, one small window", '', ''),
 ('d03',N,"But it killed the rich and famous too. And that changed how people saw it.", "a gilded Victorian picture frame on a wall, empty inside, with a small black mourning ribbon on the corner; objects only", '', ''),
 ('d04',N,"The poet John Keats trained as a doctor. He coughed up blood, looked at the colour, and said, that's my death warrant.", PEOPLE+"a young English Romantic poet with curly auburn hair and an open white shirt collar, looking calmly at a small red spot on a white handkerchief", 'Keats', 'him'),
 ('d05',N,"He died in Rome at twenty five.", "a simple old gravestone under a cypress tree in Rome with violets growing at its base; no letters on the stone", '25', 'the gravestone'),
 ('d06',N,"Chopin had it. The Bronte sisters had it. Two of them died of it within six months.", "three small framed silhouette portraits on a wall: a pianist at a piano, and two Victorian women in bonnets; objects only", '', ''),
 ('d07',N,"And somehow, people decided it was romantic.", LADY+"posing elegantly on a velvet fainting couch like a painting, one hand on her forehead, sighing dramatically", 'romantic?!', 'her'),
 ('d08',N,"It was the disease of sensitive, artistic souls. Pale skin, thin body, bright eyes, flushed cheeks.", "a fashion plate from the 1850s showing a very thin pale young lady with huge bright eyes and pink cheeks in a white dress", '', ''),
 ('d09',N,"Lord Byron supposedly said he'd like to die of consumption, so the ladies would say, how interesting he looks.", PEOPLE+"Lord Byron, a handsome dark-haired Romantic poet in a dark velvet jacket and a black cape, posing dramatically with a hand on his chest", 'Byron', 'him'),
 ('d10',N,"Women used pale powder and rouge to look a little bit consumptive. It was fashionable.", PEOPLE+"a young Victorian woman at a dressing table dabbing pale powder on her face, a pot of rouge and a mirror", 'the look', 'her'),
 ('d11',N,"Imagine a fashion trend based on a deadly lung disease.", YOU+"standing with his hands on his head and his mouth wide open in disbelief", '', ''),
 ('d12',L_,"I made pale fashionable. You're welcome.", LADY+"curtsying gracefully, holding the edges of her tattered nightgown, a smug little smile", '', ''),

 # ---- e: the vampire panic ----
 ('e01',N,"But in the countryside of New England, people had a darker explanation.", "a lonely New England farmhouse on a snowy hill at dusk with bare trees and a small family graveyard behind it", '', ''),
 ('e02',N,"Tuberculosis spreads inside families. So one by one, a whole family would waste away.", "a row of five empty wooden chairs at a kitchen table, one chair still with a shawl on it; objects only", '', ''),
 ('e03',N,"And people wondered. What if the first one who died is coming back at night, and draining the others?", "a pale ghostly woman's silhouette in a long flowing nightgown with no feet visible, floating over a sleeping family's small cottage, a crescent moon; not scary, a bit eerie", '?', 'the silhouette'),
 ('e04',N,"Rhode Island, eighteen ninety two. George Brown has lost his wife and his daughter Mary Olive.", PEOPLE+"a tired 1890s New England farmer in a worn coat and wide hat standing alone by two small graves in the snow", 'Rhode Island, 1892', 'the farmer'),
 ('e05',N,"His second daughter, Mercy, dies too. Now his son Edwin is sick.", PEOPLE+"a thin young 1890s man in a coat and scarf sitting by a fire, coughing into a handkerchief", 'Edwin', 'him'),
 ('e06',N,"So the villagers dig up the family graves.", "two shovels stuck in fresh snowy earth next to an old wooden coffin in a small village graveyard at dawn; no people", '', ''),
 ('e07',N,"Mercy has been dead for two months. But it's winter, the body is frozen, and it looks too fresh.", "an old wooden coffin with the lid slightly open and frost crystals on it, a lantern beside it; objects only, nothing visible inside", 'too fresh', 'the coffin'),
 ('e08',N,"So they take out her heart, burn it on a rock, mix the ashes with water, and give it to Edwin to drink.", "a flat rock in the snow with a small fire on it, and a tin cup of grey water beside it; objects only, not gory", '', ''),
 ('e09',N,"Edwin died two months later.", "the tin cup lying on its side in the snow, empty; objects only", '', ''),
 ('e10',L_,"Vampires. They thought it was vampires. I was flattered, honestly.", LADY+"holding a little paper vampire mask with fangs up to her face, amused", '', ''),
 ('e11',N,"Mercy Brown is sometimes called the last American vampire. Some say she inspired a scene in Bram Stoker's Dracula.", "a small old gravestone in a snowy New England cemetery with a few coins and plastic fangs left on top by visitors; no letters on the stone", 'Mercy', 'the gravestone'),

 # ---- f: Koch ----
 ('f01',N,"For thousands of years, nobody knew what caused it. Bad air? Bad blood? Being too sensitive?", "a messy old chalkboard covered with chalk doodles of a cloud, a drop of blood and a crying face, all with question marks; no words", '', ''),
 ('f02',N,"Many doctors were sure it was inherited, because it ran in families.", PEOPLE+"a Victorian doctor in a black frock coat pointing confidently at a big family tree chart drawn with little faces", 'wrong', 'the family tree'),
 ('f03',N,"Then, on the twenty fourth of March, eighteen eighty two, in Berlin, a German doctor named Robert Koch stood up and showed the world the germ.", PEOPLE+"a German scientist with round glasses, a short dark beard and a white lab coat proudly holding up a glass microscope slide in a lecture hall", 'Robert Koch', 'him'),
 ('f04',N,"He had to invent a new way to stain it, because that waxy coat wouldn't take the dye.", ROD+"standing under a dripping paintbrush, the paint sliding off his waxy raincoat, smirking", '', ''),
 ('f05',N,"March twenty fourth is still World Tuberculosis Day.", "a wall calendar page with the 24th circled in thick red marker; objects only, only the number 24", '', ''),
 ('f06',N,"Koch got a Nobel Prize. But knowing the enemy is not the same as beating it.", "a gold medal on a red ribbon lying next to an old microscope; objects only", '', ''),
 ('f07',N,"In eighteen ninety, Koch announced a cure. Tuberculin. Thousands of patients rushed to Berlin.", "a crowded 1890 Berlin train station with excited sick travellers carrying suitcases and blankets", '', ''),
 ('f08',N,"It didn't work.", YOU+"holding an empty medicine bottle upside down and shaking it, disappointed face", 'nope', 'the bottle'),
 ('f09',N,"But tuberculin turned out to be useful for something else. It became the skin test for TB, still used today.", "a forearm with a small round red bump on the inner side and a tiny ruler next to it; not gory", '', ''),

 # ---- g: sanatoriums ----
 ('g01',N,"So without a cure, doctors tried the next best thing. Fresh air.", "a sunny alpine meadow with snowy mountains and a clear blue sky; no people", '', ''),
 ('g02',N,"Sanatoriums. Big hospitals in the mountains, by the sea, or in pine forests.", "a large elegant white sanatorium building with long wooden balconies, nestled among pine trees below snowy mountains", 'sanatorium', 'the building'),
 ('g03',N,"Patients lay outside on balconies all day, wrapped in blankets. Even in winter. Even in the snow.", "a long row of patients lying in wooden reclining chairs on a snowy balcony, wrapped up to their chins in thick blankets, only their faces and woolly hats showing", '', ''),
 ('g04',N,"Rest, fresh air, lots of food. Some sanatoriums made patients eat huge amounts. Several litres of milk a day.", YOU+"wrapped in a blanket in a wooden deck chair, looking in horror at a tall tower of old-fashioned tin milk churns and glass milk bottles and a pile of bread loaves, boiled eggs and porridge bowls next to him", '', ''),
 ('g05',N,"When that didn't work, surgeons collapsed the sick lung on purpose, to let it rest.", LUNGS+"one lung pink and normal, the other one flat and deflated like an empty balloon with a little bandage; objects only", '', ''),
 ('g06',N,"Did it cure people? Some got better. Many didn't.", ROD+"lying back in a tiny deck chair on a balcony with a tiny blanket, sipping a tiny drink, enjoying the mountain air", 'thriving', 'Rod'),
 ('g07',N,"But sanatoriums did one important thing. They took sick people out of crowded homes. And that slowed the spread.", "a small horse-drawn carriage driving away from a crowded smoky 1900 industrial city with brick factories and chimneys, towards green hills; no faces visible", '', ''),

 # ---- h: the cure ----
 ('h01',N,"The real weapon came from the dirt.", "a handful of rich dark soil with a small sprouting seedling; objects only", '', ''),
 ('h02',N,"In nineteen forty three, in New Jersey, a young student named Albert Schatz was searching soil for bacteria that kill other bacteria.", PEOPLE+"a young 1940s scientist with dark hair and a white lab coat in a basement lab, holding up a glass petri dish full of soil", 'Albert Schatz', 'him'),
 ('h03',N,"He found one. Streptomycin. And for the first time, the waxy coat wasn't enough.", ROD+"looking up in terror as a small green drop falls towards him, his raincoat starting to melt", 'streptomycin', 'the green drop'),
 ('h04',N,"In nineteen forty four, the first patient was treated. She got better.", PEOPLE+"a young woman in a 1940s hospital bed sitting up and smiling, sunlight coming through the window", '', ''),
 ('h05',N,"His boss, Selman Waksman, got the Nobel Prize. Schatz had to go to court just to be credited as co-discoverer.", PEOPLE+"a young scientist in a lab coat standing in a 1950s courtroom with a folder, a judge at the bench", 'unfair', 'the young scientist'),
 ('h06',L_,"Wait. That's not fair. I was winning.", LADY+"backing away with both hands raised, a melting candle in front of her, alarmed", '', ''),
 ('h07',N,"But the bacteria fought back. With just one drug, some of them survived and became resistant.", ROD+"standing in a boxing ring with tiny boxing gloves, bandaged but still standing", 'resistant', 'Rod'),
 ('h08',N,"So doctors started using several drugs at once. In nineteen fifty two came isoniazid. Then more.", "three different glass medicine bottles of pills lined up side by side like a team, each with a tiny cartoon fist; objects only, no letters", '', ''),
 ('h09',N,"Three or four drugs together. For six months. And finally, tuberculosis could be cured.", "a 6-month wall calendar with every day ticked off and a small gold star at the end; objects only, only numbers", '6 months', 'the calendar'),
 ('h10',N,"There's also a vaccine, BCG, from nineteen twenty one. Two French scientists grew a cow tuberculosis germ on potato slices for thirteen years, until it got weak.", "a brown and white cow looking curiously at a laboratory shelf full of glass jars with potato slices inside; objects only", '13 years', 'the jars'),
 ('h11',N,"Yes, another cow helped. Check our smallpox video.", "the brown and white cow winking and giving a hoof bump, a tiny play-button icon next to it; no letters", 'see: smallpox', 'the cow'),
 ('h12',N,"In rich countries, TB cases fell and fell. Sanatoriums closed down. Some became hotels.", "an old white sanatorium building with a new hotel sign shape and a swimming pool in front, tourists in sun hats; no letters", '', ''),

 # ---- i: today ----
 ('i01',N,"So, problem solved? Not quite.", YOU+"in a dark grey hoodie and jeans, a modern stick figure, scratching his head", '', ''),
 ('i02',N,"In twenty twenty three, more than ten million people got sick with tuberculosis. About one and a quarter million died.", "a modern bar chart drawn by hand with one tall dark bar, a small skull icon at the top; objects only, no letters", '1.25 million', 'the tall bar'),
 ('i03',N,"That's more than any other infectious disease. More than HIV. More than malaria.", "three cartoon podiums: the tallest one in the middle has a small pink rod bacterium on it, two smaller empty podiums beside it; objects only", '#1', 'the tall podium'),
 ('i04',N,"Most cases are in poorer countries. Crowded homes, hunger, and HIV, which knocks out the immune guards.", "a crowded small house in a hot dusty town with laundry and a water tank, many people outside", '', ''),
 ('i05',N,"The treatment works, but it's six months of pills every day. Many people stop early when they feel better.", YOU+"in a dark grey hoodie looking at a weekly pill organiser box, half full, with a guilty face", '', ''),
 ('i06',N,"And that's how drug resistant tuberculosis grows. Some strains now shrug off almost every drug we have.", ROD+"wearing sunglasses and a tiny armoured vest over his yellow raincoat, flexing", 'drug resistant', 'Rod'),
 ('i07',L_,"Eighteen fifty or today, darling. I'm still here.", LADY+"sitting in a modern waiting room plastic chair, filing her nails, bored and patient", '', ''),

 # ---- j: back to you ----
 ('j01',N,"So, back to you. London, eighteen fifty. A clerk with a little cough.", YOU+"in a black top hat sitting at the tall 1850s office desk again, coughing into a handkerchief", '', ''),
 ('j02',N,"In eighteen fifty, nobody could help you. No germ theory, no test, no drug.", "an empty 1850s doctor's bag lying open with only a spoon and a bottle of brown syrup inside; objects only", '', ''),
 ('j03',N,"Today, you'd get a chest X-ray, a sputum test, and six months of pills.", "a modern chest X-ray picture on a light box next to a blister pack of pills; objects only, no letters", '', ''),
 ('j04',N,"And you'd almost certainly survive.", YOU+"in a dark grey hoodie walking happily out of a clinic door into the sunshine", 'cured', 'him'),
 ('j05',N,"The difference between those two worlds is one germ, one microscope, and a handful of dirt.", "a small pink rod bacterium, an old brass microscope and a handful of dark soil arranged side by side on the white background; objects only", '', ''),
 ('j06',N,"Would you have trusted the sanatorium, or stayed home? Tell me in the comments.", YOU+"wrapped in a blanket in a deck chair on a snowy balcony, sipping tea, raising one eyebrow at the viewer", '', ''),
]

if __name__ == '__main__':
    here = os.path.dirname(os.path.abspath(__file__))
    voices = os.path.join(here, '../../../voices/tb_ketchup'); os.makedirs(voices, exist_ok=True)
    with open(os.path.join(voices, 'lines.txt'), 'w') as f:
        for i, r, t, *_ in L: f.write(f"{i}|{'NARRATOR' if r == N else 'LADY'}|{t}\n")
    def has_people(p): return not ('objects only' in p or 'no people' in p.lower() or p.startswith(ROD) or 'no faces' in p)
    frames = [{'id': i, 'line': t, 'prompt': ST + (PEOPLE if has_people(p) and not p.startswith(PEOPLE) else '') + p + '.' + NOTE(n, tg)} for i, r, t, p, n, tg in L]
    json.dump(frames, open(os.path.join(here, 'frames.json'), 'w'), indent=1)
    words = sum(len(t.split()) for _, _, t, *_ in L)
    assert len({x[0] for x in L}) == len(L)
    assert not any('often' in t.lower() for _, _, t, *_ in L)
    print(len(L), 'lines', words, 'words', f'~{words / 2.95 / 60:.1f} min')
