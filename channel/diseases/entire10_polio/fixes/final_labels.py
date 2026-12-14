import math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import labels as Lb
from variants import stroke,arrow_pts,SS
def short(a0,a1,L=95):
    dx,dy=a1[0]-a0[0],a1[1]-a0[1];n=math.hypot(dx,dy)
    return a0 if n<=L else a0, (a0[0]+dx*L/n,a0[1]+dy*L/n)
def render(name):
    src,txt,(tx,ty),a0,a1,b=Lb.S[name]
    f=ImageFont.truetype(Lb.FONT,60*SS)
    bb=ImageDraw.Draw(Image.new('L',(10,10))).multiline_textbbox((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',spacing=4*SS)
    x0,y0,x1,y1=[v/SS for v in bb]
    # direction from text centre to target
    dx,dy=a1[0]-tx,a1[1]-ty;n=math.hypot(dx,dy);ux,uy=dx/n,dy/n
    # leave the text box along that direction, plus a gap
    t=min((x1-tx)/abs(ux) if ux else 1e9,(y1-ty)/abs(uy) if uy else 1e9)
    s0=(tx+ux*(t+16),ty+uy*(t+16))
    rem=math.hypot(a1[0]-s0[0],a1[1]-s0[1])
    Lr=max(45,min(85,rem-70))      # stop well before the subject
    a0,a1=s0,(s0[0]+ux*Lr,s0[1]+uy*Lr)
    im=Image.open(Lb.SRC+src+'.jpg').convert('RGBA');W,H=im.size
    ink=(20,18,16,255)
    lay=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(lay)
    pts,heads=arrow_pts(a0,a1,b*1.2);w=5*SS
    stroke(d,pts,w,ink);[stroke(d,h,w,ink) for h in heads]
    d.multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=ink,spacing=4*SS)
    # separate layers for animation: arrow and text, each with its own glow
    def glowed(L):
        L=L.resize((W,H),Image.LANCZOS)
        a=L.split()[3].filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(8))
        g=Image.new('RGBA',(W,H),(255,250,236,0));g.putalpha(a)
        return Image.alpha_composite(g,L)
    LA=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));da=ImageDraw.Draw(LA)
    stroke(da,pts,w,ink);[stroke(da,h,w,ink) for h in heads]
    LT=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));ImageDraw.Draw(LT).multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=ink,spacing=4*SS)
    GA,GT=glowed(LA),glowed(LT)
    import os,json;os.makedirs('assets/plague/ep10/ov',exist_ok=True)
    GA.save(f'assets/plague/ep10/ov/{name}_arrow.png');GT.save(f'assets/plague/ep10/ov/{name}_text.png')
    meta=json.load(open('assets/plague/ep10/ov/meta.json')) if os.path.exists('assets/plague/ep10/ov/meta.json') else {}
    meta[name]={'src':src,'a0':list(a0),'a1':list(a1),'tc':[tx,ty],'size':[W,H]}
    json.dump(meta,open('assets/plague/ep10/ov/meta.json','w'))
    out=Image.alpha_composite(Image.alpha_composite(im,GA),GT).convert('RGB');out.save(Lb.SRC+name+'.jpg',quality=95);return out
if __name__=='__main__':
    ims=[render(n) for n in Lb.S]
    for k in range(0,len(ims),6):
        s=Image.new('RGB',(1344*2,752*3),'white')
        for j,im in enumerate(ims[k:k+6]): s.paste(im,((j%2)*1344,(j//2)*752))
        s.resize((1344,1128),Image.LANCZOS).save(f'qc/fin{k//6}.jpg',quality=90)
