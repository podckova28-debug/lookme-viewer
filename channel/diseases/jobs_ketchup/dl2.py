"""stdin: '<index> <result_url>' lines -> raw/<id>.png, f/<id>.jpg (1920x1080), appended to urls.txt"""
import sys, json, subprocess
from PIL import Image
ids = [a['id'] for a in json.load(open('req2.json'))['all']]
for l in sys.stdin:
    if not l.strip(): continue
    k, u = l.split(); i = ids[int(k)]
    subprocess.run(['curl', '-sf', '-o', f'raw/{i}.png', u], check=True)
    Image.open(f'raw/{i}.png').convert('RGB').resize((1920, 1080), Image.LANCZOS).save(f'f/{i}.jpg', quality=93)
    open('urls2.txt', 'a').write(f'{k} {u}\n'); print(i, end=' ')
