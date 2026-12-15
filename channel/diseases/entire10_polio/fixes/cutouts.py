import cv2,numpy as np
from PIL import Image
FR='/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/polio/assets/plague/ep10/frames/';U='entire10_polio/upload/';O='/tmp/claude-0/-home-user-lookme-viewer/d988da9f-ecb7-58b0-8ed3-812e14dc8a4a/scratchpad/cut/'
import os;os.makedirs(O,exist_ok=True)
def save(img,mask,name):
    mask=cv2.morphologyEx(mask,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(mask);k=1+np.argmax(st[1:,4]);m=(lab==k).astype(np.uint8)*255
    # fill holes
    ff=m.copy();h,w=m.shape;cv2.floodFill(ff,np.zeros((h+2,w+2),np.uint8),(0,0),255);m=m|cv2.bitwise_not(ff)
    ys,xs=np.where(m>0);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    rgba=cv2.cvtColor(img,cv2.COLOR_BGR2BGRA);rgba[...,3]=cv2.GaussianBlur(m,(3,3),0)
    cv2.imwrite(O+name+'.png',rgba[y0:y1+1,x0:x1+1])
def white(f,box,name,thr=740):
    im=cv2.imread(f)[box[1]:box[3],box[0]:box[2]];m=((im.astype(int).sum(2))<thr).astype(np.uint8)*255
    save(im,m,name)
def grab(f,rect,name,it=6):
    im=cv2.imread(f);mask=np.zeros(im.shape[:2],np.uint8);b=np.zeros((1,65),np.float64);f2=np.zeros((1,65),np.float64)
    cv2.grabCut(im,mask,rect,b,f2,it,cv2.GC_INIT_WITH_RECT)
    m=np.where((mask==1)|(mask==3),255,0).astype(np.uint8);x,y,w,h=rect
    save(im[y:y+h,x:x+w],m[y:y+h,x:x+w],name)
white(U+'thumb_2_swimmingonce.jpg',(0,0,500,720),'boy_crutch')
white(U+'thumb_3_vacation.jpg',(0,0,700,720),'lung')
grab(FR+'d15a.jpg',(590,270,340,330),'sugar')
grab(FR+'c01c.jpg',(820,150,220,600),'nurse')
