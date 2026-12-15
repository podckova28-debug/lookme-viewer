import math
from PIL import Image,ImageDraw,ImageFont
U='entire10_polio/upload/';FD='fonts/'
SS=3;W,H=1280,720
def hand(sz): return ImageFont.truetype(FD+'CaveatBrush-Regular.ttf',sz*SS)
def mark(sz): return ImageFont.truetype(FD+'PermanentMarker-Regular.ttf',sz*SS)
def arrow(d,p0,p1,bend,w,col):
    (x0,y0),(x1,y1)=[(x*SS,y*SS) for x,y in (p0,p1)];mx,my=(x0+x1)/2,(y0+y1)/2;dx,dy=x1-x0,y1-y0;cx,cy=mx-dy*bend,my+dx*bend
    pts=[((1-t)**2*x0+2*(1-t)*t*cx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1) for t in [i/150 for i in range(151)]]
    def st(p):
        d.line(p,fill=col,width=w*SS);r=w*SS/2
        for x,y in p: d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    st(pts);ang=math.atan2(pts[-1][1]-pts[-10][1],pts[-1][0]-pts[-10][0]);L=34*SS
    for s in (.5,-.5): st([(x1,y1),(x1-L*math.cos(ang-s),y1-L*math.sin(ang-s))])
def crop(f,box,h,wipe=None):
    im=Image.open(U+f).convert('RGB')
    if wipe: ImageDraw.Draw(im).rectangle(wipe,fill='white')
    im=im.crop(box);return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
def finish(c,name):
    c.resize((W,H),Image.LANCZOS).save(f'entire10_polio/upload/{name}',quality=93)
# 1: summer -> iron lung
c=Image.new('RGB',(W*SS,H*SS),'white');d=ImageDraw.Draw(c)
v=crop('thumb_1_summercold.jpg',(0,0,680,720),720*SS,(470,50,800,175));vs=v.resize((v.width*640//720,640*SS),Image.LANCZOS);c.paste(vs,(0,80*SS))
il=crop('thumb_3_vacation.jpg',(0,180,790,720),470*SS,(700,190,850,305));c.paste(il,((W-12)*SS-il.width,(H-10)*SS-il.height))
arrow(d,(560,220),(820,250),-.3,9,(200,30,30))
d.text((690*SS,140*SS),'one swim',font=hand(96),anchor='mm',fill=(20,18,16))
finish(c,'thumb_5_oneswim.jpg')
# 2: villain + big POLIO
c=Image.new('RGB',(W*SS,H*SS),'white');d=ImageDraw.Draw(c)
c.paste(v,(0,0))
d.text((960*SS,300*SS),'POLIO',font=mark(170),anchor='mm',fill=(200,30,30))
d.text((960*SS,470*SS),'he loved summer',font=hand(84),anchor='mm',fill=(20,18,16))
arrow(d,(745,425),(600,330),.3,7,(20,18,16))
finish(c,'thumb_6_polio.jpg')
