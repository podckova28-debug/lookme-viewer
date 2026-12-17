# Notes audit: renders every picture as it appears in the video (scene + note only if shown) with its note text.
# Usage: python notes_audit.py <episode dir> <work dir with timeline.json>  -> <work>/notes_audit_NN.jpg
# Look for: an arrow without its note (add the picture to FORCE_NOTES or erase the arrow), a note that repeats text already in the picture (DROP_NOTES).
import sys, os
EP=sys.argv[1]
src=open('/home/user/lookme-viewer/history/qc/applique_render.py').read()
src=src[:src.index('json.dump(dict(total=TOTAL')]
WK=sys.argv[2]; sys.argv=['x',EP,WK]
g={'__name__':'prev'}; exec(src,g)
sys.path.insert(0,EP); import shots
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
shown={}
for i,(st,k) in enumerate(g['cuts']):
    pic=g['_pic'](i); shown[pic]=bool(g['PLAN'][i]['notes'] or pic in g['FORCE_NOTES'])
tiles=[]
for k in range(1,len(shots.SHOTS)+1):
    P=g['prep'](k); fr=g['PAPER'].copy()
    for pc in P['whole']:
        if pc['kind']=='note' and not shown.get(k): continue
        fr.alpha_composite(pc['img'],(int(pc['x']),int(pc['y'])))
    t=fr.convert('RGB').resize((640,360)); d=ImageDraw.Draw(t)
    note=shots.SHOTS[k-1][3].split('|')[0] if len(shots.SHOTS[k-1])>3 else ''
    d.rectangle((0,0,640,40),fill='black'); d.text((6,4),f"f{k:03d} {'SHOWN' if shown.get(k) else 'hidden'} | {note}",fill='yellow' if shown.get(k) else 'white',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22))
    tiles.append(t)
for n in range(0,116,12):
    sh=Image.new('RGB',(4*640,3*360),'white')
    for i,t in enumerate(tiles[n:n+12]): sh.paste(t,((i%4)*640,(i//4)*360))
    sh.resize((1920,810)).save(os.path.join(sys.argv[-1] if False else WK, f'notes_audit_{n//12:02d}.jpg'),quality=80)
print(sum(shown.values()),'shown of',len(shown))
