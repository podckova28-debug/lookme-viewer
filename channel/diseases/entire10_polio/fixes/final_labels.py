import math,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import labels as Lb
from variants import stroke,arrow_pts,SS
def short(a0,a1,L=95):
    dx,dy=a1[0]-a0[0],a1[1]-a0[1];n=math.hypot(dx,dy)
    return a0 if n<=L else a0, (a0[0]+dx*L/n,a0[1]+dy*L/n)
def render(name):
    src,txt,(tx,ty),a0,a1,b=Lb.S[name]
    a0,a1=short(a0,a1)
    im=Image.open(Lb.SRC+src+'.jpg').convert('RGBA');W,H=im.size
    ink=(20,18,16,255)
    lay=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(lay)
    pts,heads=arrow_pts(a0,a1,b*1.2);w=5*SS
    stroke(d,pts,w,ink);[stroke(d,h,w,ink) for h in heads]
    f=ImageFont.truetype(Lb.FONT,60*SS)
    d.multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=ink,spacing=4*SS)
    lay=lay.resize((W,H),Image.LANCZOS)
    a=lay.split()[3].filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(8))
    g=Image.new('RGBA',(W,H),(255,250,236,0));g.putalpha(a.point(lambda v:min(255,int(v*1.0))));im=Image.alpha_composite(im,g)
    out=Image.alpha_composite(im,lay).convert('RGB');out.save(Lb.SRC+name+'.jpg',quality=95);return out
if __name__=='__main__':
    ims=[render(n) for n in Lb.S]
    for k in range(0,len(ims),6):
        s=Image.new('RGB',(1344*2,752*3),'white')
        for j,im in enumerate(ims[k:k+6]): s.paste(im,((j%2)*1344,(j//2)*752))
        s.resize((1344,1128),Image.LANCZOS).save(f'qc/fin{k//6}.jpg',quality=90)
