# junta o que assa.c gravou em webp. Vai para jogo/pronto/fumo/
import numpy as np, os; from PIL import Image
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../jogo/pronto/fumo'); os.makedirs(d,exist_ok=True)
for n in ('fumaca','fogo'):
    a=np.fromfile(f'/tmp/{n}.raw',np.uint8).reshape(1024,1024,4); im=Image.fromarray(a,'RGBA'); im=im if n=='fumaca' else im.convert('RGB'); im.save(f'{d}/{n}.webp',quality=82,alpha_quality=88,method=6,exact=True); print(n,os.path.getsize(f'{d}/{n}.webp')//1024,'KB')
