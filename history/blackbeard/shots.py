# Blackbeard storyboard (old Legends Retold format, like Genghis Khan): (part, line, frac, description).
# A frame starts at `frac` of its narration line. Recurring people are named "(as in the sheet)" -> their reference image.
# Rules: no gore, no blood, no bodies, no severed head shown (the head on the bowsprit is told in words, shown as the flag/ship from afar),
# no enslaved people shown suffering (La Concorde is shown as a ship), period-accurate 1700-1718 Caribbean and Carolinas.
import re
BB = "Blackbeard (as in the sheet)"
YT = "young Edward Teach (as in the sheet)"
SB = "Stede Bonnet (as in the sheet)"
RM = "Robert Maynard (as in the sheet)"
S = [
 # c00 cold open
 ("c00",0,0,"Charles Town in 1718 seen from the sea: a small walled town with wooden wharves, one church spire, calm water, morning"),
 ("c00",1,0,"four pirate ships with black flags anchored in a line across the mouth of a harbour, blocking it, merchant ships stopped"),
 ("c00",2,0,"a small merchant sloop surrounded by pirate rowing boats, its crew raising their hands on deck"),
 ("c00",3,0,"wealthy colonial gentlemen in powdered wigs and fine coats standing nervously on a pirate ship's deck, guarded by rough pirates with no long black beards"),
 ("c00",3,.6,f"{BB} looking down at the frightened gentlemen from the quarterdeck, arms crossed"),
 ("c00",4,0,"a folded letter with a black wax seal being handed from a pirate rowing boat to a colonial official on a wharf"),
 ("c00",5,0,"a crowd of panicked townspeople in colonial clothes running along a cobbled street, shutters closing"),
 ("c00",6,0,"Governor Robert Johnson, a man of about 40 in a brown wig and grey coat, at a desk unfolding a letter, surprised, candlelight"),
 ("c00",7,0,"close-up of a wooden medicine chest with brass corners, glass bottles and small packets inside, on a table"),
 ("c00",8,0,f"{BB} standing on the deck in thick smoke, lit fuses smouldering under his hat, staring at the viewer"),
 ("c00",9,0,"a stack of old court records and logbooks with a quill and an empty page, candlelight"),
 ("c00",10,0,f"heroic portrait of {BB} on the deck of his ship, plain black flag behind him, stormy pale sky"),
 # c01 the name
 ("c01",0,0,"an old parchment map of the Atlantic with England and Jamaica marked by two red pins and a question mark between them"),
 ("c01",1,0,"the busy port of Bristol in England around 1680: tall ships, warehouses, a stone bridge"),
 ("c01",1,.55,"a sunny harbour in Jamaica around 1680 with palm trees, sugar warehouses and sailing ships"),
 ("c01",2,0,"an old parish register book open on a table with faded handwriting and blank spaces"),
 ("c01",3,0,"two old documents side by side with the names 'TEACH' and 'THATCH' written in brown ink"),
 ("c01",4,0,"an old document with the name 'EDWARD' written in brown ink and a quill beside it"),
 ("c01",5,0,"a teenage boy in sailor clothes reading a letter by a lantern on a ship's deck while older sailors play dice"),
 ("c01",6,0,"a poor muddy street in a 17th-century port town with shabby houses, no people"),
 ("c01",7,0,"a respectable merchant family's house interior around 1690: a table with books, a globe, a writing desk"),
 ("c01",8,0,"a Royal Navy warship of 1702 under full sail with the English flag, cannon ports open"),
 # c02 the letter
 ("c02",0,0,"an old map of Europe with England, France and Spain, crossed swords drawn over it, '1702'"),
 ("c02",1,0,"a small Royal Navy fleet of only a few warships on a wide empty ocean"),
 ("c02",2,0,"an official parchment document with a royal seal and red ribbon, titled 'LETTER OF MARQUE'"),
 ("c02",3,0,"a privateer ship firing a warning shot at a Spanish merchant ship, white smoke, no damage shown"),
 ("c02",4,0,"sailors carrying crates and barrels from a captured ship onto their own, a man with a ledger counting"),
 ("c02",4,.6,"a Caribbean sea full of sailing ships, privateers and merchants, seen from above, turquoise water"),
 ("c02",5,0,"a town crier reading a proclamation in a colonial square, the word 'PEACE 1713' on a poster"),
 ("c02",6,0,"a letter of marque torn in half lying on a tavern floor"),
 ("c02",6,.55,"unemployed sailors sitting idle on a dock with their sea bags, empty ships behind them"),
 ("c02",7,0,f"{YT} and other sailors looking at a passing rich merchant ship from a small sloop"),
 ("c02",8,0,"a black pirate flag being raised on the mast of a small sloop"),
 # c03 nassau
 ("c03",0,0,"a ruined town of Nassau on New Providence island in the Bahamas: broken fort walls, tents and shacks on the beach, ships in the harbour"),
 ("c03",1,0,"an empty governor's chair in a ruined colonial house with a cracked portrait of the king on the wall"),
 ("c03",2,0,"a crowded beach camp of pirates with tents, campfires and barrels, many ships anchored offshore, sunset"),
 ("c03",3,0,"Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat) at a table with a map"),
 ("c03",4,0,f"{YT} climbing aboard a pirate sloop from a rowing boat, tall and strong, Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat) watching"),
 ("c03",5,0,f"close-up of {YT}, confident, wind in his hair, the sea behind him"),
 ("c03",6,0,f"Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat) pointing at a small sloop and handing {YT} a captain's hat"),
 ("c03",7,0,"Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat) raising his hand to stop his men as an English merchant ship with the English flag passes"),
 ("c03",8,0,"a crew of angry pirates on deck shouting and pointing at the passing English ship"),
 ("c03",9,0,"pirates on a deck raising their hands in a vote while Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat) stands apart, alone"),
 ("c03",10,0,f"{YT} at the helm of a sloop sailing out of Nassau harbour at dawn with a cheering crew"),
 # c04 the gentleman
 ("c04",0,0,"a pirate sloop meeting a strange, elegant sloop on a calm sea, the crews looking at each other"),
 ("c04",1,0,"a wealthy sugar plantation house in Barbados seen from a distance, palm trees, green cane fields, no people in the fields"),
 ("c04",1,.55,f"{SB} at a desk in his plantation house with account books and a portrait of his wife on the wall"),
 ("c04",2,0,f"{SB} paying a shipbuilder a bag of coins at a Barbados dock, a new sloop with the name 'REVENGE' on its stern"),
 ("c04",3,0,f"{SB} looking out of a window at the sea, thoughtful, his wife's portrait behind him"),
 ("c04",4,0,"a small sloop with torn sails and broken rigging escaping from a big Spanish warship in the distance, smoke, no bodies"),
 ("c04",4,.6,f"{SB} with a bandaged arm sitting on a barrel, sulking, while his sailors wave with relief at an approaching pirate sloop"),
 ("c04",5,0,f"{YT} stepping onto {SB}'s ship, Bonnet bowing politely, no other long black beards"),
 ("c04",6,0,f"{SB} walking on deck in an emerald green silk dressing gown with a book, slippers on his feet, while pirates work around him"),
 ("c04",7,0,f"{YT} at a table on deck with a map of the Caribbean, two sloops anchored behind him"),
 # c05 the fuses
 ("c05",0,0,"a pirate sloop chasing a big three-masted French merchant ship near a green volcanic island, Martinique, 1717"),
 ("c05",1,0,"a large French three-masted ship named La Concorde at sea, seen from a distance, no people visible on deck"),
 ("c05",2,0,"two ships anchored off a small green island, small boats rowing toward the beach, seen from far away"),
 ("c05",3,0,"pirates hoisting heavy cannons onto the deck of a big ship with ropes and pulleys, rows of gun ports"),
 ("c05",3,.55,"the big warship Queen Anne's Revenge under full sail with forty cannons and a plain black flag, sunset"),
 ("c05",4,0,f"{YT} standing alone at the bow of his big ship, looking at the horizon"),
 ("c05",5,0,"merchant sailors whispering to each other on a dock, pointing at a big dark ship on the horizon"),
 ("c05",6,0,f"close-up of {BB}'s long black beard reaching his chest, braided with small red ribbons"),
 ("c05",7,0,"a colonial newspaper and letters on a table with the word 'BLACKBEARD' written large on one of them"),
 ("c05",8,0,f"{BB} lighting slow-burning fuses tucked under his black tricorn hat, grey smoke curling around his face"),
 ("c05",9,0,f"{BB} standing in his long crimson coat with a sling across his chest holding six pistols"),
 ("c05",10,0,f"the frightened crew of a merchant ship looking at a pirate ship coming out of a cloud of smoke, {BB} as a distant silhouette at its bow"),
 ("c05",11,0,f"{BB} smiling slightly in the smoke, calm"),
 ("c05",12,0,"a merchant captain lowering his flag while pirates climb aboard peacefully, nobody fighting"),
 ("c05",13,0,"a merchant ship's gunners beside their cannon, trembling, as a huge pirate ship looms close in the smoke"),
 ("c05",14,0,"several merchant ships with their flags lowered, sails slack, pirates rowing toward them"),
 ("c05",15,0,f"{BB} unrolling a map of the American coast on a table on his ship, his finger on the Carolinas"),
 # c06 the medicine chest
 ("c06",0,0,"a fleet of four pirate ships approaching Charleston harbour, the town in the distance"),
 ("c06",1,0,"a merchant ship being stopped by a pirate sloop at the mouth of the harbour, pirates rowing toward it"),
 ("c06",2,0,"Samuel Wragg, a dignified gentleman of 50 in a grey wig and dark blue coat, holding the hand of his small son on a ship's deck, both afraid"),
 ("c06",3,0,"three pirates rowing a small boat toward the Charleston wharves with a white flag"),
 ("c06",4,0,"a wooden medicine chest with brass corners opened on a table, glass bottles and small packets"),
 ("c06",5,0,"three historians in a modern library arguing over old books, a question mark above them"),
 ("c06",6,0,"sick pirates lying in hammocks below deck in a dim ship's hold, a doctor with a small bottle labelled 'MERCURY'"),
 ("c06",7,0,"Governor Robert Johnson, a man of about 40 in a brown wig and grey coat, sitting at his desk, head in his hands"),
 ("c06",8,0,"colonial men carrying a medicine chest along a wharf toward a pirate rowing boat"),
 ("c06",9,0,"wealthy gentlemen in shirts and stockings, without coats and wigs, being rowed back to the town, relieved"),
 ("c06",10,0,f"{BB} watching Charleston from his deck, not a single cannon fired, the town untouched"),
 ("c06",11,0,"pirates on deck looking at each other with suspicion, their captain's cabin door closed"),
 # c07 the sandbar
 ("c07",0,0,"a narrow inlet with sandbars and low dunes in North Carolina, ships entering"),
 ("c07",1,0,"the big ship Queen Anne's Revenge stuck on a sandbar, tilted, waves around her hull"),
 ("c07",2,0,"a second, smaller sloop stuck on the sand beside the big ship"),
 ("c07",3,0,f"{BB} standing on the beach looking at his stuck ship, calm, not surprised"),
 ("c07",4,0,"a pile of coins and goods divided into hundreds of tiny shares on a long table"),
 ("c07",5,0,"pirates loading chests and barrels from the stuck ship into a small sloop at night by lantern light"),
 ("c07",6,0,f"{SB} being rowed away toward the coast in a small boat, waving goodbye"),
 ("c07",7,0,f"{SB} standing on the beach staring at an empty sea where the sloop used to be"),
 ("c07",8,0,"an empty ship's hold, a single coin on the floor"),
 ("c07",9,0,"a group of stranded pirates on a tiny bare sandbank in the sea, waving their arms at a ship sailing away"),
 ("c07",10,0,"a small sloop sailing north along the coast of North Carolina, the sun rising"),
 ("c07",11,0,f"{BB} in a clean coat, no sling, no pistols, looking at a small colonial town"),
 # c08 the pardon
 ("c08",0,0,"a royal proclamation poster nailed to a tavern wall with the words 'ROYAL PARDON' and the royal arms"),
 ("c08",1,0,f"{BB} bowing before Governor Charles Eden, a calm middle-aged man in a wig, in a plain wooden room of a colonial house in Bath, North Carolina"),
 ("c08",2,0,"a small wooden colonial house with a porch on a quiet river in Bath, North Carolina"),
 ("c08",3,0,f"a small colonial wedding: {BB} in a clean coat, no sling, no pistols, beside a young woman in a plain dress, a preacher, a few guests"),
 ("c08",4,0,"thirteen empty picture frames on a wall with question marks inside"),
 ("c08",5,0,f"{BB} sitting on his porch looking at the river, restless, a pistol on the table"),
 ("c08",6,0,"a small pirate sloop beside a French merchant ship near the island of Bermuda, crates being moved"),
 ("c08",6,.55,f"{BB} on a wharf in Bath pointing at an empty French ship, spreading his hands innocently, a colonial official listening"),
 ("c08",7,0,"an old map of Virginia and North Carolina with a red line at the border and an angry red cross mark"),
 # c09 the sloop
 ("c09",0,0,"Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) at a desk with a map of the coast"),
 ("c09",1,0,"Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) tearing up a letter"),
 ("c09",2,0,"Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) counting gold coins into a bag on his desk, a sketch of two sloops beside it"),
 ("c09",3,0,f"{RM} on the deck of a small sloop with Royal Navy sailors, saluting"),
 ("c09",4,0,"two small sloops entering a narrow misty inlet at dawn, Ocracoke, November 1718"),
 ("c09",5,0,f"{BB} on the deck of his small sloop with a few pirates, waking up, looking at two sails in the mist"),
 ("c09",6,0,"a broadside of cannon smoke from a pirate sloop toward two navy sloops, their sails torn, sailors ducking, no blood"),
 ("c09",7,0,f"{RM} pointing down a hatch, sailors hurrying below deck"),
 ("c09",8,0,f"{BB} and his pirates jumping onto an apparently empty navy sloop deck covered in smoke"),
 ("c09",9,0,"Royal Navy sailors bursting up out of a hatch onto the deck with swords, surprise"),
 ("c09",10,0,f"{BB} and {RM} facing each other on a smoky deck, each with a cutlass in one hand and a smoking pistol in the other"),
 ("c09",11,0,f"{BB}'s black tricorn hat and cutlass lying on the smoky deck, no person"),
 ("c09",12,0,"a navy sloop sailing away into the mist, seen from far behind, nothing hanging from it"),
 ("c09",13,0,"dark waves closing over a splash in the grey sea"),
 ("c09",14,0,"the empty grey sea around a sloop at dusk, ripples circling it three times"),
 ("c09",15,0,f"close-up of {BB} looking older and tired, seen in profile"),
 ("c09",16,0,"an old calendar from spring 1717 to November 1718 with a black line across it"),
 ("c09",17,0,"a stack of old court records with a magnifying glass, the page empty"),
 ("c09",18,0,"a smoky deck after a battle, broken muskets and swords, a torn black flag, no people"),
 ("c09",19,0,"men in 1800s clothes digging holes on a sandy beach with shovels, empty holes everywhere"),
 ("c09",20,0,"divers in modern diving gear examining a pile of old cannons on the sandy sea floor, 1996"),
 ("c09",21,0,"close-up of a green bronze ship's bell held by a diver underwater"),
 ("c09",22,0,f"{BB}'s black tricorn hat with fuses, a sling of pistols and a crimson coat hanging on a costume stand"),
 ("c09",23,0,f"{BB} standing on the deck in smoke, watching a merchant ship lower its flag"),
 ("c09",24,0,f"{BB} as a silhouette in the smoke at the bow of his ship, a black flag above him, sunset"),
]

# G3 review fixes: frame number -> corrected description (the original stays in S above for history)
HG = "Benjamin Hornigold (stocky pirate captain of about 40, short grey hair, grey stubble, faded brown coat, no black beard, no hat)"
FIXES = {
 44: f"{YT} at the helm of a sloop sailing out of Nassau harbour at dawn with a cheering crew, a plain black flag on the mast, the ruined fort with no flag",
 45: "a rough pirate sloop meeting an elegant freshly painted sloop on a calm sea, no flags on either ship, both crews in plain shirts and sailor clothes looking at each other",
 48: f"{SB} paying a shipbuilder in a plain shirt and knitted cap a bag of coins at a Barbados dock, a new single-masted sloop with the name 'REVENGE' painted on its stern, no flags",
 50: "a small single-masted sloop with torn sails escaping from a big dark Spanish warship in the distance, cannon smoke, no flags anywhere, no bodies",
 51: f"{SB} with a bandaged arm sitting on a barrel on the deck of his sloop, sulking, while three of his sailors wave with relief at an approaching pirate sloop",
 53: f"{SB} strolling on the deck of a ship in a loose emerald green silk dressing gown and soft slippers, reading a book, pirates working around him",
 55: "a pirate sloop chasing a big three-masted merchant ship near a green volcanic island, Martinique, no flags on the big ship",
 56: "a large three-masted merchant ship named La Concorde at sea, seen from a distance, no flags, no people visible on deck",
 57: "a small pirate sloop and a big three-masted ship anchored off a small green island, small boats rowing toward the beach, seen from far away, no flags",
 58: "pirates hoisting a heavy cannon in the air with ropes and pulleys onto the deck of a big ship, rows of gun ports, ropes clearly separate from the men",
 60: f"{YT} standing alone at the high bow of a large three-masted ship, looking at the horizon",
 61: "merchant sailors whispering to each other on a wooden dock, pointing at a big dark ship with black sails on the horizon, no flags anywhere",
 64: f"{BB} lighting slow-burning fuses tucked under his black tricorn hat with a glowing slow-match cord, grey smoke curling around his face, plain sky",
 65: f"{BB} on deck, three-quarter view, his leather sling across his chest carrying six flintlock pistols in three pairs, one hand resting on a pistol grip",
 67: f"{BB} smiling slightly and calmly, grey smoke from the fuses under his hat curling around his face",
 68: "a merchant captain in a brown coat with no hat lowering his ship's red flag while pirates climb aboard peacefully, nobody fighting",
 70: "several merchant ships with no flags and slack sails, pirates rowing toward them in small boats",
 72: "a fleet of four pirate ships with white sails and black flags approaching a flat low coastline, a small town with one church spire in the distance",
 73: "a merchant ship being stopped by a pirate sloop with a black flag at the mouth of a harbour on a flat, low coast, wharves and a church spire on the flat shore, no other flags",
 75: "three pirates rowing a small boat with a white flag toward wooden wharves on a flat shore with a church spire, no other flags",
 76: "close-up of a wooden medicine chest with brass corners opened on a table, glass bottles and small paper packets, no people, no emblems",
 78: "sick pirates lying in hammocks below deck in a dim ship's hold, a ship's surgeon in a plain brown coat and no hat holding a small bottle labelled 'MERCURY'",
 79: "Governor Robert Johnson, a man of about 40 in a brown wig and grey coat, sitting at his desk with his head in his hand, bookshelves behind him, no flags",
 80: "two colonial men in brown coats carrying a plain wooden medicine chest with brass corners along a wharf toward a rowing boat with two short-bearded sailors in bandanas, no emblems",
 84: "a narrow inlet with sandbars and low dunes in North Carolina, pirate ships with black flags entering it",
 86: "the big ship Queen Anne's Revenge tilted on a sandbar, and right beside her a second, smaller single-masted sloop also heeled over and stuck on the same sandbar, waves around both hulls",
}
FIXES.update({
 88: "rough pirates in bandanas and vests, no coats, no women, at a long wooden table on a beach, splitting a pile of gold coins into hundreds of tiny coin stacks",
 90: f"{SB} sitting in a small rowing boat, waving goodbye, one sailor rowing, being rowed away toward the coast, the pirate ship behind flying a plain black flag",
 93: "about seventeen stranded pirates crowded on a tiny bare sandbank in the sea, waving their arms at a small single-masted sloop sailing away",
 94: "a small single-masted pirate sloop steered by a tiller, a rough pirate crew, sailing north along an empty wild North Carolina shore of dunes and pine woods at sunrise, no buildings",
 96: "a royal proclamation poster nailed to a tavern wall with the words 'ROYAL PARDON' and a simple crown above them, no other writing",
 97: f"{BB} bowing before Governor Charles Eden, a calm middle-aged man in a grey wig and a plain brown civilian coat, in a plain wooden office",
 98: "a small wooden colonial house with a porch on a quiet river in Bath, North Carolina, pine trees, no people",
 99: f"a small colonial wedding: {BB} in a clean coat, no sling, no pistols, holding hands with a young woman in a plain everyday colonial dress, a preacher and a few guests, pine trees, no palms",
 100: "a long wall covered with many empty old picture frames, each with a question mark inside",
 102: "a small pirate sloop beside a big merchant ship with a plain white flag on the open sea near Bermuda, crates being moved between them",
 104: "an old map of Virginia and North Carolina with a red line at the border and an angry red cross mark, no people",
 105: "Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) at a desk with a map of the Virginia and Carolina coast, oak trees outside the window, no flags",
 106: "Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) tearing up a letter in his study, no flags",
 107: "Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) counting gold coins into a sailor's hand at a desk, a map of the Virginia coast on the wall",
 108: f"{RM} standing at attention on the deck of a small single-masted sloop with sailors in mixed plain clothes, a temperate bay with oak trees behind",
 109: "two small single-masted sloops entering a narrow misty inlet at dawn, marsh grass and low dunes on both sides, no buildings, no towers",
 110: f"{BB} on the deck of his small sloop with a few pirates, waking up, looking at two small single-masted sloops in the morning mist",
 111: "a broadside of cannon smoke from a small pirate sloop toward two small single-masted sloops, their sails torn, sailors ducking, no flags, low marshy shore, no bodies",
 115: f"{BB} and {RM} facing each other on a smoky deck, each holding one cutlass, their scabbards empty, tense",
 118: "dark calm grey water of an inlet closing over a small splash",
 119: "the empty grey water of an inlet around a dark-hulled single-masted wooden sloop at dusk, ripples circling it three times",
 120: f"close-up profile of {BB}, older and tired, a few grey streaks in his beard, lined face, tired eyes",
 121: "an old ship's logbook open on a table, its two pages headed '1717' and '1718', a black line drawn across them, candlelight",
 122: "a stack of old court records with a magnifying glass, the top page empty, candlelight, no flags",
 125: "two 1990s scuba divers examining a pile of old encrusted cannons on the sandy sea floor, one diver holds a torch in one hand and touches a cannon with the other, the other diver holds a small white writing slate",
 126: "close-up of a 1990s scuba diver in a black wetsuit, mask and regulator holding a green bronze ship's bell underwater in murky green water",
 127: f"{BB}'s black tricorn hat with fuses, a sling of pistols and a crimson coat hanging on a wooden costume stand, no flags",
 129: f"a dark silhouette of {BB} in the smoke at the bow of his ship, a black flag above him, sunset behind",
})
FIXES.update({
 2: "four pirate ships with plain black flags anchored in a line across the mouth of a harbour, a small colonial town of wooden wharves and one white church spire behind, stopped merchant ships with no flags",
 5: f"{BB} on the quarterdeck, arms crossed, looking down at three frightened gentlemen in white powdered wigs and green, blue and maroon coats",
 6: "a folded letter with a black wax seal being handed from a pirate rowing boat to a colonial official on a wooden wharf, no flags",
 9: "close-up of a wooden medicine chest with brass corners, glass bottles and small packets inside, on a table, no window, no flags",
 10: f"{BB} in a slight three-quarter stance on the deck in thick smoke, lit slow-burning fuses tucked under his hat brim smouldering beside his face, staring at the viewer",
 11: "a stack of old court records and logbooks with a plain goose-feather quill, an inkwell and an empty page, candlelight",
 13: "an old parchment map of the Atlantic Ocean with a large question mark drawn in red ink in the middle of the ocean, no pins, no labels",
 14: "the busy port of Bristol in England around 1680: tall ships without flags, warehouses, a stone bridge, small figures far away, no foreground person",
 15: "a sunny harbour in Jamaica around 1680 with palm trees, sugar warehouses and sailing ships without flags, small workers far away, no foreground person",
 18: "an old document with the name 'EDWARD' written in brown ink, a plain goose-feather quill and an inkwell beside it",
 19: "a teenage boy in a blue sailor jacket reading a letter by a small candle lantern made of pierced tin on a ship's deck at dusk, while older sailors play dice on a barrel",
 22: "a Royal Navy warship of 1702 under full sail, cannon ports open, a plain red flag at the stern",
 24: "a small fleet of only a few warships with plain red flags on a wide empty ocean",
 25: "an official parchment document with a royal seal and red ribbon, titled 'LETTER OF MARQUE', on a desk, no flags",
 26: "a privateer ship firing a warning shot at a Spanish merchant galleon flying only a white flag with a red ragged diagonal cross, white smoke, no damage shown",
 27: "sailors carrying crates and barrels from a captured ship onto their own, a man with a ledger and a feather quill counting, no flags",
 28: "a Caribbean sea full of sailing ships, merchants and privateers, seen from high above, turquoise water, no flags, no black flags",
 32: f"{YT} and other sailors looking from a small sloop at a passing rich merchant ship with no flags",
 34: "a ruined town of Nassau on New Providence island in the Bahamas: broken fort walls with an empty broken flagpole, tents and shacks on the beach, ships in the harbour with no flags",
 35: "an empty governor's chair in a ruined colonial house with a cracked portrait of a queen on the wall, dust and broken furniture, no flags",
 36: "a crowded beach camp of pirates with tents, campfires, torches and barrels, many ships anchored offshore, sunset",
 37: f"{HG} at a table with a map, a ruined fort with no flag behind him",
 41: f"{HG} raising his hand to stop his men as a big English merchant ship with a plain red flag passes",
 42: "a crew of angry pirates on deck shouting and pointing at a passing big merchant ship with a plain red flag",
})
# round 2 (re-review of the regenerated frames)
FIXES.update({
 93: "about seventeen stranded pirates all standing on a tiny bare sandbank, each with two arms and two legs, some waving bare hands, a few waving the hat they took off, nobody sitting or lying, a small single-masted sloop sailing away",
 101: f"{BB} sitting on the porch of a small wooden house looking at a quiet river, restless, a pistol on the table, pine and oak trees, no palms",
 103: f"{BB} on a wooden wharf in a small river town pointing at an empty merchant ship, spreading his hands innocently, a colonial official in a brown coat and grey wig listening, pine trees, no palms",
 106: "Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) tearing up a letter in his study, oak trees and a flat river outside the window, a map of the Virginia coast on the wall, no flags",
 109: "two small single-masted sloops with sailors in plain clothes entering a narrow misty inlet at dawn, marsh grass and low dunes on both sides, no flags at all, no buildings",
 110: f"{BB} on the deck of his small sloop with a few pirates, waking up, staring at two small single-masted sloops with no flags coming out of the morning mist",
 114: "sailors in plain shirts and knitted caps, no coats, bursting up out of a hatch onto a smoky deck with cutlasses, surprise",
 115: f"{BB} and {RM} facing each other on a smoky deck, each with only one cutlass in his hand, no second sword anywhere, tense",
 118: "dark calm grey water of a sandy marsh inlet closing over a small splash, low dunes and marsh grass on the far shore, one small single-masted sloop with no flag in the distance",
 119: "the empty grey water of a marsh inlet around a dark-hulled single-masted wooden sloop at dusk, ripples circling it three times, low dunes and marsh grass on the shore",
 121: "an old ship's logbook open on a table, its two pages headed '1717' and '1718', one bold black ink stroke drawn diagonally across both pages, candlelight",
 125: "two 1990s scuba divers examining a pile of old encrusted cannons on the sandy sea floor, one diver holds a torch in one hand and touches a cannon with the other, the other diver holds a small matte white plastic dive slate with a pencil on a cord",
 127: f"a single black tricorn hat with smoking fuses on top of a wooden costume stand, {BB}'s pistol sling and crimson coat hanging below it, no second hat, no flags",
})
FIXES.update({
 2: "four pirate sloops with ordinary weathered canvas sails and small plain black flags anchored in a line across the mouth of a harbour, anchor cables going down into the water, a small colonial town of wooden wharves and one white church spire behind, stopped merchant ships with no flags",
 6: "a folded and sealed sheet of paper with a black wax seal being handed from a pirate rowing boat to a colonial official on a wooden wharf, no flags",
 13: "close-up of an old parchment map of the Atlantic Ocean lying on a table, a large question mark drawn in red ink in the middle of the ocean, no pins, no labels, no people",
 18: "an old parchment with the name 'EDWARD' written in brown ink and a squat pewter inkwell beside it, no pen",
 19: "a teenage boy in a plain blue wool jacket over a loose white shirt, no collar flap, no neckerchief, bareheaded, reading a folded letter by a pierced-tin candle lantern on a ship's deck at dusk while older sailors play dice on a barrel",
 24: "a small fleet of only three warships with plain red flags sailing on a wide empty blue ocean, seen from far away",
 26: "a privateer ship firing a warning shot at a Spanish merchant galleon flying only a white flag with a red ragged diagonal cross, white smoke, no damage shown, the gunners in knitted caps",
 28: "a Caribbean sea full of sailing ships with clean canvas sails, seen from high above, turquoise water, no flags",
 44: f"{YT} at the tiller of a sloop sailing out of Nassau harbour at dawn with a cheering crew, a plain black flag on the mast, the ruined fort with no flag",
})
FIXES.update({
 58: "sailors working a wooden deck crane with a rope and a pulley to lower a big iron cannon onto the deck of a large ship, rows of gun ports, calm sea",
 50: "a decked single-masted sloop with torn sails fleeing from a big dark Spanish warship firing cannons in the distance, cannon smoke, no flags, no bodies",
 51: f"{SB} with a bandaged arm sitting on a barrel on the deck of his sloop, sulking, while three of his sailors wave with relief at an approaching single-masted sloop",
 53: f"{SB} strolling on the deck of a ship in a loose emerald green silk dressing gown and soft slippers, reading a book, two pirates coiling ropes nearby, each with two arms",
 57: "a small pirate sloop and a big three-masted ship anchored off a small green island with bare mastheads, small boats rowing toward the beach, seen from very far away",
 61: "merchant sailors whispering to each other on a wooden dock, pointing at a big dark ship with black sails on the horizon, bare mastheads, no flags or pennants anywhere",
 65: "close-up of a broad leather sling hanging on a wooden peg holding six flintlock pistols in three side-by-side pairs, no person",
 67: f"close-up of {BB}'s face with a faint calm smile, grey smoke from the fuses under his hat curling around it, plain smoky background, no flag",
 68: "a merchant captain in a brown coat with no hat lowering his ship's red flag while pirates in bandanas and vests, without hats, climb aboard peacefully, nobody fighting",
 73: "a merchant ship whose crew wear brown and grey shirts being stopped by a pirate sloop with a black flag at the mouth of a harbour on a flat, low coast, wharves and a church spire on the flat shore, no other flags",
 74: "Samuel Wragg, a dignified gentleman of 50 in a grey wig and a brown coat, holding the hand of his small son on a ship's deck, both afraid",
 77: "old books and letters spread on a desk with a large question mark drawn in ink over them, candlelight, no people",
 78: "sick pirates lying in hammocks below deck in a dim ship's hold, a ship's surgeon in a plain brown coat and no hat holding up a small brown bottle by its neck, its large label clearly reading 'MERCURY'",
 79: "Governor Robert Johnson, a man of about 40 in a brown wig and grey coat, sitting at his desk with his head in his hand, bookshelves behind him, no pen, no flags",
 86: "the big ship Queen Anne's Revenge tilted on a sandbar, and right beside her a second, smaller single-masted sloop also heeled over and stuck on the same sandbar, waves around both hulls, no flags",
 88: "rough pirates in bandanas and vests, no coats, no women, at a long wooden table on a sandy beach with dune grass and grey-blue water, splitting a pile of gold coins into hundreds of tiny coin stacks, no palms",
 90: f"{SB} sitting in a small rowing boat, waving goodbye, one sailor pulling two oars, being rowed toward a low sandy coast with pine trees, the pirate ship behind flying a plain black flag, no palms",
})
for _k, _v in FIXES.items(): S[_k - 1] = S[_k - 1][:3] + (_v,)
STYLE_REFS = ["5d5f0d40-6d72-4644-b3e1-0f824c81becb", "8e1e1260-e11b-4083-a4d6-5f15a0a4008c"]
PREF = {"Blackbeard": "64ab2696-2fee-48bc-b502-ec9a39854ea2", "young Edward Teach": "70cd1c4f-fd75-4dd8-b6f7-7c8542d32bdc",
        "Stede Bonnet": "dcd3af9f-42b6-4423-b70c-a2ddb585bf0c", "Robert Maynard": "596869cc-5b66-494d-a55a-e80d3a703993"}   # chars/*.png
LOOK = {"Blackbeard": "tall man of about 37, very long thick black beard to the chest braided with small red ribbons, bushy black eyebrows, black tricorn hat, long dark crimson coat, white shirt, black boots, a leather sling across the chest",
        "young Edward Teach": "tall strong man of about 30, short black beard, black hair tied back, no hat, plain blue sailor jacket and white shirt",
        "Stede Bonnet": "plump gentleman of about 30, clean-shaven, white powdered wig, EMERALD GREEN silk dressing gown with gold trim over a white waistcoat",
        "Robert Maynard": "Royal Navy lieutenant of about 30, clean-shaven, own brown hair tied back, dark blue naval coat with gold buttons, white waistcoat, black tricorn"}
STYLE = ("Use reference images 1 and 2 ONLY for drawing style: clean editorial comic illustration, even medium-weight black outlines, "
         "flat muted colours, minimal cel shading, calm simple backgrounds, period-accurate Caribbean and American colonies around 1700-1718. "
         "Do not copy any person or scene from them. ")
# Extra frames for pacing (user: more frames for dynamics). (part, line, anchor words where the frame starts, description).
# frac = character position of the anchor in the line; make_video drops any split that would leave a shot under 1.5 s.
EXTRA = [
 ("c00",1,"and nothing","a merchant ship turning back in alarm at the mouth of a harbour, four pirate ships with black flags blocking the way in the distance"),
 ("c00",4,"give me","close-up of a folded letter sealed with black wax lying on a rough wooden table in a ship's cabin beside a cutlass, candlelight"),
 ("c00",10,"the pirate who","a pirate ship with black sails and a black flag crossing a stormy sea at sunset, seen from far away"),
 ("c01",7,"into a family","a respectable colonial family of around 1680 at a dinner table, father in a brown coat, mother in a plain dress and a small boy, books on a shelf"),
 ("c03",0,"in a ruined","close-up of old cannons half buried in sand under broken stone fort walls on a Bahamas beach, shacks behind"),
 ("c03",4,"joins his crew","pirates on a deck shaking hands with a tall newcomer seen from behind, black hair tied back, plain blue sailor jacket"),
 ("c03",10,"toward the biggest","an open sea at sunrise, a lone sloop sailing toward a distant big three-masted ship on the horizon"),
 ("c04",2,"hires a crew",f"{SB} standing on a dock before a line of rough sailors in plain shirts, handing one of them a coin"),
 ("c04",5,"and keeps",f"{SB} sitting in a comfortable ship's cabin with a book and a glass of wine, a pirate in a bandana standing at the door"),
 ("c04",6,"reading books","close-up of a stack of leather-bound books and an empty wooden chair on a ship's deck, the sea behind"),
 ("c05",0,"Teach captures",f"{YT} leading pirates climbing up the side of a big three-masted ship on ropes, no fighting shown"),
 ("c05",2,"and keeps the ship",f"{YT} standing on the deck of a big ship with his hand on the rail, looking up at its tall masts"),
 ("c05",6,"and braids it","close-up of a braid of a long black beard being tied with a small red ribbon"),
 ("c05",15,"subscribe","a long coastline of the American colonies seen from the sea at dusk, small town lights, a pirate ship with black sails in the foreground"),
 ("c06",0,"one of the richest","a busy colonial wharf with merchants, barrels and bales, tall brick warehouses and ships at the docks, no flags"),
 ("c06",6,"and the medicine","close-up of a small brown glass bottle with a label reading 'MERCURY' on a wooden table, candlelight"),
 ("c06",9,"robbed of","a pile of fine powdered wigs, embroidered coats and purses lying on a pirate ship's deck"),
 ("c07",0,"in North Carolina","an old map of the Carolina coast with one small inlet circled in red ink, no other marks"),
 ("c07",5,"with a few dozen",f"{BB} standing at the gangway of a small sloop at night watching a few dozen pirates carry chests aboard by lantern light"),
 ("c08",1,"and accepts it","a pardon document with a red wax seal lying on a wooden desk next to a goose-feather quill and an inkwell"),
 ("c09",1,"and he does not ask","Alexander Spotswood (stern man of 42, long brown wig, clean-shaven, dark green coat) alone at his desk by candlelight pressing his seal onto an order, no other people"),
 ("c09",2,"and sends","sailors in plain shirts and knitted caps boarding two small single-masted sloops at a wooden dock at dawn, carrying muskets, no flags"),
 ("c09",4,"they find him","a small single-masted sloop at anchor in a misty marsh inlet at dawn, seen from far away through tall marsh grass"),
 ("c09",6,"and many of","sailors ducking low behind the rail of a small sloop in thick cannon smoke, torn sails above, no blood, no bodies"),
 ("c09",10,"then fight","close-up of two cutlass blades crossing in thick grey smoke, no hands visible"),
 ("c09",20,"with a pile","close-up of a pile of old encrusted iron cannons on a sandy sea floor, small fish around, green water"),
]
for _p, _l, _a, _d in EXTRA:
    _t = open(__file__.rsplit("/", 1)[0] + f"/vo/{_p}.txt").read().strip().split("\n")[_l]
    assert _a in _t, (_p, _l, _a)
    S.append((_p, _l, round(_t.index(_a) / len(_t), 3), _d))

# review fixes for the extra frames
XFIX = {
 130: "a merchant ship turning back in alarm at the mouth of a harbour, exactly four pirate ships with black flags blocking the way in the distance",
 135: f"{HG} shaking hands on deck with a tall newcomer seen from behind, black hair tied back, plain blue sailor jacket, pirates watching",
 137: f"{SB} on a dock handing a coin to the first of a line of rough sailors in plain shirts, each sailor with exactly two arms, the first one holding out one open palm",
 144: "a busy colonial wharf around 1718 with merchants in tricorns and long coats, barrels and bales, low timber warehouses, merchant ships with white sails at the docks, no flags",
 148: f"{BB} standing at the gangway of a small sloop at night watching a few dozen pirates carry chests aboard by lantern light, a low pine-forested shore behind, no palm trees",
 149: "a pardon document with a red wax seal on a wooden desk next to a goose-feather quill and an inkwell, the window shows a quiet river town with wooden houses and pine trees, no palms",
 151: "sailors in plain shirts and knitted caps carrying muskets boarding two small decked single-masted sloops at a wooden dock at dawn, pine and oak trees on the shore, no palms, no flags",
 153: "sailors ducking low behind the rail of a small sloop in thick cannon smoke under torn sails, a small single-masted sloop with a black flag firing at them through the smoke, no blood",
}
for _k, _v in XFIX.items(): S[_k - 1] = S[_k - 1][:3] + (_v,)

# Rules added after the G3 review (modern Union Jacks, tricolours, a red-cross chest and Maynard look-alikes slipped in)
RULES = ("Year 1700-1718: avoid national flags; if a flag is needed use ONLY plain black for pirate ships (never on navy or merchant ships), a plain red flag for British ships, plain white for French ships. Never the modern Union Jack, never the French tricolour, never modern Spanish colours, no red-cross emblems, "
         "no matches, no lighthouses, no metal pen nibs (quills are plain goose feathers), no glass hurricane or kerosene lamps (only candle lanterns), no modern objects. Unnamed men must not wear a dark blue naval coat with gold buttons, and must not have a long black braided beard. ")
def request(i):
    p, l, frac, desc = S[i - 1]
    medias = [{"role": "image_references", "value": v} for v in STYLE_REFS]
    char = ""
    for n, mid in PREF.items():
        if re.search(re.escape(n) + r" \(as in the sheet\)", desc):
            medias.append({"role": "image_references", "value": mid})
            char += f"Reference image {len(medias)} shows {n} ({LOOK[n]}): draw him with exactly that face, hair, beard and clothes. "
    if char: char += "Each named person appears ONCE; nobody else in the scene may look like them. "
    suffix = "Any words or numbers written in the scene must be exactly as given." if re.search(r"'[A-Z0-9][^']*'", desc) else "No text, no captions, no title, no letters anywhere."
    return {"index": i, "params": {"model": "gpt_image_2_5", "variant": "flare", "quality": "low", "aspect_ratio": "16:9", "use_unlim": False, "medias": medias,
            "prompt": STYLE + char + "Every person has exactly two arms, two hands and two legs; hands attached to arms. No gore, no blood, no dead bodies, no wounds. " + RULES + "SCENE (16:9): " + desc + ". " + suffix}}
if __name__ == "__main__":
    import glob, os
    D = os.path.dirname(os.path.abspath(__file__))
    for p in sorted({x[0] for x in S}):
        n = len([l for l in open(f"{D}/vo/{p}.txt") if l.strip()]); used = {x[1] for x in S if x[0] == p}
        assert used == set(range(n)), (p, n, sorted(set(range(n)) - used))
    print(len(S), "frames OK")
