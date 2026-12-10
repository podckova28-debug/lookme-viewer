# usage: python3 dl.py "idx:HHMMSS:jobid" ...  -> downloads f{idx:03d}.png and records it in jobs.json
import json, sys, subprocess, os
J = json.load(open('jobs.json')) if os.path.exists('jobs.json') else {}
J = {str(k): v for k, v in J.items()}
for a in sys.argv[1:]:
    i, ts, jid = a.split(':')
    url = f"https://d8j0ntlcm91z4.cloudfront.net/user_35NOdNk1NKtyC7RbzyCbNu39KlI/hf_20261210_{ts}_{jid}.png"
    out = f"f{int(i):03d}.png"
    r = subprocess.run(["curl", "-sf", "-o", out, url])
    if r.returncode: print("FAIL", i); continue
    J[str(int(i))] = jid
json.dump(J, open('jobs.json', 'w'), indent=0)
print(len(J), "frames recorded")
