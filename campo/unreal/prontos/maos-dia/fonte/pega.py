"""Resolvedor de pega por contato: a pele inteira da mão contra a distância até a peça de verdade (Levenberg-Marquardt).
Referencial: o da peça no glTF (metros, Y para cima). Mão direita; a esquerda é o espelho."""
import os; os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=true')
import numpy as np,jax,jax.numpy as jn,igl,functools
jax.config.update('jax_enable_x64',False)
G=np.pi/180; DD=('index','middle','ring','pinky'); N=dict()
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
un=lambda v:v/np.linalg.norm(v)
class Mao: pass
def catmull(F,A):
    n=len(A); fp=A[F].mean(1); E=np.sort(np.stack([F,np.roll(F,-1,1)],-1).reshape(-1,2),1); ue,inv=np.unique(E,axis=0,return_inverse=True); inv=inv.ravel(); ne=len(ue); fi=np.repeat(np.arange(len(F)),4); s=np.zeros((ne,A.shape[1]));c=np.bincount(inv,minlength=ne); np.add.at(s,inv,fp[fi]); mid=A[ue].mean(1); ep=np.where((c==2)[:,None],(A[ue].sum(1)+s)/4,mid); b=c<2
    val=np.bincount(F.ravel(),minlength=n); Q=np.zeros_like(A); np.add.at(Q,F.ravel(),fp[fi]); Rr=np.zeros_like(A); np.add.at(Rr,ue.ravel(),np.repeat(mid,2,0)); ev=np.bincount(ue.ravel(),minlength=n); v=np.maximum(val,1)[:,None]; vp=(Q/v+2*Rr/np.maximum(ev,1)[:,None]+(v-3)*A)/v; bv=np.zeros(n,bool); bv[ue[b].ravel()]=True; vp[bv]=A[bv]
    e=inv.reshape(-1,4)+n; f=np.arange(len(F))+n+ne; F2=np.concatenate([np.stack([F[:,k],e[:,k],f,e[:,k-1]],1) for k in range(4)]); return F2,np.concatenate([vp,ep,fp])
def carrega(q,z=None):
    z=np.load(f'/home/claude/mh/w/mao_{q}.npz') if z is None else z; M=Mao(); M.q=q; M.nomes=[str(x) for x in z['nomes']]; ix={n:i for i,n in enumerate(M.nomes)}; M.ix=ix; J=z['J'].copy(); X=z['X']; V=z['V']; W=z['W'].copy(); M.F=z['F']; M.FT=z['FT']; M.UV=z['UV']; M.pai=z['pai']; k=np.linalg.norm(V.max(0)[0])/.19
    # nó dos dedos no lugar do osso, atrás da dobra da pele
    for d,r in zip(DD,(.013,.014,.013,.011)):
        a,b,c=ix[d+'_metacarpal'],ix[d+'_01'],ix[d+'_02']; e=un(J[a]-J[b]); J[b]=J[b]+e*r*k; J[b][1]-=.0015*k; u=(V-J[b])@un(J[c]-J[b]); pal=sm(-.006,.010,V[:,1]-J[b][1])*k; S=W[:,a]+W[:,b]; g=sm(-.007*k+.009*pal,.009*k+.012*pal,u); W[:,a]=S*(1-g); W[:,b]=S*g
    J[ix['index_metacarpal']]+=np.array([0,0,.012])*k; J[ix['ring_metacarpal']]+=np.array([0,0,.006])*k; J[ix['pinky_metacarpal']]+=np.array([0,0,-.004])*k
    # malha de prova: subdivide uma vez, com os pesos junto
    M.F,A=catmull(M.F,np.concatenate([V,W],1)); V,W=A[:,:3],A[:,3:]; W=W/W.sum(1)[:,None]; M.J=J; M.V=V; M.W=W; n=np.zeros_like(V); P=V[M.F]; fn=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1])
    for a in range(4): np.add.at(n,M.F[:,a],fn)
    M.n=n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
    if (M.n*(V-V[W[:,0]>.5].mean(0)))[W[:,0]>.9].sum()<0: M.n*=-1
    tip={}; 
    for d,l in [('thumb','thumb_03')]+[(d,d+'_03') for d in DD]:
        i=ix[l]; s=W[:,i]>.6; e=un(X[i]-J[i]); u=(V[s]-J[i])@e; tip[d]=J[i]+e*(u.max()-.004); 
    M.tip=tip
    # eixos: dobra (para a palma) e abertura de cada dedo
    ax={}; vz=np.array([0,1.,0])
    for d in DD:
        a=[J[ix[d+f'_0{k}']] for k in(1,2,3)]+[tip[d]]; b=[un(a[i+1]-a[i]) for i in range(3)]; e=un(np.cross(b[0],b[2])); ax[d]=(e,np.cross(e,b[0]),b)
    a=[J[ix[f'thumb_0{k}']] for k in(1,2,3)]+[tip['thumb']]; b=[un(a[i+1]-a[i]) for i in range(3)]
    M.unha=un(np.cross(b[2],[0,1.,0])); e=un(np.cross(b[2],-M.unha)); ax['thumb']=(e,None,b); M.ax=ax
    M.e=np.zeros((21,3)); 
    for d in DD:
        for kk in(1,2,3): M.e[ix[d+f'_0{kk}']]=ax[d][0]
        M.e[ix[d+'_metacarpal']]=ax[d][0]
    for kk in(1,2,3): M.e[ix[f'thumb_0{kk}']]=e
    M.ab=np.zeros((21,3)); 
    for d in DD: M.ab[ix[d+'_01']]=-ax[d][1]
    # dobra que a malha já tem parada (graus somados no relatório)
    M.rep={d:[0,np.degrees(np.arccos(np.clip(ax[d][2][0]@ax[d][2][1],-1,1))),np.degrees(np.arccos(np.clip(ax[d][2][1]@ax[d][2][2],-1,1)))] for d in DD}
    # regiões de contato na pele
    R={}
    for d in('thumb',)+DD:
        for kk in(1,2,3):
            nm=f'{d}_0{kk}'; i=ix[nm]; a=J[i]; c=tip[d] if kk==3 else J[ix[f'{d}_0{kk+1}']]; bb=un(c-a); L=np.linalg.norm(c-a); pol=np.cross(M.e[i],bb); u=(V-a)@bb/L; s=(W[:,i]>.55)&(M.n@pol>.45)&(u>(.25 if kk==3 else .15))&(u<(1.0 if kk==3 else .9)); R[nm]=np.nonzero(s)[0]
    pm=(M.n[:,1]>.35)&(W[:,ix['lowerarm']]<.05)&(V[:,0]>.012*k); foraP=W[:,[ix[x] for x in('thumb_02','thumb_03')]+[ix[d+f'_0{j}'] for d in DD for j in(1,2,3)]].sum(1)<.5
    R['palma_nos']=np.nonzero(pm&foraP&(V[:,0]>.075*k))[0]; R['palma_meio']=np.nonzero(pm&foraP&(V[:,0]>.045*k)&(V[:,0]<.08*k)&(abs(V[:,2])<.022*k))[0]; R['tenar']=np.nonzero(pm&(V[:,2]>.012*k)&(V[:,0]<.062*k)&(W[:,ix['thumb_02']]<.3))[0]; R['hipotenar']=np.nonzero(pm&foraP&(V[:,2]<-.014*k)&(V[:,0]<.066*k))[0]
    lado=np.cross(ax['index'][0],ax['index'][2][1]); s=(W[:,ix['index_02']]>.5)&(M.n@ax['index'][0]*1>.55); s2=(W[:,ix['index_02']]>.5)&(M.n@ax['index'][0]<-.55); R['lado_do_indicador']=np.nonzero(s2 if V[s2][:,2].mean()>V[s][:,2].mean() else s)[0]
    M.R=R; M.rn=list(R); mask=np.zeros((len(R),len(V)),np.float32)
    for i,r in enumerate(R): mask[i,R[r]]=1; assert len(R[r])>0,(r,len(R[r]))
    M.mask=mask; fl=np.zeros(len(V))
    for r in R: fl[R[r]]=1
    M.carne=np.maximum(fl,(M.n[:,1]>.2)*(W[:,ix['lowerarm']]<.5)*foraP)      # onde a pele é polpa
    # cápsulas para dedo contra dedo
    C=[]
    for d in('thumb',)+DD:
        for kk in(1,2,3):
            i=ix[f'{d}_0{kk}']; a=J[i]; c=tip[d] if kk==3 else J[ix[f'{d}_0{kk+1}']]; bb=c-a; s=W[:,i]>.7; u=(V[s]-a)@bb/(bb@bb); w=(u>.2)&(u<.9); r=np.median(np.linalg.norm(V[s][w]-a-u[w][:,None]*bb,axis=1)); C.append((i,a,c,r,('thumb',)+DD, d))
    M.cap=C; M.k=k
    s=np.linspace(.12,.97,4); M.cp=np.array([a+(c-a)*x for _,a,c,*_ in C for x in s],np.float32); M.ci=np.array([i for i,*_ in C for x in s]); M.cr=np.array([r for *_1,r,_a,_b in C for x in s],np.float32); fd=np.array([('thumb',)+DD.__class__(DD) and (('thumb',)+DD).index(d) for *_,d in C for x in s]); fk=np.array([j%3 for j,_ in enumerate(C) for x in s]); 
    pr=[(i,j) for i in range(60) for j in range(i) if fd[i]!=fd[j] and (abs(fd[i]-fd[j])==1 or 0 in(fd[i],fd[j])) and not(0 in(fd[i],fd[j]) and fk[i if fd[i]==0 else j]==0)]; M.pr=np.array(pr); return M
def rv(v):
    a=jn.sqrt(jn.sum(v*v)+1e-12); k=v/a; K=jn.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]); return jn.eye(3)+jn.sin(a)*K+(1-jn.cos(a))*K@K
def r6(v): a=v[:3]/jn.linalg.norm(v[:3]); b=v[3:]-a*(a@v[3:]); b=b/jn.linalg.norm(b); return jn.stack([a,b,jn.cross(a,b)],1)
# x: 0-2 punho | 3-5 giro (vetor, sobre R0) | 6-21 quatro dedos (nó, abre, meio, ponta) | 22,23 palma fecha (anelar, mínimo) | 24-26 base do polegar | 27,28 polegar | 29 cotovelo | 30-32 ombro
NX=33
def cinem(M,x,R0,ombro,bra):
    ix=M.ix; J=jn.asarray(M.J,jn.float32); R=[None]*21; O=[None]*21; e=M.e; Rh=jn.asarray(R0)@rv(x[3:6]); R[0]=Rh; O[0]=x[:3]
    def junta(i,p,L): O[i]=O[p]+R[p]@(J[i]-J[p]); R[i]=R[p]@L
    for a,d in enumerate(DD):
        m=ix[d+'_metacarpal']; junta(m,0,rv(jn.asarray(e[m],jn.float32)*(x[20+a] if a>1 else 0.))); g=x[6+4*a:10+4*a]; i=ix[d+'_01']; junta(i,m,rv(jn.asarray(M.ab[i],jn.float32)*g[1])@rv(jn.asarray(e[i],jn.float32)*g[0])); junta(i+1,i,rv(jn.asarray(e[i],jn.float32)*g[2])); junta(i+2,i+1,rv(jn.asarray(e[i],jn.float32)*g[3]))
    t=ix['thumb_01']; et=jn.asarray(e[t],jn.float32); junta(t,0,rv(x[24:27])); junta(t+1,t,rv(et*x[27])); junta(t+2,t+1,rv(et*x[28]))
    # braço: ombro, cotovelo por círculo, antebraço
    S=jn.asarray(ombro)+x[30:33]; D=x[:3]-S; L=jn.sqrt(D@D+1e-9); u,f=bra; c=jn.clip((u*u-f*f+L*L)/(2*L),-u*.999,u*.999); h=jn.sqrt(jn.maximum(u*u-c*c,1e-6)); n=D/L; dn=jn.array([0.,-1,0]); a=dn-n*(n@dn); a=a/jn.sqrt(a@a+1e-6); b=jn.cross(n,a); El=S+n*c+(a*jn.cos(x[29])+b*jn.sin(x[29]))*h; fa=(x[:3]-El); fa=fa/jn.linalg.norm(fa); q=Rh.T@fa     # antebraço visto pela mão: x = reto
    v=jn.cross(jn.array([1.,0,0]),q); cc=q[0]; K=jn.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); Rf=jn.eye(3)+K+K@K/(1+cc+1e-3); i=ix['lowerarm']; R[i]=Rh@Rf; O[i]=O[0]+R[i]@J[i]
    global _ex; nn=jn.cross(El-S,fa); sn=jn.linalg.norm(nn)/u; nn=nn/(jn.linalg.norm(nn)+1e-6); pp=Rh[:,1]; pr=jn.arctan2(pp@jn.cross(fa,-nn),-(pp@nn)); _ex=(pr,sn,S)
    return jn.stack(R),jn.stack(O),q,El,jn.maximum(L-(u+f)*.985,0)
def pele(M,R,O,V,W): J=jn.asarray(M.J,jn.float32); P=jn.einsum('bij,vj->vbi',R,V)-jn.einsum('bij,bj->bi',R,J)[None]+O[None]; return jn.einsum('vb,vbi->vi',W,P)
def tri(gr,o,h,P):
    s=jn.array(gr.shape); q=(P-o)/h; qc=jn.clip(q,0.001,s-1.002); i=jn.floor(qc).astype(int); f=qc-i; g=lambda a,b,c:gr[i[:,0]+a,i[:,1]+b,i[:,2]+c]; fx,fy,fz=f.T
    d=(g(0,0,0)*(1-fx)+g(1,0,0)*fx)*(1-fy)*(1-fz)+(g(0,1,0)*(1-fx)+g(1,1,0)*fx)*fy*(1-fz)+(g(0,0,1)*(1-fx)+g(1,0,1)*fx)*(1-fy)*fz+(g(0,1,1)*(1-fx)+g(1,1,1)*fx)*fy*fz
    return d+jn.sqrt(jn.sum(((q-qc)*h)**2,1)+1e-12)
def dois(c,P):
    q=(P-c['o'])/c['h']; fora=((q<0)|(q>jn.array(c['g'].shape)-1)).any(1); return jn.where(fora&(c['tem']>0),tri(c['gc'],c['oc'],c['hc'],P),tri(c['g'],c['o'],c['h'],P))
def campo(V,F,lo,hi,h=.001):
    lo=np.array(lo);n=np.ceil((np.array(hi)-lo)/h).astype(int)+1; P=np.stack(np.meshgrid(*[lo[i]+h*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).reshape(-1,3); d=dist(V,F,P); return dict(g=d.reshape(n).astype(np.float32),o=lo.astype(np.float32),h=np.float32(h))
def dist(V,F,P):
    V=np.asarray(V,float);F=np.asarray(F,np.int64);P=np.asarray(P,float); r=igl.signed_distance(P,V,F,sign_type=igl.SIGNED_DISTANCE_TYPE_FAST_WINDING_NUMBER); return np.asarray(r[0])
LIM=dict(no=(-20,88),ab=(-14,14),meio=(-12,100),ponta=(-12,68))
def limites():
    lo=np.full(NX,-9.);hi=np.full(NX,9.)
    for a in range(4):
        for j,k in enumerate(('no','ab','meio','ponta')): lo[6+4*a+j],hi[6+4*a+j]=[v*G for v in LIM[k]]
    lo[22:24]=0;hi[22]=8*G;hi[23]=16*G; lo[24:27]=-.9;hi[24:27]=.9; lo[27]=-15*G;hi[27]=52*G;lo[28]=-22*G;hi[28]=70*G; lo[29]=-7;hi[29]=7; lo[30:]=-.16;hi[30:]=.16; return lo,hi
LO,HI=limites()
_J={}
def funcs(M):
    if M.q in _J: return _J[M.q]
    V=jn.asarray(M.V,jn.float32);W=jn.asarray(M.W,jn.float32);mask=jn.asarray(M.mask);carne=jn.asarray(M.carne,jn.float32); n0=jn.asarray(M.n,jn.float32)
    def res(x,c):
        R,O,q,El,fal=cinem(M,x,c['R0'],c['ombro'],c['bra']); P=pele(M,R,O,V,W); d=dois(c,P); r=[]; mm=1000.
        k=1100.; d2=tri(c['g2'],c['o'],c['h'],P); e=jn.where(mask>0,-k*d2[None],-1e9); lsm=-(jax.scipy.special.logsumexp(e,axis=1)-jn.log(3.))/k; r.append((lsm+c['alvo'])*mm*c['peso'])            # cada região encosta com a sua força
        tol=carne*c['mole']+.0002; pen=jn.maximum(-d-tol,0)*mm; r.append(pen*c['wp'])
        cp=jn.einsum('nij,nj->ni',R[M.ci],jn.asarray(M.cp)-jn.asarray(M.J,jn.float32)[M.ci])+O[M.ci]; a,b=M.pr.T; dd=jn.sqrt(jn.sum((cp[a]-cp[b])**2,1)+1e-9)-(M.cr[a]+M.cr[b])*.93; r.append(jn.maximum(-dd,0)*mm*.7)
        # pontos marcados: junta ou ponta que deve ficar num lugar da peça
        rp=jn.einsum('rv,vi->ri',mask,P)/mask.sum(1)[:,None]; r.append(((rp-c['marca'])*c['pmarca'][:,None]*mm).ravel())
        fle=jn.arctan2(q[1],q[0]); des=jn.arctan2(q[2],q[0]); r.append(jn.array([jn.maximum(jn.abs(fle)-20*G,0)*14,jn.maximum(jn.abs(des)-10*G,0)*22,jn.maximum(jn.abs(fle)-50*G,0)*60,jn.maximum(jn.abs(des)-20*G,0)*80,fle*1.2,des*1.6,fal*400]))
        pr,sn,S=_ex; r.append(jn.array([jn.maximum(jn.abs(pr)-65*G,0)*30*sn,pr*.5*sn]))     # giro do antebraço em limite de gente
        t=jn.linspace(.35,1.,8)[:,None]; r.append(jn.maximum(c['ru']-tri(c['g'],c['o'],c['h'],S+(El-S)*t),0)*mm*.5)
        r.append((x-c['x0'])*c['px']); r.append(jn.array([(x[9+4*i]-.62*x[8+4*i])*4.5 for i in range(4)])); r.append(jn.array([x[6+4*i]-x[2+4*i]-.04 for i in(1,2,3)]+[x[8+4*i]-x[4+4*i]-.03 for i in(1,2,3)])*c['vizinho'])
        r.append(jn.maximum(x-HI,0)*80); r.append(jn.maximum(LO-x,0)*80); return jn.concatenate(r)
    def passo(x,c): r=res(x,c); J=jax.jacfwd(res)(x,c); return J.T@J,J.T@r,r@r
    A=jax.jit(passo); C=jax.jit(jax.vmap(lambda x,c:(lambda r:r@r)(res(x,c)),(0,None))); _J[M.q]=(A,C,jax.jit(res)); return _J[M.q]
def lm(M,x,c,n=60):
    A,C,_=funcs(M); x=np.array(x,np.float32); mu=1e-2; best=None
    for it in range(n):
        H,g,f=[np.asarray(v,float) for v in A(x,c)]; mus=mu*np.array([.03,.2,1,6,40,400.]); D=np.diag(H)+1e-6
        T=np.stack([np.clip(x-np.linalg.solve(H+np.diag(m*D),g),LO-.02,HI+.02) for m in mus]).astype(np.float32); cs=np.asarray(C(T,c)); j=int(np.nanargmin(cs))
        if not cs[j]<f*(1-1e-5): 
            if mu>1e3 or cs[j]>=f and it>3 and mu>10: break
            mu*=50; 
            if mu>1e4: break
            continue
        x=T[j]; mu=float(np.clip(mus[j],1e-6,1e3)); best=cs[j]
        if f-cs[j]<1e-4*f and it>8: break
    return x,float(np.asarray(C(x[None],c))[0])
X0=np.zeros(NX,np.float32); 
def pose(no,meio,ponta,abre=(3,0,-2,-5),pol=(0,0,0),p2=(8,12)):
    x=X0.copy(); f=lambda v,i:v[i] if hasattr(v,'__len__') else v
    for a in range(4): x[6+4*a:10+4*a]=[f(no,a)*G,f(abre,a)*G,f(meio,a)*G,f(ponta,a)*G]
    x[24:27]=pol; x[27:29]=[p2[0]*G,p2[1]*G]; return x
def base(f,p): f=un(np.array(f,float)); p=np.array(p,float); p=un(p-f*(f@p)); return np.stack([f,p,np.cross(f,p)],1).astype(np.float32)
BRA=dict(ele=(.328,.272),ela=(.304,.251))
def ctx(M,campo,contatos,x0,R0,ombro,mole=.0022,wp=2.2,marca=None,px=None,viz=1.0,ru=-1.):
    n=len(M.rn); al=np.zeros(n);pe=np.zeros(n); ma=np.zeros((n,3));pm=np.zeros(n)
    for k,(a,w) in contatos.items(): i=M.rn.index(k); al[i]=a/1000; pe[i]=w
    for k,(p,w) in (marca or {}).items(): i=M.rn.index(k); ma[i]=p; pm[i]=w
    P=np.full(NX,1.); P[:3]=70; P[3:6]=3; P[7:22:4]=9; P[6:22:4]=1.8;P[8:22:4]=1.8; P[22:24]=5; P[24:27]=2.2; P[27:29]=2; P[29]=.5; P[30:]=8
    if px is not None: P=P*px
    f=lambda a:jn.asarray(np.asarray(a,np.float32)); return dict(gc=f(campo.get('gc',np.zeros((2,2,2)))),oc=f(campo.get('oc',np.zeros(3))),hc=f(campo.get('hc',1.)),tem=f(1. if 'gc' in campo else 0.),g=f(campo['g']),g2=f(campo.get('g2',campo['g'])),o=f(campo['o']),h=f(campo['h']),alvo=f(al),peso=f(pe),mole=f(mole),wp=f(wp),marca=f(ma),pmarca=f(pm),R0=f(R0),ombro=f(ombro),bra=f(BRA[M.q]),x0=f(x0),px=f(P),vizinho=f(viz),ru=f(ru))
def posa(M,x,c,V=None,W=None):
    R,O,q,El,fal=cinem(M,jn.asarray(x),c['R0'],c['ombro'],c['bra']); P=pele(M,R,O,jn.asarray(M.V if V is None else V,jn.float32),jn.asarray(M.W if W is None else W,jn.float32)); return np.asarray(P),np.asarray(R),np.asarray(O),np.degrees([np.arctan2(q[1],q[0]),np.arctan2(q[2],q[0])]),np.asarray(El),float(fal)
