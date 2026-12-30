"""Figura de prova vestida: calça, blusa, sapato e cabelo são casca da própria pele, só para a foto."""
from vivo import *
import scipy.sparse as sp; from scipy.spatial import ConvexHull,cKDTree
def alisa(P,F,n,l,trava=None):
    E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); N=len(P); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(N,N)).tocsr(); A.data[:]=1; d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    for _ in range(n): Q=(A@P)/d[:,None]; P=P+(Q-P)*(l if trava is None else (l*trava)[:,None])
    return P
class Roupa:
    def __init__(s,C):
        s.C=C; V,n=C.V,C.n.copy(); H=V[:,1].max(); ix=C.ix; y=V[:,1]; br=C.arm['l']+C.arm['r']; ca=(y<C.cos+.012)&(y>.040*H)&(br<.4); nk=C.J[ix['neck_01']]; bl=(y>C.cos-.125)&(y<.885*H)&~((np.hypot(V[:,0],V[:,2]-nk[2]+.0*y)<.078)&(y>nk[1]-.035*(V[:,2]>nk[2]+.03)))&(C.W[:,[ix['neck_02'],ix['head']]].sum(1)<.3); lw=C.W[:,[ix[f'{k}_{d}'] for d in 'lr' for k in('hand','lowerarm_twist_01')+tuple(f'{x}_{j}' for x in DD for j in('metacarpal','01','02','03'))+tuple(f'thumb_0{j}' for j in(1,2,3))]].sum(1); bl&=lw<.35; pe=(y<.052*H)&(br<.1)
        cab=C.W[:,ix['head']]>.6; hc=V[cab]; cy=hc[:,1].max(); cz=np.median(hc[:,2]); ca_=cab&(abs(V[:,0])<np.where((y<cy-.09)&(V[:,2]>cz-.03),.070,1))&((y>cy-.055)|((V[:,2]<cz+.005-(cy-y)*.12)&(y>cy-(.150 if C.q=='ele' else .175)))) ; s.partes=[]
        esp=.004
        oc=.009+.012*np.clip((.45*H-y)/(.35*H),0,1)+.004; ob=.013+.016*np.clip((C.cos+.10-y)/.14,0,1)
        for nome,m,o,al in(('calca',ca,oc,3),('blusa',bl,ob,22),('sapato',pe,np.full(len(V),.015),30),('cabelo',ca_,np.where(y>cy-.05,.014,.012)*(1.0 if C.q=='ele' else 1.5),2)):
            if nome=='sapato':
                for sd in(1,-1):
                    k=np.nonzero(m&(V[:,0]*sd>0))[0]; P=V[k]+n[k]*.009; P[:,1]=np.where(V[k][:,1]<.016,-.016,P[:,1]); h=ConvexHull(P); j=np.unique(h.simplices); mp=-np.ones(len(P),int); mp[j]=range(len(j)); t=mp[h.simplices]; s.partes.append((nome,np.c_[t,t[:,2]],P[j],C.W[k][j]))
                continue
            f=C.F[m[C.F].all(1)]; k=np.unique(f); mp=-np.ones(len(V),int); mp[k]=range(len(k)); f=mp[f]; V0=V[k]
            if nome=='blusa': pz=np.exp(-((V0[:,1]-(nk[1]-(.24 if C.q=='ele' else .21)))/.13)**2)*sm(0,.04,V0[:,2])*((C.arm['l']+C.arm['r'])[k]<.30); iz=np.nonzero((pz>.02))[0]; vz=np.nonzero((V0[:,2]>-.02)&(tr0:=((C.arm['l']+C.arm['r'])[k]<.45)))[0]; kt=cKDTree(V0[vz]); de=np.array([len(a) for a in kt.query_ball_point(V0[vz],.008)],float); D2=((V0[iz][:,None]-V0[vz][None])**2).sum(2); w_=np.exp(-D2/.030**2)/de[None]; w_/=w_.sum(1)[:,None]; Vs=V0.copy(); Vs[iz]=w_@V0[vz]; nk_=n[k].copy(); ns=w_@nk_[vz]; Vs[iz]+=ns/np.linalg.norm(ns,axis=1)[:,None]*.007; qz=np.clip(pz*1.6,0,1)[:,None]; V0=V0*(1-qz)+Vs*qz; n=n.copy(); nz=nk_*(1-qz); nz[iz]+=ns*qz[iz]; n[k]=nz/(np.linalg.norm(nz,axis=1)[:,None]+1e-9); Vb0=V0.copy()
            P=V0+n[k]*o[k][:,None]; Q=alisa(P,f,al,.5)
            if nome=='blusa':      # cai do peito reto: raio por ângulo e altura, só desce devagar
                tr=(C.arm['l']+C.arm['r'])[k]<.30; zc=lambda yy:np.interp(yy,[C.cos,nk[1]],[-.005,nk[2]-.01]); X=Q[tr]; th=np.arctan2(X[:,0],X[:,2]-zc(X[:,1])); rr=np.hypot(X[:,0],X[:,2]-zc(X[:,1])); nt,ny=48,40; ys=np.linspace(X[:,1].min(),X[:,1].max(),ny); g=np.zeros((ny,nt)); it=((th+np.pi)/(2*np.pi)*nt).astype(int)%nt; iy=np.clip(np.round((X[:,1]-ys[0])/(ys[1]-ys[0])).astype(int),0,ny-1); np.maximum.at(g,(iy,it),rr)
                from scipy.ndimage import maximum_filter,gaussian_filter; m0=maximum_filter(g,(3,3),mode=('nearest','wrap')); g=np.where(g==0,m0,g)
                for j in range(ny-2,-1,-1): g[j]=np.maximum(g[j],np.where(ys[j]<nk[1]-.16,g[j+1]-.22*(ys[1]-ys[0]),0))
                g=gaussian_filter(g,(2.4,2.6),mode=('nearest','wrap')); from scipy.ndimage import map_coordinates; al_=map_coordinates(np.c_[g,g[:,:1]],[(X[:,1]-ys[0])/(ys[1]-ys[0]),(th+np.pi)/(2*np.pi)*nt-.5],order=1,mode='nearest'); f_=np.clip((nk[1]-.10-X[:,1])/.10,0,1); sc_=1+(np.maximum(al_/rr,1)-1)*f_; X=X.copy(); X[:,0]*=sc_; X[:,2]=zc(X[:,1])+(X[:,2]-zc(X[:,1]))*sc_; Q[tr]=X; Q=alisa(Q,f,5,.5); peit=np.exp(-((V[k][:,1]-(nk[1]-(.24 if C.q=='ele' else .21)))/.10)**2)*(V[k][:,2]>.02)*tr; Vl=Vb0; dd=((Q-Vl)*n[k]).sum(1); Q=Q+n[k]*(np.maximum(o[k]*.62-dd,0))[:,None]; Q=alisa(Q,f,2,.4)
            elif nome!='sapato': dd=((Q-V[k])*n[k]).sum(1); Q=Q+n[k]*np.maximum(o[k]*.55-dd,0)[:,None]
            else: Q[:,1]=np.where(V[k][:,1]<.016,-.016,Q[:,1]); 
            wk=C.W[k]
            if nome=='calca': 
                f,A=catmull(f,np.c_[Q,wk]); f,A=catmull(f,A); Q,wk=A[:,:3],A[:,3:]
            s.partes.append((nome,f,Q,wk))
            if nome=='blusa':
                y_=V[k][:,1]; ab=(V[k][:,2]>.0)&(abs(V[k][:,0])<np.interp(y_,[C.cos,nk[1]-.30,nk[1]-.02],[.080,.040,.066]))&tr; J_=alisa(Q+n[k]*.010,f,4,.4); fj=f[~ab[f].any(1)]; ee=np.sort(np.concatenate([fj[:,[a,(a+1)%4]] for a in range(4)]),1); eu,ec=np.unique(ee,axis=0,return_counts=True); bo=np.zeros(len(J_),bool); bo[eu[ec==1].ravel()]=1; bo&=(abs(J_[:,0])<.13)&(J_[:,2]>0)&(y_<nk[1]-.05)&(y_>C.cos-.09); J_[bo,0]=np.sign(J_[bo,0])*np.interp(y_[bo],[C.cos,nk[1]-.30,nk[1]-.02],[.090,.058,.080]); e_=1. if C.q=='ele' else .93; c0=nk+np.array([.070,-.205,.142 if C.q=='ele' else .150])*e_; bi=np.nonzero(bo)[0]
                for sg in(1,-1): c1=c0*[sg,1,1]-[sg*.012,0,-.006]; j=bi[np.argmin(np.linalg.norm(J_[bi]-c1,axis=1))]; dl=np.linalg.norm((J_-J_[j])*[1,.55,1],axis=1); J_=J_+(c1-J_[j])*np.exp(-(dl/.038)**2)[:,None]
                for sg in(1,-1):
                    z=bi[J_[bi,0]*sg>0]; K_=np.exp(-((J_[z,1][:,None]-J_[z,1][None])/.016)**2); J_[z]=np.c_[(K_@J_[z,0])/K_.sum(1),J_[z,1],(K_@J_[z,2])/K_.sum(1)]
                s.jaqueta=('jaqueta',fj,J_,wk)
        dentro=np.zeros(len(V),bool); dentro|=ca&(y<C.cos-.06)&(y>.06*H); dentro|=bl&(y>C.cos+.07)&(y<.795*H)&(lw<.15); dentro|=pe&(y<.045*H); s.fpele=C.F[~dentro[C.F].all(1)]
        import mao as Hm; Vb,_,_,_,Gr=Hm.base(); 
        olho=[]; 
        u=np.linspace(0,np.pi,13);w=np.linspace(0,2*np.pi,24,endpoint=False); Es=np.array([[np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)] for a in u for b in w]); Fs=np.array([[i*24+j,(i+1)*24+j,(i+1)*24+(j+1)%24,i*24+(j+1)%24] for i in range(12) for j in range(24)]); hw=np.zeros((len(Es),len(C.nomes))); hw[:,ix['head']]=1
        for e in C.olhos: s.partes.append(('olho',Fs,e[:3]+Es*e[3],hw)); s.partes.append(('iris',Fs,e[:3]+[0,0,e[3]*.58]+Es*e[3]*.49,hw))
    def veste(s,G_,O,bolso=(),jaqueta=False):
        C=s.C; S=C.pele(G_,O); r=[]; fp=s.fpele
        for n,f,P,W in s.partes+([s.jaqueta] if jaqueta else []): 
            Q=C.pele(G_,O,P,W)
            if n=='calca' and bolso:       # o pano do bolso estufa em cima da mão
                Nq=np.zeros_like(Q); pp=Q[f]; fn=np.cross(pp[:,2]-pp[:,0],pp[:,3]-pp[:,1]); [np.add.at(Nq,f[:,a],fn) for a in range(4)]; Nq/=np.linalg.norm(Nq,axis=1)[:,None]+1e-12; Nq*=np.sign((Nq*(Q-C.pele(G_,O,P-1e-3*0,W)+1e-9)).sum()+1e-12) if 0 else 1
                if (Nq*(Q-Q.mean(0)))[:,[0,2]].sum()<0: Nq=-Nq
                sobe=np.zeros(len(Q))
                for d in bolso:
                    i=[C.ix[f'{x}_{d}'] for x in tuple(f'{y}_{j}' for y in DD for j in('metacarpal','01','02','03'))]; h=S[(C.W[:,i].sum(1)>.8)&(((S-O[0])@G_[0])[:,1]<((O[C.ix['hand_'+d]]-O[0])@G_[0])[1]-.016)]; k=cKDTree(h); 
                    for _ in range(1):
                        dd,jj=k.query(Q,k=12); v=h[jj]-Q[:,None]; al=(v*Nq[:,None]).sum(2); lat=np.linalg.norm(v-al[...,None]*Nq[:,None],axis=2); g=np.where(lat<.014,al+.005,0).max(1); sobe=np.maximum(sobe,np.clip(g,0,.05))
                i_=np.nonzero(sobe>0)[0]
                if len(i_): 
                    dd,jj=cKDTree(Q[i_]).query(Q,k=min(90,len(i_)),distance_upper_bound=.026); z=np.r_[sobe[i_],0.]; sobe=np.maximum(sobe,z[np.minimum(jj,len(i_))].max(1)); xl=((Q-O[0])@G_[0])[:,0]; sobe*=sum(sm(.045,.085,xl*(1 if d_=='l' else -1)) for d_ in bolso)
                sobe=alisa(np.repeat(sobe[:,None],3,1),f,26,.6)[:,0]
                for d_ in bolso:
                    tb=S[sum(C.W[:,C.ix[f'thumb_0{j}_{d_}']] for j in(2,3))>.6]; dd,jj=cKDTree(tb).query(Q,k=10); v=tb[jj]-Q[:,None]; al=(v*Nq[:,None]).sum(2); lat=np.linalg.norm(v-al[...,None]*Nq[:,None],axis=2); li=np.where(lat<.013,al-.004,9).min(1); sobe=np.minimum(sobe,np.maximum(li,0))
                Q=Q+Nq*sobe[:,None]
            r.append((n,f,Q))
        if bolso:
            esc=np.zeros(len(S),bool); Gp=G_[0]
            for d in bolso:
                nt=sum(C.W[:,C.ix[f'thumb_0{j}_{d}']] for j in(1,2,3)); local=(S-O[0])@Gp; boca=((O[C.ix['hand_'+d]]-O[0])@Gp)[1]-.050; esc|=(C.W[:,[C.ix[x+'_'+d] for x in tuple(f'{y}_{j}' for y in DD for j in('01','02','03'))]].sum(1)>.5)
            fp=fp[~esc[fp].any(1)]
        return [('pele',fp,S)]+r
def figura(C,R,poses,arq,info):
    """poses: lista de (partes, giro em y, desloc x, extras)"""
    d={}; k=0
    for partes,ry,dx,dz in poses:
        A=RY(ry)
        for n,f,P in partes: Q=P@A.T+[dx,0,dz]; d[f'n{k}']=n; d[f'f{k}']=f; d[f'v{k}']=Q.astype(np.float32); k+=1
    np.savez(arq,total=k,info=json.dumps(info),**d)
