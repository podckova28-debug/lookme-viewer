# usage: setu.py "n stamp_jobid" ... -> replace frame n in frames/urls.txt (old line kept in frames/old_urls.txt)
import sys
f='frames/urls.txt'; L=open(f).read().splitlines(); old=open('frames/old_urls.txt','a')
for a in sys.argv[1:]:
    n=a.split()[0]; keep=[]
    for l in L:
        if l.split()[:1]==[n]: old.write(l+'\n')
        else: keep.append(l)
    L=keep+[a]
open(f,'w').write('\n'.join(L)+'\n')
