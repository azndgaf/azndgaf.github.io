"""Régua de realismo: mede uma foto do jogo na mesma conta usada nos vídeos. python3 regua.py noite|dia|chuva_dia foto.jpg [mais fotos]"""
import sys, numpy as np
from PIL import Image
def mede(p, caixa=None):
    im=Image.open(p).convert('RGB'); im=im.crop(caixa) if caixa else im
    a=np.asarray(im.resize((384,212),Image.BILINEAR)).astype(float); r,g,b=a[...,0],a[...,1],a[...,2]
    l=.2126*r+.7152*g+.0722*b; M=a.max(-1); m=M>25; e=(l<60)&(l>8)
    return [int(np.percentile(l,q)) for q in(10,50,90,99)]+[round(float(((M-a.min(-1))/np.maximum(M,1))[m].mean()),2),round(float((r/(b+1))[e].mean()),1) if e.any() else 0]
# noite e dia: metade do meio de 48 quadros reais da Augusta e da Paulista. chuva_dia: GTA 6, puxado um pouco para o contraste real (ESTIMADO)
FAIXA={'noite':dict(preto=(9,16),meio=(26,58),claro=(97,141),pico=(207,250),cor=(.20,.27),quente=(1.0,1.2)),
       'dia':dict(preto=(21,48),meio=(94,116),claro=(172,192),pico=(248,253),cor=(.17,.27)),
       'chuva_dia':dict(preto=(20,38),meio=(62,90),claro=(120,185),pico=(200,250),cor=(.12,.18),quente=(.9,1.1))}
if __name__=='__main__':
    f=FAIXA.get(sys.argv[1],{})
    for p in sys.argv[2:]:
        v=mede(p); print(p.split('/')[-1]); 
        for n,x in zip(('preto','meio','claro','pico','cor','quente'),v):
            lo,hi=f.get(n,(0,999)); print(f'  {n:7}{x:>6}   alvo {lo} a {hi}   '+('ok' if lo<=x<=hi else 'BAIXO' if x<lo else 'ALTO'))
