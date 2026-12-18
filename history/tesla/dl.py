# usage: python3 dl.py N stamp_jobid [N stamp_jobid ...]  -> frames/fNNN.png, frames/jpg/fNNN.jpg, urls.txt, jobs.txt
import sys, subprocess, os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)) + "/frames/"
a = sys.argv[1:]
U = {int(l.split()[0]): l.split()[1] for l in open(D + "urls.txt")} if os.path.exists(D + "urls.txt") else {}
for n, s in zip(a[::2], a[1::2]):
    n = int(n); f = D + f"f{n:03d}.png"
    subprocess.run(["curl", "-s", "-o", f, f"https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI/hf_{s}.png"], check=True)
    Image.open(f).convert("RGB").save(D + f"jpg/f{n:03d}.jpg", quality=92); U[n] = s
open(D + "urls.txt", "w").write("".join(f"{n} {U[n]}\n" for n in sorted(U)))
open(D + "jobs.txt", "w").write("".join(f"{n} {U[n].split('_', 2)[2]}\n" for n in sorted(U)))
print(len(U), "frames recorded")
