from shots import *
from edit_shots import apply
H = " All hands are small plain round white circles with no thumbs, no fingers and no mittens."
CHAIR = "a plain tall ladder-back wooden chair"
FIX = {
 1: (f"{NAP} drawn very tiny, only knee-high, standing next to {CHAIR} that towers over him, looking annoyed", None),
 3: (f"{NAP} at normal adult height, arms crossed with both forearms fully covered by green sleeves and no hands visible, smug, next to {CHAIR} that now reaches only his waist", None),
 4: (f"{NAP} standing beside a tall old wooden measuring rod with a mark at 169 level with the top of his head (not his hat), next to a moustached French grenadier stick figure in a tall bearskin hat and blue coat with white crossbelts, no bicorne, exactly the same height", "169 cm|the 169 mark on the rod"),
 5: (f"{GIL} sitting at a wooden drawing desk, right hand holding the quill drawing a very tiny cartoon Napoleon with a huge hat, left hand resting flat on the paper, each arm from its own shoulder, no arm crossing the body, grinning mischievously", None),
 6: (f"pure white background with no haze and no vignette: {BOY} standing alone on a tiny rocky island; behind him a big old map of Europe; on one side a group of plain white rabbits (ordinary animals, no arms, no hands), on the other side a quill pen in an ink pot", None),
 13: (f"{NAPF} sitting gloomily on a wooden crate in a bare room with a small window: thighs as clear lines from the hips forward to bent knees, lower legs from the knees down into the boots, both hands resting on top of the knees (the legs do not start at the hands), sad face; a small grey rat on the floor looking up at him." + H, None),
 14: (f"{NAPF}, small round belly under the white waistcoat, shrugging with both palms up, each hand attached to its own sleeve, puzzled face, a big red question mark floating beside him." + H, None),
 22: (f"{BOY} waving goodbye with ONE raised hand from the window of a small horse coach, his other hand on the window sill, exactly two hands; the coach driven by a stick-figure coachman in a brown coat; a signpost 'BRIENNE'." + H, None),
 23: (f"{BOY} holding an OPEN book upside down in both hands in front of him, puzzled face with raised eyebrows (not angry), a speech bubble full of question marks; the book has no readable title." + H, None),
 24: (f"{BOY} standing alone with a frown while three stick-figure schoolboys in blue school coats point at him with outstretched arms and laugh." + H, None),
 27: (f"{TEEN} standing next to a small bronze cannon holding up a plain certificate reading '42 / 58' with no emblem." + H, None),
 28: (f"{TEEN}, with gold epaulettes on his artillery coat, shrugging beside a long list of French surnames (Dupont, Lefevre, Moreau, Martin...) pinned to a board, the name 'Buonaparte' circled with four names below it." + H, None),
 29: (f"{TEEN}, with gold epaulettes on his artillery coat, smirking, one hand on his hip and the other patting a small bronze cannon, thin stick legs from under the coat." + H, None),
 30: ("four stick-figure Parisians in striped trousers cheering in front of a grey stone fortress, the Bastille, with no flag; two of them bareheaded, their red caps flying in the air, the other two wearing red caps." + H, "1789|the fortress"),
 32: (f"{MUM} and two stick-figure children in a small sailing boat leaving a rocky island, everyone worried; the mother's two hands on the boat's rim; each child hugs a bundle with its own two hands." + H, "1793|the boat hull"),
 33: (f"{MUM} holding her own bundle with her two hands, and two stick-figure children beside her on a stone quay, each child hugging its bundle with its own two arms from its own shoulders, looking lost; same clothes as in the boat." + H, None),
}
apply(FIX); open('qc/redo_r2.txt','a').write(' '.join(map(str,FIX))+' ')
