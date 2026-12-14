import cv2,numpy as np,json,math
from PIL import ImageFont,ImageDraw,Image
import labels as Lb
f=ImageFont.truetype(Lb.FONT,60)
res={}
for name,(src,txt,(tx,ty),a0,a1,b) in Lb.S.items():
    im=cv2.imread(Lb.SRC+src+'.jpg');H,W=im.shape[:2]
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    e=cv2.Canny(g,60,140).astype(np.float32)/255
    var=cv2.blur((g.astype(np.float32)-cv2.blur(g.astype(np.float32),(9,9)))**2,(9,9))
    cost=e*1.0+np.clip(var/400,0,1)*0.6
    ii=cv2.integral(cost)
    bb=ImageDraw.Draw(Image.new('L',(10,10))).multiline_textbbox((0,0),txt,font=f,anchor='mm',align='center',spacing=4)
    bw,bh=int(bb[2]-bb[0]+24),int(bb[3]-bb[1]+20)
    best=None
    for cy in range(bh//2+15,H-bh//2-15,8):
        for cx in range(bw//2+15,W-bw//2-15,8):
            x0,y0=cx-bw//2,cy-bh//2
            s=(ii[y0+bh,x0+bw]-ii[y0,x0+bw]-ii[y0+bh,x0]+ii[y0,x0])/(bw*bh)
            # distance from box to target
            dx=max(x0-a1[0],0,a1[0]-(x0+bw));dy=max(y0-a1[1],0,a1[1]-(y0+bh));d=math.hypot(dx,dy)
            if d<110 or d>360: continue
            sc=s+0.0006*d
            if best is None or sc<best[0]: best=(sc,cx,cy,s)
    res[name]=(best[1],best[2]);print(name,best[1:3],round(best[3],3))
json.dump(res,open('qc/placements.json','w'))
