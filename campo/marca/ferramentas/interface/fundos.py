"""Fundos da página de prova: as fotos da placa sem a interface velha."""
import cv2,numpy as np,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../..'); S=R+'/campo/marca/interface/exemplo'
P={'missao-1833':[(6,6,162,100),(8,528,206,564),(4,596,270,614),(776,302,798,332)],'v66-16h':[(6,6,162,100),(4,596,270,614),(776,302,798,332)],'v65-dirigindo-chuva':[(4,4,165,100),(4,590,290,616),(776,302,798,332)],'v66-calcada':[(6,6,162,100),(4,596,270,614),(776,302,798,332)],'chuva-v65':[(4,4,165,100),(4,596,290,616),(776,302,798,332)]}
for n,L in P.items():
    a=cv2.imread(f'{R}/campo/equipe/placa/{n}.jpg'); m=np.zeros(a.shape[:2],np.uint8)
    if n=='missao-1833':   # a guia passa debaixo da legenda: copia um trecho dela mais à frente
        x0,y0,x1,y1=658,512,910,554; dx,dy=256,28; f=a[y0+dy:y1+dy,x0+dx:x1+dx].copy(); k=np.full(f.shape[:2],255,np.uint8); a=cv2.seamlessClone(f,a,k,((x0+x1)//2,(y0+y1)//2),cv2.NORMAL_CLONE)
    if n=='v66-calcada':   # a dica velha: rua para cima da linha do capô e do vidro, carro para baixo
        b=a.copy(); lin=np.interp(np.arange(730,838),[734,760,797,838],[388,381,366,340])
        for x in range(731,837):
            for y in range(369,396): a[y,x]=b[y,728] if y<lin[x-730] else b[397,x]
        r=a[366:399,728:840]; a[366:399,728:840]=cv2.GaussianBlur(r,(0,0),.8)
    for x0,y0,x1,y1 in L:
        r=a[y0:y1,x0:x1]; g=cv2.cvtColor(r,cv2.COLOR_BGR2GRAY).astype(int)
        if y0<20 or 500<y0<530 and x0>600 or y0==366: m[y0:y1,x0:x1]=255
        else: b=cv2.medianBlur(g.astype(np.uint8),21).astype(int); m[y0:y1,x0:x1]=np.maximum(m[y0:y1,x0:x1],cv2.dilate((abs(g-b)>9).astype(np.uint8)*255,np.ones((5,5))))
    o=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)[65:620,164:1568];   # o canto da caixa velha sai no corte
    o=cv2.resize(o,None,fx=1.9,fy=1.9,interpolation=cv2.INTER_LANCZOS4); b=cv2.GaussianBlur(o,(0,0),1.2); o=cv2.addWeighted(o,1.35,b,-.35,0); cv2.imwrite(f'{S}/{n}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,82])
