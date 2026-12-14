import json
F=json.load(open('tools/plague/ep10_timeline_fast3.json'));S=F['shots'];X=F['texts']
S[40]['t1']=188.0
S[41]['t0']=188.0; S[43]['t0']=191.3; S[42]['t0']=194.6
S[61]['t0']=304.4; S[62]['t0']=297.3
S.sort(key=lambda s:s['t0'])
for a,b in zip(S,S[1:]): a['t1']=b['t0']
tx={x['text']:x for x in X}
for name,t in [('The March of Dimes, 1938',188.2),('Send a dime',191.5),('Millions of dimes',194.8),('1988: 350,000 cases a year',297.5),('Door to door, village to village',304.6)]:
    x=tx[name]; x['t1']=t+(x['t1']-x['t0']); x['t0']=t
X.sort(key=lambda x:x['t0'])
for a,b in zip(X,X[1:]):
    if a['t1']>b['t0']-0.15: a['t1']=round(b['t0']-0.15,3)
json.dump(F,open('tools/plague/ep10_timeline_fast3.json','w'),indent=1)
sh=sorted(s['t1']-s['t0'] for s in S); print('shots min',round(sh[0],2)); print('text min',round(min(x['t1']-x['t0'] for x in X),2))
print([(x['text'],round(x['t1']-x['t0'],2)) for x in X if x['t1']-x['t0']<1.5])
