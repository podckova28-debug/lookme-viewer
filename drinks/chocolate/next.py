# print JSON for the next N frames not yet in frames/urls.txt or frames/pending.txt
import sys,json; from shots import prompt, SHOTS
N=int(sys.argv[1]) if len(sys.argv)>1 else 8
done=set()
for f in ("frames/urls.txt","frames/pending.txt"):
    try: done|={int(l.split()[0]) for l in open(f) if l.strip() and not l.startswith('#')}
    except FileNotFoundError: pass
from shots import SKIP_GEN
todo=[i for i in range(1,len(SHOTS)+1) if i not in done and i not in SKIP_GEN][:N]
print(json.dumps([{"index":i,"params":{"model":"gpt_image_2_6","aspect_ratio":"16:9","use_unlim":False,"use_case":"illustration","prompt":prompt(i)}} for i in todo]))
