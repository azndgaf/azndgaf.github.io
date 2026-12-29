import numpy as np,cv2
from tinta import *
def tatua(b,claro={},preto=(),escuro={},g=1.0,seed=4,vinco=.42,ig=(),contraste=1.25):
    """preto e cinza: linha, mancha preta chapada, passagem em pontinho e branco da pele. devolve densidade de tinta 0..1"""
    H,W=b.shape[:2];m=b[...,4];d=b[...,0]<9e3;l=luz(b);t=1-np.clip(l,0,1)**.62
    t=np.clip((t-.30)*contraste+.18,0,1)
    for k,vv in claro.items(): t=np.where(m==k,np.clip(t-vv,0,1),t)
    for k,vv in escuro.items(): t=np.where(m==k,np.clip(t*.75+vv,0,1),t)
    t=np.where(d,t,0);fresn=np.clip(1-b[...,3],0,1)**3;t=np.clip(t+.18*fresn*d,0,1)
    # luz que volta: fio claro do lado da sombra
    ch=(sv0(.80,.93,t)).astype(np.float32)
    s=pontilha(np.clip(t*.92,0,1)**1.18,seed,max(1,g*.95))*.86;lav=bl(t,1.2)*.40
    out=np.maximum(np.clip(s*.72+lav,0,1),ch*.96)
    for k in preto: 
        f=np.clip(b[...,5]*1.4-.55,0,1)*b[...,6];out=np.where(m==k,np.maximum(out,.96-.62*pontilha(f**1.4,seed+3,max(1,g))),out)
    L=traco(b,g,vinco,ig);return np.maximum(out*d,L)
def sv0(a,b,x): x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
if __name__=='__main__':
    import sys
    W,H=int(sys.argv[1]),int(sys.argv[2]);o=[]
    for f in sys.argv[3:-1]:
        b=le(f,W,H);k=tatua(b,claro={3:.6,4:.35,1:.10,15:.15},preto=(6,10,8),escuro={12:.22,5:.6,9:.32,16:.30,2:.12,7:.35},g=W/900);o.append(255*(1-k*.93))
    cv2.imwrite(sys.argv[-1],np.hstack(o))
