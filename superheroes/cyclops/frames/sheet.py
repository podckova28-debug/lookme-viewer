# contact sheet: python3 sheet.py out.jpg idx idx ...
import sys
from PIL import Image, ImageDraw
out, ids = sys.argv[1], [int(x) for x in sys.argv[2:]]
W, H, C = 640, 360, 3
R = (len(ids) + C - 1) // C
sh = Image.new('RGB', (W * C, H * R), 'white'); d = ImageDraw.Draw(sh)
for n, i in enumerate(ids):
    src = Image.open(f'f{i:03d}.png').convert('RGBA'); bg = Image.new('RGBA', src.size, 'white'); bg.alpha_composite(src); im = bg.convert('RGB').resize((W, H))
    x, y = (n % C) * W, (n // C) * H
    sh.paste(im, (x, y)); d.rectangle([x, y, x + 50, y + 26], fill='black'); d.text((x + 6, y + 6), str(i), fill='yellow')
sh.save(out, quality=85)
