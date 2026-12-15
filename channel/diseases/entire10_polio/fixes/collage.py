import math,numpy as np,cv2,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,'/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad')
from thumbs2 import cut,arrow,hand,mark,INK,RED,U
C='/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/cut/'
W,H=1280,720
def sticker(path,h,rot=0,border=10,fade=1.0):
    im=Image.open(path).convert('RGBA');im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    pad=border+20;c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0));c.paste(im,(pad,pad),im)
    a=np.array(c.split()[3]);k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*border+1,2*border+1))
    out=Image.fromarray(cv2.dilate(a,k));wh=Image.new('RGBA',c.size,(255,255,255,255));wh.putalpha(out)
    sh=Image.new('RGBA',c.size,(0,0,0,0));sh.putalpha(out.point(lambda v:int(v*.28)).filter(ImageFilter.GaussianBlur(6)))
    res=Image.new('RGBA',c.size,(0,0,0,0));res.alpha_composite(sh,(4,6));res.alpha_composite(wh);res.alpha_composite(c)
    if fade<1:
        r=np.array(res).astype(float);r[...,:3]=r[...,:3]*fade+255*(1-fade);res=Image.fromarray(r.astype(np.uint8))
    return res.rotate(rot,resample=Image.BICUBIC,expand=True)
def villain_st(h): 
    v=cut('thumb_1_summercold.jpg',(0,0,700,720),[(470,40,820,180)]).convert('RGBA')
    a=np.array(v);m=(a[...,:3].astype(int).sum(2)<705).astype(np.uint8)*255;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(m);m=((lab==1+np.argmax(st[1:,4]))*255).astype(np.uint8)
    ff=m.copy();hh,ww=m.shape;cv2.floodFill(ff,np.zeros((hh+2,ww+2),np.uint8),(0,0),255);m=m|cv2.bitwise_not(ff)
    a[...,3]=m;v=Image.fromarray(a);v.save(C+'villain.png');return v
villain_st(0)
def put(c,st,x,y=None,bottom=712): c.alpha_composite(st,(int(x),int(bottom-st.height if y is None else y)))
# --- B: POLIO collage
c=Image.new('RGBA',(W,H),(255,255,255,255))
put(c,sticker(C+'nurse.png',360,-4,fade=.94),1070,bottom=690)
put(c,sticker(C+'lung.png',330,-4,fade=.94),740,bottom=718)
put(c,sticker(C+'boy_crutch.png',320,6,fade=.94),560,bottom=712)
v=Image.open(C+'villain.png');v=v.resize((int(v.width*650/v.height),650),Image.LANCZOS);c.alpha_composite(v,(20,H-650))
d=ImageDraw.Draw(c)
f=ImageFont.truetype('fonts/PermanentMarker-Regular.ttf',150)
d.text((930,130),'POLIO',font=f,anchor='mm',fill=RED,stroke_width=8,stroke_fill='white')
f2=ImageFont.truetype('fonts/CaveatBrush-Regular.ttf',78)
d.text((930,250),'he loved summer',font=f2,anchor='mm',fill=INK,stroke_width=6,stroke_fill='white')
c.convert('RGB').save(U+'thumb_6_polio.jpg',quality=93)
# --- A: one swim collage
c=Image.new('RGBA',(W,H),(255,255,255,255))
put(c,sticker(C+'nurse.png',380,5,fade=.94),1070,bottom=600)
put(c,sticker(C+'boy_crutch.png',330,-6,fade=.94),430,bottom=715)
put(c,sticker(C+'lung.png',440,-3),660,bottom=712)
c.alpha_composite(v.resize((int(v.width*560/v.height),560),Image.LANCZOS),(30,H-560))
d=ImageDraw.Draw(c)
d.text((760,80),'one swim',font=ImageFont.truetype('fonts/CaveatBrush-Regular.ttf',100),anchor='mm',fill=INK,stroke_width=6,stroke_fill='white')
L=Image.new('RGBA',(W*3,H*3),(0,0,0,0));arrow(ImageDraw.Draw(L),(560,220),(880,245),-.25,10,RED);c.alpha_composite(L.resize((W,H),Image.LANCZOS))
c.convert('RGB').save(U+'thumb_5_oneswim.jpg',quality=93)
