# Storyboard check for old-format (comic) episodes, run BEFORE any frame is generated (gate G1b).
# Lesson from Blackbeard: too many wide shots of ships, sea and maps -> "just a slideshow".
# Each shot description is classified from its words:
#   HERO   - the hero (or another recurring character "(as in the sheet)") is in the picture
#   PEOPLE - other people doing something, framed close enough to see faces/emotion (medium / close-up)
#   DETAIL - close-up of an object (letter, bottle, coins)
#   WIDE   - landscape, ships, sea, town, map, crowd seen from far away
# Rules (FAIL): HERO >= 40% of shots; WIDE <= 15%; never 3 WIDE shots in a row; never 2 maps in a chapter;
#               every chapter has at least one HERO close-up ("close-up" / "face" in a HERO shot).
#   python3 storyboard_lint.py <episode dir>
import sys, os, re, importlib.util
from collections import Counter
ep = os.path.abspath(sys.argv[1]); sys.path.insert(0, ep)
spec = importlib.util.spec_from_file_location("shots", os.path.join(ep, "shots.py")); sh = importlib.util.module_from_spec(spec); spec.loader.exec_module(sh)
S = sh.S
WIDE = re.compile(r"\b(seen from (far|a distance|above|high)|from far away|in the distance|map|sea\b|ocean|horizon|harbou?r|coast|coastline|inlet|island|town|port|fleet|aerial)", re.I)
CLOSE = re.compile(r"close-up|face|portrait|waist-up|looking at|eyes|smil|frown|afraid|angry|shouting|whisper", re.I)
def kind(d):
    if "(as in the sheet)" in d: return "HERO"
    if re.match(r"\s*close-up of (a|an|the|two|old|small|stack)", d, re.I) and not re.search(r"face|man|woman", d[:60], re.I): return "DETAIL"
    lead = re.search(r"\b(man|men|woman|boy|pirates?|sailors?|gentlem[ae]n|captain|governor|family|divers?|Spotswood|Hornigold|Johnson|Wragg|Eden)\b", d[:70], re.I)
    if lead and not re.search(r"from far away|seen from (far|a distance|above|high)|in the distance", d, re.I): return "PEOPLE"
    if WIDE.search(d) and not CLOSE.search(d): return "WIDE"
    if re.search(r"\b(man|men|woman|women|boy|girl|pirates?|sailors?|gentlem[ae]n|captain|crew|governor|family|divers?)\b", d, re.I): return "PEOPLE"
    return "WIDE" if WIDE.search(d) else "DETAIL"
K = [kind(s[3]) for s in S]; n = len(K); c = Counter(K); fails = []
if c["HERO"] / n < .40: fails.append(f"hero in only {c['HERO']}/{n} shots ({c['HERO']/n:.0%}) - need >= 40%")
if c["WIDE"] / n > .15: fails.append(f"{c['WIDE']}/{n} wide shots ({c['WIDE']/n:.0%}) - max 15%")
order = sorted(range(n), key=lambda i: (S[i][0], S[i][1], S[i][2]))
run = []
for i in order:
    run = run + [i + 1] if K[i] == "WIDE" else []
    if len(run) == 3: fails.append(f"3 wide shots in a row: {run}")
for p in sorted({s[0] for s in S}):
    ids = [i for i in range(n) if S[i][0] == p]
    if sum(bool(re.search(r"\bmap\b", S[i][3], re.I)) for i in ids) > 1: fails.append(f"{p}: more than one map")
    if not any(K[i] == "HERO" and CLOSE.search(S[i][3]) for i in ids) and p != "c00" and any(K[i] == "HERO" for i in ids):
        fails.append(f"{p}: no close-up of the hero")
print(f"{n} shots: " + ", ".join(f"{k} {c[k]} ({c[k]/n:.0%})" for k in ("HERO", "PEOPLE", "DETAIL", "WIDE")))
for f in fails: print("FAIL", f)
print("PASS" if not fails else f"FAIL: {len(fails)}"); sys.exit(1 if fails else 0)
