# Chapa, cano e plástico que amassam: nós com massa e hastes que cedem de vez (o mesmo princípio do prontos/destruicao/feixe.cpp), batidos por um para-choque que se move. Depois a malha fina veste o resultado.
import numpy as np,math; from numba import njit; from scipy.spatial import cKDTree
@njit(cache=True,fastmath=True)
def corre(p,v,m,fixo,A,B,k,fy,rompe,L0,viva,obs,vo,ro,cil,rc,dt,n,parar,recuo,par,volta,hist,atrito,amort):
    N=len(p); f=np.zeros((N,3)); L=L0.copy(); des=np.zeros(3); u=vo.copy(); nh=0
    for s in range(n):
        for i in range(N): f[i,0]=0;f[i,1]=0;f[i,2]=-9.81*m[i]
        for e in range(len(A)):
            if not viva[e]: continue
            a=A[e];b=B[e]; dx=p[b,0]-p[a,0];dy=p[b,1]-p[a,1];dz=p[b,2]-p[a,2]; l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; fe=k[e]*(l-L[e])
            if fe>fy[e]: L[e]=l-fy[e]/k[e]; fe=fy[e]
            elif fe<-fy[e]: L[e]=l+fy[e]/k[e]; fe=-fy[e]
            if L[e]>L0[e]*(1+rompe[e]): viva[e]=False; continue
            mr=m[a]*m[b]/(m[a]+m[b]); vr=((v[b,0]-v[a,0])*dx+(v[b,1]-v[a,1])*dy+(v[b,2]-v[a,2])*dz)/l; c=amort*2*math.sqrt(k[e]*mr)*vr; c=max(-fy[e],min(fy[e],c)); q=(fe+c)/l
            f[a,0]+=q*dx;f[a,1]+=q*dy;f[a,2]+=q*dz;f[b,0]-=q*dx;f[b,1]-=q*dy;f[b,2]-=q*dz
        t=s*dt
        w=1.0 if t<parar*.55 else max(0.,1-(t-parar*.55)/(parar*.45)) if t<parar else -recuo
        for q in range(3): u[q]=vo[q]*w; des[q]+=u[q]*dt
        for i in range(N):
            for c in range(len(obs)):   # cápsulas do carro
                ax,ay,az=obs[c,0]+des[0],obs[c,1]+des[1],obs[c,2]+des[2]; ex,ey,ez=obs[c,3]-obs[c,0],obs[c,4]-obs[c,1],obs[c,5]-obs[c,2]; LL=ex*ex+ey*ey+ez*ez; h=((p[i,0]-ax)*ex+(p[i,1]-ay)*ey+(p[i,2]-az)*ez)/LL; h=min(1.,max(0.,h)); gx,gy,gz=p[i,0]-ax-ex*h,p[i,1]-ay-ey*h,p[i,2]-az-ez*h; d=math.sqrt(gx*gx+gy*gy+gz*gz)+1e-9; pe=ro[c]-d
                if pe>0:
                    gx/=d;gy/=d;gz/=d; vx,vy,vz=v[i,0]-u[0],v[i,1]-u[1],v[i,2]-u[2]; vn=vx*gx+vy*gy+vz*gz; fn=m[i]*(1.5e6*pe-1500*vn)
                    if fn>0: tx,ty,tz=vx-vn*gx,vy-vn*gy,vz-vn*gz; sv=math.sqrt(tx*tx+ty*ty+tz*tz)+1e-4; at=min(atrito*fn,m[i]*2000*sv)/sv; f[i,0]+=gx*fn-tx*at;f[i,1]+=gy*fn-ty*at;f[i,2]+=gz*fn-tz*at
            if p[i,2]<.004: fn=m[i]*(8e5*(.004-p[i,2])-800*v[i,2]); 
            else: fn=0.
            if fn>0: f[i,2]+=fn; sv=math.sqrt(v[i,0]**2+v[i,1]**2)+1e-3; at=min(.6*fn,m[i]*1500*sv)/sv; f[i,0]-=v[i,0]*at;f[i,1]-=v[i,1]*at
        for q in range(len(par)):   # peças diferentes não se atravessam
            a=par[q,0];b=par[q,1]; dx=p[b,0]-p[a,0];dy=p[b,1]-p[a,1];dz=p[b,2]-p[a,2]; d2=dx*dx+dy*dy+dz*dz
            if d2<rc*rc:
                d=math.sqrt(d2)+1e-9; mr=min(m[a],m[b]); vr=((v[b,0]-v[a,0])*dx+(v[b,1]-v[a,1])*dy+(v[b,2]-v[a,2])*dz)/d; fn=mr*(1.2e6*(rc-d)-900*vr)
                if fn>0: fn/=d; f[a,0]-=fn*dx;f[a,1]-=fn*dy;f[a,2]-=fn*dz;f[b,0]+=fn*dx;f[b,1]+=fn*dy;f[b,2]+=fn*dz
        am=1-(.0 if t<parar*1.6 else 14.)*dt
        for i in range(N):
            if fixo[i]: v[i,0]=v[i,1]=v[i,2]=0.; continue
            for q in range(3):
                v[i,q]=(v[i,q]+f[i,q]*dt/m[i])*am
                if v[i,q]>45: v[i,q]=45.
                if v[i,q]<-45: v[i,q]=-45.
                p[i,q]+=v[i,q]*dt
        if s%volta==0 and nh<len(hist): hist[nh]=p; nh+=1
    return nh
class Modelo:
    def __init__(s): s.p=[];s.m=[];s.fx=[];s.g=[];s.H=[];s.n=0
    def poe(s,p,massa,g,fixo=None): p=np.asarray(p,float); s.p.append(p); s.m.append(np.full(len(p),massa/len(p))); s.fx.append(np.zeros(len(p),bool) if fixo is None else fixo); s.g+=[g]*len(p); a=s.n; s.n+=len(p); return np.arange(a,s.n)
    def P(s): return np.concatenate(s.p)
    def haste(s,a,b,fy,ey=.012,rompe=9.): s.H.append((np.asarray(a),np.asarray(b),fy,ey,rompe))
    def malha(s,I,fy,dobra,ey=.012,rompe=9.,fechaU=False,diag=True):   # I: grade [i,j] de índices: chapa com fibra, diagonal e dobra
        def r(d,e): J=I if not fechaU else np.r_[I,I[:max(1,d)]]; a=J[:len(J)-d] if d else J; b=J[d:] if d else J; return (a[:,:a.shape[1]-e].ravel() if e>=0 else a[:,-e:].ravel()),(b[:,e:].ravel() if e>=0 else b[:,:e].ravel())
        for d,e in((1,0),(0,1)): s.haste(*r(d,e),fy,ey,rompe)
        if diag: [s.haste(*r(1,e),fy*.6,ey,rompe) for e in(1,-1)]
        for d,e in((2,0),(0,2)): s.haste(*r(d,e),dobra,ey,rompe)
        for d,e in((4,0),(0,4)): s.haste(*r(d,e),dobra*.6,ey,rompe)
    def liga(s,a,b,n,fy,rompe,raio,ey=.03):
        P=s.P(); d,j=cKDTree(P[b]).query(P[a],k=n); d=d.reshape(len(a),-1); j=j.reshape(len(a),-1); m=d<raio; x=np.repeat(np.asarray(a)[:,None],d.shape[1],1)[m]; y=np.asarray(b)[j[m]]; s.haste(x,y,fy,ey,rompe); return len(x)
    def roda(s,obs,ro,vo,parar,T,recuo=.25,dt=5e-5,rc=.0,pares=(),quadros=40,atrito=.4,amort=.05):
        p=s.P().copy(); p0=p.copy(); m=np.concatenate(s.m); A=np.concatenate([h[0] for h in s.H]).astype('i8'); B=np.concatenate([h[1] for h in s.H]).astype('i8'); L=np.linalg.norm(p[A]-p[B],axis=1); fy=np.concatenate([np.full(len(h[0]),h[2],float) for h in s.H]); ey=np.concatenate([np.full(len(h[0]),h[3]) for h in s.H]); ro_=np.concatenate([np.full(len(h[0]),h[4]) for h in s.H]); mr=m[A]*m[B]/(m[A]+m[B]); k=np.minimum(fy/(ey*np.maximum(L,1e-4)),mr*.035/dt**2)
        g=np.array(s.g); pr=np.zeros((0,2),'i8')
        if len(pares):
            T_=cKDTree(p); l=[]
            for a,b,al in pares: ia,ib=np.where(g==a)[0],np.where(g==b)[0]; q=cKDTree(p[ia]).query_ball_tree(cKDTree(p[ib]),al); l+=[(ia[i],ib[j]) for i,w in enumerate(q) for j in w if (np.linalg.norm(p[ia[i]]-p[ib[j]])>rc if a!=b else (ia[i]<ib[j] and np.linalg.norm(p[ia[i]]-p[ib[j]])>.11))]
            pr=np.array(l,'i8').reshape(-1,2)
        n=int(T/dt); volta=max(1,n//quadros); hist=np.zeros((quadros+2,len(p),3)); viva=np.ones(len(A),bool); v=np.zeros_like(p)
        nh=corre(p,v,m,np.concatenate(s.fx),A,B,k,fy,ro_,L,viva,np.array(obs,float),np.array(vo,float),np.array(ro,float),np.zeros((0,6)),rc,dt,n,parar,recuo,pr,volta,hist,atrito,amort)
        s.p0=p0; s.p1=p; s.hist=hist[:nh]; s.A,s.B,s.viva=A,B,viva; print('nós',len(p),'hastes',len(A),'rompidas',(~viva).sum(),'pares',len(pr),'desloca máx',np.linalg.norm(p-p0,axis=1).max().round(3),'vel fim',np.abs(v).max().round(2)); return p
    def veste(s,v,grupos,p1=None,K=5,viz=.09):   # malha fina -> posição nova e quanto dobrou
        p1=s.p1 if p1 is None else p1; ch=(tuple(grupos),id(p1),viz)
        if not hasattr(s,'_c'): s._c={}
        if ch not in s._c:
            idx=np.where(np.isin(np.array(s.g),grupos))[0]; X,Y=s.p0[idx],p1[idx]; T=cKDTree(X); R=np.zeros((len(idx),3,3)); q=T.query(X,k=min(13,len(X)))[1]; dx=X[q]-X[:,None]; dy=Y[q]-Y[:,None]; C=np.einsum('nki,nkj->nij',dy,dx); nx=np.cross(dx[:,1],dx[:,2]) 
            U,S_,Vt=np.linalg.svd(C); de=np.sign(np.linalg.det(U@Vt)); U[:,:,2]*=de[:,None]; R=U@Vt; dob=np.linalg.norm((R[q]-R[:,None]).reshape(len(idx),q.shape[1],9),axis=2).mean(1); s._c[ch]=(T,X,Y,R,dob)
        T,X,Y,R,dob=s._c[ch]; d,j=T.query(v,k=K); w=1/(d+.004)**2; w/=w.sum(1)[:,None]; o=np.einsum('nkij,nkj->nki',R[j],v[:,None]-X[j])+Y[j]; return (o*w[...,None]).sum(1),(dob[j]*w).sum(1)
