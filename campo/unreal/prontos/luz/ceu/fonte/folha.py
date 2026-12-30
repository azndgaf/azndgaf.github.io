"""As folhas: seis-ceus.jpg e gira-com-o-sol.jpg, so com as texturas publicadas"""
import sys,os; sys.argv=['x','azul','1','1','t']; import numpy as np,cv2,compoe as CP,prova24 as P; F=os.path.dirname(os.path.abspath(__file__))+'/../fotos/'
def foto(t,phi,al,olha,giro,cid,alvo,W=960,H=460,fov=78,el=21):
    d=CP.cam(olha,el,fov,W,H); c=np.concatenate([CP.pinta(P.casca(t),k,t,phi,al,giro,cid) for k in np.array_split(d,6)]); return (CP.agx(c*alvo/np.median(c@[.2126,.7152,.0722]))[...,::-1]*255).astype(np.uint8).copy()
def txt(im,s): cv2.putText(im,s,(19,im.shape[0]-17),0,.72,(0,0,0),1,cv2.LINE_AA); cv2.putText(im,s,(18,im.shape[0]-18),0,.72,(255,255,255),1,cv2.LINE_AA); return im
L=[txt(foto('limpo',0,23,60,200,0,.42),'1 limpo com fiapo'),txt(foto('algodao',0,50,70,0,0,.46),'2 algodao de verao'),txt(foto('nublado',0,50,20,0,0,.34),'3 nublado com relevo'),txt(foto('chumbo',0,30,0,60,0,.12),'4 chumbo de temporal, fresta no horizonte'),txt(foto('fogo',0,1.5,10,90,0,.17),'5 fogo de fim de tarde'),txt(foto('noite',0,-30,0,0,1.2,.028),'6 noite de cidade')]
cv2.imwrite(F+'seis-ceus.jpg',np.vstack([np.hstack(L[i:i+2]) for i in(0,2,4)]),[1,88])
G=[txt(foto('algodao',a,35,70,0,0,.46,640,340),'sol '+s) for a,s in((160,'a esquerda, atras'),(70,'de frente'),(-20,'a direita'),(250,'atras de quem olha'))]; cv2.imwrite(F+'gira-com-o-sol.jpg',np.vstack([np.hstack(G[:2]),np.hstack(G[2:])]),[1,88])
