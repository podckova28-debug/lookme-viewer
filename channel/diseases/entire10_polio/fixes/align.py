import json,re
F=json.load(open('tools/plague/ep10_timeline_fast2.json'));LW=json.load(open('out/linewords.json'))
W=[]
for v in F['vo']: W+=[(w[0],v['t']+w[1]) for w in LW[v['file']]]
STOP=set('the a an of and in on to is it his he her was for by from with at as more than only just one two'.split())
num={'1':'one','2':'two','1400':'1400'}
def toks(s): return [x for x in (re.sub(r'[^a-z0-9]','',y.lower()) for y in s.split()) if x]
S=F['shots']; changes=[]
for c in F['texts']:
    if c['text'].isupper() or c['text'] in ('SUBSCRIBE',): continue
    q=toks(c['text']); key=[x for x in q if x not in STOP] or q
    win=[(i,t) for i,(w,t) in enumerate(W) if c['t0']-4<=t<=c['t0']+12]
    # score: first position where >=1 key word matches, preferring 2 consecutive matches
    best=None
    for k in key:
        hit=[t for i,t in win if W[i][0]==k]
        if hit: best=(1,hit[0]); break
    if not best: continue
    t=best[1]; d=t-c['t0']
    si=min(range(len(S)),key=lambda k:abs(S[k]['t0']-c['t0']))
    if abs(S[si]['t0']-c['t0'])>0.7: continue
    if d>1.2 or d<-1.5: changes.append((si,c,t-0.3))
for si,c,nt in changes:
    lo=S[si-1]['t0']+1.6 if si>0 else 0; hi=S[si]['t1']-1.6
    nt=min(max(nt,lo),hi)
    print(f"{S[si]['img']:6} {c['text'][:34]:34} {S[si]['t0']:7.1f} -> {nt:7.1f}")
    dt=nt-S[si]['t0']; S[si]['t0']=round(nt,3)
    if si>0: S[si-1]['t1']=round(nt,3)
    c['t1']=round(c['t1']+dt,3); c['t0']=round(nt+0.2,3)
json.dump(F,open('tools/plague/ep10_timeline_fast3.json','w'),indent=1)
sh=sorted(s['t1']-s['t0'] for s in S); print('min shot',round(sh[0],2),'max',round(sh[-1],2))
