# Re-check 11.12, full set: glow/mutation/black-background fixes (regen2) + continuity fixes from the logic audit.
# python3 regen3.py > build/regen3.json   (list of {"index", "params"}); already-submitted indices are skipped via DONE.
import json, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    _a = sys.argv; sys.argv = [sys.argv[0]]
    import shots, regen2
    sys.argv = _a
J = json.load(open("frames/jobs.json"))
NOHEAT = (" The beam is pure force, not heat: nothing is burnt, charred, scorched, smoking or glowing hot anywhere; "
          "holes have clean broken edges with crumbled plaster and bricks.")
SC, SCC, LO, JE = shots.SC, shots.SCC, shots.LO, shots.JE
# index -> (new prompt or None to keep, extra text, refs list of job ids / REF letters)
C = {
 1: (None, " The beam's force knocks the slice of bread out of his hand; the bread is not toasted, not glowing, no steam." + NOHEAT, None),
 22: (f"{shots.SIL} welding a steel girder using two thin red beams from his eyes, a hot weld spot and sparks; no torch, no welding machine.", "", None),
 24: ("The same small kitchen as in the reference image (same cabinets and window): a toast-shaped hole punched through the wall beside the window; "
      "through the hole, a surprised neighbour in a bathrobe holding a coffee mug peeks in from the next flat.", NOHEAT, ["2"]),
 25: (None, " The same small kitchen as in the reference image, with the toast-shaped hole beside the window." + NOHEAT, ["S", "2"]),
 27: ("Close-up of the same sci-fi laser cannon as in the reference image, on a velvet display stand with a price tag reading '$1,200,000'; still life, no people.", "", ["26"]),
 28: ("The same sci-fi laser cannon as in the reference image resting calmly on a wooden shelf, a small switch on it labelled 'SAFETY'. "
      "Note with arrow: 'you can put it down', the arrow pointing at the cannon. Still life, no people.", "", ["26"]),
 29: ("The same sci-fi laser cannon as in the reference image standing in an umbrella stand by a front door, between two umbrellas. "
      "Note with arrow: 'leave it at the door', the arrow pointing at the cannon. Still life, no people.", "", ["26"]),
 128: ("The tiny 'DEMO' box next to the same big sci-fi laser cannon as in the reference image, which has a red ribbon bow and a tag 'UPGRADE'. Still life, no people.", "", ["26"]),
 41: (f"The same rainy evening room as in the reference image: {SC} stands in the same pose, staring sadly into an empty window frame blown out of the wall, "
      "rain blowing in, a torn curtain fluttering; he holds nothing." + shots.NOBEAM, NOHEAT, ["S", "40"]),
 45: ("Close-up of the same woman as in the reference image (same hair, same dress, same cocktail), eyebrows raised, bricks falling behind her.", NOHEAT, ["44"]),
 47: (None, " The house is the same one-storey clapboard house as in the reference image, now without its roof.", ["S", "46"]),
 51: (f"A bathroom: {SCC('a pink shower cap, seen from the shoulders up behind a shower curtain, water running')}, still wearing the visor, holding a rubber duck." + shots.NOBEAM, "", None),
 53: (None, f" The bride is {JE.replace('green sweater, jeans', 'a white wedding dress and veil')}.", ["S", "J"]),
 63: (None, " He wears exactly the same thin dark sunglasses with ruby-red lenses as in the reference image.", None),
 72: (None, " The table has the same white tablecloth, candle and wine glasses as the second reference image.", ["S", "71"]),
 74: (None, " The table has the same white tablecloth, candle and wine glasses as the second reference image." + NOHEAT, ["S", "71"]),
 78: (f"{SCC('a neat blue shirt')}, red-faced and sweating, opening his mouth but nothing comes out, a tiny '...' speech bubble; next to him {JE} "
      "smiles and answers him out loud, amused." + shots.NOBEAM, "", ["S", "J"]),
 82: (f"A big wooden mansion door kicked wide open; {LO} swaggers in alone with a cigar; nobody else in the doorway.", "", ["L"]),
 97: (None, " Same café as the reference image: the same table and chair.", ["L", "96"]),
 99: (f"{JE} giving a quick kiss on the cheek to {LO}, who smirks; far in the background a small sad figure in a dark suit with a glowing red visor watches.", "", ["J", "L"]),
 100: (None, NOHEAT, None),
 107: ("An open comic book page whose panels show two identical red-haired young women side by side and a shadowy villain in a lab coat with a test tube, "
       "with a big red rubber stamp across the page that reads 'REAL'. Still life.", "", None),
 112: (f"An empty soccer stadium with round-ball goals and a soccer ball on the grass; {SCC('a hoodie')} sits alone in the bleachers holding a tiny foam finger; "
       "the scoreboard reads 'YEAR 3990'." + shots.NOBEAM, "", None),
 117: (None, " Same sofa and same blue cardigan as the reference image; the thought bubble shows two people standing apart, not touching, each holding a clipboard.", ["S", "116"]),
 123: (None, NOHEAT, None),
}
def ref(x): return J[x] if x.isdigit() else shots.REF[x]
def build(i):
    r = regen2.req(i)
    if i in C:
        newp, extra, refs = C[i]
        ln, k, p, rr = shots.SHOTS[i]
        base = newp if newp else p
        hero = "red-visor hero" in base or "red visor" in base
        r["params"]["prompt"] = (shots.STYLE + base + regen2.N2.get(i, "") * (newp is None) + extra + regen2.FIX
                                 + ((regen2.VISOR + regen2.VIS2) if hero else "") + regen2.WHITE)
        if refs is not None: r["params"]["medias"] = [{"value": ref(x), "role": "image_references"} for x in refs]
        elif newp and not rr.strip(): r["params"].pop("medias", None)
    return r
DONE = {63, 101, 107}  # submitted in the first batch (63/107 redone here again with continuity changes)
IDX = sorted(set(regen2.IDX) | set(C)) 
if __name__ == "__main__":
    out = [build(i) for i in IDX if i not in {101}]
    print(json.dumps(out, ensure_ascii=False))
