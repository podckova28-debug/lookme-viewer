import math,numpy as np
from PIL import Image,ImageDraw,ImageFont
U='entire10_polio/upload/';FD='fonts/';SS=3;W,H=1280,720
INK=(20,18,16);RED=(196,30,30)
def hand(sz): return ImageFont.truetype(FD+'CaveatBrush-Regular.ttf',sz*SS)
def mark(sz): return ImageFont.truetype(FD+'PermanentMarker-Regular.ttf',sz*SS)
def arrow(d,p0,p1,bend,w,col):
    (x0,y0),(x1,y1)=[(x*SS,y*SS) for x,y in (p0,p1)];mx,my=(x0+x1)/2,(y0+y1)/2;dx,dy=x1-x0,y1-y0;cx,cy=mx-dy*bend,my+dx*bend
    pts=[((1-t)**2*x0+2*(1-t)*t*cx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1) for t in [i/150 for i in range(151)]]
    def st(p):
        d.line(p,fill=col,width=w*SS);r=w*SS/2
        for x,y in p: d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    st(pts);ang=math.atan2(pts[-1][1]-pts[-12][1],pts[-1][0]-pts[-12][0]);L=36*SS
    for s in (.5,-.5): st([(x1,y1),(x1-L*math.cos(ang-s),y1-L*math.sin(ang-s))])
def cut(f,box,wipe=None):
    im=Image.open(U+f).convert('RGB')
    if wipe:
        for w in wipe: ImageDraw.Draw(im).rectangle(w,fill='white')
    im=im.crop(box);a=np.array(im).astype(int);m=(a.sum(2)<735)
    ys,xs=np.where(m);return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
villain=cut('thumb_1_summercold.jpg',(0,0,700,720),[(470,40,820,180)])
lung=cut('thumb_3_vacation.jpg',(0,0,860,720),[(690,150,860,310)])
print(villain.size,lung.size)
def place(c,im,h,x,bottom=True,y=None):
    r=im.resize((int(im.width*h/im.height)*SS,h*SS),Image.LANCZOS)
    yy=(H*SS-r.height) if bottom else y*SS
    c.paste(r,(x*SS,yy));return (x,yy//SS,x+r.width//SS,yy//SS+h)
# A: one swim
c=Image.new('RGB',(W*SS,H*SS),'white');d=ImageDraw.Draw(c)
vb=place(c,villain,560,40)
lb=place(c,lung,480,0)  # temp to get size
c=Image.new('RGB',(W*SS,H*SS),'white');d=ImageDraw.Draw(c)
vb=place(c,villain,560,40)
lw=lb[2]-lb[0];lb=place(c,lung,480,W-40-lw,False,H-30-480)
d.text((800*SS,80*SS),'one swim',font=hand(100),anchor='mm',fill=INK)
arrow(d,(590,250),(lb[0]+lw*0.45,lb[1]-20),-.22,10,RED)
c.resize((W,H),Image.LANCZOS).save(U+'thumb_5_oneswim.jpg',quality=93)
# B: POLIO
c=Image.new('RGB',(W*SS,H*SS),'white');d=ImageDraw.Draw(c)
vb=place(c,villain,650,20)
d.text((965*SS,250*SS),'POLIO',font=mark(160),anchor='mm',fill=RED)
d.text((965*SS,420*SS),'he loved summer',font=hand(88),anchor='mm',fill=INK)
arrow(d,(770,470),(vb[2]-10,560),-.3,8,INK)
c.resize((W,H),Image.LANCZOS).save(U+'thumb_6_polio.jpg',quality=93)
