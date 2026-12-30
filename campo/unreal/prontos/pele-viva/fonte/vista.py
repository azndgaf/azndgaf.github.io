"""vista ortográfica do dorso: serve para marcar junta e veia em pixel e jogar de volta na pele"""
import numpy as np,cv2,sys
z=np.load('/tmp/pv/braco0.npz'); X=z['X']*100; F=z['F']; l=np.load('/tmp/pv/linhas.npz'); N=l['N']; nor=lambda a:a/np.linalg.norm(a)
def base(D,up): D=nor(np.array(D,float)); up=np.array(up,float); U=nor(up-D*(up@D)); return np.stack([np.cross(U,D),U,D])   # x direita, y cima, z para a câmera
def zbuf(B,c,esc,W,H):
    P=(X-c)@B.T; x=P[:,0]*esc+W/2; y=H/2-P[:,1]*esc; T=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]]; Zb=np.full((H,W),-1e9); I=np.zeros((H,W,3)); Q=np.zeros((H,W,3))
    vis=(N@B[2])[T].max(1)>-.1
    for t in T[vis]:
        xs,ys=x[t],y[t]; x0,x1,y0,y1=int(max(xs.min(),0)),int(min(xs.max()+1,W-1)),int(max(ys.min(),0)),int(min(ys.max()+1,H-1))
        if x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1)); d=(ys[1]-ys[2])*(xs[0]-xs[2])+(xs[2]-xs[1])*(ys[0]-ys[2])
        if abs(d)<1e-9: continue
        a=((ys[1]-ys[2])*(gx-xs[2])+(xs[2]-xs[1])*(gy-ys[2]))/d; b=((ys[2]-ys[0])*(gx-xs[2])+(xs[0]-xs[2])*(gy-ys[2]))/d; c_=1-a-b; m=(a>=-.01)&(b>=-.01)&(c_>=-.01); zz=a*P[t[0],2]+b*P[t[1],2]+c_*P[t[2],2]; s=Zb[y0:y1+1,x0:x1+1]; m&=zz>s
        s[m]=zz[m]; w=np.stack([a,b,c_],-1)[m]; I[y0:y1+1,x0:x1+1][m]=w@N[t]; Q[y0:y1+1,x0:x1+1][m]=w@X[t]
    return Zb,I,Q
if __name__=='__main__':
    TH=dict(polegar=92,indicador=15,medio=22,anelar=10,minimo=-17); out=[]
    for nome,D,c,esc,W,H in(('mao',(.95,-.25,.1),(-186,-9.5,83),44,900,1150),('ante',(.9,.35,.15),(-195,1,103),30,900,1150)):
        B=base(D,(-.35,.15,1) if nome=='ante' else (-.1,.3,1)); Zb,I,Q=zbuf(B,np.array(c,float),esc,W,H); L=nor(np.array([.75,.35,.35])@B); s=np.clip(I@L,0,1); im=(40+200*s); im[Zb<-1e8]=30; im=cv2.cvtColor(im.astype('u1'),cv2.COLOR_GRAY2BGR); np.savez(f'/tmp/pv/v_{nome}.npz',Q=Q,Z=Zb,B=B,c=np.array(c,float),esc=esc)
        for x in range(0,W,100): cv2.line(im,(x,0),(x,H),(120,90,30),1); cv2.putText(im,str(x),(x+2,12),0,.4,(0,255,255),1)
        for y in range(0,H,100): cv2.line(im,(0,y),(W,y),(120,90,30),1); cv2.putText(im,str(y),(2,y+12),0,.4,(0,255,255),1)
        if nome=='mao':
            for k in TH:
                P=l[k]; s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
                for t in range(1,9):
                    if t>s_[-1]: break
                    q=np.array([np.interp(t,s_,P[:,j]) for j in range(3)]); p=(q-np.array(c))@B.T; cv2.circle(im,(int(p[0]*esc+W/2),int(H/2-p[1]*esc)),3,(0,0,255),-1); cv2.putText(im,str(t),(int(p[0]*esc+W/2)+5,int(H/2-p[1]*esc)),0,.4,(0,0,255),1)
        out.append(im)
    cv2.imwrite('/tmp/r/a.jpg',np.hstack(out),[1,92])
