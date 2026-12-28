"""Talho-doce: linhas que seguem a forma. Direção -> campo de listras de passo constante -> largura pelo tom."""
import numpy as np, cv2
def fecha(th): return np.cos(2*th),np.sin(2*th)
def campo(h,w,guias,sig=None):
    """guias: [(x,y,ang_graus,peso)] em fração 0..1 -> ângulo da LINHA em cada ponto (dobrado, interpolado)"""
    yy,xx=np.mgrid[0:h:8,0:w:8].astype(np.float32); C=np.zeros_like(xx);S=C.copy();W=C.copy()
    for x,y,a,*p in guias:
        d=((xx-x*w)**2+(yy-y*h)**2)/(w*w); k=(p[0] if p else 1)/(d+2e-4)**1.5; t=np.radians(a)
        C+=k*np.cos(2*t);S+=k*np.sin(2*t);W+=k
    r=lambda a:cv2.resize(a/W,(w,h),interpolation=cv2.INTER_CUBIC)
    return .5*np.arctan2(r(S),r(C))
def tensor(g,s1,s2):
    """direção do pelo na foto e o quanto ela é clara (0..1)"""
    g=cv2.GaussianBlur(g.astype(np.float32),(0,0),s1); gx=cv2.Sobel(g,cv2.CV_32F,1,0);gy=cv2.Sobel(g,cv2.CV_32F,0,1)
    B=lambda a:cv2.GaussianBlur(a,(0,0),s2); a,b,c=B(gx*gx),B(gy*gy),B(gx*gy)
    ang=.5*np.arctan2(2*c,a-b)+np.pi/2; coh=np.sqrt((a-b)**2+4*c*c)/(a+b+1e-6); return ang,coh,a+b
def mistura(a,b,w): 
    C=(1-w)*np.cos(2*a)+w*np.cos(2*b);S=(1-w)*np.sin(2*a)+w*np.sin(2*b); return .5*np.arctan2(S,C)
def listras(th,passo,ini=None,it=14,semente=1,nb=36):
    """campo de listras de período `passo` px, linha ao longo de th; devolve fase em -1..1 (0 = meio da linha)"""
    h,w=th.shape; r=np.random.RandomState(semente); e=max(1,passo/7.); H,Wd=int(h/e),int(w/e); p=passo/e
    c=cv2.resize(np.cos(2*th).astype(np.float32),(Wd,H),interpolation=cv2.INTER_AREA);s=cv2.resize(np.sin(2*th).astype(np.float32),(Wd,H),interpolation=cv2.INTER_AREA); t=(.5*np.arctan2(s,c))%np.pi
    I=(r.randn(H,Wd).astype(np.float32) if ini is None else cv2.resize(ini.astype(np.float32),(Wd,H),interpolation=cv2.INTER_AREA)); n=int(p*2.2)|1; q=np.arange(-n,n+1,dtype=np.float32); X,Y=np.meshgrid(q,q)
    K=[]
    for b in range(nb):
        a=np.pi*b/nb; u=X*np.cos(a)+Y*np.sin(a); v=-X*np.sin(a)+Y*np.cos(a); g=np.exp(-u*u/(2*(p*.95)**2)-v*v/(2*(p*.5)**2)); kc=g*np.cos(2*np.pi*v/p);ks=g*np.sin(2*np.pi*v/p); kc-=g*kc.sum()/g.sum(); K.append((kc/np.abs(kc).sum(),ks/np.abs(ks).sum()))
    f=t/np.pi*nb; b0=np.floor(f).astype(int)%nb; fr=(f-np.floor(f)).astype(np.float32); b1=(b0+1)%nb
    def passa(I,qd=False):
        A=np.zeros_like(I);B=np.zeros_like(I)
        for b in range(nb):
            m0=(b0==b);m1=(b1==b)
            if not(m0.any() or m1.any()): continue
            wt=m0*(1-fr)+m1*fr; A+=wt*cv2.filter2D(I,-1,K[b][0],borderType=cv2.BORDER_REFLECT)
            if qd: sg=np.where(m1&(b==0),-1,1).astype(np.float32); B+=wt*sg*cv2.filter2D(I,-1,K[b][1],borderType=cv2.BORDER_REFLECT)
        return A,B
    for k in range(it):
        A,_=passa(I); m=np.sqrt(cv2.GaussianBlur(A*A,(0,0),p*1.2))+1e-6; I=np.tanh(1.6*A/m)
    A,_=passa(I); m=np.sqrt(cv2.GaussianBlur(A*A,(0,0),p*.9))*1.414+1e-6; Z=np.clip(A/m,-1.0,1.0)
    Z=cv2.resize(Z,(w,h),interpolation=cv2.INTER_CUBIC); return np.arccos(np.clip(Z,-1,1))/np.pi   # 0 no meio da linha, 1 no meio do vão
def corta(f,larg,passo,af=1.0):
    """larg: fração do passo coberta de tinta (0..1) -> tinta com borda suave"""
    return np.clip((larg-f)*passo/2/af+.5,0,1)*(larg>.02)
