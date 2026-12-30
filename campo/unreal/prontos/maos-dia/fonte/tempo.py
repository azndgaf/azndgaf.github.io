"""Do toque à mão no tempo: chegar, encostar, apertar, segurar, largar. tempo.py quem peca,peca"""
from quatro import *
FPS=30
# de onde a mão vem e para onde sai, no referencial da peça (m)
VEM=dict(porta_da_loja=([-.32,-.08,.03],[-.13,-.03,.07]),geladeira=([.05,-.10,.32],[.07,-.02,.13]),tomate=([.05,.13,.12],[.04,.12,.08]),limao=([.05,.13,.12],[.04,.12,.08]),garrafa=([.07,-.05,.20],[.08,.0,.13]))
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
BARRA=('porta_da_loja','geladeira')
def largo(n):
    C,ml=camp(n)
    if n in BARRA and 'gc' not in C: lo,hi=[np.array(v) for v in PECA[n]['caixa']]; k=campo(*ml,lo-.26,hi+.26,h=.0042); C['gc'],C['oc'],C['hc']=k['g'],k['o'],k['h']
    return C,ml
def saida(M,n,xt,ab,K=44):
    """do toque até a mão livre, passo a passo, sem atravessar; ao contrário, é a chegada"""
    s=spec(n,M.q); C,ml=largo(n); c=ctx(M,C,{},xt,s['R0'],s['ombro']); ve=np.array(VEM[n][0]); Rh=np.asarray(posa(M,xt,c)[1][0]); p=Rh[:,1]; f=Rh[:,0]; pr=np.full(NX,5.); pr[:3]=500; pr[3:6]=40; pr[7:22:4]=20; pr[24:27]=7; pr[29:]=60; cc=dict(c); cc['px']=jn.asarray(pr,jn.float32); cc['mole']=jn.asarray(-.0009,jn.float32); cc['wp']=jn.asarray(6.,jn.float32); X=[xt.copy()]; ant=xt.copy()
    if M.q=='ele' and n=='geladeira': Se=np.load('S_geladeira_ela.npy')      # a mão dele, mais grossa, segue o caminho que passou nela
    for k in range(1,K+1):
        u=k/K; r=xt.copy()
        if n in BARRA:
            a=ez(u/.30); b=ez((u-.10)/.56); d=ez((u-.60)/.40); r[8:22:4]=xt[8:22:4]*(1-.60*a)*(1-.3*d); r[9:22:4]=xt[9:22:4]*(1-.95*a); r[6:22:4]=xt[6:22:4]*(1-a)+np.minimum(xt[6:22:4]+16*G,70*G)*a; r[6:22:4]=r[6:22:4]*(1-d)+24*G*d; r[24:29]=xt[24:29]*(1-a)+ab[24:29]*a; w=-p*.088*b+(ve+p*.050)*d
        else: a=ez(u/.45); b=ez((u-.10)/.90); r[6:29]=xt[6:29]*(1-a)+ab[6:29]*a; w=ve*b
        r[:3]=xt[:3]+w
        if M.q=='ele' and n=='geladeira': r=xt+Se[k]-Se[0]
        cc['x0']=jn.asarray(r,jn.float32); y,_=lm(M,ant+(r-X[-1]*0-r0 if k>1 else r-xt),cc,14); r0=r.copy(); X.append(y); ant=y
    from scipy.ndimage import gaussian_filter1d; X=np.array(X); A,_c,_r2=funcs(M)
    pq=np.full(NX,18.); pq[:3]=420; pq[3:6]=70; pq[29:]=60; cc['px']=jn.asarray(pq,jn.float32); cc['mole']=jn.asarray(-.0005,jn.float32); cc['wp']=jn.asarray(9.,jn.float32)
    for sg in(1.2,.8,.5):
        Y=gaussian_filter1d(X,sg,axis=0,mode='nearest'); Y[0]=X[0]
        for k in range(1,K+1):
            if np.asarray(dois(c,jn.asarray(posa(M,Y[k],c)[0]))).min()<.0003: cc['x0']=jn.asarray(Y[k]); Y[k],_=lm(M,Y[k],cc,10)
        X=Y
    pen=[round(float(-np.asarray(dois(c,jn.asarray(posa(M,x,c)[0]))).min()*1000),1) for x in X]; print('      caminho',pen,flush=True); np.save(f'S_{n}_{M.q}.npy',X)
    return X
def filme(M,n,xp):
    s=spec(n,M.q); C,ml=camp(n); c=ctx(M,C,{},xp,s['R0'],s['ombro']); xt,ab=chaves(M,n,xp,c); S=saida(M,n,xt,ab); from scipy.ndimage import gaussian_filter1d; from scipy.interpolate import PchipInterpolator
    S2=S; K=len(S)-1;  I=PchipInterpolator(np.arange(K+1)/K,S2,axis=0); F=dict(FASE,chegar=.95 if n in BARRA else .70,largar=.80 if n in BARRA else .60); T=np.cumsum([0]+list(F.values())); N=int(round(T[-1]*FPS))+1; X=[]
    for i in range(N):
        t=i/FPS
        if t<=T[1]: u=t/T[1]; X.append(I(np.clip((1-u)**1.7*(1+.7*u)*.985+.015*(1-u),0,1)))
        elif t<=T[2]: X.append(xt)
        elif t<=T[3]: w=ez((t-T[2])/(T[3]-T[2])); X.append(xt*(1-w)+xp*w)
        elif t<=T[4]: X.append(xp)
        else: u=(t-T[4])/(T[5]-T[4]); w=ez(u/.16); X.append(xp*(1-w)+xt*w if u<.16 else I(np.clip(((u-.16)/.84)**1.6,0,1)))
    Z=np.array(X,np.float32); C2,_m=largo(n); cc=ctx(M,C2,{},xt,s['R0'],s['ombro']); pq=np.full(NX,18.); pq[:3]=420; pq[3:6]=70; pq[29:]=60; cc['px']=jn.asarray(pq,jn.float32); cc['mole']=jn.asarray(-.0002,jn.float32); cc['wp']=jn.asarray(9.,jn.float32)
    for i in range(N):
        t=i/FPS
        if t<T[1]-.02 or t>T[4]+.16*(T[5]-T[4])+.02:
            if -dist(*ml,posa(M,Z[i],c)[0]).min()>.0007: cc['x0']=jn.asarray(Z[i]); Z[i],_=lm(M,Z[i],cc,12)
    m=[]
    for i in range(N): P,_,_,p,_,fal=posa(M,Z[i],c); d=dist(*ml,P)*1000; m.append((-d[M.carne>0].min(),-d[M.carne==0].min(),*p,fal*1000))
    m=np.array(m,float).round(2); seg=np.arange(N)/FPS; r={}
    for k,a,b in zip(F,T[:-1],T[1:]): q=(seg>=a-1e-6)&(seg<=b+1e-6); r[k]=[float(max(0,m[q,0].max())),float(max(0,m[q,1].max())),float(abs(m[q,2]).max()),float(abs(m[q,3]).max()),float(m[q,4].max())]
    vel=np.abs(np.diff(Z[:,6:29],axis=0)).max()*FPS/G; ace=np.abs(np.diff(Z,2,axis=0))[:,6:29].max()/G
    return Z,xt,T,r,dict(giro_max_graus_s=round(float(vel)),tranco=round(float(ace),1),colunas='polpa mm, resto mm, punho dobra, punho lado, falta de braço mm')
if __name__=='__main__':
    for q in sys.argv[1].split(','):
        M=carrega(q)
        for n in sys.argv[2].split(','):
            xp=np.load(f'x_{n}_{q}.npy'); t=time.time(); Z,xt,T,r,e=filme(M,n,xp); np.savez(f'f_{n}_{q}.npz',Z=Z,T=T,xt=xt,xp=xp); print(q,n,round(time.time()-t),'s',e,flush=True); [print('    ',k,v) for k,v in r.items()]
