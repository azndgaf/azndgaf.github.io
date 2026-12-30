"""Do toque à mão no tempo: chegar, encostar, apertar, segurar, largar. tempo.py quem peca,peca"""
from quatro import *
FPS=30
# de onde a mão vem e para onde sai, no referencial da peça (m)
VEM=dict(porta_da_loja=([-.20,-.10,.06],[-.13,-.03,.07]),geladeira=([.05,-.12,.20],[.07,-.02,.13]),tomate=([.05,.13,.12],[.04,.12,.08]),limao=([.05,.13,.12],[.04,.12,.08]),garrafa=([.07,-.05,.20],[.08,.0,.13]))
FASE=dict(chegar=.60,encostar=.10,apertar=.20,segurar=.40,largar=.45)
ez=lambda u:(lambda u:u*u*u*(u*(6*u-15)+10))(np.clip(u,0,1))
def chaves(M,n,xp,c):
    """toque (pele só encosta), solta (aberta, livre da peça)"""
    s=spec(n,M.q); C,ml=camp(n); pr=np.full(NX,14.); pr[:3]=500; pr[29:]=60
    ct=ctx(M,C,{k:(.15,w*1.5) for k,(a,w) in s['con'].items() if relT(M,xp,c,ml).get(k,-9)>.25},xp,s['R0'],s['ombro'],px=None); ct['px']=jn.asarray(pr,jn.float32); ct['mole']=jn.asarray(.00015,jn.float32); xt,_=lm(M,xp,ct,30)
    ab=xp.copy(); ab[6:22]*=.42; ab[9:22:4]*=.8; ab[7:22:4]=xp[7:22:4]*.5+np.array([5,0,-4,-7])*G*.7; ab[24:27]*=.35; ab[27:29]=[4*G,10*G]
    return xt,ab
_r={}
def relT(M,x,c,ml):
    k=(M.q,x.tobytes()); 
    if k not in _r: _r[k]=relata(M,x,c,ml)['toca']
    return _r[k]
def filme(M,n,xp):
    s=spec(n,M.q); C,ml=camp(n); c=ctx(M,C,{},xp,s['R0'],s['ombro']); xt,ab=chaves(M,n,xp,c); ve,sa=[np.array(v) for v in VEM[n]]; T=np.cumsum([0]+list(FASE.values())); N=int(round(T[-1]*FPS))+1; X=[]
    atr=np.zeros(NX); 
    for a,d in enumerate((.0,.015,.035,.055)): atr[6+4*a:10+4*a]=d
    atr[24:29]=.02
    for i in range(N):
        t=i/FPS; x=np.zeros(NX)
        if t<=T[2]:       # vem vindo e fecha até encostar
            u=ez(t/T[1]*.96); w=ez((t-atr-T[1]*.55)/(T[2]-.06-T[1]*.55)); pre=ab*(.55+.45*ez(t/(T[1]*.6))); x=pre*(1-w)+xt*w; x[:3]=xt[:3]+ve*(1-ez(t/T[2]))**1.35+np.array([0,.02,0])*np.sin(np.pi*ez(t/T[2]))*(1 if n in('tomate','limao') else .3); x[3:6]=xt[3:6]*ez(t/T[1]); x[29:]=xt[29:]
        elif t<=T[3]: w=ez((t-T[2])/(T[3]-T[2])); x=xt*(1-w)+xp*w
        elif t<=T[4]: x=xp.copy()
        else:
            tt=(t-T[4])/(T[5]-T[4]); w1=ez(tt/.28); w2=ez((tt-.22-atr*1.2)/.5); y=xp*(1-w1)+xt*w1; x=y*(1-w2)+ab*w2; x[:3]=xt[:3]*w1+xp[:3]*(1-w1)+sa*ez((tt-.34)/.66); x[3:6]=xt[3:6]*(1-ez((tt-.3)/.7)*.6)
        X.append(x)
    X=np.array(X,np.float32); Y=X.copy(); pr=np.full(NX,10.); pr[:3]=260; pr[29:]=60; cc=dict(c); cc['px']=jn.asarray(pr,jn.float32); cc['mole']=jn.asarray(.0001,jn.float32); cc['wp']=jn.asarray(3.,jn.float32); fx=[]
    for i in range(N):
        t=i/FPS
        if T[2]-.01<=t<=T[4]+.28*(T[5]-T[4])*.5: fx.append(1); continue
        P=posa(M,X[i],c)[0]; fx.append(0)
        if np.asarray(tri(c['g'],c['o'],c['h'],jn.asarray(P))).min()>.0004: continue
        cc['x0']=jn.asarray(X[i]); st=X[i]+(Y[i-1]-X[i-1] if i else 0)*.8; Y[i],_=lm(M,st,cc,12)
    from scipy.ndimage import gaussian_filter1d; D=Y-X; Z=X+gaussian_filter1d(D,.7,axis=0,mode='nearest'); 
    for i in range(N):
        if fx[i]: Z[i]=X[i]
    m=[]; R=[]
    for i in range(N):
        P,_,_,p,_,fal=posa(M,Z[i],c); d=dist(*ml,P)*1000; m.append((round(-d[M.carne>0].min(),2),round(-d[M.carne==0].min(),2),*p.round(),round(fal*1000,1)))
    m=np.array(m,float); seg=np.arange(N)/FPS; r={}
    for k,a,b in zip(FASE,T[:-1],T[1:]): q=(seg>=a-1e-6)&(seg<=b+1e-6); r[k]=dict(polpa=max(0,m[q,0].max()),resto=max(0,m[q,1].max()),punho=[abs(m[q,2]).max(),abs(m[q,3]).max()],falta_braco=m[q,4].max())
    vel=np.abs(np.diff(Z[:,6:29],axis=0)).max()*FPS/G; ace=np.abs(np.diff(Z,2,axis=0))[:,6:29].max()/G
    return Z,xt,T,r,dict(giro_max_graus_s=round(float(vel)),tranco=round(float(ace),1))
if __name__=='__main__':
    for q in sys.argv[1].split(','):
        M=carrega(q)
        for n in sys.argv[2].split(','):
            xp=np.load(f'x_{n}_{q}.npy'); t=time.time(); Z,xt,T,r,e=filme(M,n,xp); np.savez(f'f_{n}_{q}.npz',Z=Z,T=T,xt=xt,xp=xp); print(q,n,round(time.time()-t),'s',e,flush=True); [print('    ',k,v) for k,v in r.items()]
