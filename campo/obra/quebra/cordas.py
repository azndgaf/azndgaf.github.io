# Todo fio do poste vira corda com peso (XPBD): acompanha a queda, arrebenta onde a tração mandou, embola no chão e em cima do carro. Uso: cordas.py carro|livre -> /tmp/q/cordas_X.pkl
import sys,pickle,bpy,numpy as np,math; from numba import njit; from scipy.spatial import cKDTree
CASO=sys.argv[1]; S='/tmp/q/'; R=np.random.default_rng(3); D=pickle.load(open(S+'poste.pkl','rb')); Q=pickle.load(open(S+f'queda_{CASO}.pkl','rb')); bpy.ops.wm.open_mainfile(filepath=S+'pecas.blend')
P=[];ini=[];rai=[];info=[]
def poe(p,r,mat,tipo,n=7): ini.append(len(P)); P.extend(p); rai.extend([r]*len(p)); info.append(dict(i=ini[-1],n=len(p),r=r,mat=mat,tipo=tipo,lados=n))
def passo(p,h):
    p=np.array(p); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; n=max(5,int(d[-1]/h)+1); t=np.linspace(0,d[-1],n); return np.stack([np.interp(t,d,p[:,k]) for k in range(3)],1).tolist()
for q in D['mt']: poe(q,.0062,'aluminio_nu','mt',8)
for i,q in enumerate(D['bt']): poe(q,.0075,['fio_preto','fio_preto','fio_preto','aluminio_nu'][i],'bt',8)
for q,(r,m) in zip(D['tel'],D['telinfo']): poe(q,r,m,'tel',7)
NL=len(info)
for c in D['cordas']: poe(passo(c['P'],.024),c['r'],c['m'],c['tipo'],c['n']); info[-1]['nome']=c['nome']
P=np.array(P); N=len(P); rai=np.array(rai); A=[];B=[];K=[]
def v(n): m=bpy.data.objects[n].data; q=np.zeros(len(m.vertices)*3); m.vertices.foreach_get('co',q); return q.reshape(-1,3)
sol=np.concatenate([v(n) for n in('ponta','g_cruzeta_alta','g_cruzeta_chaves','g_armacao','g_caixa','g_ganchos','g_suporte') if n in bpy.data.objects]); TS=cKDTree(sol); TF=cKDTree(v('g_trafo')); LONG=np.arange(ini[NL]); TL=cKDTree(P[LONG])
for f in info:
    i,n=f['i'],f['n']; a=np.arange(i,i+n-1); A+=a.tolist(); B+=(a+1).tolist(); K+=[1.]*(n-1)
    s=.25 if f['tipo'] in('mt','bt','tel') else .5
    for d in(2,4):
        a=np.arange(i,i+n-d); A+=a.tolist(); B+=(a+d).tolist(); K+=[s*min(1,(f['r']/.006)**2)*(.5 if d==4 else 1)*.25]*(len(a))
    if f['tipo']=='rolo':
        p=P[i:i+n]; T=cKDTree(p)
        for x,y in T.query_pairs(.022): 
            if abs(x-y)>12: A.append(i+x);B.append(i+y);K.append(.5)
pino={} # ponto -> corpo
XS=D['XS']; meio=int(np.argmin(abs(XS))); 
for k in range(NL):
    f=info[k]; pino[f['i']]='mundo'; pino[f['i']+f['n']-1]='mundo'; pino[f['i']+meio]='ponta'
    if f['tipo']=='tel' and k%3==0: pino[f['i']+meio+3]='ponta'
liga=[]
for f in info[NL:]:
    for e in(f['i'],f['i']+f['n']-1):
        p=P[e]; dl,il=TL.query(p); ds=TS.query(p)[0]; dt=TF.query(p)[0]
        if dl<.025: A.append(e);B.append(int(LONG[il]));K.append(1.); liga.append((e,int(LONG[il])))
        elif dt<.03: pino[e]='trafo'
        elif ds<.045: pino[e]='ponta'
        elif f['tipo']=='terra': pino[e]='ponta'
A=np.array(A,'i8');B=np.array(B,'i8');K=np.array(K); L0=np.linalg.norm(P[A]-P[B],axis=1); viva=np.ones(len(A),bool); print('pontos',N,'ligas',len(A),'pinos',len(pino),'cordas',len(info))
for f in info[NL:]:   # fiapo de cobre, linha: presos na corda de onde saem
    a,b=f['i'],f['i']+f['n']-1
    if a in pino or b in pino or any(e in(a,b) for e,_ in liga): continue
    m=np.r_[np.arange(0,a),np.arange(b+1,N)]; T_=cKDTree(P[m]); d,j=T_.query(P[[a,b]]); e=int(np.argmin(d))
    if d[e]<.06: A=np.r_[A,[a,b][e]];B=np.r_[B,m[j[e]]];K=np.r_[K,1.];liga.append(([a,b][e],int(m[j[e]])))
L0=np.maximum(np.linalg.norm(P[A]-P[B],axis=1),1e-4); viva=np.ones(len(A),bool)
soltos=[i for i,f in enumerate(info[NL:]) if f['i'] not in pino and f['i']+f['n']-1 not in pino and not any(e in(f['i'],f['i']+f['n']-1) for e,_ in liga)]; print('sem apoio',[(info[NL+i]['nome'],info[NL+i]['tipo']) for i in soltos])
# cortes: hora e lugar
cortes=[]
for t,e in Q['ev']:
    if e.startswith('arrebenta'):
        w=e.split(); n=w[1]; s=1 if w[2][0]=='+' else -1
        ks=[int(n[2:])] if n[:2]=='mt' else [3+int(n[2:])] if n[:2]=='bt' else [7+i for i in range(19) if i%4==int(n[3:])]
        for k in ks: x=s*(R.uniform(.25,.6) if R.random()<.3 else R.uniform(1.2,7.5)); j=int(np.argmin(abs(XS-x))); cortes.append((t+(R.uniform(0,.18) if n[0]=='t' else 0),info[k]['i']+j))
if CASO=='rachado':
    for k in(9,16,21): cortes.append((Q['TI']+.35,info[k]['i']+int(np.argmin(abs(XS-R.uniform(1.4,3))))))
else:   # os que o tranco não cortou soltam do gancho e ficam nos vizinhos, ou cedem
    for k in range(7,NL): 
        for s in(-1,1):
            if not any(info[k]['i']<=c<info[k]['i']+info[k]['n'] and (c-info[k]['i']-meio)*s>0 for _,c in cortes) and R.random()<.55: j=int(np.argmin(abs(XS-s*R.uniform(1.5,8)))); cortes.append((Q['TI']+R.uniform(1.3,2.0),info[k]['i']+j))
CO=[] ; [CO.append((t,int(e))) for t,c in cortes for e in np.where(((A<=c)&(B>c))|((B<=c)&(A>c)))[0] if A[e]<ini[NL] and B[e]<ini[NL]]; CO.sort()
@njit(cache=True)
def resolve(p,w,A,B,L0,K,viva,its):
    for _ in range(its):
        for e in range(len(A)):
            if not viva[e]: continue
            a=A[e];b=B[e]; s=w[a]+w[b]
            if s==0: continue
            dx=p[b,0]-p[a,0];dy=p[b,1]-p[a,1];dz=p[b,2]-p[a,2]; l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-12
            c=(l-L0[e])/l*K[e]/s
            p[a,0]+=dx*c*w[a];p[a,1]+=dy*c*w[a];p[a,2]+=dz*c*w[a]; p[b,0]-=dx*c*w[b];p[b,1]-=dy*c*w[b];p[b,2]-=dz*c*w[b]
@njit(cache=True)
def contato(p,q,w,r,alto,C,CR,hm,hx,hy,hc,TM,TC,temcarro):
    n=len(p)
    for i in range(n):
        if w[i]==0: continue
        tocou=False
        for c in range(len(C)):   # postes: cápsulas
            ax,ay,az,bx,by,bz=C[c]; dx,dy,dz=bx-ax,by-ay,bz-az; L=dx*dx+dy*dy+dz*dz; t=((p[i,0]-ax)*dx+(p[i,1]-ay)*dy+(p[i,2]-az)*dz)/L
            if t<0 or t>1: continue
            ex,ey,ez=p[i,0]-ax-dx*t,p[i,1]-ay-dy*t,p[i,2]-az-dz*t; d=math.sqrt(ex*ex+ey*ey+ez*ez)+1e-9; R=CR[c,0]+(CR[c,1]-CR[c,0])*t+r[i]+.001
            if d<R: k=(R-d)/d; p[i,0]+=ex*k;p[i,1]+=ey*k;p[i,2]+=ez*k; tocou=True
        lx=TM[0,0]*(p[i,0]-TC[0])+TM[1,0]*(p[i,1]-TC[1])+TM[2,0]*(p[i,2]-TC[2]); ly=TM[0,1]*(p[i,0]-TC[0])+TM[1,1]*(p[i,1]-TC[1])+TM[2,1]*(p[i,2]-TC[2]); lz=TM[0,2]*(p[i,0]-TC[0])+TM[1,2]*(p[i,1]-TC[1])+TM[2,2]*(p[i,2]-TC[2])
        gx,gy,gz=.41-abs(lx),.24-abs(ly),.35-abs(lz)
        if gx>0 and gy>0 and gz>0:
            m=min(gx,gy,gz)
            if m<.09:
                if m==gx: u,s=0,(1. if lx>0 else -1.)
                elif m==gy: u,s=1,(1. if ly>0 else -1.)
                else: u,s=2,(1. if lz>0 else -1.)
                for k in range(3): p[i,k]+=TM[k,u]*s*m
                tocou=True
        if temcarro:
            a=int((p[i,0]-hx)/hc); b=int((p[i,1]-hy)/hc)
            if 0<=a<hm.shape[0] and 0<=b<hm.shape[1]:
                h=hm[a,b]+r[i]+alto[i]*.5
                if h>.2 and p[i,2]<h:
                    if h-p[i,2]<.30: p[i,2]=h
                    else: p[i,1]+=.02*(1. if p[i,1]>0 else -1.)
                    tocou=True
        h=r[i]+alto[i]
        if p[i,2]<h: p[i,2]=h; tocou=True
        if tocou:
            for k in range(3): q[i,k]+=(p[i,k]-q[i,k])*.55
qt=lambda q:np.array([[1-2*(q[2]**2+q[3]**2),2*(q[1]*q[2]-q[3]*q[0]),2*(q[1]*q[3]+q[2]*q[0])],[2*(q[1]*q[2]+q[3]*q[0]),1-2*(q[1]**2+q[3]**2),2*(q[2]*q[3]-q[1]*q[0])],[2*(q[1]*q[3]-q[2]*q[0]),2*(q[2]*q[3]+q[1]*q[0]),1-2*(q[1]**2+q[2]**2)]])
quad=Q['q']; dtq=quad[1][0]-quad[0][0]
def pose(n,t):
    k=min(len(quad)-2,max(0,int(t/dtq))); u=min(1,max(0,t/dtq-k)); a,b=quad[k][1][n],quad[k+1][1][n]; qa,qb=a[3:],b[3:]; qb=qb if qa@qb>0 else -qb; q=qa*(1-u)+qb*u; return a[:3]*(1-u)+b[:3]*u,qt(q/np.linalg.norm(q))
hm=np.zeros((1,1)); hx=hy=0.; hc=.04; tem=CASO in('carro','rachado')
if tem:
    from carro import le; o=le(['poste_65','capotou','poste_45'],lambda n:not n.startswith(('limpador','antena'))); c=np.concatenate([p+(d['poste_65']+.35*d['capotou'] if CASO=='carro' else d['poste_45']) for p,d in o.values()]); X=c[:,2]+Q['q'][-1][2]; Y=c[:,0]; Z=c[:,1]; hx,hy=X.min()-.1,Y.min()-.1; hm=np.zeros((int((X.max()-hx)/hc)+3,int((Y.max()-hy)/hc)+3)); np.maximum.at(hm,(((X-hx)/hc).astype(int),((Y-hy)/hc).astype(int)),Z)
    from scipy.ndimage import grey_closing; hm=grey_closing(hm,5)
w=np.ones(N); dono=np.zeros(N,int); quebr={}
for i_,f in enumerate(info): dono[f['i']:f['i']+f['n']]=i_
dA=dono[A]
corpo={'ponta':[],'trafo':[]}
for i,b in pino.items(): w[i]=0; (b in corpo and corpo[b].append(i))
corpo={k:np.array(x,'i8') for k,x in corpo.items()}; alto=np.zeros(N); 
for k,f in enumerate(info): alto[f['i']:f['i']+f['n']]=R.uniform(0,.012)
p=P.copy(); q=p.copy(); SUB=8; h=dtq/SUB; T=quad[-1][0]; g=np.array([0,0,-9.81*h*h]); sai=[]; ic=0; Tem2=[]; FIM=T+2.0; cabosT=[(f['i'],f['i']+f['n']-1) for f in info[NL:]]
for k in range(int(FIM/h)):
    t=k*h; tq=min(t,T)
    if t<Q['TI']:
        if k%SUB==0: sai.append((t,p.astype('f4').copy()))
        continue
    while ic<len(CO) and CO[ic][0]<=t: viva[CO[ic][1]]=False; ic+=1
    nv=p+(p-q)*(.9985 if t<T else .99)+g*w[:,None]; q=p.copy(); d=nv-q; l=np.linalg.norm(d,axis=1); m=l>25*h; nv[m]=q[m]+d[m]*(25*h/l[m])[:,None]; p=nv
    C=[(0,0,-.2,0,0,.58)];CR=[(.166,.162)]
    for n in('ponta','trafo'):
        c,M=pose(n,tq); I=corpo[n]; I=I[w[I]==0]; p[I]=P[I]@M.T+c
        if n=='ponta': C.append((*(M@[0,0,3.75]+c),*(M@[0,0,9.2]+c))); CR.append((.139,.10))
        else: TM=M; TC=M@np.array([0,.52,7.0])+c
    c,M=pose('tronco',tq); C.append((*(M@[0,0,.62]+c),*(M@[0,0,3.7]+c))); CR.append((.161,.139)); C=np.array(C);CR=np.array(CR)
    resolve(p,w,A,B,L0,K,viva,9); contato(p,q,w,rai,alto,C,CR,hm,hx,hy,hc,TM,TC,tem and t>Q['TI'])
    if k%80==0:   # cabo entre poste e transformador, ou esticado demais: solta
        l=np.linalg.norm(p[A]-p[B],axis=1); 
        for e in np.where((l>1.30*L0+.006)&(K==1)&viva&(L0>.01))[0]:   # um rompimento por vez em cada corda, no pior ponto
            f=dono[A[e]]
            if dono[B[e]]!=f: viva[e]=False; continue
            if quebr.get(f,0)<2 and l[e]>=(l/L0)[(dA==f)&(K==1)&viva&(L0>.01)].max()*L0[e]*.999: quebr[f]=quebr.get(f,0)+1; a_=A[e]; viva[((A<=a_)&(B>a_))|((B<=a_)&(A>a_))]=False
        for a,b in cabosT:
            if w[a]==0 and w[b]==0 and np.linalg.norm(p[a]-p[b])>.93*np.linalg.norm(np.diff(P[a:b+1],axis=0),axis=1).sum(): w[b if R.random()<.5 else a]=1
    if k%SUB==0: sai.append((t,p.astype('f4').copy()))
u_=viva&(K==1)&(L0>.01); l=np.linalg.norm(p[A]-p[B],axis=1)[u_]/L0[u_]; l=l[np.isfinite(l)]; print('esticão p99',np.quantile(l,.99),'max',l.max(),'z min',p[:,2].min(),'mexe',np.linalg.norm(sai[-1][1]-sai[-12][1],axis=1).max())
pickle.dump(dict(info=info,P0=P,sai=sai[::1],viva=viva,A=A,B=B,K=K,NL=NL,cortes=cortes,meio=meio),open(S+f'cordas_{CASO}.pkl','wb'))
