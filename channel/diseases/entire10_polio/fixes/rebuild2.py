import json,re
B=json.load(open('tools/plague/ep10_beats.json')); F=json.load(open('tools/plague/ep10_timeline_fast2b.json'))
LW=json.load(open('out/linewords2.json'))
import soundfile as sf
ANCH={1:'by the next',2:'by evening',4:'that summer',6:'they kept',9:'one of the smallest',12:'you swallow',13:'most of the time',
15:'he slips',18:'the muscles they',20:'shows a priest',22:'the infection was',26:'a headache',28:'the paralysis',
30:'without help',36:'more than 2',37:'families fled',40:'after a swim',41:'but in 1938',43:'a comedian',42:'americans mailed',
46:'it changed the',47:'pulling',51:'killed it',53:'they lined',55:'asked who',59:'given by mouth',60:'the soviet',
61:'the world launched',62:None,67:'polio survivors',70:'a few dozen',71:'and where vaccination',
75:'a president',76:'he was beaten',77:'a sugar cube',78:'and he isnt'}
ORDER={61:62,62:61,42:43,43:42}   # swap positions within beat
norm=lambda s:[re.sub(r'[^a-z0-9]','',w.lower()) for w in s.split()]
vo_by=[v for v in F['vo']]; vi=0
shots=[];texts=[];sfx=[x for x in F['sfx'] if x['kind'] in('drone','wind')]
beats=B['beats']; starts=[]
# beat start times
for k,b in enumerate(beats):
    if 'vo' in b:
        v=vo_by[vi]; vi+=1; b['_v']=v; b['_t0']=v['t']-0.3; b['_d']=sf.info(v['file']).duration
    else: b['_v']=None
for k,b in enumerate(beats):
    if b['_v'] is None: b['_t0']=beats[k-1]['_v']['t']+beats[k-1]['_d']+0.15 if k>0 else 0
for k,b in enumerate(beats): b['_t1']=beats[k+1]['_t0'] if k+1<len(beats) else F['duration']
beats[0]['_t0']=0
n=0
for b in beats:
    sh=list(b['shots']); idx=list(range(n,n+len(sh))); n+=len(sh)
    # reorder
    order=idx[:]
    for i,j in ORDER.items():
        if i in idx and j in idx: pass
    if 61 in idx: order=[62,61]
    if 42 in idx: order=[41,43,42]
    if 9 in idx: order=[10,9]
    byi=dict(zip(idx,sh))
    W=[(w[0],b['_v']['t']+w[1]) for w in LW[b['_v']['file']]] if b['_v'] else []
    ws=[w for w,_ in W]
    times=[]
    for p,i in enumerate(order):
        if p==0: times.append(b['_t0']); continue
        a=ANCH.get(i); t=None
        if a:
            q=norm(a)
            for s in range(len(ws)-len(q)+1):
                if ws[s:s+len(q)]==q: t=W[s][1]-0.25; break
            if t is None: print('NOT FOUND',i,a)
        times.append(t)
    # fill None evenly
    tt=times+[b['_t1']]
    for p in range(1,len(order)):
        if tt[p] is None:
            q=p
            while tt[q] is None: q+=1
            for r in range(p,q): tt[r]=tt[p-1]+(tt[q]-tt[p-1])*(r-p+1)/(q-p+1)
    for p,i in enumerate(order):
        s=byi[i]; t0=tt[p]; t1=tt[p+1]
        o={k:v for k,v in s.items() if k not in('w','sfx','text')}
        o['from']=o['from'][:2]+[min(o['from'][2],1.12)]; o['to']=o['to'][:2]+[min(o['to'][2],1.15)]
        o['t0']=round(t0,3); o['t1']=round(t1,3); shots.append(o)
        for e in s.get('sfx',[]): sfx.append({**{k:v for k,v in e.items() if k!='at'},'t':round(t0+e.get('at',0),3)})
        tx=s.get('text'); tx=[tx] if isinstance(tx,dict) else (tx or [])
        for x in tx:
            at=x.get('at',.2); texts.append({**{k:v for k,v in x.items() if k not in('at','len')},'t0':round(t0+at,3),'t1':round(t0+at+min(x.get('len',99),t1-t0-at-.15),3)})
G=dict(F); G['shots']=shots; G['texts']=texts; G['sfx']=sfx
json.dump(G,open('tools/plague/ep10_timeline_fast5.json','w'),indent=1)
L=sorted((s['t1']-s['t0'],s['img']) for s in shots); print(len(shots),'min',L[:4],'max',L[-3:])
