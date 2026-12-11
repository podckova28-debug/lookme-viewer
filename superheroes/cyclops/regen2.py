# Re-check 11.12: re-draw requests for frames flagged by the strict re-check (glow at temples, black backgrounds,
# mutations, continuity). Notes/arrows that are in the original prompt stay. usage: python3 regen2.py > build/regen2.json
import json, sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    _argv = sys.argv; sys.argv = [sys.argv[0]]
    import shots
    from regen import FIX, VISOR, NOTE
    sys.argv = _argv
WHITE = " Plain pure white background around the drawing: no black or dark background, no dark vignette, no glow halo around the figure."
VIS2 = (" The visor is a solid red band whose soft glow stays INSIDE the front lens: the visor's side ends, the temples, ears, hair and "
        "the back of the head show no red or pink glow, haze or light at all.")
N2 = dict(NOTE)
N2.update({
  5: " Plain white background instead of a dark one.",
  6: " The sticker on his chest reads exactly 'HELLO my name is' in clean neat letters and nothing else is written below it. No other notes.",
  9: " Only the one note 'his own fault' and its arrow; no empty boxes, frames or blank labels anywhere.",
  10: " Only the one note 'his own fault' with its arrow pointing at him; no beam at all.",
  50: (" The eye doctor is the SAME woman as in the reference image: brown hair in a messy bun, black-rimmed glasses, white lab coat over a blue shirt, "
       "grey trousers; now her bun is half undone with hair sticking out in shock, glasses askew, mouth open, holding the pointer in one hand. Only the doctor is in this picture: no patient, no other people."),
  67: (" Seen from the side: the hero sits at the desk facing his open laptop; the laptop screen faces HIM (we see the back of the lid and a small "
       "side view of the screen showing 'INBOX: 0'), his gloved hands rest on the keyboard in front of him."),
  73: " The woman under the table kneels on one knee: exactly two legs and exactly two sneakers, nothing else on the floor beside her.",
  101: (" Each tally is ONE single long scratch: the left one labelled '1', the right one labelled '2' — exactly two scratches in total, no groups of five."),
  107: (" The comic panels show a boy walking a dog: in every panel the dog stands or walks on its four legs (no rolling, no lying on its back), "
        "exactly four legs and one tail per dog."),
})
def req(i):
    ln, k, p, r = shots.SHOTS[i]
    hero = "red-visor hero" in p
    if i == 67: p = p.replace("behind an open laptop", "at an open laptop").replace("; we see the laptop screen facing us, and the screen shows 'INBOX: 0'", "")
    prompt = shots.STYLE + p + N2.get(i, "") + FIX + ((VISOR + VIS2) if hero else "") + WHITE
    params = {"model": "gpt_image_2_5", "quality": "low", "aspect_ratio": "16:9", "use_unlim": False, "prompt": prompt}
    refs = [shots.REF[c] for c in r.split()]
    if i == 50: refs = [json.load(open("frames/jobs.json"))["48"]]
    if refs: params["medias"] = [{"value": v, "role": "image_references"} for v in refs]
    return {"index": i, "params": params}
IDX = [5, 6, 9, 10, 20, 63, 113, 67, 73, 101, 107, 50,
       3, 19, 49, 61, 79, 80, 98, 100, 103, 108, 116, 117, 120, 123, 59, 68, 70, 72, 74, 112, 125, 127]
if __name__ == "__main__":
    print(json.dumps([req(i) for i in IDX], ensure_ascii=False))
