import json,numpy as np,soundfile as sf
F=json.load(open('tools/plague/ep11_timeline_fast.json'));LW=json.load(open('out/linewords.json'))
KEEP={'C04':[(0,5),(7,11)],'L07':[(0,1),(9,11)],'L26':[(0,2),(10,16)],'A03':[(0,9)]}
LW2={};anch=[(0,0)];shift=0;prev_old_end=None
for v in F['vo']:
    f=v['file'];lid=f.split('/')[-1][:-4];nf=f.replace('/vo_fast/','/vo_fast2/')
    x,sr=sf.read(f);w=LW[f];d0=len(x)/sr
    if lid in KEEP:
        parts=[];nw=[];pos=0.0
        for a,b in KEEP[lid]:
            s=max(0,w[a][1]-0.08, (w[a-1][2] if a>0 else 0))
            e=(min(w[b][2]+0.25,w[b+1][1]-0.02) if b+1<len(w) else d0)
            seg=x[int(s*sr):int(e*sr)]
            fade=int(.02*sr);seg=seg.copy();seg[:fade]*=np.linspace(0,1,fade);seg[-fade:]*=np.linspace(1,0,fade)
            if parts: parts.append(np.zeros(int(.2*sr)));pos+=.2
            for k in range(a,b+1): nw.append([w[k][0],w[k][1]-s+pos,w[k][2]-s+pos])
            parts.append(seg);pos+=len(seg)/sr
        y=np.concatenate(parts)
    else: y=x;nw=w
    sf.write(nf,y,sr);d1=len(y)/sr
    t_old=v['t'];t_new=t_old+shift
    anch+=[(t_old,t_new),(t_old+d0,t_new+d1)]
    shift+=d1-d0
    v['file']=nf;v['t']=round(t_new,3);LW2[nf]=nw
dur=F['duration']+shift;anch.append((F['duration'],dur))
a=np.array(anch);M=lambda t:float(np.interp(t,a[:,0],a[:,1]))
for m in F['music']:
    m['t0']=round(M(m['t0']),3)
    if m['t1']!='ALL': m['t1']=round(M(m['t1']),3)
for s in F['shots']+F['texts']:
    s['t0']=round(M(s['t0']),3); s['t1']=round(M(s['t1']),3)
for s in F['sfx']:
    s['t']=round(M(s['t']),3)
    if 'd' in s.get('args',{}) and s['args']['d']>100: s['args']['d']=round(dur,3)
F['duration']=round(dur,3)
json.dump(F,open('tools/plague/ep11_timeline_trim.json','w'),indent=1);json.dump(LW2,open('out/linewords2.json','w'))
print('saved',round(-shift,1),'s; new duration',round(dur,1))
