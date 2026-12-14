# apply per-frame fixes: FIX = {frame: (new_desc or None, new_note or None)}; rewrites the P block of shots.py
import importlib, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shots
def apply(FIX):
    S = [list(x) for x in shots.SHOTS]
    for k, (d, n) in FIX.items():
        if d is not None: S[k - 1][2] = d
        if n is not None: S[k - 1][3] = n
    out = []
    for p in range(9):
        out.append(f"P[{p}] = [")
        out += [f" ({s[2]!r}, {s[3]!r})," for s in S if s[0] == p]
        out.append("]")
    src = open(shots.__file__).read()
    a = src.index("P[0] = ["); b = src.index("REUSE = {}")
    open(shots.__file__, "w").write(src[:a] + "\n".join(out) + "\n" + src[b:])
