"""Porta-malas do hatch: boca limpa, piso, laterais, forro do fundo, soleira, tampão, luz, trava. Mede o vão e devolve onde cabe arma e bolsa."""
import numpy as np, shapely
from shapely.geometry import Polygon
from pecas import *
from pecas import relevo, base
import pecas
MED={}
def abre_boca(M,C,c,r):
    """tira da carroceria e do forro o que sobrou dentro da boca da tampa"""
    b3=np.vstack([r['boca3'],r['base3']]); pol=Polygon(np.c_[np.abs(b3[:,1]),b3[:,2]]).buffer(0).buffer(-.007).union(Polygon([(0,b3[:,2].min()+.001),(.44,b3[:,2].min()+.001),(.44,b3[:,2].min()+.05),(.05,b3[:,2].min()+.05),(.05,b3[:,2].max()-.007),(0,b3[:,2].max()-.007)]).buffer(0)); xm=b3[:,0].max()+.03; fora=0
    i=0
    for j in range(len(M.f)):
        if len(M.f[j])==0: continue
        v0=sum(len(a) for a in M.v[:j]) if False else None
    off=0; ini=[]
    for a in M.v: ini.append(off); off+=len(a)
    V=np.vstack(M.v); L=np.concatenate([np.full(len(f),k) for k,f in enumerate(M.f)]); F=np.vstack(M.f); m=np.array(M.m); p=np.array(M.p)
    ct=V[F].mean(1); alvo=np.isin(p,['carroceria','teto_int'])&np.isin(m,['pintura','forro'])&(ct[:,0]<xm)&shapely.contains_xy(pol,np.abs(ct[:,1]),ct[:,2]); k=np.where(alvo)[0]
    if len(k):
        xs=C.da_ponta(np.c_[np.abs(ct[k,1]),ct[k,2]],-1)[:,0]; k=k[ct[k,0]<xs+.075]
    fica=np.ones(len(F),bool); fica[k]=False; M.f=[f[fica[L==j]] for j,f in enumerate(M.f)]; M.m=[a for a,q in zip(M.m,fica) if q]; M.p=[a for a,q in zip(M.p,fica) if q]; print('boca: tirou',len(k),'triângulos')
def batente(M,C,c,r):
    """dobra da carroceria em volta da boca, pintada, com a borracha de vedação"""
    yz=lambda a:Polygon(np.c_[a[:,1],a[:,2]]).buffer(0); b=np.vstack([r['boca3'],r['base3']]); T=yz(b).difference(yz(r['lant3']).buffer(.0005)); T=max(getattr(T,'geoms',[T]),key=lambda g:g.area).buffer(-.006).buffer(.006); q=densa(np.array(T.exterior.coords)[:-1],.024); 
    k=int(np.argmax(np.linalg.norm(np.roll(q,-1,0)-q,axis=1))); q=q[(q[:,0]>.003)]; d=np.linalg.norm(np.roll(q,-1,0)-q,axis=1); q=np.roll(q,-(int(np.argmax(d))+1),0)
    for e in (0,-1): q=np.vstack([[0,q[0,1]],q]) if e==0 else np.vstack([q,[0,q[-1,1]]])
    p=C.da_ponta(q,-1); n=C.n(p); t=norm(np.gradient(p,axis=0)); w=norm(np.cross(n,t)); cent=np.array([p[:,0].mean(),0,q[:,1].mean()]); 
    if np.mean(np.sum(w*(cent-p),1))<0: w=-w
    A=[p-n*.0045+w*0,p-n*.018+w*.0015,p-n*.034+w*.004,p-n*.036+w*.016]; X=np.stack(A,0); M.peca='carroceria'; m,k_=X.shape[:2]; P=X.reshape(-1,3); F=grade(m,k_,False); N=normais(P,F); N*=np.where(np.sum(N*np.tile(w,(m,1)),1)[:,None]+.3*np.sum(N*np.tile(n,(m,1)),1)[:,None]<0,-1,1); poe_ori(M,P,N,F,'pintura')
    v=p-n*.029+w*.013; v[0,1]=v[-1,1]=0; varre(M,v,oval(.0075,.0062,6),'borracha',cima=(1,0,0),tampas=False)
def _lat(C,c,x,z):
    """meia largura livre no ponto (x,z): chapa menos forração, com a caixa de roda"""
    x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); s=x.shape; x=x.ravel(); z=z.ravel()
    y=C.da_lateral(np.c_[x,z])[:,1]-.075; y=np.minimum(y,.64); R=c['ra']+.022; d=np.hypot(x-c['et'],z-c['rz'])-R; k=np.clip(.5-d/.05,0,1); k=k*k*(3-2*k); return (y*(1-k)+np.minimum(y,.485)*k).reshape(s)
def monta(M,C,c,r):
    zb=float(r['base3'][:,2].max()); zp=c.get('malas_piso',max(c.get('piso_int',.215)+.185,zb-.215)); x0=c.get('xbanco_t',-.94)-.375; incl=.10; zt=c.get('malas_topo',c['conchas'][0][1]+.135 if c.get('conchas') else .93)
    fundo=lambda y,z:C.da_ponta(np.c_[np.ravel(y),np.ravel(z)],-1)[:,0].reshape(np.shape(y))+.062         # chapa de trás por dentro
    xf=float(fundo(np.array([0.]),np.array([zp+.05]))[0]); K=lambda X,s,mat,uv=2.:_poe(M,X,s,mat,uv)
    # piso com friso de borracha nas bordas
    M.peca='malas'; nx,ny=6,10; xs=np.linspace(x0,xf,nx); X=np.zeros((nx,ny,3))
    for i,x in enumerate(xs): yy=np.linspace(0,float(_lat(C,c,x,zp+.02))-.004,ny); xx=np.maximum(x,fundo(np.minimum(yy,.60),0*yy+zp+.05)) if i==nx-1 else 0*yy+x; X[i]=np.c_[xx,yy,0*yy+zp]
    K(X,(0,0,1),'carpete')
    q=Polygon([(x0-.045,0),(x0-.045,.40),(xf+.045,.40),(xf+.045,0)]) if x0>xf else None
    # laterais moldadas, com nervuras
    nx,nz=30,12; zz=np.tile(np.linspace(zp-.004,zt,nz),(nx,1)); fim=np.maximum(xf-.01,fundo(0*zz[0]+.52,zz[0])+.012); xx=x0+.03+(fim-x0-.03)[None]*np.linspace(0,1,nx)[:,None]; Y=_lat(C,c,xx,zz); t=(zz-zp)/(zt-zp); Y=Y-.004*np.exp(-((np.mod(xx,.085)-.0425)/.006)**2)*((t>.16)&(t<.80)); K(np.stack([xx,Y,zz],-1),(0,-1,0),'painel')
    # beiral da lateral até a chapa
    e=xx[:,-1]; y0=_lat(C,c,e,0*e+zt); y1=C.da_lateral(np.c_[e,0*e+zt])[:,1]-.012; K(np.stack([np.c_[e,y0+(y1-y0)*k,0*e+zt+.004*np.sin(np.pi*k)] for k in np.linspace(0,1,5)],0),(0,0,1),'painel')
    # forro do fundo e soleira
    nz=10; yy=np.linspace(0,.60,30); zz=np.linspace(zp-.003,zb-.006,nz); Yg,Zg=np.meshgrid(yy,zz,indexing='ij'); lim=np.array([_lat(C,c,xf,z) for z in zz]); Yg=np.minimum(Yg,lim[None]); Xg=fundo(Yg,Zg); K(np.stack([Xg,Yg,Zg],-1),(1,0,0),'painel')
    s=np.linspace(0,1,7); S=np.stack([np.c_[fundo(yy,0*yy+zb+.002)-.050*k+.004,yy,0*yy+zb+.0015+.0055*np.sin(np.pi*min(1,k*1.15))] for k in s],0); K(S,(0,0,1),'plastico')
    # encosto do banco forrado por trás
    yy=np.linspace(0,.60,20); zz=np.linspace(zp-.003,zt+.02,14); Yg,Zg=np.meshgrid(yy,zz,indexing='ij'); lim=np.array([_lat(C,c,x0,z) for z in zz]); Yg=np.minimum(Yg,lim[None]); K(np.stack([x0+(Zg-zp)*-incl*0+0*Yg-.004*np.cos(Yg*0),Yg,Zg],-1),(-1,0,0),'carpete')
    # luz na lateral, gancho da trava, argola de amarrar
    xl=(x0+xf)/2; yl=float(_lat(C,c,xl,zt-.07)); B=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]); relevo(M,Polygon([(-.028,-.012),(.028,-.012),(.028,.012),(-.028,.012)]).buffer(-.004).buffer(.004),lambda a,b:.004+0*a,(xl,yl,zt-.07),B,'bulbo',passo=.02,lado=.004,bisel=.001,borda=.003)
    for xa in (x0-.06,xf+.07): ya=float(_lat(C,c,xa,zp+.05)); varre(M,np.array([[xa,ya+.004,zp+.045],[xa,ya-.012,zp+.043],[xa,ya-.016,zp+.028],[xa,ya-.004,zp+.022]]),oval(.0028,.0028,8),'aco',cima=(1,0,0))
    xt=float(C.da_ponta([[0.,zb+.030]],-1)[0][0])+.030; M.peca='malas'; varre(M,np.array([[xt,.0,zb+.026],[xt,.014,zb+.026],[xt,.020,zb+.020],[xt,.020,zb-.004]]),oval(.0040,.0040,10),'aco',cima=(1,0,0))
    batente(M,C,c,r)
    # tampão, preso na tampa: sobe com ela
    M.peca='tampao'; zq=zt+.012; xq=max(xf+.02,float(fundo(np.array([0.]),np.array([zq]))[0])+.005); nx,ny=6,10; X=np.zeros((nx,ny,3))
    for i,x in enumerate(np.linspace(x0-.02,xq,nx)): yy=np.linspace(0,float(min(C.da_lateral([[x,zq]])[0][1]-.07,.60)),ny); X[i]=np.c_[np.maximum(0*yy+x,fundo(yy,0*yy+zq)+.004),yy,0*yy+zq+.003*(i in(0,nx-1))]
    K(X,(0,0,1),'carpete'); K(X-[0,0,.012],(0,0,-1),'painel')
    # medidas
    xs=np.linspace(x0,xf,40); zs=np.linspace(zp,zt,30); A,B_=np.meshgrid(xs,zs,indexing='ij'); litros=2*float(_lat(C,c,A,B_).mean())*abs(x0-xf)*(zt-zp)*1000; bw=2*float(np.abs(r['base3'][:,1]).max()); MED.clear(); MED.update(litros=round(litros),comp=round(abs(x0-xf),3),larg=round(2*float(_lat(C,c,xf+.12,zp+.08)),3),larg_min=round(2*float(_lat(C,c,xs,0*xs+zp+.08).min()),3),alt=round(zt-zp,3),piso_z=round(zp,3),x=[round(x0,3),round(xf,3)],boca=dict(larg=round(bw,3),soleira=round(zb,3),topo=round(float(r['boca3'][:,2].max()),3)),acesso='tras'); print('malas',MED)
def _poe(M,X,s,mat,uv):
    m,n=X.shape[:2]; F=grade(m,n,False); P=X.reshape(-1,3); N=normais(P,F); N=N*np.where((N@np.array(s,float))[:,None]<0,-1,1); poe_ori(M,P,N,F,mat,P[:,:2]*uv)

def ficha(bolsa=(.60,.31,.29),arma=1.0):
    """encaixes no eixo do ateliê (x frente, y esquerda, z cima): quantas bolsas e onde deita a arma"""
    m=dict(MED); x0,xf=m['x']; comp=m['comp']; z=m['piso_z']; col=int((m['larg_min']+.30)//bolsa[0]); fil=int((comp+.012)//bolsa[1]); cam=max(1,int((m['boca']['soleira']+.16-z+.02)//bolsa[2])); L=m['larg']; pts=[]
    for c in range(cam):
        for f in range(fil):
            for k in range(col): pts.append([round((x0+xf)/2 if fil==1 else x0-bolsa[1]*(f+.5)-.004,3),round((k-(col-1)/2)*(bolsa[0]+.004),3),round(z+c*bolsa[2],3)])
    m['bolsas']=len(pts); m['encaixe_bolsa']=pts; diag=float(np.hypot(L-.04,comp*.6)); m['arma_max']=round(diag-.04,3); n=min(4,int(comp//.075)); m['encaixe_arma']=[[round(x0-.055-i*(comp-.11)/max(1,n-1),3),0,round(z+.012,3)] for i in range(n)]; m['arma_sobre_bolsa_z']=round(z+cam*bolsa[2]+.012,3); m['obs']='litros até o tampão, medidos na malha'; return m
