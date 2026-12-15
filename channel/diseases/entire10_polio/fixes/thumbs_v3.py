import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F='/home/user/lookme-viewer/history/fonts/LuckiestGuy-Regular.ttf'
W,H=1280,720
def cutout(path,thr=742):
    im=Image.open(path).convert('RGB');a=np.array(im).astype(int);m=(a.sum(2)<thr).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    ff=m.copy();h,w=m.shape;cv2.floodFill(ff,np.zeros((h+2,w+2),np.uint8),(0,0),255);m=m|cv2.bitwise_not(ff)
    m=cv2.GaussianBlur(m,(3,3),0);rgba=np.dstack([np.array(im),m]);o=Image.fromarray(rgba.astype(np.uint8))
    return o.crop(o.getbbox())
def text(c,t,xy,size,fill,anchor='mm',sw=10):
    d=ImageDraw.Draw(c);f=ImageFont.truetype(F,size)
    sh=Image.new('RGBA',c.size,(0,0,0,0));ImageDraw.Draw(sh).text((xy[0]+4,xy[1]+7),t,font=f,anchor=anchor,fill=(0,0,0,110),stroke_width=sw,stroke_fill=(0,0,0,110))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d.text(xy,t,font=f,anchor=anchor,fill=fill,stroke_width=sw,stroke_fill='white')
def fit(im,h): return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
RED=(214,32,32);INK=(22,20,18)
vil=cutout('/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/p03_villain_clean.jpg');ward=Image.open('/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/p02_ward_clean.jpg').convert('RGBA');boy=cutout('/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/p01_boy_clean.jpg')
# A: ward background + villain + SUMMER 1952
c=Image.new('RGBA',(W,H),'white');w=fit(ward,620);c.alpha_composite(w,(W-w.width+40,H-620+30))
v=fit(vil,700);c.alpha_composite(v,(-60,H-700+20))
text(c,'POLIO',(830,95),150,RED);text(c,'SUMMER 1952',(830,205),72,INK,sw=8)
c.convert('RGB').save('upload/thumb_12_ward_villain.jpg',quality=93)
# B: boy headache + villain behind + JUST A HEADACHE?
c=Image.new('RGBA',(W,H),'white');v=fit(vil,640);c.alpha_composite(v,(W-v.width+60,H-640+25))
b=fit(boy,500);c.alpha_composite(b,(-40,H-500+10))
text(c,'JUST A',(560,80),90,INK,sw=9);text(c,'HEADACHE?',(560,175),104,RED)
c.convert('RGB').save('upload/thumb_13_headache.jpg',quality=93)
# C: big villain centre-left + POLIO + iron lung small
c=Image.new('RGBA',(W,H),'white');w=fit(ward,360).crop((0,0,int(fit(ward,360).width*0.45),360));c.alpha_composite(fit(ward,380),(560,H-380))
v=fit(vil,720);c.alpha_composite(v,(-20,0))
text(c,'POLIO',(900,110),170,RED);text(c,'HE LOVED SUMMER',(900,230),64,INK,sw=8)
c.convert('RGB').save('upload/thumb_14_heloved.jpg',quality=93)
s=Image.new('RGB',(1940,370),'gray')
for k,f in enumerate(['thumb_12_ward_villain','thumb_13_headache','thumb_14_heloved']): s.paste(Image.open('upload/'+f+'.jpg').resize((640,360)),(k*650+5,5))
s.save('/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/tv.jpg')
