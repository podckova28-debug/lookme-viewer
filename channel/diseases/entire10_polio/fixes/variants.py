import math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import labels as Lb
SS=4;FONT=Lb.FONT
def stroke(d,pts,w,col):
    d.line(pts,fill=col,width=w);r=w/2
    for x,y in pts: d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def arrow_pts(p0,p1,bend):
    (x0,y0),(x1,y1)=[(x*SS,y*SS) for x,y in (p0,p1)];mx,my=(x0+x1)/2,(y0+y1)/2;dx,dy=x1-x0,y1-y0;cx,cy=mx-dy*bend,my+dx*bend
    pts=[((1-t)**2*x0+2*(1-t)*t*cx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1) for t in [i/120 for i in range(121)]]
    ang=math.atan2(pts[-1][1]-pts[-8][1],pts[-1][0]-pts[-8][0]);L=20*SS
    return pts,[[(x1,y1),(x1-L*math.cos(ang-s),y1-L*math.sin(ang-s))] for s in (0.5,-0.5)]
def render(name,mode):
    src,txt,(tx,ty),a0,a1,b=Lb.S[name]
    im=Image.open(Lb.SRC+src+'.jpg').convert('RGBA');W,H=im.size
    ink=(20,18,16,255) if mode!='white' else (255,252,245,255)
    lay=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(lay)
    pts,heads=arrow_pts(a0,a1,b);w=5*SS
    stroke(d,pts,w,ink);[stroke(d,h,w,ink) for h in heads]
    f=ImageFont.truetype(FONT,60*SS)
    d.multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=ink,spacing=4*SS)
    lay=lay.resize((W,H),Image.LANCZOS)
    if mode=='glow':   # soft light glow behind black ink
        a=lay.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(7))
        g=Image.new('RGBA',(W,H),(255,250,235,0));g.putalpha(a.point(lambda v:int(v*.75)));im=Image.alpha_composite(im,g)
    if mode=='white':  # soft dark shadow behind white ink
        a=lay.split()[3].filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(6))
        g=Image.new('RGBA',(W,H),(0,0,0,0));g.putalpha(a.point(lambda v:int(v*.7)));im=Image.alpha_composite(im,g)
    return Image.alpha_composite(im,lay).convert('RGB')
names=['c04a_L','c19a_L']
rows=[]
for mode in ('plain','glow','white'):
    rows.append([render(n,mode) for n in names])
s=Image.new('RGB',(1344*2,752*3),'white')
for r,row in enumerate(rows):
    for c,im in enumerate(row): s.paste(im,(c*1344,r*752))
s.resize((1344,1128),Image.LANCZOS).save('qc/variants.jpg',quality=92)
for r,mode in enumerate(('plain','glow','white')): rows[r][0].save(f'qc/var_{mode}.jpg',quality=92)
