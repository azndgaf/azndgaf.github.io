"""Roupa com molde: tubo reto de costura, corpo que baixa o braço, dobra que nasce onde o corpo dobra.
python3 tecido.py marina camiseta jeans  -> ../roupa/<peca>@marina.bin.gz (feita na própria pessoa)"""
import sys,json,time
sys.path.insert(0,'teste')
QUEM=sys.argv[1] if __name__=='__main__' else 'marina'
import vejo
from lote import L as LOTE
FICHAS=dict(LOTE)
import roupa as R
from roupa import *
TC=ctypes.CDLL('/home/claude/tmp/tecido.so')
class Sob(Corpo):
    """o mesmo Corpo da fábrica, na forma de uma pessoa do lote"""
    def __init__(s,S):
        cp,inf=solta([dict(S=S)],True);R.corpos[0]=cp[0];R.info[0]=json.loads(inf.strip().split('\n')[0]);super().__init__(0);s.sx='f' if S['sexo']>.5 else 'm';s.S=S
def rot(ax,g):
    a=np.radians(g);x,y,z=np.array(ax,float)/np.linalg.norm(ax);c,s_=np.cos(a),np.sin(a);return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s_,x*z*(1-c)+y*s_],[y*x*(1-c)+z*s_,c+y*y*(1-c),y*z*(1-c)-x*s_],[z*x*(1-c)-y*s_,z*y*(1-c)+x*s_,c+z*z*(1-c)]])
def matrizes(c,k):
    """k 0 = pose do esqueleto, 1 = em pé, braço caído, cotovelo solto, pés na largura do quadril"""
    J=c.J;M=np.tile(np.eye(4),(len(OS),1,1))
    def em(p,Q): m=np.eye(4);m[:3,:3]=Q;m[:3,3]=p-Q@p;return m
    for sd,sg in(('L',1),('R',-1)):
        a=J[sd+' UpperArm'];b=J[sd+' Forearm'];h=J[sd+' Hand'];d=(b-a)/np.linalg.norm(b-a);ab=np.degrees(np.arctan2(abs(d[0]),-d[1]))
        cl_=em(J[sd+' Clavicle'],rot([0,0,1],-sg*3.5*k)); up=cl_@em(a,rot([0,0,1],-sg*(ab-9)*k)@rot([1,0,0],3*k)); fo=up@em(b,rot([1,0,0],-13*k)@rot([0,0,1],-sg*0*k))
        t=J[sd+' Thigh'];f=J[sd+' Foot'];ap=np.degrees(np.arctan2(abs(f[0])-abs(t[0]),t[1]-f[1])); th=em(t,rot([0,0,1],-sg*(ap-.5)*k)); ft=th@em(f,rot([0,0,1],sg*(ap-.5)*k))
        for i,o in enumerate(OS):
            if not o.startswith(sd+' '):continue
            r=o[2:]
            if r=='Clavicle':M[i]=cl_
            elif r=='UpperArm':M[i]=up
            elif r in('Forearm','Torce','Hand') or 'Finger' in r:M[i]=fo
            elif r in('Thigh','Calf'):M[i]=th
            elif r in('Foot','Toe0'):M[i]=ft
    return M
def pele_(X,w,M): m=np.einsum('ij,jkl->ikl',w,M);return np.einsum('ikl,il->ik',m[:,:3,:3],X)+m[:,:3,3]
def volta(X,w,M): m=np.linalg.inv(np.einsum('ij,jkl->ikl',w,M));return np.einsum('ikl,il->ik',m[:,:3,:3],X)+m[:,:3,3]
def fatia(Q,eixo_a,eixo_b,n=48):
    """raio do contorno convexo por ângulo"""
    a=np.arange(n)/n*2*np.pi;d=np.stack([np.sin(a),np.cos(a)],1);s=(Q@d.T).max(0);dif=np.cos(a[:,None]-a[None]);return np.where(dif>.12,s[None]/np.maximum(dif,.12),9).min(1)
def molde(c,x,t,ce,ax,Q,qt,raio,n=48,passo=.02,cresce=None):
    """leva cada ponto x para a superfície do molde: contorno convexo do corpo + sobra, nunca menor que raio(t).
    ce(t): centro; ax: (u,v) eixos da fatia; Q,qt: pontos da pele e o t deles"""
    ts=np.arange(qt.min(),qt.max()+passo,passo);Rr=[]
    for a in ts:
        m=np.abs(qt-a)<passo*.9
        Rr.append(fatia(np.stack([(Q[m]-ce(a))@ax[0],(Q[m]-ce(a))@ax[1]],1),0,0,n) if m.sum()>8 else np.full(n,np.nan))
    Rr=np.array(Rr);ok=~np.isnan(Rr[:,0]);Rr=np.stack([np.interp(ts,ts[ok],Rr[ok,j]) for j in range(n)],1)
    if cresce is not None: Rr=cresce(ts,Rr)
    rt=raio(ts);per=Rr.mean(1);Rr=Rr*np.maximum(1,rt/per)[:,None]
    q=x-np.array([ce(a) for a in t]);u=q@ax[0];v=q@ax[1];th=(np.arctan2(u,v)%(2*np.pi))/(2*np.pi)*n;i=np.clip((t-ts[0])/passo,0,len(ts)-1.001);i0=i.astype(int);fi=i-i0;j0=th.astype(int)%n;fj=th-th.astype(int);j1=(j0+1)%n;i1=np.minimum(i0+1,len(ts)-1)
    r=(Rr[i0,j0]*(1-fj)+Rr[i0,j1]*fj)*(1-fi)+(Rr[i1,j0]*(1-fj)+Rr[i1,j1]*fj)*fi;l=np.hypot(u,v)+1e-9;k=r/l
    return x+(u*(k-1))[:,None]*ax[0]+(v*(k-1))[:,None]*ax[1],r
def corpo_denso(c):
    """colisor: a pele de verdade, só o bico do peito e o umbigo amaciados"""
    ok=((T0<nPe)|(T0>=nI)).all(1);T=T0[ok];Pq=c.P.copy();e,A=viz(T,len(Pq));w=(ss(.45,.6,c.h)*ss(.95,.85,c.h)*(c.wb<.3)*(c.cz>.03)*(.9 if c.sx=='f' else .6)+.25*(c.h>-.05)*(c.h<.9)*(c.wb<.3))[:,None]
    # entre as nádegas e entre os seios o pano passa reto
    rg=np.exp(-(c.P[:,0]/.030)**2)*(c.wb<.2);w=np.maximum(w,(rg*np.maximum(ss(-.12,-.02,c.h)*ss(.30,.18,c.h)*(c.cz<0),ss(.5,.6,c.h)*ss(.9,.8,c.h)*(c.cz>0)))[:,None])
    for _ in range(34):Pq=Pq+np.minimum(w,.9)*.6*(A@Pq-Pq)
    P,T,_=refina(Pq,T,{},1);return P,T
def eixos(d): d=d/np.linalg.norm(d);u=np.cross(d,[0,0,1.]);u/=np.linalg.norm(u);return u,np.cross(u,d)
# medida de costura de cada peça: raio em metros (circunferência / 6,28)
CORTE={
 'camiseta':dict(tronco=1.10,sobra=.012,manga=(.092,.080),dob=.035,comp=.55,mar=.0028,peso=3.2,longo=1.0,cai=.0),
 'baby_look':dict(tronco=1.02,sobra=.004,manga=(.076,.066),dob=.03,comp=.5,mar=.0025,peso=3.,longo=1.),
 'camisa_curta':dict(tronco=1.13,sobra=.014,manga=(.100,.094),dob=.10,comp=.62,mar=.0034,peso=3.,longo=1.),
 'camisa':dict(tronco=1.13,sobra=.014,manga=(.098,.056),dob=.10,comp=.62,mar=.0034,peso=3.,longo=1.03),
 'moletom':dict(tronco=1.20,sobra=.022,manga=(.108,.062),dob=.22,comp=.7,mar=.005,peso=3.6,longo=1.05),
 'jeans':dict(perna=[(0,1.02),(.35,1.02),(1.0,.063),(1.9,.056)],dob=.42,comp=.88,mar=.0035,peso=3.0,longo=1.03),
 'jeans_justo':dict(perna=[(0,1.0),(.35,1.0),(1.0,.058),(1.9,.050)],dob=.18,comp=.7,mar=.003,peso=3.4,longo=1.04),
 'calca_social':dict(perna=[(0,1.05),(.35,1.05),(1.0,.076),(1.9,.066)],dob=.07,comp=.6,mar=.0035,peso=3.4,longo=1.02)}
def corta(c,nome,sub=2):
    t=MODELO[nome];f=t['f'];g=R.costura(c,nome,f,1.,1.,alisa=30,mar=.004,sub=sub,passos=0,fixa=None);return g,t
def topologia(T,N):
    e,A=viz(T,N);op={}
    for a,b,d in T.tolist():
        for p,q,r in((a,b,d),(b,d,a),(d,a,b)):op.setdefault((p,q) if p<q else (q,p),[]).append(r)
    return e,A,np.array([v for v in op.values() if len(v)==2])
def pesos(c,g,A,bd):
    """peso do osso escorrido pelo pano, já com quatro ossos: é o mesmo que o jogo vai usar"""
    bw=g['S']@W
    for sd in 'LR':a,b=OS.index(sd+' Forearm'),OS.index(sd+' Torce');bw[:,a]+=bw[:,b];bw[:,b]=0
    if g['nome'] in CORTE and 'tronco' in CORTE[g['nome']]:
        pv=OS.index('Pelvis')
        for sd in'LR':a=OS.index(sd+' Thigh');t=bw[:,a].copy();bw[:,a]=t*.4;bw[:,pv]+=t*.6
    for _ in range(40): bw=bw*.4+.6*(A@bw)
    i=np.argsort(-bw,1)[:,:4];o=np.zeros_like(bw);np.put_along_axis(o,i,np.take_along_axis(bw,i,1),1);return o/o.sum(1,keepdims=True)
def cose(c,nome,baixo_=None):
    K=CORTE[nome];t0=time.time();g,t=corta(c,nome);S,T=g['S'],g['T'];N=S.shape[0];x=S@c.P;nn=g['nn'];val=lambda v:S@v;e,A,be=topologia(T,N);bd=g['bd'];P=c.P;pele=(np.arange(len(P))>=nI)
    wb,wp,br,pe,h=val(c.wb),val(c.wp),val(c.braco),val(c.perna),val(c.h); y=x+nn*.006; w_=np.where(bd,0.,1.)[:,None]
    for _ in range(60): y=y+.6*(A@y-y)*np.where(bd,.0,1.)[:,None]
    y=y+nn*np.maximum(0,.005-((y-x)*nn).sum(1))[:,None]; X0=y.copy(); fl=np.ones(N)
    if 'tronco' in K:
        # tronco: do peito para baixo o pano desce reto
        J=c.J;czy=lambda a:np.array([0,a,np.interp(a,[J['Pelvis'][1],J['Spine2'][1]],[J['Pelvis'][2],J['Spine2'][2]])]); m=pele&(c.wb<.25)&(c.wp<.6);Q=P[m]
        ypeito=c.y0+.66*(c.y1-c.y0)
        def cresce(ts,Rr):
            pt_=Rr[np.argmin(np.abs(ts-ypeito))]*K['tronco']; ab=ss(ypeito+.16,ypeito,ts)[:,None]; return np.maximum(Rr+.004+K['sobra']*ab,pt_*ab)
        Xt,_=molde(c,y,x[:,1],czy,(np.array([1.,0,0]),np.array([0,0,1.])),Q,Q[:,1],lambda a:0*a,cresce=cresce)
        k=(ss(ypeito+.13,ypeito-.02,x[:,1])*ss(.55,.15,wb))[:,None]; X0=X0*(1-k)+Xt*k
        for sd,sg in(('L',1),('R',-1)): # manga: tubo no eixo do braço
            a,b,hh=J[sd+' UpperArm'],J[sd+' Forearm'],J[sd+' Hand'];m=pele&(c.wb>.4)&(P[:,0]*sg>0)&(c.braco<1.97)&(c.braco>.08);fim=min(t['f'](c)[0]*0+{'camiseta':.62,'baby_look':.36,'camisa_curta':.68}.get(nome,1.95),1.95)
            ce=lambda s,a=a,b=b,hh=hh:a+(b-a)*min(s,1)+(hh-b)*max(s-1,0); r0,r1=K['manga'];Lb=np.linalg.norm(b-a)
            Xm,_=molde(c,y,br,ce,eixos(b-a),P[m],c.braco[m],lambda s:np.interp(s,[.1,fim],[r0,r1]),passo=.05,cresce=lambda ts,Rr:Rr+.006)
            q=(x[:,0]*sg>0);k=(ss(.35,.85,wb)*ss(.10,.42,br)*q)[:,None];X0=X0*(1-k)+Xm*k
        fl=np.where(wb>.5,1+(K['longo']-1)*2*(nome in('camisa','moletom')),1.)
    if 'perna' in K:
        J=c.J;tt=[a for a,_ in K['perna']]
        for sd,sg in(('L',1),('R',-1)):
            a,b,f=J[sd+' Thigh'],J[sd+' Calf'],J[sd+' Foot'];m=pele&(c.wp>.5)&(P[:,0]*sg>0)&(c.perna>.06)&(c.perna<1.96); ce=lambda s,a=a,b=b,f=f:a+(b-a)*min(s,1)+(f-b)*max(s-1,0)
            def raio(s): # os dois primeiros são múltiplos da coxa; os outros, metros
                return s*0
            kc=K['perna'][0][1]; r1,r2=K['perna'][2][1],K['perna'][3][1]
            def cresce(ts,Rr):
                per=Rr.mean(1);cx=per[np.argmin(np.abs(ts-.30))]; alvo=np.interp(ts,[0,.30,1.0,1.9],[cx*kc*1.05,cx*kc,max(r1,cx*.70),max(r2,cx*.63)]);red=ss(.5,1.6,ts)[:,None]; Rm=Rr*(1-red*.8)+per[:,None]*red*.8;return np.maximum(Rr+.004,Rm*np.maximum(1,alvo/per)[:,None])
            Xm,_=molde(c,y,pe,ce,eixos(f-a),P[m],c.perna[m],raio,passo=.05,cresce=cresce); q=(x[:,0]*sg>0);k=(ss(.12,.40,pe)*ss(.4,.8,wp)*q)[:,None];X0=X0*(1-k)+Xm*k
        fl=1+(K['longo']-1)*ss(.9,1.5,pe)*2
    for _ in range(8): X0=X0+.5*(A@X0-X0)*w_
    R.alisa_borda(type('p',(),dict(x=X0,T=T,c=c))(),[]) if 0 else None
    # borda limpa: gola, manga e barra
    q=type('p',(),{})();q.x=X0;q.T=T;q.c=c;R.alisa_borda(q,laços(bordas(T)));X0=q.x
    ax=S@c.eixo;ax/=np.linalg.norm(ax,axis=1,keepdims=True)
    def rep(a,b):
        d=X0[b]-X0[a];ex=ax[a]+ax[b];ex/=np.linalg.norm(ex,axis=1,keepdims=True)+1e-9;pa=(d*ex).sum(1);return np.sqrt((pa*(fl[a]+fl[b])/2)**2+np.maximum((d*d).sum(1)-pa**2,0))
    G=t['fixa'](c,val) if t.get('fixa') else np.zeros(N,bool); im=np.where(G,0,1.).astype('f4').copy()
    bw=pesos(c,g,A,bd); E=np.concatenate([e,be]).astype('i4');L_=np.concatenate([rep(e[:,0],e[:,1]),rep(be[:,0],be[:,1])]).astype('f4');k1=np.r_[np.full(len(e),.96),np.full(len(be),K['dob'])].astype('f4');k2=np.r_[np.full(len(e),K['comp']),np.full(len(be),K['dob'])].astype('f4')
    # barra e punho são pano dobrado e costurado: mais duros
    db=cKDTree(X0[bd]).query(X0)[0] if bd.any() else np.full(N,9.);du=db<(.028 if 'perna' not in K else .022);z_=du[be].all(1);k1[len(e):][z_]=np.maximum(k1[len(e):][z_],.45);k2[len(e):][z_]=k1[len(e):][z_]
    pm=np.random.default_rng(1).permutation(len(E));E,L_,k1,k2=E[pm].copy(),L_[pm].copy(),k1[pm].copy(),k2[pm].copy()
    P2,T2=corpo_denso(c)
    n0=len(P);e2=np.unique(np.sort(np.concatenate([T0[:,[0,1]],T0[:,[1,2]],T0[:,[2,0]]]),1),axis=0)
    jd,ji=cKDTree(P).query(P2,k=3);wq=1/(jd+1e-4);wq/=wq.sum(1,keepdims=True);WP=sum(W[ji[:,k]]*wq[:,k:k+1] for k in range(3)); usa=np.ones(len(P2),bool)
    # presilha: distância pelo molde até o ponto preso mais perto
    from scipy.sparse.csgraph import dijkstra
    gr=sp.coo_matrix((np.linalg.norm(X0[e[:,0]]-X0[e[:,1]],axis=1),(e[:,0],e[:,1])),(N,N)).tocsr(); fonte=np.nonzero(G)[0]; dd_,_,fo_=dijkstra(gr,directed=False,indices=fonte,return_predecessors=True,min_only=True); ti=np.where(np.isfinite(dd_)&~G,fo_,-1).astype('i4').copy();tl=(np.where(np.isfinite(dd_),dd_,9)*(1.0 if 'perna' in K else 1.0)*np.maximum(1,fl)+.004).astype('f4').copy()
    pin=X0+0; n2=normais(X0,T); pinS=x+nn*(.0030+.0012*(nome not in('camiseta','baby_look'))); 
    X=X0.astype('f4').copy();V=np.zeros_like(X); mg=np.full(N,K['mar'],'f4'); TC.tec_zera(N); ant=None
    etapas=[0]*3+[i/26 for i in range(1,27)]+[1]*int(16)
    pinA=np.where(G[:,None],pinS,X0)
    for it,kk in enumerate(etapas):
        M=matrizes(c,ss(0,1,kk));B=pele_(P2,WP,M).astype('f4').copy();Nb=normais(B.astype(float),T2).astype('f4').copy();np_=8
        if baixo_ is not None: # por cima de outra peça: ela também empurra
            Bq=pele_(baixo_['x'],baixo_['bw'],M);B=np.concatenate([B,Bq.astype('f4')]).copy();Nb=np.concatenate([Nb,normais(Bq,baixo_['T']).astype('f4')]).copy()
        bm=((B-ant)/np_ if ant is not None else np.zeros_like(B)).astype('f4').copy();ant=B.copy()
        alvo=pele_(pinA,bw,M).astype('f4');X[G]=alvo[G]; TC.tec_corpo(len(B),pt(B)); fim=it>=len(etapas)-8
        TC.tec_anda(N,pt(X),pt(V),pt(im),len(E),pt(E),pt(L_),pt(k1),pt(k2),pt(B),pt(Nb),pt(bm),pt(mg),pt(ti),pt(tl),np_,26,cf(1/90),cf(K['peso']*1.5),cf(.10 if 'perna' in K else .16),cf(.90 if fim else .975))
    # beliscão: ponto que dobrou sobre si mesmo cede para a média dos vizinhos
    Xp=X.astype(float)
    for r in range(14):
        n_=normais(Xp,T);b_=((A@n_)*n_).sum(1);w=(np.clip((.80-b_)/.3,0,1)*np.where(G,0,1))[:,None] if r>1 else .35*np.where(G,0,1.)[:,None]; Xp=Xp+w*.8*(A@Xp-Xp)
    M=matrizes(c,1); Xf=volta(Xp,bw,M); print(f'{nome}: {N} v {len(T)} tri, molde a {100*np.linalg.norm(X0-x,axis=1).mean():.1f} cm da pele, {time.time()-t0:.0f} s',flush=True)
    g.update(x=Xf,X0=X0,pose=Xp,bw=bw,sob=c);return g,t
def cavado(x,T):
    """sombra que mora na dobra: quanto o ponto está abaixo da vizinhança, em duas escalas"""
    e,A=viz(T,len(x));n=normais(x,T);o=np.zeros(len(x));y=x.copy()
    for k in range(1,31):
        y=.4*y+.6*(A@y)
        if k in(8,30): o+=((y-x)*n).sum(1)*(110 if k==8 else 60)
    for _ in range(2):o=.5*o+.5*(A@o)
    return np.clip(1-np.maximum(o,-.12)*.9,.42,1.10)
def grava_sob(g,t,c,quem,lods):
    R.alisa_borda=lambda *a,**k:None
    p=acaba(g,c,t); o=p.org; X0=g['X0'][o]+(p.x-g['x'][o]); xr=p.x; p.x=X0; C=campos(p,c,g); p.x=xr
    R.campos=lambda *a:C; ao=cavado(xr[:p.N0],p.T[(p.T<p.N0).all(1)])[o]; bw=g['bw'][o]; bi=np.argsort(-bw,1)[:,:4];bq=np.take_along_axis(bw,bi,1);bq/=bq.sum(1,keepdims=True);bq=np.round(bq*255).astype(int);bq[:,0]+=255-bq.sum(1)
    p.sob=quem;p.pr=X0;p.ao=ao;p.bi=bi;p.bq=bq; f=len(p.T); grava(p,c,g,t,[a/f for a in lods]); R.campos=campos
if __name__=='__main__':
    c=Sob(FICHAS[QUEM]); M=matrizes(c,1);Bp=pele_(c.P,W,M); ims=[]
    G_={}
    for n in sorted(sys.argv[2:],key=lambda n:'perna' not in CORTE[n]):
        g,t=cose(c,n,None if 'perna' in CORTE[n] else next(iter(G_.values()),None));G_[n]=g;pickle.dump({k:v for k,v in g.items() if k in('x','X0','pose','bw','T','S','bd','nome','sx')},open(f'/home/claude/tmp/tec-{QUEM}-{n}.pkl','wb')); ims.append(g);grava_sob(g,t,c,QUEM,[26000,5200 if 'tronco' in CORTE[n] else 4600,2000,620,170])
    k=sum((len(g['x']) for g in ims),0);PP=[Bp];TT=[T0[((T0<nPe)|(T0>=nI)).all(1)&~((c.h[T0]<.97)&(c.h[T0]>-.5)&(c.wb[T0]<.5)).any(1)&~((c.wp[T0]>.5)&(c.perna[T0]<1.7)).any(1)]];CC=[np.tile([.55,.38,.30],(len(Bp),1))];o=len(Bp)
    for g in ims:PP.append(g['pose']);TT.append(g['T']+o);CC.append(np.tile([.75,.75,.72] if 'perna' not in CORTE[g['nome']] else [.25,.34,.5],(len(g['x']),1)));o+=len(g['x'])
    PP=np.concatenate(PP);TT=np.concatenate(TT);CC=np.concatenate(CC)
    lado(*[foto(PP,TT,az=a,W=560,H=1300,centro=[0,.80,0],escala=760,cor=CC) for a in(20,-60,180)]).save('/home/claude/tmp/a.png')
