import sys
from PIL import Image, ImageDraw
import os
L = [i for i in sys.argv[2:] if os.path.exists(f'f/{i}.jpg')]; W, H = 960, 540; cols = 2; rows = (len(L) + 1) // 2
s = Image.new('RGB', (W * cols, H * rows), 'white'); d = ImageDraw.Draw(s)
for k, i in enumerate(L):
    x, y = (k % cols) * W, (k // cols) * H; s.paste(Image.open(f'f/{i}.jpg').resize((W, H)), (x, y))
    d.rectangle([x, y, x + W - 1, y + H - 1], outline='gray'); d.text((x + 6, y + 4), i, fill='red')
s.save(sys.argv[1])
