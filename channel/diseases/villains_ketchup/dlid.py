"""stdin: '<id> <url>' -> raw/<id>.png, f/<id>.jpg; logs to urls_fix.txt"""
import sys, subprocess
from PIL import Image
for l in sys.stdin:
    if not l.strip(): continue
    i, u = l.split()
    subprocess.run(['curl', '-sf', '-o', f'raw/{i}.png', u], check=True)
    Image.open(f'raw/{i}.png').convert('RGB').resize((1920, 1080), Image.LANCZOS).save(f'f/{i}.jpg', quality=93)
    open('urls_fix.txt', 'a').write(f'{i} {u}\n'); print(i, end=' ')
