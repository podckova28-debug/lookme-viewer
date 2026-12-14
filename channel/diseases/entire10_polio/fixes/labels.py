import json,math,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FONT='/home/user/lookme-viewer/channel/diseases/fonts/CaveatBrush-Regular.ttf'
SRC='assets/plague/ep10/frames/'
# name: (src, text, text_xy(center), arrow_from, arrow_to, bend)
S={
 'c04a_L':('c04a','yes, this is polio',(417,477),(870,120),(712,170),-.3),
 'd02a_L':('d02a','a million of him\nfit across a pin head',(930,650),(660,630),(535,603),-.3),
 'c08a_L':('c08a','just visiting',(836,580),(380,250),(565,250),-.3),
 'c11a_L':('c11a','clean water',(1159,55),(1080,140),(1010,215),.3),
 'c13a_L':('c13a','totally harmless',(969,53),(860,120),(690,150),-.3),
 'c16a_L':('c16a','his big city debut',(330,640),(480,480),(585,360),-.3),
 'c19a_L':('c19a','one dime',(1060,120),(950,140),(805,185),.3),
 'c24a_L':('c24a','his own dead virus',(1100,690),(1080,110),(1060,470),-.2),
 'c27a_L':('c27a','only 1 of 3 types left',(230,60),(470,140),(640,240),-.3),
 'c29a_L':('c29a','ramps: thanks, polio',(250,700),(330,650),(470,560),-.3),
 'c31a_L':('c31a','almost gone',(1080,110),(450,270),(640,200),-.3),
 'c01c_L':('c01c','millions of children',(250,60),(240,170),(255,330),.3),
 'c02a_L':('c02a','millions of children',(820,650),(900,600),(980,470),.3),
 'c18b_L':('c18b','millions of dimes',(378,240),(950,140),(780,220),.3),
 'c23a_L':('c23a','beaten by a dead virus',(811,157),(470,130),(600,320),-.3),
 'c26a_L':('c26a','two drops',(680,90),(700,130),(775,390),.15),
 'c32a_L':('c32a','not gone yet',(1183,251),(880,520),(775,390),.3),
 'c33a_L':('c33a','next: typhus',(900,330),(880,320),(720,330),-.3),
}
SS=4
def _stroke(d,pts,w,col):
    d.line(pts,fill=col,width=w)
    r=w/2
    for x,y in pts: d.ellipse((x-r,y-r,x+r,y+r),fill=col)
def arrow(d,p0,p1,bend,w=5):
    (x0,y0),(x1,y1)=[(x*SS,y*SS) for x,y in (p0,p1)]
    mx,my=(x0+x1)/2,(y0+y1)/2; dx,dy=x1-x0,y1-y0
    cx,cy=mx-dy*bend,my+dx*bend
    pts=[((1-t)**2*x0+2*(1-t)*t*cx+t*t*x1,(1-t)**2*y0+2*(1-t)*t*cy+t*t*y1) for t in [i/120 for i in range(121)]]
    tx,ty=pts[-1][0]-pts[-6][0],pts[-1][1]-pts[-6][1];ang=math.atan2(ty,tx);L=22*SS
    heads=[[(x1,y1),(x1-L*math.cos(ang-s),y1-L*math.sin(ang-s))] for s in (0.45,-0.45)]
    for ww,col in ((w+6,(255,255,255,230)),(w,(20,18,16,255))):
        _stroke(d,pts,ww*SS,col)
        for h in heads: _stroke(d,h,ww*SS,col)
def draw(name):
    src,txt,(tx,ty),a0,a1,b=S[name]
    im=Image.open(SRC+src+'.jpg').convert('RGBA');W,H=im.size
    A=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));arrow(ImageDraw.Draw(A),a0,a1,b)
    A=A.resize((W,H),Image.LANCZOS)
    T=Image.new('RGBA',(W*SS,H*SS),(0,0,0,0));d=ImageDraw.Draw(T)
    f=ImageFont.truetype(FONT,58*SS)
    d.multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=(255,255,255,235),stroke_width=7*SS,stroke_fill=(255,255,255,235),spacing=4*SS)
    d.multiline_text((tx*SS,ty*SS),txt,font=f,anchor='mm',align='center',fill=(20,18,16,255),spacing=4*SS)
    T=T.resize((W,H),Image.LANCZOS)
    im=Image.alpha_composite(Image.alpha_composite(im,A),T).convert('RGB');im.save(SRC+name+'.jpg',quality=95);return im
if __name__=='__main__':
    names=sys.argv[1:] or list(S)
    ims=[draw(n) for n in names]
    from PIL import Image as I
    for k in range(0,len(ims),4):
        s=I.new('RGB',(1344*2,752*2),'white')
        for j,im in enumerate(ims[k:k+4]): s.paste(im,((j%2)*1344,(j//2)*752))
        s.save(f'qc/lab{k//4}.jpg',quality=85)
