import json,difflib,numpy as np
O=json.load(open('tools/plague/ep10_timeline.json'));F=json.load(open('tools/plague/ep10_timeline_fast.json'))
LW=json.load(open('out/linewords.json'))
import soundfile as sf
anch=[(0.0,0.0)]
for vo,vf in zip(O['vo'],F['vo']):
    a=LW[vo['file']];b=LW[vf['file']]
    sm=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False)
    anch.append((vo['t'],vf['t']))
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            wa=a[blk.a+k];wb=b[blk.b+k]
            anch.append((vo['t']+wa[1],vf['t']+wb[1])); anch.append((vo['t']+wa[2],vf['t']+wb[2]))
    d0=sf.info(vo['file']).duration;d1=sf.info(vf['file']).duration
    anch.append((vo['t']+d0,vf['t']+d1))
anch.append((O['duration'],F['duration']))
anch=sorted(set(anch)); a=np.array(anch)
# enforce monotonic
keep=[0]
for i in range(1,len(a)):
    if a[i,0]>a[keep[-1],0] and a[i,1]>a[keep[-1],1]: keep.append(i)
a=a[keep]
M=lambda x: float(np.interp(x,a[:,0],a[:,1]))
dr=[]
for so,sf_ in zip(O['shots'],F['shots']): dr.append(('shot',so['img'],round(M(so['t0'])-sf_['t0'],2)))
for so,sf_ in zip(O['texts'],F['texts']): dr.append(('text',so['text'][:30],round(M(so['t0'])-sf_['t0'],2)))
dr.sort(key=lambda r:-abs(r[2])); print(dr[:12]); print('max',max(abs(r[2]) for r in dr))
# write corrected timeline
G=json.loads(json.dumps(F))
for so,s in zip(O['shots'],G['shots']): s['t0']=round(M(so['t0']),3); s['t1']=round(M(so['t1']),3)
for so,s in zip(O['texts'],G['texts']): s['t0']=round(M(so['t0']),3); s['t1']=round(M(so['t1']),3)
for so,s in zip(O['sfx'],G['sfx']): s['t']=round(M(so['t']),3)
json.dump(G,open('tools/plague/ep10_timeline_fast2.json','w'),indent=1)
