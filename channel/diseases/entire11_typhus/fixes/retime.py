import json,subprocess,numpy as np,soundfile as sf
T=json.load(open('tools/plague/ep11_timeline.json'))
T0=json.load(open("tools/plague/ep11_timeline.json"))["duration"]
TEMPO=1.12; MAXP=0.30; GAP=0.45
def trim(x,sr):
    e=np.convolve(np.abs(x),np.ones(int(sr*.02))/int(sr*.02),'same'); q=e<.01
    out=[];i=0;n=len(x);mp=int(MAXP*sr)
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            if i>0 and j<n and j-i>mp: out.append(x[i:i+mp//2]); out.append(x[j-mp//2:j])
            else: out.append(x[i:j])
            i=j
        else:
            j=i
            while j<n and not q[j]: j+=1
            out.append(x[i:j]); i=j
    return np.concatenate(out)
old=[];new=[];t=T['vo'][0]['t'];anch=[(0,0)]
for k,v in enumerate(T['vo']):
    f=v['file']; nf=f.replace('/vo/','/vo_fast/')
    x,sr=sf.read(f); x=x if x.ndim==1 else x.mean(1)
    sf.write('tmp.wav',trim(x,sr),sr)
    subprocess.run(['ffmpeg','-v','error','-y','-i','tmp.wav','-filter:a',f'atempo={TEMPO}',nf],check=True)
    d0=sf.info(f).duration; d1=sf.info(nf).duration
    s0=v['t']
    if k>0:
        g0=s0-pe0; t=pE+(min(g0,GAP) if g0<2 else g0*0.5)
    anch+= [(s0,t),(s0+d0,t+d1)]
    v['file']=nf; v['t']=round(t,3); pe0=s0+d0; pE=t+d1
tail=T['duration']-pe0; newdur=pE+min(tail,6)
anch.append((T['duration'],newdur))
a=np.array(anch); M=lambda x: float(np.interp(x,a[:,0],a[:,1]))
for s in T['shots']: s['t0']=round(M(s['t0']),3); s['t1']=round(M(s['t1']),3)
for s in T['texts']: s['t0']=round(M(s['t0']),3); s['t1']=round(M(s['t1']),3)
for s in T['sfx']:
    s['t']=round(M(s['t']),3)
    if 'd' in s.get('args',{}) and s['args']['d']>100: s['args']['d']=round(newdur,3)
for m in T['music']:
    m['t0']=round(M(m['t0']),3)
    if m['t1']!='ALL': m['t1']=round(M(m['t1']),3)
T['duration']=round(newdur,3)
json.dump(T,open('tools/plague/ep11_timeline_fast.json','w'),indent=1)
print('old',T0,'new',round(newdur,1),'tail',round(tail,1))
sh=sorted(s['t1']-s['t0'] for s in T['shots']); print('shot len min/avg/max',round(sh[0],2),round(sum(sh)/len(sh),2),round(sh[-1],2))
