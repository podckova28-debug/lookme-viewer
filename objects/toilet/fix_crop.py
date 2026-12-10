# fix_crop.py n x0 y0 x1 y1 scale -> replace frame n by the cropped region, scaled and centred on white (free local fix)
import sys; from PIL import Image
n,x0,y0,x1,y1=map(int,sys.argv[1:6]); k=float(sys.argv[6]); P='/tmp/claude-0/s/674697335403/scratchpad/png'
im=Image.open(f'{P}/f{n:03d}.png').convert('RGB'); c=im.crop((x0,y0,x1,y1)); c=c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS)
out=Image.new('RGB',im.size,'white'); out.paste(c,((im.width-c.width)//2,(im.height-c.height)//2)); out.save(f'{P}/f{n:03d}.png'); out.save(f'frames/jpg/f{n:03d}.jpg',quality=90)
