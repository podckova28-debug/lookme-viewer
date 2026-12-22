# Vertical frames for the whisky reel "Whiskey on prescription" (style of the hamburger reels)
S = ("Vertical 9:16 illustration. White background; detailed ink-line illustration, fine cross-hatching, soft muted "
     "watercolour, warm amber, oak-brown and brick-red accents, playful humorous caricature tone; cut out on white. "
     "The top third of the image is empty white space. In the lower two thirds: ")
END = " No stick figures; people drawn as detailed humorous caricatures. No brand logos, no flags, no other text."
DOC = ("a plump 1920s American doctor with round wire spectacles, a bushy grey moustache, a bald head with grey sides, "
       "a white doctor's coat over a brown waistcoat and a stethoscope around his neck")
F = {
 1: "a 1920s city saloon with its double doors chained shut with a big padlock and a hand-painted 'CLOSED' sign nailed across, empty street. Handwritten black marker note + arrow: '1920'. Objects only, no people.",
 2: "a wooden crate holding a beer mug, a wine bottle and a whiskey bottle with blank labels, a big red ink stamp 'BANNED' across the crate. Objects only, no people.",
 3: "the same wooden crate stamped 'BANNED', and one single whiskey bottle with a blank label peeking out cheekily from behind it, with tiny cartoon eyes and a sly grin. Handwritten black marker note + arrow: 'almost...'. Objects only, no people.",
 4: "an open black leather 1920s doctor's bag on a desk, with a stethoscope, a small glass medicine bottle and a pint bottle of amber whiskey with a blank label inside it. Handwritten black marker note + arrow: 'the loophole'. Objects only, no people.",
 5: DOC + ", sitting at a wooden desk and writing on a small prescription pad with a fountain pen, a raised eyebrow and a knowing little smile, a pint bottle of amber whiskey with a blank label on the desk.",
 6: "a close-up of an official 1920s prescription form on a desk: printed header 'PRESCRIPTION', an engraved border and a round official seal, a few lines of illegible doctor's handwriting, a fountain pen beside it. Handwritten black marker note + arrow: 'official!'. Objects only, no people.",
 7: "a pint bottle of amber whiskey with a pharmacy label that says only 'MEDICINAL', next to an old paper wall calendar with ten days crossed out one by one. Handwritten black marker note + arrow: '1 pint / 10 days'. Objects only, no people.",
 8: "a queue of four 1920s caricature people in hats and coats outside a door with a sign 'DOCTOR', each dramatically pretending to be ill: one coughing into a fist, one with a hand on the forehead, one with a scarf wrapped up to the nose, one leaning on a cane theatrically. Handwritten black marker note + arrow: 'suddenly sick'.",
 9: DOC + ", smiling happily behind his desk and stacking a small tower of coins, a pile of torn-off prescription slips beside him.",
 10: "a 1920s pharmacy counter with shelves of medicine bottles with blank labels, a cheerful pharmacist with slicked hair, a bow tie and a white jacket handing a paper-wrapped pint bottle across the counter to a customer in a bowler hat who is holding a prescription slip.",
 11: "a row of identical small 1920s drugstore shop fronts with striped awnings stretching far into the distance, getting smaller and smaller, with blank signs. Handwritten black marker note + arrow: 'from 20 to 100s'. Objects only, no people.",
 12: "a giant chocolate malted milkshake in a tall fluted glass with whipped cream and a red-and-white straw on a drugstore marble counter, with tiny cartoon eyes giving a big innocent wink. Handwritten black marker note + arrow: 'officially...'. Objects only, no people.",
 13: "a row of six small brick distilleries with smoke coming from their chimneys, standing among many boarded-up distilleries with planks across their doors. Handwritten black marker note + arrow: 'only 6'. Objects only, no people, no signs.",
 14: "the padlock and chain falling off the saloon doors and the doors swinging open, the 'CLOSED' sign flying off, confetti and streamers in the air. Handwritten black marker note + arrow: '1933'. Objects only, no people.",
 15: "the same four 1920s caricature people from the doctor's queue now suddenly cured: one throwing his cane in the air, one pulling off his scarf, one jumping for joy, one tipping his hat, all grinning. Handwritten black marker note + arrow: 'a miracle!'.",
 16: DOC + ", leaning forward and pointing straight at the viewer with his fountain pen, holding his prescription pad, an amused curious look over his spectacles. Handwritten black marker note + arrow: 'your turn?'.",
}
def prompt(i): return S + F[i] + END
