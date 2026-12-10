# thumbnails 1280x720: drawing from thumbs/jobs.txt + huge Bebas Neue phrase (black, key word red, white outline)
from PIL import Image, ImageDraw, ImageFont
S='/tmp/claude-0/s/674697335403/scratchpad'; F='../../history/fonts/BebasNeue-Regular.ttf'
def thumb(n, lines, box, out):
    im=Image.open(f'{S}/thumb_raw{n}.png').convert('RGB').resize((1280,720),Image.LANCZOS); d=ImageDraw.Draw(im)
    x0,y0,x1,y1=box; size=260
    while True:
        f=ImageFont.truetype(F,size); hs=[d.textbbox((0,0),t,font=f) for t,_ in lines]
        if max(b[2]-b[0] for b in hs)<=x1-x0 and sum(b[3]-b[1] for b in hs)+12*(len(lines)-1)<=y1-y0: break
        size-=4
    y=y0+((y1-y0)-(sum(b[3]-b[1] for b in hs)+12*(len(lines)-1)))//2
    for (t,c),b in zip(lines,hs):
        x=x0+((x1-x0)-(b[2]-b[0]))//2
        d.text((x-b[0],y-b[1]),t,font=f,fill=c,stroke_width=6,stroke_fill='white'); y+=b[3]-b[1]+12
    im.save(out,quality=92)
thumb(1,[('ONE SPONGE.','#111'),('SHARED.','#d22')],(40,90,620,630),'thumbs/thumb1.jpg')
thumb(2,[('SHARED BY','#111'),('20','#d22'),('STRANGERS','#111')],(40,60,640,660),'thumbs/thumb2.jpg')
thumb(3,[('20 STRANGERS. 1 SPONGE.','#111')],(60,8,1220,190),'thumbs/thumb3.jpg')
