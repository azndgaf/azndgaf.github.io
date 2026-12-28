"""Picape de cabine dupla em cima do molde de hatch. A ficha liga com c['cacamba']=dict(...); quem não tem a chave não muda nada.
Peças próprias: `cacamba` (chapa de fora e caixa por dentro) e `tampa` (desce, dobradiça embaixo).
c['cacamba']=dict(x_vao, vao, x0, x1, piso, borda, larg, y_boca, caixa_y, caixa_alt, tampa_y, tampa_z, labio)   metros, eixos do ateliê"""
import numpy as np, hatch, malas, casca
from casca import *
from pecas import *
from shapely.geometry import box
_monta,_sedan,_aventura,_constroi=hatch.monta,malas.monta_sedan,hatch.aventura,hatch.constroi
CEN=.8*np.pi/2
def _pol(C,ch,*p): return Polygon(C.volta(ch,np.vstack(p))).buffer(0)
def monta(c=hatch.CFG,passo=.03):
    C,r=_monta(c,passo); b=c.get('cacamba')
    if not b: return C,r
    ty,(z0,z1),xl=b['tampa_y'],b['tampa_z'],b['labio']; tx=c['tras_x']
    # vidro de trás: desenhado de frente, com raios saindo de dentro da cabine
    dv=lambda yz:C.raio(np.stack([0*yz[:,0]-.35,yz[:,0],yz[:,1]],-1),np.tile([-1.,0,0],(len(yz),1))); v=b['vidro']; q=densa([(-v[0][0],v[0][1])]+v+[(-v[-1][0],v[-1][1])],.012,True,.045); q=q[q[:,0]>=-.02]; q=q[np.argsort(np.arctan2(q[:,1]-np.mean([z for _,z in v]),q[:,0]))]
    r['vig']=_pol(C,'l',dv(q)).intersection(Polygon([(-9,-9),(9,-9),(9,CEN),(-9,CEN)]))
    # tampa: lábio de cima, lado, base
    lab=C.de_cima(np.stack([0*np.linspace(0,ty,20)+xl,np.linspace(0,ty,20)],-1)); xs=np.linspace(xl,tx+.055,8); alto=C.de_cima(np.stack([xs,0*xs+ty],-1)); lado=C.da_ponta(np.stack([0*np.linspace(0,1,30)+ty,np.linspace(alto[-1,2]-.012,z0,30)],-1),-1); base_=C.da_ponta(np.stack([np.linspace(ty,0,24),0*np.linspace(0,1,24)+z0],-1),-1)
    r['tampa']=_pol('t' and C,'t',lab,alto,lado,base_); fora=np.array([[tx-.6,.01,.4],[tx-1.,.3,.6],[tx-1.,.01,1.5]]); tl=_pol(C,'l',lab,alto,lado,base_,fora); r['tampal']=tl; r['pct']=max(getattr(r['pct'].difference(r['tampa']),'geoms',[r['pct'].difference(r['tampa'])]),key=lambda a:a.area)
    # boca vista de cima, até a tampa
    bo=densa([(b['x0'],-.3),(b['x0'],b['y_boca']),(xl+.002,b['y_boca']),(xl+.002,-.3)],.015,True,.030); bo=bo[bo[:,1]>-.001]; bo=bo[np.argsort(np.arctan2(bo[:,1]+.0,bo[:,0]-(b['x0']+xl)/2))]; boca=_pol(C,'l',C.de_cima(np.vstack([[xl+.002,0],bo,[b['x0'],0]])))
    boca=boca.union(_pol(C,'l',C.de_cima(np.array([[xl+.05,0],[xl+.05,b['y_boca']-.03],[xl+.05,b['y_boca']],[xl-.004,b['y_boca']],[xl-.004,0]]))))
    from shapely.affinity import translate as mv; boca=boca.union(mv(boca.intersection(box(-9,CEN-.05,9,9)),0,.03)); XL=float(C.volta('l',C.de_cima([[xl,.05]]))[0,0]); boca=boca.union(box(-9,CEN-.35,XL+.004,9))          # nada da caçamba sobra no meio, atrás
    lant=r['lanl']; todo=r['base'].difference(unary_union([r['capo'],r['ad'],r['at'],r['farl'],r['pcl'],r['pctl'],lant,r['pb'],r['teto'],r['pd'],r['ptr'],r['dlo'],r['vig'],r['churr'],r['para'],tl,tl.union(r['pctl']).buffer(.014).buffer(-.014)]))
    big=lambda g:max(g.geoms,key=lambda a:a.area) if hasattr(g,'geoms') else g; xg=b['x_vao']; h=b.get('vao',.006)/2
    r['cab']=big(todo.intersection(box(xg+h,-9,9,CEN)).buffer(-.002).buffer(.002)); r['cac']=big(todo.intersection(box(-9,-9,xg-h,CEN)).difference(boca).buffer(-.0015).buffer(.0015)); r['corpo_todo']=r['cab'].union(r['cac']); r['corpo']=Polygon(); r['boca_cac']=boca
    return C,r
def aventura(M,C,c,r): return _aventura(M,C,c,dict(r,corpo=r['corpo_todo']) if c.get('cacamba') else r)
def _chapa(M,P,s,mat): malas._poe(M,np.asarray(P,float),s,mat,2.)
def dentro(M,C,c,r):
    b=c.get('cacamba')
    if not b: return _sedan(M,C,c,r)
    K=dict(M=M); ln=[C.volta('l',C.da_lateral(np.stack([x,sp(v['linha'])(x)],-1))) for v in c['vincos'] for x in [np.linspace(v['ini'],v['fim'],90)]]; ps=c.get('passo_lat',.015)
    M.peca='carroceria'; painel(C,'l',r['cab'],mat='pintura',meio=True,vao=0,linhas=ln,passo=ps,**K); M.peca='cacamba'; painel(C,'l',r['cac'],mat='pintura',meio=True,vao=0,linhas=ln,passo=ps,aba=.030,**K)
    x0,x1,zp,zt,W=b['x0'],b['x1'],b['piso'],b['borda'],b['larg']/2; yb=b['y_boca']; et,R=c['et'],b.get('raio_caixa',c['ra']+.020); yc,ha=b['caixa_y'],b['caixa_alt']; mat=b.get('forro','plastico')
    # fundo escuro entre cabine e caçamba
    # caixa de roda da caçamba: meia lua achatada, com canto redondo
    def larg(x,z,quer_k=False):
        x,z=np.broadcast_arrays(np.asarray(x,float),np.asarray(z,float)); y=W+(yb+.012-W)*np.clip((z-zp)/(zt-zp),0,1)**2; hz=zp+ha*np.clip(1-np.abs((x-et)/(b['caixa_c']/2))**3.2,0,1)**(1/2.2); k=degrau((hz-z)/.040+.5)*(np.abs(x-et)<b['caixa_c']/2); return (y*(1-k)+yc*k,k) if quer_k else y*(1-k)+yc*k
    for a in M.v:                                           # a caixa de roda do ateliê vai até y=.50; aqui ela para atrás da forração
        k=(a[:,0]<b['x_vao']-.02)&(np.abs(a[:,1]-.50)<.004)&(a[:,2]>.24)
        if len(a) in (120,31) and k.any(): a[k,1]=yc+.012
    # paredes com nervura em pé
    nx,nz=170,90; xx=np.linspace(x0,x1,nx); zz=np.linspace(zp,zt-.010,nz); X,Z=np.meshgrid(xx,zz,indexing='ij'); Y,kx=larg(X,Z,True); t=(Z-zp)/(zt-zp); per=.155; onda=degrau((np.abs(np.mod(X-x0,per)-per/2)-.030)/.012)*(1-degrau((np.abs(np.mod(X-x0,per)-per/2)-.062)/.012))
    Y=Y-.007*onda*degrau((t-.06)/.05)*(1-degrau((t-.84)/.05))*(1-degrau(kx*30)); _chapa(M,np.stack([X,Y,Z],-1),(0,-1,0),mat)
    # tampo da caixa de roda (a parede acima, de lado, fica rala ali)
    # piso com nervura ao comprido, que não atravessa a caixa de roda
    ny=130; X=np.zeros((nx,ny,3)); u=np.linspace(0,1,ny)
    for i,x in enumerate(xx): y=np.minimum(u*W,float(larg(x,zp+.004))); on=degrau((np.abs(np.mod(y+.045,.09)-.045)-.012)/.008); X[i]=np.c_[0*y+x,y,zp+.009*on*degrau((x0-.05-x)/.03)*degrau((x-x1-.03)/.03)*(1-degrau((y-W+.10)/.02))]
    _chapa(M,X,(0,0,1),mat)
    # parede da frente, com três nervuras
    yy=np.linspace(0,1,70); zz=np.linspace(zp,zt-.010,30); P=np.stack([np.c_[0*yy+x0+.0,yy*float(larg(x0,z)),0*yy+z] for z in zz],0); P[...,0]-=.008*degrau((np.abs(np.mod(P[...,1]+.09,.18)-.09)-.040)/.015)*degrau((P[...,2]-zp-.05)/.03)*(1-degrau((P[...,2]-zt+.09)/.03)); _chapa(M,P,(-1,0,0),mat)
    # capa de plástico da borda, com degrau, e ganchos de amarrar
    g=r['cac'].intersection(_pol(C,'l',C.de_cima(densa([(x0-.012,yb+.006),(x0-.012,b['capa_y']),(x1+.020,b['capa_y']),(x1+.020,yb+.006)],.02,True)))).buffer(-.004).buffer(.004); painel(C,'l',g,mat='plastico',vao=0,dobra=.003,fundo=-.006,aba=.008,passo=.03,**K)
    gf=r['cac'].intersection(_pol(C,'l',C.de_cima(densa([(b['x_vao']-.012,-.2),(b['x_vao']-.012,yb-.02),(x0-.004,yb-.02),(x0-.004,-.2)],.02,True)))).intersection(box(-9,-9,9,CEN)); 
    if gf.area>1e-4: painel(C,'l',gf,mat='plastico',vao=0,dobra=.002,fundo=-.005,aba=.006,passo=.03,meio=True,**K)
    for x in (x0-.10,x1+.10):
        for z in (zp+.13,): y=float(larg(x,z)); varre(M,np.array([[x+.045,y+.004,z],[x+.040,y-.020,z],[x+.022,y-.034,z],[x-.022,y-.034,z],[x-.040,y-.020,z],[x-.045,y+.004,z]]),oval(.0055,.0055,10),'aco',cima=(0,0,1)); [relevo(M,box(-.014,-.020,.014,.020).buffer(-.004).buffer(.004),lambda a,b_:0*a+.004,(x+s*.045,y+.001,z),np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]),'aco',passo=.03,lado=.004,bisel=.001) for s in (-1,1)]
    # batente pintado, dos lados e embaixo da tampa: parede de 6 cm entre a caixa e a chapa de trás
    ty,(z0,z1)=b['tampa_y'],b['tampa_z']; zz=np.linspace(z0-.004,zt-.012,24); xa=C.da_ponta(np.stack([0*zz+ty+.003,zz],-1),-1)[:,0]; P=np.stack([np.c_[xa+.014+(x1+.004-xa-.014)*k,0*zz+ty+.004+(np.array([float(larg(x1,z)) for z in zz])-ty-.004)*max(0,(k-.85)/.15),zz] for k in np.linspace(0,1,8)],0); _chapa(M,P,(0,-1,0),'pintura')
    yy=np.linspace(0,ty+.004,30); xa=C.da_ponta(np.stack([yy,0*yy+z0-.006],-1),-1)[:,0]; P=np.stack([np.c_[xa+.014+(x1+.004-xa-.014)*k,yy,0*yy+z0-.010+(zp-.006-z0+.010)*degrau(max(0,(k-.25)/.75))] for k in np.linspace(0,1,10)],0); _chapa(M,P,(.6,0,1),'pintura')
    # avesso da tampa: painel com moldura e chanfro, espessura de verdade
    M.peca='tampa'; xf=x1-.010; q=box(-.3,z0+.012,ty-.006,min(z1,zt)-.016); q=q.buffer(-.018).buffer(.018).intersection(box(0,-9,9,9)); B=np.array([[0,1.,0],[0,0,1.],[1.,0,0]])
    m=box(-.3,z0+.09,ty-.10,z1-.105).buffer(-.025).buffer(.025); hh=lambda y,z:-.012*degrau((shapely.distance(shapely.points(y,z),m.boundary)*shapely.contains_xy(m,y,z))/.018)
    y=np.linspace(0,ty-.008,70); z=np.linspace(z0+.012,zt-.020,46); Yg,Zg=np.meshgrid(y,z,indexing='ij'); H=hh(Yg.ravel(),Zg.ravel()).reshape(Yg.shape); _chapa(M,np.stack([xf+H,Yg,Zg],-1),(1,0,0),'plastico')
    xt=C.da_ponta(np.stack([0*z+ty-.004,z],-1),-1)[:,0]+.004; _chapa(M,np.stack([np.c_[xf+(xt-xf)*k,0*z+ty-.008+.003*k,z] for k in (0,.5,1.)],0),(0,1,0),'pintura'); xt=C.da_ponta(np.stack([y,0*y+z0+.012],-1),-1)[:,0]+.004; _chapa(M,np.stack([np.c_[xf+(xt-xf)*k,y,0*y+z0+.010] for k in (0,.5,1.)],0),(0,0,-1),'pintura')
    xl=b['labio']; zl=C.de_cima(np.stack([0*y+xl,y],-1))[:,2]-.004; _chapa(M,np.stack([np.c_[0*y+xl+(xf-xl)*k,y,zl+(zt-.020-zl)*degrau(k)] for k in np.linspace(0,1,7)],0),(.3,0,1),'plastico')
    # cabo que segura a tampa aberta: preso na caçamba, recolhido no canto
    M.peca='cacamba'; varre(M,np.array([[x1+.03,ty+.006,zt-.09],[x1+.012,ty+.004,zt-.16],[x1+.010,ty+.004,zt-.30],[x1+.02,ty+.006,zt-.38]]),oval(.0035,.0035,8),'aco',cima=(0,1,0))
    if b.get('arco'):                                       # santantônio: dois tubos por lado e travessa
        a=b['arco']; ro=.024; y=a['y']; M.peca='cacamba'; zb=float(C.de_cima([[a['x1'],y]])[0,2])+.004; zc=float(C.de_cima([[a['x0'],y]])[0,2])+.004
        from cofre import curva3
        def cano(P,rr=ro): P=np.array(P,float); L=[P[0]]
        def curvo(P,rr,n=9):                                # cantos do tubo com raio
            P=np.array(P,float); o=[P[0]]
            for i in range(1,len(P)-1):
                a_,b_,c_=P[i-1],P[i],P[i+1]; u=norm(a_-b_); w=norm(c_-b_); d=min(rr,np.linalg.norm(a_-b_)*.45,np.linalg.norm(c_-b_)*.45); s=np.linspace(0,1,n)[:,None]; o+=list((1-s)**2*(b_+u*d)+2*s*(1-s)*b_+s*s*(b_+w*d))
            return np.array(o+[P[-1]])
        yt=a['y_topo']; L=curvo([(a['x0'],y,zc),(a['x0']+a.get('recuo',.03),yt,a['z']),(a['x0']+a.get('recuo',.03),-.02,a['z'])],.10); k=L[:,1]>=0; L=L[k]; L[-1,1]=0; varre(M,L,oval(ro,ro,20),'preto_liso',cima=(1,0,0),tampas=False)
        varre(M,curvo([(a['x0']+.02,yt+.012,a['z']-.05),(a['x0']-.16,yt+.03,a['z']-.09),(a['x1'],y,zb)],.12),oval(ro,ro,20),'preto_liso',cima=(0,1,0),tampas=False)
        for x,z in ((a['x0'],zc),(a['x1'],zb)): relevo(M,box(-.055,-.030,.055,.030).buffer(-.012).buffer(.012),lambda a_,b_:0*a_+.012,(x,y,z-.004),np.eye(3),'preto_liso',passo=.03,lado=.02,bisel=.003)
    malas.MED.clear(); A,Bz=np.meshgrid(np.linspace(x0,x1,60),np.linspace(zp,zt,30),indexing='ij'); lt=2*float(larg(A,Bz).mean())*(x0-x1)*(zt-zp)*1000
    malas.MED.update(litros=round(lt),comp=round(x0-x1,3),larg=round(2*W,3),larg_min=round(2*yc,3),alt=round(zt-zp,3),piso_z=round(zp+.009,3),x=[round(x0,3),round(x1,3)],boca=dict(larg=round(2*yb,3),soleira=round(zp+.009,3),topo=round(zt,3)),acesso='cacamba'); print('cacamba',malas.MED)
def constroi(c=hatch.CFG,passo=.03):
    C,r,M=_constroi(c,passo)
    for (y0,y1,z,alt) in c.get('rasgos_f',[]):              # frente assimétrica: filetes que não se espelham (y para a esquerda do carro)
        y=np.linspace(y0,y1,24); q=C.raio(np.stack([0*y+c['centro']['f'][0],np.abs(y),0*y+z],-1),np.tile([1.,0,0],(24,1))); q[:,1]*=np.sign(y); n=C.n(q*[1,np.sign(1),1]*np.c_[np.ones(24),np.sign(y),np.ones(24)]); n[:,1]*=np.sign(y); M.peca='grade'; varre(M,q-n*c.get('rasgos_rec',.010),oval(alt/2,.006,16,5),c.get('rasgos_mat','cromado'),cima=n)
    return C,r,M
def liga():
    import plaquinha; plaquinha.MAT.setdefault('relevo na chapa','pintura_fosca')
    hatch.monta,hatch.aventura,hatch.constroi,malas.monta_sedan=monta,aventura,constroi,dentro
