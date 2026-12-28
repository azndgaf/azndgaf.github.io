"""Porta-malas do hatch: boca limpa, piso, laterais, forro do fundo, soleira, tampão, luz, trava. Mede o vão e devolve onde cabe arma e bolsa."""
import numpy as np, shapely
from shapely.geometry import Polygon
from pecas import *
from pecas import relevo, base
import pecas
MED={}
def abre_boca(M,C,c,r):
    """tira da carroceria e do forro o que sobrou dentro da boca da tampa"""
    b3=np.vstack([r['boca3'],r['base3']]); pol=Polygon(np.c_[np.abs(b3[:,1]),b3[:,2]]).buffer(0).buffer(-.007).union(Polygon([(0,b3[:,2].min()-.005),(.47,b3[:,2].min()-.005),(.44,b3[:,2].min()+.05),(.05,b3[:,2].min()+.05),(.05,b3[:,2].max()-.007),(0,b3[:,2].max()-.007)]).buffer(0)); xm=b3[:,0].max()+.03; fora=0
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
    sa=c['frente_'].get('saia',.232)+.004; kp=np.where(np.isin(p,['paralama'])&(m=='pintura')&(ct[:,2]<sa)&(ct[:,0]>c['ed']+c['ra']*.86))[0]
    fica=np.ones(len(F),bool); fica[k]=False; fica[kp]=False; M.f=[f[fica[L==j]] for j,f in enumerate(M.f)]; M.m=[a for a,q in zip(M.m,fica) if q]; M.p=[a for a,q in zip(M.p,fica) if q]; print('boca: tirou',len(k),'triângulos')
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
    y=C.da_lateral(np.c_[x,z])[:,1]-.075; y=np.minimum(y,.64); R=c['ra']+c.get('malas_folga',.022); d=np.hypot(x-c['et'],z-c['rz'])-R; k=np.clip(.5-d/.05,0,1); k=k*k*(3-2*k); return (y*(1-k)+np.minimum(y,.485)*k).reshape(s)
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

# ---------- três volumes ----------
def _anel(r,n=110):
    """meia volta da boca (y>=0), do meio da dobradiça ao meio da soleira, em passos iguais"""
    b=np.vstack([r['boca3'],r['base3']])*[1,1,1]; b[:,1]=np.abs(b[:,1]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(b,axis=0),axis=1))]; k=np.r_[True,np.diff(s)>1e-6]; t=np.linspace(0,s[-1],n); q=np.stack([np.interp(t,s[k],b[k,i]) for i in range(3)],-1); q[0,1]=q[-1,1]=0; return q
def batente_sedan(M,C,c,r):
    p=_anel(r); n=C.n(p); t=norm(np.gradient(p,axis=0)); w=norm(np.cross(n,t)); cent=np.array([p[:,0].mean(),0,p[:,2].mean()+.05])
    if np.mean(np.sum(w*(cent-p),1))<0: w=-w
    import shapely; g_=Polygon(C.volta('t',r['lant3'])).buffer(0); at_=p[:,0]<c['centro']['t'][0]; d_=np.zeros(len(p),bool); d_[at_]=shapely.contains_xy(g_,*C.volta('t',p[at_]).T)
    d_=d_|np.roll(d_,1)|np.roll(d_,-1); e_=np.where(d_,c['lanterna'].get('prof',.06)+.006,0.)[:,None]          # atrás da lanterna o batente recua para o fundo da caixa, senão aparece pela lente
    X=np.stack([p-n*(.0045+e_),p-n*(.018+e_)+w*.0015,p-n*(.034+e_)+w*.004,p-n*(.036+e_)+w*.018],0); X[:,0,1]=X[:,-1,1]=0; M.peca='carroceria'; m,k=X.shape[:2]; P=X.reshape(-1,3); F=grade(m,k,False); N=normais(P,F); N*=np.where(np.sum(N*np.tile(w,(m,1)),1)[:,None]+.3*np.sum(N*np.tile(n,(m,1)),1)[:,None]<0,-1,1); poe_ori(M,P,N,F,'pintura')
    v=p-n*(.029+e_)+w*.013; v[0,1]=v[-1,1]=0; varre(M,v,oval(.0075,.0062,6),'borracha',cima=(1,0,0),tampas=False); return p,n,w
def monta_sedan(M,C,c,r):
    p,n,w=batente_sedan(M,C,c,r); K=lambda X,s,mat,uv=2.:_poe(M,X,s,mat,uv); zb=float(r['base3'][:,2].max()); xh=float(p[:,0].max()); zd=float(p[0,2]); zt=zd-.060; zp=c.get('malas_piso',max(c.get('piso_int',.215)+.150,zb-.235)); x0=c['xbanco_t']-.50; c['malas_folga']=.040
    fundo=lambda y,z:C.da_ponta(np.c_[np.ravel(y),np.ravel(z)],-1)[:,0].reshape(np.shape(y))+.062; xf=float(fundo(np.array([0.]),np.array([zp+.05]))[0]); M.peca='malas'; L=lambda x,z:_lat(C,c,x,z)
    from projeto import CAT
    alvo=(CAT.get(c.get('id_',''),{}).get('malas') or {}).get('litros')
    def vol(z,x):
        A,B=np.meshgrid(np.linspace(x,xf,40),np.linspace(z,zt,30),indexing='ij'); return 2*float(L(A,B).mean())*abs(x-xf)*(zt-z)*1000*.93
    if alvo:        # sobe o piso até a soleira e, se ainda sobrar, traz a parede do banco
        while vol(zp,x0)>alvo and zp<zb-.075: zp+=.004
        while vol(zp,x0)>alvo and x0>xh+.06: x0-=.005
    # piso, com tapete e tampa do estepe
    nx,ny=16,12; X=np.zeros((nx,ny,3))
    for i,x in enumerate(np.linspace(x0,xf,nx)): yy=np.linspace(0,float(L(x,zp+.02))-.004,ny); xx=np.maximum(x,fundo(np.minimum(yy,.62),0*yy+zp+.05)); X[i]=np.c_[xx,yy,0*yy+zp]
    K(X,(0,0,1),'carpete'); a=np.linspace(0,np.pi,24); xe=(x0+xf)/2-.05; varre(M,np.c_[xe+.29*np.cos(a),.29*np.sin(a),0*a+zp+.0015],oval(.0025,.0016,6),'borracha',cima=(0,0,1),tampas=False)
    # laterais com nervura e caixa de roda
    nx,nz=44,14; zz=np.tile(np.linspace(zp-.004,zt,nz),(nx,1)); fim=np.maximum(xf-.01,fundo(0*zz[0]+.56,zz[0])+.012); xx=x0+(fim-x0)[None]*np.linspace(0,1,nx)[:,None]; Y=L(xx,zz); t=(zz-zp)/(zt-zp); Y=Y-.004*np.exp(-((np.mod(xx,.11)-.055)/.007)**2)*((t>.16)&(t<.80)); K(np.stack([xx,Y,zz],-1),(0,-1,0),'carpete')
    # da lateral até a aba da boca, e o teto embaixo do vidro
    e=xx[:,-1]; y0=Y[:,-1]; lado=p[(p[:,2]>zd-.08)&(p[:,1]>p[:,1].max()*.55)]; lado=lado[np.argsort(lado[:,0])]; alvo_y=np.interp(e,lado[:,0],lado[:,1])-.004; alvo_z=np.interp(e,lado[:,0],lado[:,2])-.034; sob=e>xh-.02
    S=[np.c_[e,y0+(alvo_y-y0)*k,np.where(sob,zt+.004*np.sin(np.pi*k),zt+(alvo_z-zt)*k)] for k in np.linspace(0,1,6)]; K(np.stack(S,0),(0,-.6,.8) if y0.mean()>alvo_y.mean() else (0,-1,0),'painel')
    xs=np.linspace(x0,xh-.012,8); X=np.stack([np.c_[0*yy+x,yy,0*yy+zt+.004] for x in xs for yy in [np.linspace(0,float(L(x,zt)),12)]]); K(X,(0,0,-1),'painel'); q=p[(p[:,0]>xh-.10)&(p[:,2]>zd-.03)]; K(np.stack([np.c_[0*q[:,0]+xh-.012+(q[:,0]-.0-xh+.012)*k,q[:,1],(zt+.004)*(1-k)+(q[:,2]-.034)*k] for k in np.linspace(0,1,4)],0),(-1,0,0),'painel')
    # forro do fundo, cantos atrás da lanterna, soleira
    yy=np.linspace(0,.63,30); zz=np.linspace(zp-.003,zb-.006,10); Yg,Zg=np.meshgrid(yy,zz,indexing='ij'); lim=np.array([float(L(xf+.05,z)) for z in zz]); Yg=np.minimum(Yg,lim[None]); K(np.stack([fundo(Yg,Zg),Yg,Zg],-1),(1,0,0),'painel')
    tr=p[p[:,0]<p[:,0].min()+.09]; zz=np.linspace(zb-.006,zt,10); yo=np.interp(zz,tr[np.argsort(tr[:,2]),2],np.maximum.accumulate(tr[np.argsort(tr[:,2]),1][::-1])[::-1])-.006; X=np.stack([np.c_[fundo(0*zz+np.minimum(yo+(np.array([float(L(xf+.06,z)) for z in zz])-yo)*k,.70),zz)+.0,yo+(np.array([float(L(xf+.06,z)) for z in zz])-yo)*k,zz] for k in np.linspace(0,1,8)],0); K(X,(1,0,0),'painel')
    ym=float(np.abs(r['base3'][:,1]).max())-.01; yy=np.linspace(0,ym,30); s=np.linspace(0,1,7); K(np.stack([np.c_[fundo(yy,0*yy+zb+.002)-.050*k+.004,yy,0*yy+zb+.0015+.0055*np.sin(np.pi*min(1,k*1.15))] for k in s],0),(0,0,1),'plastico')
    # parede do banco
    yy=np.linspace(0,.66,20); zz=np.linspace(zp-.003,zt+.004,14); Yg,Zg=np.meshgrid(yy,zz,indexing='ij'); lim=np.array([float(L(x0,z)) for z in zz]); Yg=np.minimum(Yg,lim[None]); K(np.stack([x0+0*Yg,Yg,Zg],-1),(-1,0,0),'carpete')
    # luz, argolas, trava, braço da tampa
    xl=(xh+xf)/2; yl=float(L(xl,zt-.05)); B=np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]); relevo(M,Polygon([(-.028,-.012),(.028,-.012),(.028,.012),(-.028,.012)]).buffer(-.004).buffer(.004),lambda a,b:.004+0*a,(xl,yl,zt-.05),B,'bulbo',passo=.02,lado=.004,bisel=.001,borda=.003)
    for xa in (x0-.08,xf+.09): ya=float(L(xa,zp+.05)); varre(M,np.array([[xa,ya+.004,zp+.045],[xa,ya-.012,zp+.043],[xa,ya-.016,zp+.028],[xa,ya-.004,zp+.022]]),oval(.0028,.0028,8),'aco',cima=(1,0,0))
    xt=float(C.da_ponta([[0.,zb+.030]],-1)[0][0])+.030; varre(M,np.array([[xt,.0,zb+.026],[xt,.014,zb+.026],[xt,.020,zb+.020],[xt,.020,zb-.004]]),oval(.0040,.0040,10),'aco',cima=(1,0,0))
    # caixa da lanterna: chapa em volta e tampa forrada por trás, para ela não ficar solta na boca
    q=np.array(Polygon(C.volta('t',r['lant3'])).buffer(0).buffer(.007).exterior.coords)[:-1]; q=densa(q,.014); a=C.vai('t',q); nn=C.n(a); d=float(c['lanterna'].get('prof',.06))+.030; pr=np.array([1.,0,0]); H=np.stack([a-nn*.003+pr*d*t for t in (0,.25,.6,1.)],0); ce=a.mean(0); o_=a-ce; m_,k_=H.shape[:2]; H[...,1]=np.clip(H[...,1],0,None); poe_ori(M,H.reshape(-1,3),np.tile(norm(o_-pr*0),(m_,1)),grade(m_,k_),'pintura_fosca'); cp=np.vstack([[ce+pr*(d+.004)],H[-1]]); poe_ori(M,cp,np.tile([1.,0,0],(len(cp),1)),np.stack([np.zeros(k_,int),1+np.arange(k_),1+(np.arange(k_)+1)%k_],-1),'painel')
    # avesso da tampa: a mesma chapa, 16 mm para dentro, com reforço
    off=0; vs=[]; ns=[]
    novo=[]
    pec=np.array(M.p); mt=np.array(M.m); L_=np.concatenate([np.full(len(f),j) for j,f in enumerate(M.f)]); 
    k0=0
    for j,f in enumerate(M.f):
        a=pec[k0:k0+len(f)]; b=mt[k0:k0+len(f)]; k0+=len(f)
        if len(f): ok=np.char.startswith(a.astype(str),'tampa')&(b=='pintura'); 
        if len(f) and ok.any(): novo.append(f[ok])
    if novo:
        V=np.vstack(M.v); Nn=np.vstack(M.n); F=np.vstack(novo); u,inv=np.unique(F,return_inverse=True); F2=inv.reshape(-1,3); P=V[u]-Nn[u]*.016; y=np.clip(P[:,1],0,None); P=P-Nn[u]*(.010*(np.exp(-((np.abs(y)-.22)/.035)**2)))[:,None]; M.peca='tampa'; poe_ori(M,P,-Nn[u],F2,'pintura_fosca')
    xs=np.linspace(x0,xf,40); zs=np.linspace(zp,zt,30); A,B_=np.meshgrid(xs,zs,indexing='ij'); litros=2*float(L(A,B_).mean())*abs(x0-xf)*(zt-zp)*1000*.93; MED.clear(); MED.update(litros=round(litros),comp=round(abs(x0-xf),3),larg=round(2*float(L(xf+.14,zp+.08)),3),larg_min=round(2*float(L(xs,0*xs+zp+.08).min()),3),alt=round(zt-zp,3),piso_z=round(zp,3),x=[round(x0,3),round(xf,3)],boca=dict(larg=round(2*float(p[:,1].max()),3),soleira=round(zb,3),topo=round(zd,3)),acesso='cima'); print('malas',MED)
