# Why It Sucks to Be Cyclops — frame plan. SHOTS[line] = list of (prompt, refs). Line numbers match script.md (1..60).
# Rules: no hero names in prompts (Higgsfield IP filter); beam only where the joke needs it (BEAM), otherwise NOBEAM;
# eyes never visible; plain white background; every frame is checked for limbs, hands and beams at full size.
REF = {  # job ids used as image_references
    "S": "280df677-0c0b-45ec-83fa-07380c80c0eb",   # red-visor hero (suit)
    "L": "c427e1b7-f27a-4db9-8cee-3f9fba9582a1",   # short hairy guy (civilian)
    "J": "f1a0daac-2987-4ee8-ab4c-c3d2863a3368",   # red-haired woman
    "T": "0e4a2cfc-7946-4dc0-b8bc-b9b8da755ba5",   # teen with red sunglasses
}
STYLE = ("White background; detailed ink-line illustration, fine cross-hatching, soft muted watercolour, playful humorous cartoon tone; "
         "cut out on white, lots of white space. Every person has exactly two arms, two legs and five fingers per hand. "
         "Add NO text, captions, labels or notes of any kind, except a note whose exact words are quoted in this description (black marker handwriting with a curved hand-drawn arrow). No logos. Only what is described. ")
SC = ("the red-visor hero (as in reference image: same face, brown hair, dark navy-blue suit with yellow shoulder straps, yellow gloves, "
      "narrow red wraparound visor; his eyes are never visible)")
def SCC(clothes): return (f"the red-visor hero (same face, brown hair and narrow red wraparound visor as in reference image; ignore the suit) "
                          f"wearing {clothes}; his eyes are never visible")
LO = ("the short stocky hairy man (as in reference image: huge bushy sideburns, black hair swept into two pointed tufts, "
      "white tank top, brown leather jacket, jeans; no claws shown unless stated)")
JE = "the red-haired young woman (as in reference image: long wavy bright red hair, green sweater, jeans)"
TE = "the skinny teenage boy (as in reference image: brown hair, grey hoodie, dark sunglasses with ruby-red lenses that hide his eyes)"
SIL = "a big muscular caped hero drawn only as a flat dark-blue shadow silhouette, no face details, no emblem, no letters"
TEAM = "three generic costumed heroes in plain grey bodysuits with no emblems"
NOBEAM = " His visor glows softly red; NO beam comes out of it."
BEAM = (" Exactly ONE straight ruby-red beam, as wide as the visor, comes out of the FRONT of his visor only; "
        "no beams from hands, mouth, chest or anywhere else. The beam is force, not fire: no flames.")
POV = "a first-person view: the whole picture is solid black except ONE thin horizontal slit across the middle; through the slit, everything is tinted red: "

S = {}
S[1] = [(f"A small kitchen. {SC} holds a slice of bread in front of his face, looking hungry and hopeful." + BEAM + " The beam hits the bread.", "S"),
        ("The same small kitchen: a toast-shaped hole punched clean through the kitchen wall, crumbs and plaster flying; "
         f"{SC} stands holding an empty plate, embarrassed." + NOBEAM, "S")]
S[2] = [(f"{SC} standing full body in a heroic pose, hands on hips. Handwritten notes with arrows: 'visor' at the visor, 'leader' at his chest, "
         "'face beams' at his face." + NOBEAM, "S"),
        (f"Close-up of {SC}'s face from the front, serious and dramatic." + NOBEAM, "S")]
S[3] = [(f"A huge one-eyed giant from Greek myth (one big eye in the middle of the forehead, fur loincloth, wooden club) standing next to {SC}, "
         "who is half his height. Notes with arrows: '1 eye' at the giant, '2 eyes' at the hero.", "S"),
        (f"{SC} pointing at his own visor with an awkward shrug. Note with arrow: 'named after his glasses'." + NOBEAM, "S")]
S[4] = [(f"{SC} adjusting his visor with one finger, smug but awkward. Note with arrow: 'his own fault'." + NOBEAM, "S")]
S[5] = [("A shelf of identical cardboard boxes each labelled 'STARTER PACK', and several flat dark shadow silhouettes of heroes reaching for them.", ""),
        ("One cardboard box labelled 'STARTER PACK' with a gift bow, sitting alone on a table; still life, no people.", "")]
S[6] = [(f"A huge shiny golden box labelled 'DELUXE' bursting open with icons flying out: a pair of wings, a snowflake, x-ray glasses, a flexed arm, a fist; "
         f"next to it {SIL}.", ""),
        (f"{SIL} posing with a perfect wavy quiff. Note with arrow at the hair: 'great hair'.", "")]
S[7] = [(f"{SC} holding up a small plain cardboard box between his thumb and fingers; the box side shows the single word DEMO in large, clean, bold block capital letters, deeply disappointed." + NOBEAM, "S"),
        ("The tiny 'DEMO' box opened on a table: inside, only one small red visor. Note with arrow: '1 feature'. Still life, no people.", "")]
S[8] = [(f"{SC} looking at a punching bag in a gym; the beam from his visor is shaped like a giant red cartoon fist at its tip and knocks the bag off its chain." + BEAM, "S"),
        (f"{SC} holding a thermometer up to his visor; the thermometer reads cold. Note with arrow: 'not even hot'." + NOBEAM, "S")]
S[9] = [(f"{SIL} welding a steel girder with a glowing hot weld spot and sparks.", ""),
        (f"A supermarket aisle: {SC} stares at an empty shopping cart, which rolls slowly away." + BEAM, "S")]
S[10] = [("A kitchen wall with a toast-shaped hole; through the hole, a surprised neighbour in a bathrobe holding a coffee mug peeks in from the next flat.", ""),
         (f"{SC} holding an empty toaster, looking sheepish, crumbs on his shoulders." + NOBEAM, "S")]
S[11] = [(f"{SC} pressing his hands against a shop window, gazing longingly at a huge shiny sci-fi laser cannon on display with a price tag." + NOBEAM, "S"),
         ("Close-up of the huge shiny sci-fi laser cannon on a velvet display stand with a price tag; still life, no people.", "")]
S[12] = [("The sci-fi laser cannon resting calmly on a wooden shelf, a small switch on it labelled 'SAFETY'. Note with arrow: 'you can put it down'. Still life.", ""),
         (f"A bathroom: {SCC('nothing visible below the shoulders behind a shower curtain, a pink shower cap on his head')}, holding a rubber duck, glum." + NOBEAM, "S")]
S[13] = [("An old computer monitor showing an error window that reads 'KNOWN ISSUE: CANNOT TURN OFF' and below 'STATUS: WON'T FIX'; still life.", ""),
         (f"{SC} reading the error window on an old computer monitor, slumping in his chair." + NOBEAM, "S")]
S[14] = [("A small propeller plane on fire in the sky; a little boy of about ten with messy brown hair, wearing a green jacket, blue shorts and red sneakers falls from it under a parachute that is also on fire.", ""),
         ("A little boy of about ten with messy brown hair, wearing a green jacket, blue shorts and red sneakers, in a tiny parachute harness, landed head-first upside down in a bush, legs in blue shorts and red sneakers sticking out, cartoon stars around.", "")]
S[15] = [("A generic video player frame (no logos) titled 'FAIL COMPILATION #47', showing a little boy's legs in blue shorts and red sneakers sticking out of a bush, a big play button.", ""),
         ("Two cartoon doctors looking at a brain X-ray on a light box; one small area of the brain circled in red with a note 'this part. gone.'", "")]
S[16] = [("A big light switch on a wall, taped in the ON position with lots of grey duct tape. Note with arrow: 'forever'. Still life.", "")]
S[17] = [(f"A rainy evening: {SC} stands at a window, one hand on the glass, staring out sadly like a sad movie hero." + NOBEAM, "S"),
         (f"The same room: a big round hole in the wall where the window used to be, a torn curtain fluttering, rain coming in; {SC} still stands there sadly.", "S")]
S[18] = [(f"{SC} rolling his head back in annoyance at a bad joke, visor tilted up to the ceiling; the ceiling above him has a round hole, plaster falling on him." + BEAM, "S")]
S[19] = [(f"A bar: {SC} leans on the counter and winks at a woman holding a cocktail; she is fine, but the brick wall behind her has half collapsed." + NOBEAM, "S"),
         ("Close-up of the woman at the bar with her cocktail, eyebrows raised, bricks falling behind her.", "")]
S[20] = [(f"A suburban house with the whole top floor missing, smoke-free; {SC} stands in front holding a tissue to his nose; a building inspector sternly reads a ticket on his clipboard." + NOBEAM, "S")]
S[21] = [(f"An optometrist's office: the eye doctor points with a pointer at a big round hole in the wall where the eye chart used to be; {SC} sits in the patient chair. "
          "Note: 'read the bottom line'." + NOBEAM, "S"),
         ("Close-up of the eye doctor holding the pointer, hair standing on end, glasses askew, through the hole in the wall the street is visible.", "")]
S[22] = [("REUSE:refs/hero_A_bed.png", ""),
         (f"A small wedding: {SCC('a black tuxedo')}, next to a bride in a white veil; the priest is sweating nervously and holding his book like a shield. His visor is a solid red band with a faint soft glow; absolutely no red line, streak, ray or beam leaves the visor, and nothing red is in the air between him and the bride.", "S")]
S[23] = [(POV + "a city street with houses and people.", ""),
         (f"{SC} crouching and peering through the mail slot of a front door, with exactly the same narrow view." + NOBEAM, "S")]
S[24] = [(POV + "a beautiful sunset over the sea, only a thin stripe of it visible.", ""),
         (POV + "a football match, only a thin stripe of the pitch and one player's legs visible.", ""),
         (POV + "a smiling girl's face, only a thin stripe across her nose and cheeks visible.", "")]
S[25] = [(f"A colourful house party with balloons; only three dancers, small and far behind him in the background, clearly separate from each other; in the foreground {SC} stands still, staring only at a sheet of paper labelled 'PLAN' held in front of his visor." + NOBEAM, "S")]
S[26] = [(f"A simple classroom with only four other students at desks, each clearly separate, all turning around in horror as {TE} raises one hand eagerly; the teacher stands at the blackboard looking surprised, with exactly two arms: one hand holds a piece of chalk, the other hangs at her side.", "T"),
         (f"Close-up of {TE} smiling proudly with his hand up. Note with arrow: 'you forgot the homework'.", "T")]
S[27] = [(f"{SCC('striped pyjamas')}, carefully ironing his navy-blue superhero suit on an ironing board." + NOBEAM, "S"),
         ("A laminated schedule stuck on a fridge with magnets: 'SAVE WORLD 9:00-9:30', 'LUNCH 12:00', 'BED 21:00'. Still life.", "")]
S[28] = [(f"{SC} sitting at a desk behind an open laptop, smiling proudly; we see the laptop screen facing us, and the screen shows 'INBOX: 0'; far away in the background, through a big window, {TEAM} stand small on a green lawn playing frisbee and laughing." + NOBEAM, "S")]
S[29] = [(f"A meeting room: {SC} with a marker at a whiteboard titled 'MEETING ABOUT THE MEETING'; {TEAM} sit at a bare table with only notepads on it (no cups, no mugs), yawning and slumped, clearly separate from each other." + NOBEAM, "S"),
         ("Close-up of one bored hero in a plain grey bodysuit asleep on the meeting table with drool.", "")]
S[30] = [(f"{SCC('a neat blue shirt and chinos')}, at a front door holding a bouquet of flowers, nervously adjusting his visor." + NOBEAM, "S")]
S[31] = [(f"A candlelit restaurant table: {JE} leans in smiling romantically; across from her {SCC('a neat blue shirt')} leans in too." + NOBEAM, "S J"),
         ("The same restaurant: a big round hole in the back wall behind an empty chair, a waiter frozen holding a tray; the woman is safe, ducking under the table.", "J")]
S[32] = [(f"Yellow police tape reading 'CRIME SCENE' around the restaurant table; {SCC('a neat blue shirt')} sits alone, sheepish, holding a menu." + NOBEAM, "S")]
S[33] = [(f"{JE} smiling, with soft glowing light rings around her head, as if reading minds.", "J")]
S[34] = [(f"{SCC('a neat blue shirt')}, red-faced and sweating next to {JE}; a big thought bubble above his head clearly reads 'she's so pretty', and she reads it, amused." + NOBEAM, "S J")]
S[35] = [(POV + "a red-haired young woman smiling; her eyes are just red like everything else. Note: '??'", "J")]
S[36] = [(f"A door kicked wide open; {LO} stands in the doorway with a cigar, everyone inside turns to look.", "L"),
         (f"Close-up of {LO} smirking with the cigar.", "L")]
S[37] = [(f"{LO} holding a beer can, with handwritten notes with arrows: '5 ft 3' at his height, 'smell' with stink lines, 'claws' at his fist (three metal claws out).", "L")]
S[38] = [(f"{SC} standing alone at a whiteboard in an empty meeting room full of empty chairs, holding a marker." + NOBEAM, "S")]
S[39] = [(f"{SCC('a neat blue shirt')}, holding a big bouquet of flowers, hopeful." + NOBEAM, "S"),
         (f"{LO} riding a motorcycle and grinning; a small sign hanging on the motorcycle reads 'SCOTT'S'.", "L")]
S[40] = [(f"{JE} looking dreamily to the side at someone off-picture, hearts floating around her.", "J"),
         (f"{SCC('a neat blue shirt')} standing behind, holding a bouquet that is wilting in his hand." + NOBEAM, "S")]
S[41] = [(f"{LO} sitting at a café table drinking coffee and reading a newspaper; a small red aiming dot sits on his forehead.", "L")]
S[42] = [(f"{LO} reading a newspaper, completely unbothered; a round hole through the newspaper and his tank top is closing up by itself with little healing sparkles.", "L")]
S[43] = [("A plaster wall with two big tally marks scratched into it labelled '1' and '2'. Note with arrow: 'progress?'. Still life.", "")]
S[44] = [(f"A rainy cemetery: {SC} under a black umbrella at a gravestone, head bowed." + NOBEAM, "S"),
         (f"A bar: {SCC('a neat blue shirt')} meets a red-haired young woman who looks exactly like {JE}; he looks hopeful." + NOBEAM, "S J")]
S[45] = [("Two identical photos of a red-haired young woman pinned side by side, labelled 'spot the difference'. Still life.", "J"),
         ("A shadowy villain in a lab coat, face hidden in shadow, giggling behind a glowing test tube.", "")]
S[46] = [("A swirling blue time portal; a baby cradle with a blanket floats gently into it.", "")]
S[47] = [(f"An empty football stadium; {SCC('a hoodie')} sits alone in the bleachers holding a tiny foam finger; the scoreboard reads 'YEAR 3990'." + NOBEAM, "S")]
S[48] = [(f"{SCC('a coat')}, tiptoeing out of a house at night with a suitcase. Note with arrow: 'not great, Scott'." + NOBEAM, "S")]
S[49] = [(f"{SCC('a cardigan')}, sitting on a sofa with a dreamy smile; a thought bubble shows a blonde woman in an elegant white outfit." + NOBEAM, "S")]
S[50] = [("A laminated schedule on a fridge reading 'AFFAIR: TUE 3:00-3:15' with a small heart. Still life.", "")]
S[51] = [(f"{JE} standing right behind {SCC('a cardigan')} with arms crossed and a stern face; a light bulb above them reads 'BUSTED'." + NOBEAM, "S J")]
S[52] = [(f"A movie poster of {LO} flexing his abs, with ten gold stars around him; no title text.", "L")]
S[53] = [("A dark cinema hall seen from the back rows: rows of seats with the dark silhouettes of a few viewers' heads seen from behind, no hands or arms visible; on the screen, an empty lake; a small timer in the corner of the screen reads '20:00'.", "")]
S[54] = [(f"A film set: {SC} in the background crowd of extras, wearing a badge 'EXTRA', eating a sandwich." + NOBEAM, "S")]
S[55] = [("The tiny 'DEMO' box next to the big sci-fi laser cannon, which has a red ribbon bow and a tag 'UPGRADE'. Still life.", "")]
S[56] = [(f"A comic page with four panels: a red mail-slot view; a toast-shaped hole in a wall; {SC} winking at a bar; a house with the top floor missing." + NOBEAM, "S")]
S[57] = [(f"{LO} riding away on a motorcycle seen from behind, a sign 'SCOTT'S' hanging on the back, dust cloud.", "L")]
S[58] = [("A clothes rack of T-shirts printed with the words 'CYCLOPS WAS RIGHT'. Still life.", "")]
S[59] = [(POV + "a clothes rack of T-shirts, all the same red colour.", "")]
S[60] = [("REUSE:refs/hero_W_airport.png", "")]
# ---- extra frames for pace (~2.2 s per frame). (line, position, prompt, refs)
EXTRA = [
 (1, 0, f"Dramatic close-up of {SC}'s face, visor glowing menacingly. Note with arrow: 'most dangerous eyes on Earth'." + NOBEAM, "S"),
 (2, 1, f"{SC} pointing forward, leading {TEAM} who march behind him. Note with arrow: 'leader'." + NOBEAM, "S"),
 (3, 0, f"{SC} wearing a white 'HELLO my name is' sticker on his chest, sighing, shoulders slumped." + NOBEAM, "S"),
 (4, 0, f"{SC} doing a facepalm with one gloved hand, embarrassed." + NOBEAM, "S"),
 (6, 1, f"{SIL} flying across a blue sky, cape flowing.", ""),
 (6, 2, f"{SIL} blowing a frosty breath that freezes a pond solid.", ""),
 (8, 0, f"A small crowd of ordinary people pointing and shouting; a speech bubble reads 'LASER!'; {SC} stands at the side shaking his head. Note: 'nope'." + NOBEAM, "S"),
 (12, 1, "The sci-fi laser cannon standing in an umbrella stand by a front door, between two umbrellas. Note with arrow: 'leave it at the door'. Still life.", ""),
 (14, 1, "A little boy of about ten with messy brown hair, wearing a green jacket, blue shorts and red sneakers, falling through the sky, screaming, holding the strings of a burning parachute.", ""),
 (16, 0, "A cartoon diagram of a brain with one big round dial knob on it. Above the knob, the word BEAMS in large clean block capitals. The knob has two positions: ON (left) and OFF (right), each written once in large clean block capitals; the OFF side of the knob is snapped off with a jagged crack across it. No other text or letters anywhere.", ""),
 (18, 0, "A comedian on a small club stage at a microphone telling a joke; a sign behind him reads 'OPEN MIC'.", ""),
 (20, 0, "A suburban house seen from the side; its whole roof flying off into the sky, shingles scattering, cartoon motion lines.", ""),
 (21, 0, f"An optometrist's office: {SC} sits in the patient chair facing a classic eye chart on the wall; the eye doctor holds a pointer." + NOBEAM, "S"),
 (22, 0, f"A bathroom: {SCC('a bathrobe')}, brushing his teeth at the mirror, still wearing the visor." + NOBEAM, "S"),
 (25, 1, POV + "a single sheet of paper reading 'PLAN', nothing else visible.", ""),
 (25, 2, f"{SC} walking down a narrow corridor with tall walls on both sides. Note with arrow: 'narrow-minded'." + NOBEAM, "S"),
 (28, 0, f"A huge muscular hero in a plain grey bodysuit lifting a car over his head, people cheering; a sign held by a fan reads 'LEADER?'.", ""),
 (31, 1, f"Close-up of {SCC('a neat blue shirt')} leaning in across the candlelit table, visor glowing brighter and brighter. Note with arrow: 'uh oh'." + NOBEAM, "S"),
 (32, 1, "A folded newspaper on a table with the headline 'DATE NIGHT ENDS IN DEMOLITION' and a photo of a restaurant with a hole in it. Still life.", ""),
 (33, 1, f"{JE} at a chalkboard full of difficult equations, solving them easily with chalk, smiling.", "J"),
 (34, 0, f"{SCC('a neat blue shirt')} opening his mouth to speak, nothing comes out, sweating heavily, a single tiny '...' speech bubble." + NOBEAM, "S"),
 (35, 0, f"{SCC('a cardigan')} and {JE} sitting on a sofa together watching TV; a wall calendar with many pages flying off." + NOBEAM, "S J"),
 (37, 0, f"{LO} standing against a wall height chart that shows he is exactly 5 ft 3, arms crossed, unimpressed.", "L"),
 (37, 1, f"{LO} with a campfire smoke cloud and beer foam stink lines around him; a fly passes out nearby.", "L"),
 (38, 0, f"{LO} slouching lazily on a sofa, with a speech bubble that reads 'HEY, SLIM'.", "L"),
 (38, 1, f"{LO} asleep in a hammock with his boots on; a wall clock nearby with a note 'meeting time'.", "L"),
 (40, 1, f"Close-up of {LO}'s face, eyes clearly visible, winking at the viewer with a smug grin.", "L"),
 (41, 0, f"Close-up of {SC} glaring hard, visor glowing bright. Note with arrow: 'deadliest stare on the planet'." + NOBEAM, "S"),
 (42, 1, f"{SC} slumped in a chair, steam coming out of his ears, arms crossed, furious." + NOBEAM, "S"),
 (43, 0, "A cinema popcorn bucket next to a film reel with a small red heart on it. Still life.", ""),
 (43, 1, f"{SC} drawn as a pale see-through ghost, floating, arms crossed, sulking." + NOBEAM, "S"),
 (44, 1, f"{SCC('a grey hoodie')}, slumped on a sofa eating ice cream straight from the tub, tissues everywhere." + NOBEAM, "S"),
 (45, 2, "An open comic book whose panels show clean simple drawings of a boy walking a dog, with a big red rubber stamp across the page that reads 'REAL'. Still life.", ""),
 (46, 0, f"{SCC('a cardigan')}, proudly holding a baby wrapped in a blue blanket." + NOBEAM, "S"),
 (46, 1, "A baby in a blue blanket with one tiny shiny metal robot hand; a cartoon doctor next to the cradle shrugs.", ""),
 (47, 0, "A sunny kids' soccer game seen from the side of the field: four ordinary dads standing in a row at the sideline, clearly separate, cheering, two of them holding a phone up with one hand; small kids play on the field in the distance.", ""),
 (48, 0, f"{JE} stepping out of a glowing golden light, alive and waving cheerfully.", "J"),
 (49, 0, "A framed wedding photo on a mantelpiece: a man in a tuxedo with a narrow red visor and a bride with long red hair. Still life.", "S J"),
 (50, 0, f"{SCC('a cardigan')}, sitting very straight on a sofa with both hands resting flat side by side on his knees (fingers not interlaced), a calm thought bubble with two people politely shaking hands." + NOBEAM, "S"),
 (51, 0, "A giant translucent human head drawn like a glass dome; inside it, a bank vault and a security guard with a flashlight looking straight out.", ""),
 (52, 1, f"{LO} in a gym flexing, showing off a big muscular stomach, a spotlight on him.", "L"),
 (53, 0, f"{SC} walking out of the picture to the right edge; only half of him is still visible. Note with arrow: 'bye?'." + NOBEAM, "S"),
 (54, 1, "An empty folding director's chair with a sign taped to it reading 'DEATH SCENE: CANCELLED'. Still life.", ""),
 (55, 0, f"{SC} holding the tiny 'DEMO' box with a sad face." + NOBEAM, "S"),
 (58, 0, "A laptop screen showing a generic social media post that says 'HE WAS RIGHT' with thousands of hearts floating up. No logos.", ""),
 (60, 0, "A generic comment section on a phone screen, many comments with question marks and a big handwritten note 'WHO NEXT?'. No people. No logos.", ""),
]
S[8] = S[8][::-1]  # thermometer ('not hot') before the punch
for ln, pos, p, r in sorted(EXTRA, key=lambda e: (e[0], e[1])):
    S[ln].insert(pos, (p, r))
# line 56: fast recap montage made of frames already generated (no new images)
S[56] = [("REUSE_SHOT:23:0", ""), ("REUSE_SHOT:1:2", ""), ("REUSE_SHOT:19:0", ""), ("REUSE_SHOT:20:1", "")]
SHOTS = [(ln, k, p, r) for ln in sorted(S) for k, (p, r) in enumerate(S[ln])]
if __name__ == "__main__":
    print(len(SHOTS), "frames,", sum(1 for s in SHOTS if not s[2].startswith("REUSE")), "to generate")
SKIP = {69, 93, 122}  # frames dropped after review (filter refusals / off-model)
