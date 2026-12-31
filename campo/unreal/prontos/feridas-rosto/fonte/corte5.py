# Volta 5: a pele rasga (não é faca), o corte ENCHE, e só depois transborda. Respingo só com outra pancada em cima.
from escorre import *
def rasgo(pts,sem,abre=1.):          # devolve profundidade 0..1: beirada irregular, fundo com fiapo atravessando
    p,w,l=__import__('ferida').curva(pts,700); r=np.random.default_rng(sem); D=np.full((H,W),9.,'f4'); k=np.exp(-(np.arange(-25,26)/9.)**2); k/=k.sum()
    zu,zd=[(lambda z:z/z.std())(np.convolve(r.standard_normal(760),k,'same')[30:730]) for _ in(0,1)]; zc=np.convolve(r.standard_normal(760),np.exp(-(np.arange(-70,71)/30.)**2),'same')[30:730]; zc/=zc.std()
    d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True); n=np.c_[-d[:,1],d[:,0]]; p=p+n*(zc*.35*CM/10)[:,None]
    for i in range(0,700,2):
        f=np.sin(np.pi*i/699)**.5; a=max(w[i]*CM/20*f*abre,.6); x,y=p[i]; m=int(a*1.6)+4; x0,y0=int(x)-m,int(y)-m; q=(slice(y0,y0+2*m),slice(x0,x0+2*m)); dx,dy=XX[q]-x,YY[q]-y; s=dx*n[i,0]+dy*n[i,1]; aa=a*np.where(s>0,1+.26*zd[i],1+.20*zu[i]); D[q]=np.minimum(D[q],np.hypot(dx,dy)/np.maximum(aa,.5))
    D=D+ruido(9,sem+7,3)*.07; c=np.clip(1-D,0,1)**.7; return c
def poe_em_cima(a,b): return np.maximum(a[0],b[0]),np.where(b[0]>a[0],b[1],np.minimum(a[1],b[1]))
def respingo(x,y,sem,n=80,longe=62,vies=(0,0)):   # sai do ponto do soco para todo lado; gota alongada na direção do voo
    r=np.random.default_rng(sem); e=np.zeros((H,W),'f4'); c=P(x,y)
    for _ in range(n):
        an=r.uniform(0,2*np.pi); R_=np.clip(r.gamma(2.2,.24),.12,1.3)*longe; px,py=x+np.cos(an)*R_+vies[0]*R_,y+np.sin(an)*R_*1.05+vies[1]*R_; g=P(px,py); a=np.clip(r.lognormal(-1.05,.55),.12,1.5)*CM/20*(1.15-.4*R_/longe); al=r.uniform(1,3.6); q=int(a*al*1.3)+3; i,j=int(g[1]),int(g[0])
        if not(q<i<H-q-1 and q<j<W-q-1): continue
        sl=(slice(i-q,i+q),slice(j-q,j+q)); dx,dy=XX[sl]-g[0],YY[sl]-g[1]; u=dx*np.cos(an)+dy*np.sin(an); v=-dx*np.sin(an)+dy*np.cos(an); D=np.hypot(u/(a*al),v/(a*(1-.25*np.clip(u/(a*al),-1,1))))+r.normal(0,.03); e[sl]=np.maximum(e[sl],np.clip(1-D**4,0,1)*r.uniform(.07,.24))
    return e
def veu(x,y,rx,ry,sem,f=.03): return f*np.clip(gor(x,y,rx,ry,0,2.4)*1.25+ruido(170,sem,4)*.16-.10,0,1)*np.clip(1+.22*ruido(12,sem+1,2),.3,1.6)      # suor levando o sangue
def narina(x,y,rx=2.9,ry=1.25,an=0): return np.clip((gor(x,y,rx,ry,an,4)-.30)*2.5,0,1)*.34                                                          # enche por dentro antes de passar da beirada
