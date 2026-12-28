#!/usr/bin/env python3
"""Monta as camadas de material dos interiores: cada tex/camNN.webp é um quadro cinza 2048 com quatro mapas (brilho, normal x | normal y, rugosidade).
A cor quem dá é o móvel; aqui só fica a matéria. Fontes: fotos CC0 que já estão no repositório e as duas madeiras de madeira.c.
Uso: python3 camadas.py"""
import cv2, json, numpy as np, os, subprocess, tempfile
A=os.path.dirname(os.path.abspath(__file__)); C=os.path.join(A,'..','..'); S=os.path.join(A,'..','tex'); N=1024
FO=C+'/carros/texturas/fonte/'; OB=C+'/obra/tex/'
# nome, origem, metros que o quadro cobre, contraste do brilho, força do relevo
L=[('reboco','o00',3.0,.6,1),('madeira_reta','m0',.5,1,1),('madeira_catedral','m1',.5,1,1),('malha','f:malha_061',.22,.8,1),('espinha','f:espinha',.2,1,1.2),('veludo','f:veludo',.2,1,1),
('couro','f:couro_026',.4,1,1),('carpete','f:carpete',.35,1,1),('xadrez','f:xadrez',.3,1,1),('escovado','f:escovado',.3,1,1),('plastico','f:plastico_018b',.6,1,1),('cimento','o08',2.6,1,1),
('granito','o04',2.4,1,.6),('lencol','f:forro',.5,1,1),('ferrugem','f:ferrugem_056',.6,1,1),('trama_grossa','f:malha_062',.22,.8,1)]
def le(p,g=0): a=cv2.imread(p,g); assert a is not None,p; return a if a.shape[0]==N else cv2.resize(a,(N,N),interpolation=cv2.INTER_AREA)
def plano(a,forca=.9):  # tira a mancha larga da foto, que é o que denuncia a repetição
    a=a.astype(np.float32); b=cv2.blur(cv2.copyMakeBorder(a,128,128,128,128,cv2.BORDER_WRAP),(201,201))[128:-128,128:-128]; return a-b*forca+a.mean()*forca
rel=[]
exe=tempfile.mktemp(); subprocess.check_call(['gcc','-O3','-march=native','-ffast-math',A+'/madeira.c','-lm','-o',exe])
for i,(n,o,m,ct,fr) in enumerate(L):
    if o[0]=='m':
        t=tempfile.mktemp(); subprocess.check_call([exe,o[1],str(11+i),t]); q=np.fromfile(t,np.uint8).reshape(4,N,N); lu,nx,ny,ru=[a.astype(np.float32) for a in q]
    else:
        if o[0]=='o': c=le(OB+'c'+o[1:]+'.webp'); nn=le(OB+'n'+o[1:]+'.webp',1); nx,ny,ru=nn[...,2],nn[...,1],nn[...,0]
        else:
            p=FO+o[2:]; c=le(p+'_cor.webp'); nn=le(p+'_normal.webp',1); d=le(p+'_dados.webp',1); nx,ny=nn[...,2],nn[...,1]; ru=d[...,2]   # dados: rugosidade, altura, oclusão
        lu=plano(c); lu=(lu-lu.mean()); s=max(lu.std(),1e-3); lu=lu*min(3.5,26/s)*ct+128
        nx,ny=[(a.astype(np.float32)-np.float32(a.mean()))*fr+128 for a in (nx,ny)]; ru=ru.astype(np.float32)
    q=np.clip(np.vstack([np.hstack([lu,nx]),np.hstack([ny,ru])]),0,255).astype(np.uint8)
    cv2.imwrite(f'{S}/cam{i:02d}.webp',q,[cv2.IMWRITE_WEBP_QUALITY,84]); rel.append(dict(nome=n,origem=o,metros=m)); print(i,n,'brilho',round(float(lu.std()),1),'rug',round(float(np.mean(ru))/255,2),os.path.getsize(f'{S}/cam{i:02d}.webp')//1024,'KB')
json.dump(rel,open(S+'/camadas.json','w'),indent=0,ensure_ascii=False)
