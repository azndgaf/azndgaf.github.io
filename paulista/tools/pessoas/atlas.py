"""Retalho de textura da versao leve: corpo, rosto e cabelo lado a lado (3 x 256 px), por avatar. Uso: atlas.py pasta_pessoas"""
import glob, os, sys
from PIL import Image
D = sys.argv[1]; t = 0
for f in sorted(glob.glob(D + '/*.lev')):
    n = f[:-4]
    if n.endswith('andar'): continue
    S = Image.new('RGBA', (768, 256), (0, 0, 0, 0))
    for k, s in enumerate(('body', 'head', 'opacity')):
        p = f'{n}_{s}.webp'
        if not os.path.exists(p): continue
        im = Image.open(p).convert('RGBA')
        if s == 'opacity':   # cabelo: reduz com a cor multiplicada pela transparencia, para nao puxar franja escura, e devolve
            im = im.convert('RGBa').resize((256, 256), Image.LANCZOS).convert('RGBA')
        else: im = im.resize((256, 256), Image.LANCZOS)
        S.paste(im, (k * 256, 0))
    S.save(n + '_lev.webp', quality=82, method=6, exact=True); t += os.path.getsize(n + '_lev.webp')
print('atlas', t / 1e6, 'MB no total')
