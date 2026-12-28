"""Empilha as texturas CC0 do jogo (main: paulista/assets/tex e acg) em duas tiras: cor (1024) e normal+rugosidade (512)."""
import cv2, numpy as np, sys
R=sys.argv[1]; L=[('tex/reboco',1),('tex/concreto',1),('tex/pastilha',1),('tex/granito',1),('tex/porta_aco',1),('acg/porta_enrolar',1),('tex/calcada',0),('tex/asfalto',0),('tex/concreto_piso',0),('tex/casca',0),('tex/folhagem',1),('tex/paralelepipedo',0)]
C=[];N=[]
for p,nz in L:
    c=cv2.resize(cv2.imread(f'{R}/{p}/cor.jpg'),(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)
    if nz:   # guarda só o detalhe fotografado: tira a cor média para a pintura de cada prédio entrar por cima
        lum=c.mean(2,keepdims=True); c=lum*.75+c*.25/np.maximum(c.mean((0,1)),1)*lum.mean(); baixa=cv2.GaussianBlur(c,(0,0),160); c=c-baixa*.6+baixa.mean()*.6; k=1.9 if 'pastilha' not in p else .62; m=c.mean(); c=(c-m)*(k if c.std()<22 else 1.0)*(.62 if 'pastilha' in p else 1)+186
    if 'calcada' in p or 'concreto_piso' in p: l_=c.mean(2,keepdims=True); c=l_+(c-l_)*.28; c=c*(1.12 if 'calcada' in p else 1.1)
    C.append(np.clip(c,0,255).astype(np.uint8)); n=cv2.resize(cv2.imread(f'{R}/{p}/normal.jpg'),(512,512),interpolation=cv2.INTER_AREA)
    a=cv2.imread(f'{R}/{p}/arm.jpg'); r=a[...,1] if a is not None else cv2.imread(f'{R}/{p}/rugosidade.jpg',0); r=cv2.resize(r,(512,512),interpolation=cv2.INTER_AREA); N.append(np.dstack([r,n[...,1],n[...,2]]))
cv2.imwrite('../texturas/cor.webp',np.vstack(C),[cv2.IMWRITE_WEBP_QUALITY,82]); cv2.imwrite('../texturas/relevo.webp',np.vstack(N),[cv2.IMWRITE_WEBP_QUALITY,84])
import atlas; atlas.gera('../texturas/letreiros.webp')
