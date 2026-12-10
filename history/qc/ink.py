from PIL import Image, ImageDraw, ImageFont
import math
FONT='/home/user/lookme-viewer/history/fonts/PatrickHand-Regular.ttf'
INK=(28,28,28)
def bez(p0,c,p1,n=40):
    return [((1-t)**2*p0[0]+2*(1-t)*t*c[0]+t*t*p1[0],(1-t)**2*p0[1]+2*(1-t)*t*c[1]+t*t*p1[1]) for t in [i/n for i in range(n+1)]]
def arrow(d,p0,c,p1,w=6):
    pts=bez(p0,c,p1); d.line(pts,fill=INK,width=w,joint='curve')
    for p in (pts[0],pts[-1]): d.ellipse((p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2),fill=INK)
    a=math.atan2(p1[1]-pts[-4][1],p1[0]-pts[-4][0]); L=30
    for s in (0.5,-0.5):
        q=(p1[0]-L*math.cos(a+s),p1[1]-L*math.sin(a+s)); d.line([p1,q],fill=INK,width=w)
        d.ellipse((q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2),fill=INK)
def note(d,xy,text,size=72):
    f=ImageFont.truetype(FONT,size); d.text(xy,text,font=f,fill=INK,stroke_width=1,stroke_fill=INK)
def erase(im,box): ImageDraw.Draw(im).rectangle(box,fill=im.getpixel((box[0]-3,box[1]-3)))
