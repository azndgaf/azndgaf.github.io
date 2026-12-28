"""Lotado (ônibus) e Lotação (micro), por dentro e por fora. A carroceria é uma superfície paramétrica: volta inteira (s, z) mais o teto (x, y), com as medidas de seis.json.
constroi(id) -> (Malha, ficha). Eixos do ateliê: x frente, y esquerda, z cima, metros, origem no chão no meio dos eixos."""
import os,json,numpy as np,triangle as tr,shapely
from scipy.interpolate import PchipInterpolator
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
from casca import degrau,rmax
from pecas import *
from leve import *
from moto import tubo as _tubo,Perfil
TUBOS=[]; ALCAS=[]
def tubo(M,P,r,*a,**k):
    if not Q.n: TUBOS.append((M.peca,np.array(P,float).tolist(),r))          # vira cápsula de contato em contato.py
    _tubo(M,P,r,*a,**k)
AQUI=os.path.dirname(os.path.abspath(__file__))
def partes(g): return [a for a in (g.geoms if hasattr(g,'geoms') else [g]) if a.geom_type=='Polygon' and not a.is_empty]
def chaikin(p,n=4):
    p=np.array(p,float)
    for _ in range(n): b=np.roll(p,-1,0); p=np.stack([p*.75+b*.25,p*.25+b*.75],1).reshape(-1,2)
    return p
class Caixa:
    def __init__(s,m):
        me=m['medidas_mm']; s.D=me['entre_eixos']/2000; d=s.D; pl=[(x/1000+d,y/1000) for x,y in m['planta']]; s.w0=max(y for _,y in pl); s.xf=max(x for x,_ in pl); s.xt=min(x for x,_ in pl)
        c=pl[::-1]+[(x,-y) for x,y in pl if y>0]; c=chaikin([a for i,a in enumerate(c) if i==0 or a!=c[i-1]]); c=c*[1,s.w0/np.abs(c[:,1]).max()]; k=int(np.argmin(np.hypot(c[:,0]-s.xt,c[:,1]))); c=np.roll(c,-k,0); c=c[np.r_[True,np.linalg.norm(np.diff(c,axis=0),axis=1)>1e-5]]
        c=np.vstack([[s.xt,0],c[1:] if c[1,1]>0 else c[1:][::-1],[s.xt,0]]); c=c[np.r_[True,np.linalg.norm(np.diff(c,axis=0),axis=1)>1e-6]]; s.c=c; s.a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; s.P=s.a[-1]; s.pol=Polygon(c)
        pf=[(x/1000+d,z/1000) for x,z in m['perfil']]; top=max(z for _,z in pf); ar=m['pecas_lado']['ar']['p']; za=me['altura_sem_ar']/1000; mx=(s.xf+s.xt)/2; f=[(z,x) for x,z in pf if x>mx and z<=za+1e-6 and x>s.xf-1.6]; t=[(z,x) for x,z in pf if x<mx and z<=za+1e-6 and x<s.xt+(1.4 if z>1.5 else .22)]
        lim=lambda l:sorted({z:x for z,x in l}.items()); f,t=lim(f),lim(t); s.za=za; f=[a for a in f if a[0]<za-.001]+[(za+.004,s.xf-3.)]; t=[a for a in t if a[0]<za-.001]+[(za+.004,s.xt+2.6)]; mk=lambda l:(lambda g,a,b:lambda z:g(np.clip(z,a,b)))(PchipInterpolator(*zip(*l)),l[0][0],l[-1][0]); s.ff,s.ft=mk(f),mk(t)
        se=[(z/1000,y/1000) for z,y in m['secao']]; se=[(z,y) for z,y in se if y>.3]+[(za+.003,.30),(za+.0052,.02)]; s.fw=mk(se); s.zb=m['soleira']/1000
        an=np.unwrap(np.arctan2(*np.diff(c,axis=0).T[::-1])); s.giro=(s.a[1:-1],np.cumsum(np.abs(np.diff(an))))
        i=int(np.argmax(c[:,0])); s.sf=s.a[i]; e=c[:i+1]; d_=c[i:]; s.le=(np.maximum.accumulate(e[:,0])+np.arange(len(e))*1e-9,s.a[:i+1]); s.ld=((np.maximum.accumulate(d_[::-1,0])+np.arange(len(d_))*1e-9),s.a[i:][::-1])
    def sh(s,xl,z): k=degrau((xl-(s.xf+s.xt)/2)/2.4+.5); return k*(s.ff(z)-s.xf)+(1-k)*(s.ft(z)-s.xt)
    def base2(s,u): u=np.mod(u,s.P); return np.stack([np.interp(u,s.a,s.c[:,0]),np.interp(u,s.a,s.c[:,1])],-1)
    def vai(s,ch,q):
        q=np.asarray(q,float)
        if ch=='p': b=s.base2(q[:,0]); return np.stack([b[:,0]+s.sh(b[:,0],q[:,1]),b[:,1]*s.fw(q[:,1])/s.w0,q[:,1]],-1)
        lo=np.full(len(q),1.8); hi=np.full(len(q),s.za+.0055)
        for _ in range(26): m=(lo+hi)/2; xl=q[:,0]-s.sh(s.xl(q[:,0],m),m); de=shapely.contains_xy(s.pol,xl,q[:,1]*s.w0/np.maximum(s.fw(m),1e-3)); lo=np.where(de,m,lo); hi=np.where(de,hi,m)
        return np.stack([q[:,0],q[:,1],(lo+hi)/2],-1)
    def xl(s,x,z):
        v=np.array(x,float)
        for _ in range(8): v=x-s.sh(v,z)
        return v
    def n(s,ch,q):
        q=np.asarray(q,float)
        if ch=='c':
            e=.03; g=lambda d:(s.vai(ch,q+d)-s.vai(ch,q-np.array(d))); a=norm(np.cross(g([e,0]),g([0,e]))); return a*np.sign(a[:,2:]+1e-9)
        e=.004; ds=s.vai(ch,q+[.02,0])-s.vai(ch,q-[.02,0]); dz=s.vai(ch,q+[0,e])-s.vai(ch,q-[0,e]); return norm(np.cross(dz,ds))*1.
    def lado(s,x,z,sg):
        """(x,z) numa lateral (sg=1 esquerda) -> (s,z)"""
        x,z=np.asarray(x,float),np.asarray(z,float); xl=s.xl(x,z); a,b=(s.le if sg>0 else s.ld); return np.stack([np.interp(xl,a,b),z],-1)
    def ponta(s,y,z,sg):
        """(y,z) na frente (sg=1) ou atrás -> (s,z); y positivo é a esquerda do carro"""
        y,z=np.broadcast_arrays(np.asarray(y,float),np.asarray(z,float)); yl=np.clip(y*s.w0/s.fw(z),-s.w0*.9995,s.w0*.9995); i=int(np.argmax(s.c[:,0])); 
        if sg>0: k=np.where((s.c[:,0]>s.xf-1.2))[0]; Y=s.c[k,1]; A=s.a[k]; o=np.argsort(Y); return np.stack([np.interp(yl,Y[o],A[o]),z],-1)
        k1=np.where((s.c[:,0]<s.xt+1.2))[0]; A=np.where(s.a[k1]>s.P/2,s.a[k1]-s.P,s.a[k1]); Y=s.c[k1,1]; o=np.argsort(A); return np.stack([np.interp(yl,np.maximum.accumulate(Y[o]),A[o]),z],-1)
def planta_(C,z,rec): u=np.linspace(0,C.P,400)[:-1]; return Polygon(C.vai('p',np.c_[u,0*u+z])[:,:2]).buffer(0).buffer(-rec,join_style=1).simplify(.002)
def dens(p,passo=.05): 
    p=np.asarray(p,float); o=[]
    for a,b in zip(p,np.roll(p,-1,0)): n=max(1,int(np.ceil(np.linalg.norm(b-a)/passo))); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o)
def red(g,r): return g.buffer(-r,join_style=1).buffer(2*r,join_style=1).buffer(-r,join_style=1) if r else g
class Obra:
    def __init__(o,M,C): o.M,o.C=M,C; o.S=o.linhas()
    def linhas(o):
        C=o.C; a,g=C.giro; pa={0:.06,1:.12,2:.22,3:.42,4:.75}[Q.n]; reto={0:.45,1:1.,2:1.6,3:4.,4:9.}[Q.n]; L=[0.]; gi=np.interp(np.linspace(0,C.P,4000),a,g); u=np.linspace(0,C.P,4000); l=0
        for i in range(1,4000):
            if gi[i]-gi[l]>pa or u[i]-u[l]>reto: L.append(u[i]); l=i
        z=[C.zb,.42,.56,.70,.9,1.1,1.3,1.6,1.9,2.2,2.45,2.6,2.7,2.8,2.88,2.95,3.02,3.08,3.14] if Q.n<3 else [C.zb,.6,1.3,2.2,2.6,2.85,3.02]; L=np.array(L); return np.r_[L-C.P,L,L+C.P],np.array(z)
    def corta(o,g,ch):
        """divide o contorno onde ele cruza as linhas da malha, para acompanhar a curva da chapa"""
        S,Z=o.S if ch=='p' else o.T; an=[]
        for r in [g.exterior,*g.interiors]:
            p=np.array(r.coords)[:-1]; q=[]
            for a,b in zip(p,np.roll(p,-1,0)):
                t=[0.]
                for k,L in ((0,S),(1,Z)):
                    if abs(b[k]-a[k])>1e-6: w=(L-a[k])/(b[k]-a[k]); t+=[x for x in w if .02<x<.98]
                t=np.unique(np.round(t,4)); q+=[a+(b-a)*x for x in t]
            q=np.array(q); k=np.linalg.norm(q-np.roll(q,1,0),axis=1)>1e-4; an.append(q[k])
        return an
    def chapa(o,ch,pol,mat,vao=.002,dobra=.0025,aba=.02,fundo=0.,mat_aba=None,avesso=False,uv=None,canto=0.):
        M,C=o.M,o.C
        if Q.n: dobra=0; pol=unary_union([a for a in partes(pol) if a.area>({1:.0005,2:.004,3:.03,4:.09}[Q.n] if mat not in ('lanterna','ambar','lente_re','tela') else {1:0,2:.001,3:.004,4:.008}[Q.n])]) if partes(pol) else pol; pol=pol.simplify({1:.003,2:.006,3:.02,4:.05}[Q.n])
        for g in partes(red(pol,canto).buffer(-(vao+dobra),join_style=2)):
            if g.area<1e-5: continue
            g=shapely.geometry.polygon.orient(g,1.); an=[a for a in o.corta(g,ch) if len(a)>2]; k=0; seg=[]
            for a in an: seg.append(np.stack([np.arange(len(a)),(np.arange(len(a))+1)%len(a)],-1)+k); k+=len(a)
            S,Z=o.S if ch=='p' else o.T; x0,y0,x1,y1=g.bounds; S=S[(S>x0)&(S<x1)]; Z=Z[(Z>y0)&(Z<y1)]; al=np.vstack(an)
            if len(S) and len(Z): G=np.stack(np.meshgrid(S,Z,indexing='ij'),-1).reshape(-1,2); G=G[shapely.contains_xy(g.buffer(-.012),G[:,0],G[:,1])]; al=np.vstack([al,G])
            D=dict(vertices=al,segments=np.vstack(seg)); ho=[list(Polygon(a).representative_point().coords[0]) for a in an[1:]]
            if ho: D['holes']=np.array(ho)
            T=tr.triangulate(D,'pQ'); q=T['vertices']; V=C.vai(ch,q); N=C.n(ch,q); W=V-N*fundo; sg=-1. if avesso else 1.; poe_ori(M,W,N*sg,T['triangles'],mat,q if uv is None else uv(q))
            if Q.n>2 or (Q.n and aba<.03) or not aba: continue
            for a in an:
                d=norm(np.roll(a,-1,0)-np.roll(a,1,0)); d2=np.c_[d[:,1],-d[:,0]]; p=C.vai(ch,a); n=C.n(ch,a); e=norm(C.vai(ch,a+d2*.003)-p); r=max(dobra,1e-5); X=[]; Y=[]
                for t in ((0,.8,1.571) if dobra else (1.571,)): X.append(p+e*r*np.sin(t)-n*(r*(1-np.cos(t))+fundo)*1.); Y.append(norm(n*np.cos(t)+e*np.sin(t)))
                if len(X)>1: poe_ori(M,np.vstack(X),np.vstack(Y),grade(3,len(a)),mat)
                poe_ori(M,np.vstack([X[-1],X[-1]-n*aba]),np.vstack([e,e]),grade(2,len(a)),mat_aba or mat)
def constroi(id_):
    TUBOS.clear() if not Q.n else None; ALCAS.clear() if not Q.n else None
    m=json.load(open(os.path.join(AQUI,'seis.json')))['modelos'][id_]; bus=id_=='lotado'; C=Caixa(m); M=Malha_(); o=Obra(M,C); d=C.D; R=m['raio_roda']/1000; me=m['medidas_mm']; E=lambda p:[(x/1000+d,z/1000) for x,z in p]; K=lambda p:[(y/1000,z/1000) for y,z in p]
    zc=3.12 if bus else 2.74; xx=np.r_[C.xt:C.xf:(.6 if Q.n<3 else 2.)]; o.T=(np.unique(np.r_[xx,C.xf-.9,C.xf-.7,C.xf-.5,C.xf-.4,C.xt+.25,C.xt+.4,C.xt+.6]),np.array([-1.05,-.95,-.8,-.6,-.35,0,.35,.6,.8,.95,1.05]) if Q.n<3 else np.array([-.95,0,.95]))
    Ld=lambda p,sg:Polygon(C.lado(*dens(E(p),.06).T,sg)).buffer(0); Le=lambda p,sg:Polygon(C.lado(*dens(p,.06).T,sg)).buffer(0)
    def Pt(p,sg,esp=True,mm=True):
        p=K(p) if mm else p; q=(p+[(-y,z) for y,z in p[::-1]]) if esp else p; q=dens(q,.05); return Polygon(C.ponta(q[:,0],q[:,1],sg)).buffer(0)
    def dois(p,sg,mm=True): p=K(p) if mm else p; return [Pt(p,sg,False,False),Pt([(-y,z) for y,z in p],sg,False,False)]
    zb,zv0,zv1=C.zb,m['vidros']['faixa'][0][1]/1000,m['vidros']['faixa'][1][1]/1000; xi=m['vidros']['faixa'][-1][0]/1000+d
    # ------------------------------------------------ recortes
    arcos=[(x/1000+d,r/1000) for x,r in m['arcos']]; port={}; 
    for k,p in m['cortes'].items():
        if k.startswith('porta_'): port['d'+k[6]]=(Ld(p,-1),-1,E(p))
    for k,p in m['so_esquerda'].items():
        if k.startswith('porta_') and k[6].isdigit(): port['e'+k[6]]=(Ld(p,1),1,E(p))
    pm=m['so_esquerda'].get('porta_motorista'); jm=m['so_esquerda'].get('janela_motorista'); pmot=Ld(pm,1) if pm else Polygon()
    roda_=[Le([(x+r*np.cos(t),max(R+r*np.sin(t),zb-.1)) for t in np.radians(np.linspace(-35,215,40 if Q.n<3 else 14))],s) for x,r in arcos for s in (1,-1)]; furos=unary_union(roda_+[p[0] for p in port.values()]+[pmot])
    xA=C.xf-(.36 if bus else .295); lim=lambda x,sg:float(C.lado(x,1.2,sg)[0]); sE,sD=lim(xA,1),lim(xA,-1); tE,tD=lim(C.xt+.30,1),lim(C.xt+.30,-1); faixa=lambda a,b,z0,z1:box(a,z0,b,z1)
    # curva da frente acompanha o para-brisa: a emenda lateral segue x constante
    fr=Polygon(np.vstack([C.lado(xA+0*np.linspace(zb,zc,30)+(np.minimum(0,C.ff(np.linspace(zb,zc,30))-C.xf))*.92,np.linspace(zb,zc,30),1),C.lado(xA+0*np.linspace(zc,zb,30)+(np.minimum(0,C.ff(np.linspace(zc,zb,30))-C.xf))*.92,np.linspace(zc,zb,30),-1)])).buffer(0); tz=faixa(tD-C.P,tE,zb,zc); esq=faixa(tE,C.sf,zb,zc).difference(fr); dir_=faixa(C.sf,tD,zb,zc).difference(fr)
    # ------------------------------------------------ laterais
    zs=zv1+.04; divs=[]; passo=1.45 if bus else 1.20
    for lado_,g,sg in (('e',esq,1),('d',dir_,-1)):
        g=g.difference(furos); band=g.intersection(box(-9e3,zv0-.03,9e3,zs)); M.peca='lateral_'+lado_; por_=[p for k,p in port.items() if p[1]==sg]
        baixo=g.intersection(box(-9e3,zb,9e3,zv0-.03)); saia=.62 if bus else .58; o.chapa('p',baixo.intersection(box(-9e3,saia,9e3,9)),'pintura',aba=.035); 
        # portinholas da saia: divisão a cada 1,45 m
        sa=baixo.intersection(box(-9e3,0,9e3,saia)); xs=[x for x in np.arange(C.xt+.6,C.xf,passo) if not any(min(a for a,_ in p[2])-.12<x<max(a for a,_ in p[2])+.12 for p in port.values() if p[1]==sg)]
        cort=unary_union([Le([(x-.0002,zb-.05),(x+.0002,zb-.05),(x+.0002,saia+.01),(x-.0002,saia+.01)],sg) for x in xs]) if Q.n<2 else Polygon(); o.chapa('p',sa.difference(cort),'pintura',aba=.03)
        o.chapa('p',g.intersection(box(-9e3,zs,9e3,zc)),'pintura',aba=.02)
        # faixa de vidro: preto contínuo, vidros por cima
        x0=xi; x1=m['vidros']['faixa'][0][0]/1000+d; todos=band; vd=[]; jx=list(np.arange(x0,x1+passo*.4,passo)); jx[-1]=x1
        for a,b in zip(jx,jx[1:]):
            v=Le([(a+.004,zv0),(b-.004,zv0),(b-.004,zv1),(a+.004,zv1)],sg); v=v.intersection(band.buffer(-.045,join_style=2)); vd+=[(w,(a+b)/2) for w in partes(red(v,.035)) if w.area>.10]
        U=unary_union([w for w,_ in vd]) if vd else Polygon(); o.chapa('p',todos.difference(U),'preto_liso',vao=.001,dobra=.001,aba=.012,fundo=.003)
        for i,(w,x) in enumerate(vd): M.peca='vidro_'+lado_; o.chapa('p',w,'vidro',vao=.0015,dobra=.0008,aba=.004,fundo=.004); 
        if Q.n<2:
            for w,x in vd:                                  # basculante em cima, com trinco
                a,b0,c_,b1=w.bounds
                if c_-a>.7: zt_=b1-.36; o.chapa('p',box(a,zt_-.010,c_,zt_+.010).intersection(w),'preto_liso',vao=.0,dobra=.001,aba=.004,fundo=-.001); q=C.vai('p',[[(a+c_)/2,zt_+.03]])[0]; n=C.n('p',[[(a+c_)/2,zt_+.03]])[0]; relevo(M,box(-.03,-.008,.03,.008).buffer(.003),lambda a_,b_:0*a_+.012,q-n*.03,base(-n),'preto_liso',passo=.05,lado=.01,bisel=.002)
        # por dentro: forro da lateral, coluna entre janelas, luz de seta e refletores
        M.peca='interior'
        if Q.n<3:
            o.chapa('p',g.intersection(box(-9e3,m['interior']['piso'][0][1]/1000-.055,9e3,zv0-.01)).buffer(-.01),'painel_claro',fundo=.055,aba=0,avesso=True); o.chapa('p',g.intersection(box(-9e3,zv1-.01,9e3,zc+.0)).buffer(-.005),'forro',fundo=.06,aba=0,avesso=True)
            if Q.n<2:
                for a in jx[1:-1]: o.chapa('p',Le([(a-.04,zv0-.02),(a+.04,zv0-.02),(a+.04,zv1+.02),(a-.04,zv1+.02)],sg).intersection(band.buffer(-.02)),'forro',fundo=.050,aba=.035,avesso=True,dobra=.004)
        M.peca='lateral_'+lado_
        if Q.n<2:
            for x in np.arange(C.xt+1.2,C.xf-1.2,2.2):
                w=Le([(x-.05,saia+.05),(x+.05,saia+.05),(x+.05,saia+.075),(x-.05,saia+.075)],sg)
                if g.contains(w): o.chapa('p',w,'ambar',vao=0,dobra=.001,aba=.006,fundo=-.004)
    # ------------------------------------------------ portas
    fic_portas=[]
    FORA_=dict(d1=.18,d2=.085)            # micro: as folhas saem e correm por fora da chapa, porque os degraus ficam atrás delas
    zp_=m['interior']['piso'][0][1]/1000+.014
    for nome,(g,sg,pts) in port.items():
        px=[x for x,_ in pts]; z0,z1=min(z for _,z in pts)+.01,max(z for _,z in pts); xa,xb=max(px),min(px); unica=(not bus and nome=='d1'); folhas=[(xa,xb,'a')] if unica else [(xa,(xa+xb)/2,'a'),((xa+xb)/2,xb,'b')]
        for a,b,f in folhas:
            M.peca=f'porta_{nome}_{f}'; w=g.intersection(Le([(b,zb),(a+.4 if f=='a' else a,zb),(a+.4 if f=='a' else a,z1+.1),(b,z1+.1)],sg)); w=w.intersection(box(-9e3,zp_,9e3,9)) if bus else w; w=max(partes(w),key=lambda t:t.area); zm=max(zv0-.55,z0+.32) if bus else z0+.34; vi=red(w.buffer(-.060,join_style=2).intersection(box(-9e3,zm,9e3,9)),.03); pai=red(w.buffer(-.060,join_style=2).intersection(box(-9e3,0,9e3,zm-.06)),.03)
            o.chapa('p',w.difference(vi),'preto_liso',vao=.005,dobra=.003,aba=.034); o.chapa('p',vi,'vidro',vao=.001,dobra=.0008,aba=.004,fundo=.006)
            if Q.n<3: o.chapa('p',w.difference(vi),'plastico',vao=.006,dobra=0,aba=0,fundo=.036,avesso=True)
            if Q.n<2:                                    # borracha de encontro e pega-mão por dentro
                b0=w.bounds; xm_=(xa+xb)/2; o.chapa('p',Le([(xm_-.013,z0+.01),(xm_+.013,z0+.01),(xm_+.013,z1-.02),(xm_-.013,z1-.02)],sg),'borracha',vao=0,dobra=.002,aba=.012,fundo=-.003) if not unica and f=='a' else None
                q=C.lado(0*np.arange(4.)+(xb+.24 if unica else (a+b)/2),np.array([zm+.10,zm+.12,zm+.62,zm+.64]),sg); P=C.vai('p',q); n=C.n('p',q); P=P-n*np.array([.034,.085 if bus else .054,.085 if bus else .054,.034])[:,None]; tubo(M,P,.012,'aco',n=10,raio=.03)
        # vão da porta: marco preto, soleira de alumínio, régua de luz
        M.peca='portal'; so_=g.intersection(box(-9e3,0,9e3,zp_-.003)) if bus else Polygon(); o.chapa('p',so_,'preto_liso',vao=.002,aba=.05) if not so_.is_empty else None; mk_=g.buffer(.03,join_style=2).difference(g.buffer(-.002)); 
        if Q.n<3:
            for q_ in partes(g): r_=np.array(q_.exterior.coords)[:-1]; r_=o.corta(Polygon(r_),'p')[0]; p=C.vai('p',r_); n=C.n('p',r_); dd=norm(np.roll(r_,-1,0)-np.roll(r_,1,0)); s_=1 if Polygon(r_).exterior.is_ccw else -1; e=-norm(C.vai('p',r_+np.c_[dd[:,1],-dd[:,0]]*s_*.004)-p); poe_ori(M,np.vstack([p-n*.012,p-n*.05]),np.vstack([e,e]),grade(2,len(r_)),'preto')
            xs=np.array([xb,xa]); P=C.vai('p',C.lado(np.linspace(xb+.01,xa-.01,8),0*np.arange(8)+z0-.004,sg)); I=P-[0,sg*.14,0]; X=np.vstack([P,I]); poe_ori(M,X,np.tile([0,0,1.],(16,1)),grade(2,8,False),'aco')
        yj=float(C.vai('p',C.lado([(xa+xb)/2],[1.2],sg))[0,1])
        yp=[sg*(abs(float(C.vai('p',C.lado([x_],[z0+.02],sg))[0,1]))-.014) for x_ in (xa,xb)]
        fic_portas.append(dict(nome=nome,lado='esquerda' if sg>0 else 'direita',largura=round(xa-xb,3),altura=round(z1-z0,3),x=[xb,xa],y=yj,z=z0,folhas=[dict(no=f'porta_{nome}_a',corre=[-(xa-xb)-.01,sg*FORA_[nome],0])] if unica else [dict(no=f'porta_{nome}_{f_}',corre=[k_*((xa-xb)/2+.01),sg*FORA_[nome],0]) for f_,k_ in (('a',1),('b',-1))] if not bus else [dict(no=f'porta_{nome}_a',pivo=[xa+.012,yp[0],z0],graus=90*sg),dict(no=f'porta_{nome}_b',pivo=[xb-.012,yp[1],z0],graus=-90*sg)]))
    if pm:
        M.peca='porta_motorista'; w=pmot; ja=red(w.buffer(-.055,join_style=2).intersection(box(-9e3,zv0,9e3,9)),.03); o.chapa('p',w.difference(ja),'pintura',vao=.003,aba=.03); o.chapa('p',ja.buffer(.03).difference(ja),'borracha',vao=0,dobra=.001,aba=.006,fundo=-.001); o.chapa('p',ja,'vidro',vao=.001,dobra=.0008,aba=.004,fundo=.004)
        if Q.n<3: o.chapa('p',w.difference(ja),'painel',vao=.004,dobra=0,aba=0,fundo=.05,avesso=True)
        if Q.n<2: q=C.vai('p',C.lado([.46+d],[zv0-.10],1))[0]; n=C.n('p',C.lado([.46+d],[zv0-.10],1))[0]; M.peca='macaneta_f_e'; ux_=norm(np.cross([0,0,1.],n)); tubo(M,[q-ux_*.072-n*.004,q-ux_*.072+n*.036,q+ux_*.072+n*.036,q+ux_*.072-n*.004],.0075,'preto_liso',raio=.014); M.peca='porta_motorista'; q=C.vai('p',C.lado([.95+d],[.52],1))[0]; tubo(M,[q+[.16,.0,0],q+[.14,.05,0],q+[-.14,.05,0],q+[-.16,0,0]],.013,'preto_liso',raio=.03)
    # ------------------------------------------------ frente
    F_=m['frente']; clip=box(-9e3,zb,9e3,zc-.03); pch=Pt(F_['parachoque']['p'],1); zp=max(z for _,z in K(F_['parachoque']['p']))-.01; inf=fr.intersection(box(-9e3,zb,9e3,zp)); fa=[g for g in dois(F_['farol']['p'],1)]; FA=unary_union(fa)
    pb=red(Pt(F_['parabrisa']['p'],1),.05); le=[(y,z) for y,z in K(F_['letreiro']['p'])]; zl0,zl1=min(z for _,z in le),max(z for _,z in le); kz=lambda z:zl0-.01+(z-zl0)*min(1,(zc-.075-zl0)/(zl1-zl0)); let=red(Pt([(y,kz(z)) for y,z in le],1,True,False),.03)
    mo=Pt(F_['moldura']['p'],1).intersection(clip) if 'moldura' in F_ else pb.union(let).buffer(.05,join_style=1).intersection(clip); mo=red(mo,.06); mo=mo.union(fr.intersection(box(-9e3,1.30,9e3,9))).buffer(.02).buffer(-.02).intersection(fr) if bus else mo
    ma=mo.difference(pb.union(let)); M.peca='frente'; o.chapa('p',fr.intersection(box(-9e3,zp,9e3,zc)).difference(mo.union(FA)),'pintura',aba=.03); o.chapa('p',ma.difference(FA),'preto_liso',vao=.001,dobra=.0015,aba=.02,fundo=.001)
    M.peca='parachoque_f'; pl_=.50; gr=Pt([(0,.36),(.62,.36),(.70,.44),(0,.44)],1,True,False) if bus else Pt([(0,.34),(.52,.34),(.58,.41),(0,.41)],1,True,False); nb=dois([(.80,.40),(.98,.42),(.98,.50),(.80,.48)] if bus else [(.70,.38),(.86,.40),(.86,.47),(.70,.455)],1,False); NB=unary_union(nb); o.chapa('p',inf.difference(FA).difference(red(gr,.012)).difference(NB),'pintura',aba=.03); o.chapa('p',red(gr,.012).buffer(.01),'preto',vao=0,dobra=0,aba=0,fundo=.035)
    if Q.n<3: o.chapa('p',NB,'lente',vao=.002,dobra=.001,aba=.03,mat_aba='preto'); o.chapa('p',NB.buffer(.006),'refletor',vao=0,dobra=0,aba=0,fundo=.03)
    if 'grade' in F_: GR=unary_union([red(g,.02) for g in dois(F_['grade']['p'],1)]); M.peca='grade'; o.chapa('p',GR,'preto_liso',vao=0,dobra=.002,aba=.006,fundo=-.004)
    if 'grade' in F_ and Q.n<2:
        for g in partes(GR):
            a,b,c_,e_=g.bounds
            for z in np.linspace(b+.014,e_-.014,4): P=C.vai('p',np.c_[np.linspace(a+.03,c_-.03,8),0*np.arange(8)+z]); N=C.n('p',np.c_[np.linspace(a+.03,c_-.03,8),0*np.arange(8)+z]); varre(M,P+N*.006,oval(.004,.005,8),'aro_escuro',cima=N,tampas=False)
    # etiqueta de preço: pentágono em pé com furo
    M.peca='emblema_f'; et=[(y,z) for y,z in K(F_['etiqueta']['p'])]; ET=red(Pt(et,1,True,False),.012); ze=max(z for _,z in et); fu=Polygon(C.ponta(.018*np.cos(np.linspace(0,6.28,18)[:-1]),ze-.075+.018*np.sin(np.linspace(0,6.28,18)[:-1]),1)); o.chapa('p',ET.buffer(.012).difference(ET),'cromado',vao=0,dobra=.002,aba=.010,fundo=-.008); o.chapa('p',ET.difference(fu),'preto_liso',vao=0,dobra=.001,aba=.010,fundo=-.005)
    if Q.n<2: o.chapa('p',fu.buffer(.006).difference(fu),'cromado',vao=0,dobra=.001,aba=.006,fundo=-.007)
    M.peca='parabrisa'; meio=box(C.sf-.004,0,C.sf+.004,9); o.chapa('p',pb.difference(meio) if bus else pb,'vidro',vao=.002,dobra=.001,aba=.006,fundo=.002); o.chapa('p',pb.difference(pb.buffer(-.045)).union(meio.buffer(.008).intersection(pb) if bus else Polygon()),'serigrafia',vao=.002,dobra=0,aba=0,fundo=.006)
    norma=lambda g:(lambda b:lambda q:np.c_[1-(q[:,0]-b[0])/(b[2]-b[0]),(q[:,1]-b[1])/(b[3]-b[1])])(g.bounds)
    M.peca='letreiro_f'; o.chapa('p',let,'tela',vao=.002,dobra=.001,aba=.02,fundo=.010,uv=norma(let)); 
    M.peca='farol'
    o.chapa('p',FA,'lente',vao=.002,dobra=.0015,aba=.09,mat_aba='farol_fundo',fundo=0); o.chapa('p',FA.buffer(.004),'farol_fundo',vao=0,dobra=0,aba=0,fundo=.09)
    for i,g in enumerate(fa):
        a,b,c_,e_=g.bounds; sg=1 if i==0 else -1; k=[(.80,.755,.046),(.955,.850,.050)] if bus else [(.735,.835,.050),(.900,.880,.048)]
        for y,z,r_ in k: q=C.ponta(sg*y,z,1)[None]; p=C.vai('p',q)[0]; n=C.n('p',q)[0]; ax=norm(np.array([1.,n[1]*.25,0])); p=p-n*.030; revolve(M,[[(r,9*r*r-9*r_*r_) for r in np.linspace(r_,.006,10)]],p,ax,'refletor',n=30); revolve(M,[[(r_+.005,-.006),(r_+.005,.002),(r_,.001),(r_,-.004)]],p,ax,'cromado',n=30); revolve(M,[[(r_*.7*np.cos(t),-.014+.016*np.sin(t)) for t in np.linspace(0,1.57,7)]],p,ax,'lente_grossa',n=24)
        y,z=(1.10,.945) if bus else (1.0,.950); q=C.ponta(sg*y,z,1)[None]; p=C.vai('p',q)[0]; n=C.n('p',q)[0]; revolve(M,[[(r,14*r*r-14*.030**2) for r in np.linspace(.030,.005,8)]],p-n*.028,n,'refletor',n=24); revolve(M,[[(.010*np.cos(t),-.012+.012*np.sin(t)) for t in np.linspace(0,1.57,6)]],p-n*.028,n,'ambar',n=14)
    M.peca='placa_f'; q=C.ponta(0,pl_+.05 if bus else .505,1)[None]; p=C.vai('p',q)[0]; relevo(M,box(-.2,-.065,.2,.065).buffer(-.012).buffer(.012),lambda a,b:0*a+.0015,p+[.014,0,0],base((1,0,.02)),'placa',passo=.1,lado=.014,bisel=.0008)
    # limpadores
    M.peca='limpador'
    for y0,y1 in (((.10,.98),(-.92,-.06)) if bus else ((.08,.82),(-.78,-.06))):
        zz=np.linspace(0,1,16); zp0=min(z for _,z in K(F_['parabrisa']['p']))+.05; q=C.ponta(y0+(y1-y0)*zz,zp0+.10*zz,1); P=C.vai('p',q); N=C.n('p',q); varre(M,P+N*.016,oval(.007,.004,8),'preto_liso',cima=N); varre(M,P+N*.006,oval(.002,.008,6),'borracha',cima=N); q=C.ponta(y0,zp0-.08,1)[None]; revolve(M,[[(.022,-.01),(.022,.012),(.015,.020),(.001,.021)]],C.vai('p',q)[0],C.n('p',q)[0],'preto_liso',n=16); varre(M,np.array([C.vai('p',q)[0]+C.n('p',q)[0]*.022,P[4]+N[4]*.030,P[8]+N[8]*.022]),oval(.010,.005,8),'preto_liso',cima=N[0])
    # espelhos: braço preto que sai do alto e avança
    for sg in (1,-1):
        M.peca='retrovisor_'+('e' if sg>0 else 'd'); zt_=2.92 if bus else 2.42; yb=1.02 if bus else .90; q=C.ponta(sg*yb,zt_,1)[None]; b=C.vai('p',q)[0]; av=.34 if bus else .26; w=(1.265 if bus else 1.15); cab=np.array([b[0]+av,sg*(w+.10),zt_-.16]); tubo(M,[b-[.03,0,0],b+[.14,sg*.06,.05],cab+[-.02,-sg*.02,.16],cab+[0,0,-.05]],.021,'preto_liso',n=14,raio=.12); h=.235 if bus else .20; c0=cab-[.0,0,h]
        f=lambda q_:caixa(q_-c0,(0,0,0),(.055,.112,h),.045); esculpe(M,lambda q_:np.maximum(f(q_),-(q_[:,0]-c0[0])-.038),c0-[.08,.14,h+.03],c0+[.08,.14,h+.03],.016,'preto_liso'); 
        for z,hh in ((.07,.130),(-.14 if bus else -.12,.060)): relevo(M,box(-.090,-hh,.090,hh).buffer(-.02).buffer(.02),lambda a,b:0*a,c0+[-.0385,0,z],base((-1,0,0)),'espelho',passo=.1,lado=.002,bisel=.0006)
    # ------------------------------------------------ traseira
    T_=m['traseira']; vt=red(Pt(T_['vidro']['p'],-1),.05); tl=red(Pt(T_['letreiro']['p'],-1),.02); tm=Pt(T_['tampa_motor' if bus else 'tampa']['p'],-1); lt=[g for p in T_['lanterna']['p'] for g in dois(p,-1)]; LT=unary_union([red(g,.018) for g in lt]); zpt=max(z for _,z in K(T_['parachoque']['p'])); M.peca='traseira'
    o.chapa('p',tz.intersection(box(-9e3,zpt,9e3,9)).difference(unary_union([vt,tl,tm,LT.buffer(.022,join_style=1)])),'pintura',aba=.03); M.peca='parachoque_t'; o.chapa('p',tz.intersection(box(-9e3,0,9e3,zpt)),'plastico',aba=.03); M.peca='vidro_t'; o.chapa('p',vt,'vidro',vao=.002,dobra=.001,aba=.006,fundo=.002); o.chapa('p',vt.difference(vt.buffer(-.05)),'serigrafia',vao=.002,dobra=0,aba=0,fundo=.006); M.peca='letreiro_t'; o.chapa('p',tl,'tela',vao=.002,dobra=.001,aba=.02,fundo=.008,uv=norma(tl))
    M.peca='tampa_motor'; ve=unary_union([red(Pt(p,-1),.012) for p in T_['veneziana']['p']]) if 'veneziana' in T_ else Polygon()
    vn=unary_union([red(g,.012) for p in T_['veneziana']['p'] for g in dois(p,-1)]) if 'veneziana' in T_ else Polygon(); o.chapa('p',tm.difference(vn),'pintura',vao=.003,aba=.025); 
    if bus: o.chapa('p',vn,'preto',vao=0,dobra=0,aba=0,fundo=.022)
    for g in partes(vn) if Q.n<2 else []:
        a,b,c_,e_=g.bounds; q=np.c_[np.linspace(a+.004,c_-.004,8),0*np.arange(8)+(b+e_)/2]; P=C.vai('p',q); N=C.n('p',q); varre(M,P-N*.010,np.array([(-.018,.010),(.016,-.012),(.018,-.009),(-.016,.013)]),'plastico',cima=N,tampas=False)
    if Q.n>2: M.peca='miolo_longe'; pl0=C.pol.buffer(-.10,join_style=1).simplify(.05).intersection(box(-99,-9,C.xf-(.45 if bus else .75),9)); relevo(M,pl0,lambda a,b:0*a,(0,0,zv0+.16),np.eye(3),'painel',passo=9.,lado=max(.12,zv0+.16-2*R-.05))          # de longe: o miolo escuro no lugar do interior
    M.peca='lanterna'; mol=LT.buffer(.022,join_style=1); o.chapa('p',mol.difference(LT),'preto_liso',vao=.001,dobra=.002,aba=.03,fundo=-.004)
    for i,g in enumerate(lt):
        k=i//2; mt='lanterna' if k!=1 or not bus else 'ambar'; mt='lente_re' if (k==2 and bus) else mt; g=red(g,.018); o.chapa('p',g,mt,vao=.001,dobra=.002,aba=.03,mat_aba='refletor',fundo=-.001); a,b,c_,e_=g.bounds; q=np.array([[(a+c_)/2,(b+e_)/2]]); p=C.vai('p',q)[0]; n=C.n('p',q)[0]; o.chapa('p',g.buffer(.004),'refletor',vao=0,dobra=0,aba=0,fundo=.034)
        if Q.n<2: revolve(M,[[(r,7*r*r-7*.055**2) for r in np.linspace(.055,.008,8)]],p-n*.010,n,'refletor',n=24); revolve(M,[[(.012*np.cos(t),-.016+.012*np.sin(t)) for t in np.linspace(0,1.57,6)]],p-n*.008,n,'bulbo',n=14)
    M.peca='placa_t'; zpl=np.mean([z for _,z in K(T_['placa']['p'])]); q=C.ponta(0,zpl,-1)[None]; p=C.vai('p',q)[0]; relevo(M,box(-.2,-.065,.2,.065).buffer(-.012).buffer(.012),lambda a,b:0*a+.0015,p-[.010,0,0],base((-1,0,.02)),'placa',passo=.1,lado=.012,bisel=.0008)
    M.peca='parachoque_t'; [o.chapa('p',Pt([(y0,.50),(y0+.16,.50),(y0+.16,.53),(y0,.53)],-1,False,False),'lanterna',vao=0,dobra=.001,aba=.006,fundo=-.004) for y0 in (.80 if bus else .72,-.96 if bus else -.88)]
    # ------------------------------------------------ teto, calha, ar, escotilhas
    M.peca='teto'; u=np.linspace(0,C.P,900 if Q.n<3 else 90)[:-1]; b=C.vai('p',np.c_[u,0*u+zc]); TT=Polygon(b[:,:2]).buffer(0).simplify(.0008 if Q.n<3 else .01); o.chapa('c',TT.buffer(.0005),'pintura',vao=.001,dobra=0,aba=0); k_=2 if Q.n<2 else 12 if Q.n<3 else 6; gu=np.c_[u[::k_],0*u[::k_]+zc]; g_=C.vai('p',gu); gn=C.n('p',gu); gn[:,2]=0; g_=g_+norm(gn)*.004; g_=np.vstack([g_,g_[:1]]); varre(M,np.vstack([g_,g_[1:2]]),oval(.009,.012,10,3),'plastico',cima=(0,0,1),tampas=False)
    if Q.n<3: M.peca='interior'; o.chapa('c',TT.buffer(-.02),'forro',fundo=.075,vao=0,dobra=0,aba=0,avesso=True)
    ar=E(m['pecas_lado']['ar']['p']); M.peca='ar'; Pa=Perfil(ar+[(ar[-1][0],C.za-.06),(ar[0][0],C.za-.06)],.012,.01); wa=.83 if bus else .72; esculpe(M,lambda q_:rmax(Pa(q_[:,0],q_[:,2]),np.abs(q_[:,1])-wa-.10*(C.za+.12-q_[:,2]),.06),(ar[-1][0]-.05,-1.05,C.za-.07),(ar[0][0]+.05,1.05,ar[2][1]+.05),{0:.05,1:.05,2:.07,3:.13,4:.22}[Q.n],'pintura'); xm=(ar[0][0]+ar[-1][0])/2; ha=ar[2][1]
    for x in ((-.85,0,.85) if bus else (-.45,.45)): revolve(M,[[(.24,-.004),(.24,.010),(.225,.014),(.215,.010),(.215,-.02)]],(xm+x,0,ha-.002),(0,0,1),'plastico',n=36); revolve(M,[[(.215,.002),(.001,.002)]],(xm+x,0,ha-.004),(0,0,1),'preto',n=30); [relevo(M,box(-.21,-.006,.21,.006),lambda a,b:0*a+.006,(xm+x,yy,ha),np.eye(3),'plastico',passo=.2,lado=.006,bisel=.001) for yy in np.linspace(-.15,.15,5)] if Q.n<2 else None
    for s in (1,-1):
        for k in range(5): relevo(M,box(-1.15 if bus else -.70,-.012,1.15 if bus else .70,.012).buffer(.004),lambda a,b:0*a+.003,(xm,s*(wa+.018+.004*k),C.za+.155-.026*k),base((0,s,.1)),'preto',passo=.4,lado=.03,bisel=.001) if Q.n<2 else None
    for x in ((C.xf-2.1,C.xt+2.2) if bus else (C.xf-1.9,C.xt+1.2)): M.peca='teto'; z=float(C.vai('c',[[x,0]])[0,2]); relevo(M,box(-.33,-.33,.33,.33).buffer(-.06).buffer(.06),lambda a,b:.045-.02*((a/.33)**4+(b/.33)**4),(x,0,z),np.eye(3),'pintura',passo=.08,lado=.06,bisel=.008)
    M.peca='teto'
    for x in (C.xt+.9,(C.xf+C.xt)/2+1.2,C.xf-1.2):
        for s in (1,-1): y=(1.0 if bus else .86)*s; p=C.vai('c',[[x,y]])[0]; n=C.n('c',[[x,y]])[0]; relevo(M,box(-.045,-.014,.045,.014).buffer(.006),lambda a,b:.016+0*a,p,np.stack([[1.,0,0],np.cross(n,[1.,0,0]),n]),'ambar',passo=.05,lado=.018,bisel=.003) if Q.n<3 else None
    # ------------------------------------------------ rodas e caixas
    aro=m['aro']*.0127; Wp=.275 if bus else .215; vao2=.040 if bus else .020
    for k,(x,ra) in enumerate(arcos):
        for s in (1,-1):
            lb='roda_'+('f' if k==0 else 't')+('_e' if s>0 else '_d'); 
            if k==0: roda(M,lb,x,s*me['bitola_diant']/2000,s,R,aro,Wp,False)
            else: yb=me['bitola_tras']/2000; dd=(Wp+vao2)/2; roda(M,lb,x,s*(yb+dd),s,R,aro,Wp,True); roda(M,lb,x,s*(yb-dd),s,R,aro,Wp,True,True)
            M.peca='chassi'; a=np.radians(np.linspace(-28,208,28 if Q.n<3 else 9)); yi=.60 if k==0 else (.50 if bus else .46); q=np.stack([x+(ra-.004)*np.cos(a),np.maximum(R+(ra-.004)*np.sin(a),zb-.05)],-1); yo=C.vai('p',C.lado(q[:,0],np.maximum(q[:,1],zb),s))[:,1]-s*.02; V=np.vstack([np.c_[q[:,0],yo,q[:,1]],np.c_[q[:,0],0*yo+s*yi,q[:,1]]]); N=np.tile(np.c_[-np.cos(a),0*a,-np.sin(a)],(2,1)); poe_ori(M,V,N,grade(2,len(a),False),'preto'); c0=np.vstack([[[x,s*yi,R]],V[len(a):]]); poe_ori(M,c0,np.tile([0,s*1.,0],(len(c0),1)),np.stack([np.zeros(len(a)-1,int),np.arange(1,len(a)),np.arange(2,len(a)+1)],-1),'preto')
            if Q.n<3:                                       # moldura preta da caixa e para-barro
                M.peca='lateral_'+('e' if s>0 else 'd'); an=np.radians(np.linspace(-20,200,60)); f_=lambda r_:C.lado(x+r_*np.cos(an),np.maximum(R+r_*np.sin(an),zb+.004),s); g=Polygon(np.vstack([f_(ra+.028),f_(ra-.002)[::-1]])).buffer(0); o.chapa('p',g.difference(unary_union([p[0] for p in port.values()]+[pmot]).buffer(.004)),'plastico',vao=0,dobra=.003,aba=.03,fundo=-.010); M.peca='chassi'; yb=(me['bitola_diant'] if k==0 else me['bitola_tras'])/2000; wd=Wp*(.6 if k==0 else 1.15); yb=min(yb,float(C.fw(C.zb))-.030-wd); relevo(M,box(-wd,-.22,wd,.22).buffer(.006),lambda a,b:0*a+.004,(x-ra+.02,s*yb,.36),base((-1,0,.05)),'borracha',passo=.2,lado=.008)
    M.peca='chassi'; fl=planta_(C,C.zb+.01,.03).simplify(.01); cx=unary_union([box(x-ra,s*.60 if s>0 else -1.4,x+ra,1.4 if s>0 else -.60) for x,ra in arcos for s in (1,-1)]); relevo(M,fl.difference(cx),lambda a,b:0*a,(0,0,zb+.03),np.array([[1.,0,0],[0,-1.,0],[0,0,-1.]]),'preto',passo=2.,lado=.02); 
    if Q.n<2: [tubo(M,[(x,-.9,R-.02),(x,.9,R-.02)],.055,'preto',n=12) for x,_ in arcos]; [esculpe(M,lambda q_:caixa(q_-np.array([arcos[1][0],0,R]),(0,0,0),(.22,.20,.21),.12),(arcos[1][0]-.25,-.25,R-.25),(arcos[1][0]+.25,.25,R+.25),.04,'preto')]
    fic=dentro(M,C,o,m,bus,port,arcos,R,zc,zb) if Q.n<4 else {}
    if pm: xh=pm[0][0]/1000+d-.012; fic['porta_motorista']=dict(pivo=[xh,abs(float(C.vai('p',C.lado([xh],[.9],1))[0,1]))-.012,pm[0][1]/1000],graus=-65)
    if not Q.n: fic.update(tubos=list(TUBOS),alcas=list(ALCAS))
    fic.update(cor=m['cor'],portas=fic_portas,D=d,R=R,comprimento=C.xf-C.xt,centro=(C.xf+C.xt)/2); return M,fic
class Malha_:
    def __init__(s): s.v=[];s.n=[];s.uv=[];s.f=[];s.m=[];s.p=[];s.k=0;s.peca='carroceria'
    def poe(s,v,n,f,m,uv=None):
        v=np.asarray(v,float); f=np.asarray(f,int)
        if not len(f): return
        s.v.append(v); s.n.append(np.asarray(n,float)); s.uv.append(np.zeros((len(v),2)) if uv is None else np.asarray(uv,float)); s.f.append(f+s.k); s.m+=[m]*len(f); s.p+=[s.peca]*len(f); s.k+=len(v)
    def junta(s): return np.vstack(s.v),np.vstack(s.n),np.vstack(s.uv),np.vstack(s.f),s.m
    def copia(s,q,o,giro=0.,peca=None):
        """põe outra malha aqui, girada no eixo z e deslocada"""
        c,k=np.cos(giro),np.sin(giro); R=np.array([[c,k,0],[-k,c,0],[0,0,1.]]); v,n,uv,f,m=q.junta(); s.v.append(v@R+np.array(o)); s.n.append(n@R); s.uv.append(uv); s.f.append(f+s.k); s.m+=list(m); s.p+=[peca or s.peca]*len(f); s.k+=len(v)
def roda(M,peca,x,y,s,R,ar,W,tras,dentro_=False):
    o=np.array([x,y,R]); ex=(0,s,0); w=W/2; M.peca=peca; n=72 if not Q.n else 40
    q=[(ar+.004,.80),(ar+.030,.92),(ar+.075,1.0),(ar+.120,1.0),(R-.055,.965),(R-.018,.90),(R-.004,.80)]; lat=[(r,h*w) for r,h in q]
    revolve(M,[lat[::-1]] ,o,ex,'pneu_lado',n=n); revolve(M,[[(r,-h) for r,h in lat]],o,ex,'pneu_lado',n=n) if Q.n<3 else None
    top=[]; g=[-.80,-.46,-.42,-.10,-.06,.06,.10,.42,.46,.80]
    for i in range(9):
        a,b=g[i]*w,g[i+1]*w
        if i%2==0 or Q.n: top.append([(R,a),(R,b)])
        else: top+=[[(R,a),(R-.013,a+.002)],[(R-.013,a+.002),(R-.013,b-.002)],[(R-.013,b-.002),(R,b)]]
    revolve(M,top if not Q.n else [[(R,-.8*w),(R,.8*w)]],o,ex,'banda',n=n,vh=(-w,w))
    if dentro_: revolve(M,[[(ar+.004,.8*w),(ar-.01,.6*w),(ar-.012,-.8*w)]],o,ex,'aro_escuro',n=n); return
    ar_=ar-.008
    if tras: pr=[[(ar+.010,.80*w),(ar+.012,.84*w),(ar,.86*w),(ar_-.008,.80*w)],[(ar_-.008,.80*w),(ar_-.014,.30*w),(ar_-.030,-.45*w),(ar_-.055,-.62*w)],[(ar_-.055,-.62*w),(.135,-.66*w)],[(.135,-.66*w),(.128,.35*w)],[(.128,.35*w),(.115,.42*w),(.001,.44*w)]]; hz=-.66*w+.004; rb=.165
    else: pr=[[(ar+.010,.80*w),(ar+.012,.84*w),(ar,.86*w),(ar_-.010,.78*w)],[(ar_-.010,.78*w),(ar_-.022,.40*w),(ar_-.040,.30*w)],[(ar_-.040,.30*w),(.20 if R>.4 else .150,.62*w),(.135 if R>.4 else .105,.66*w)],[(.135 if R>.4 else .105,.66*w),(.100,.70*w),(.085,.95*w),(.060,1.02*w),(.001,1.03*w)]]; hz=.655*w; rb=.165 if R>.4 else .125
    revolve(M,pr,o,ex,'aro',n=n)
    if Q.n<2:
        for k in range(10 if R>.4 else 6): t=2*np.pi*k/(10 if R>.4 else 6); q=o+np.array([rb*np.cos(t),0,rb*np.sin(t)]); revolve(M,[[(.016,hz-.01),(.016,hz+.020)],[(.016,hz+.020),(.010,hz+.030),(.001,hz+.031)]],q,ex,'cromado',n=6)
        rh=ar_-.075 if tras else ar_-.062; hh=(-.60*w) if tras else .42*w
        for k in range(8): t=2*np.pi*(k+.5)/8; q=o+np.array([rh*np.cos(t),0,rh*np.sin(t)]); revolve(M,[[(.022,hh+.012),(.001,hh+.012)]],q,ex,'preto',n=16)
def banco_(nivel):
    """banco de plástico com almofada: um lugar, 42 cm. Origem no chão, no meio do assento, olhando para +x"""
    q=Malha_(); at=Q.n; q.peca='banco'; Q.n=3 if at==1 else max(2,nivel)
    if at>=2:                                             # de longe: assento e encosto em duas caixas
        def cx_(P,m): P=np.array(P,float); c=P.mean(0); F=np.array([[0,1,2,3],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]); [(lambda V: poe_ori(q,V,np.tile(norm(V.mean(0)-c),(4,1)),np.array([[0,1,2],[0,2,3]]),m[i]))(P[f_]) for i,f_ in enumerate(F)]
        y=.205; cx_([(-.21,-y,.395),(.23,-y,.395),(.23,y,.395),(-.21,y,.395),(-.21,-y,.450),(.23,-y,.450),(.23,y,.450),(-.21,y,.450)],['painel','tecido2']+['painel']*4)
        cx_([(-.23,-y,.40),(-.19,-y,.40),(-.19,y,.40),(-.23,y,.40),(-.31,-y,.985),(-.26,-y,.985),(-.26,y,.985),(-.31,y,.985)],['painel','painel','painel','tecido2','painel','painel']); Q.n=at; return q
    f=lambda p:suave_min(caixa(p-np.array([.02,0,.415]),(0,0,0),(.215,.205,.022),.02)-.012*(np.abs(p[:,1])/.2)**4,caixa(np.stack([p[:,0]+.205+.16*(p[:,2]-.43),p[:,1],p[:,2]-.70],-1),(0,0,0),(.020,.205-.0,.285),.02),.05)
    if nivel<4: esculpe(q,f,(-.36,-.24,.33),(.28,.24,1.04),.022,'painel')
    for g,oo,B in ((box(-.18,-.17,.18,.17),(.035,0,.440),np.eye(3)),(box(-.17,-.21,.17,.21),(-.222,0,.735),np.array([[0,1.,0],[-.158,0,.987],[.987,0,.158]]))): relevo(q,g.buffer(-.04).buffer(.04),lambda a,b:.014-.05*((a/.2)**4+(b/.24)**4)*.2,oo,B,'tecido2',passo=.09,lado=.014,bisel=.004)
    Q.n=at; return q
def dentro(M,C,o,m,bus,port,arcos,R,zc,zb):
    """piso, caixas de roda, bancos, catraca, motorista, ferros"""
    I=m['interior']; d=C.D; pis=[(x/1000+d,z/1000) for x,z in I['piso']]; z0=pis[0][1]; larg=C.w0-.075; base_=C.pol.buffer(-.075,join_style=1).simplify(.004); M.peca='interior'; up=np.eye(3); cat=I['catraca_x']/1000+d
    xd=pis[1][0] if bus else C.xt; z1=pis[2][1] if bus else z0; ra=arcos[0][1]; cxs=[]
    poc=unary_union([box(p[2][1][0] if 0 else min(x for x,_ in p[2])-.0,(.62 if p[1]>0 else -1.4),max(x for x,_ in p[2]),(1.4 if p[1]>0 else -.62)) for k,p in port.items()]) if not bus else Polygon()
    for i,(x,r) in enumerate(arcos):
        zt=R+r+.012; zf=z0 if x>xd else z1; yi=(.60 if i==0 else (.50 if bus else .46))-.025; r=r+.02
        for s in (1,-1): cxs.append((box(x-r,min(s*yi,s*1.4),x+r,max(s*yi,s*1.4)),zt,zf,x,r,s,yi))
    CX=unary_union([c[0] for c in cxs]); bz=planta_(C,max(C.zb,z0-.034),.014).intersection(base_) if bus else base_; frente=bz.intersection(box(xd,-2,C.xf-.10,2)); relevo(M,frente.difference(CX).difference(poc),lambda a,b:0*a,(0,0,z0),up,'carpete' if not bus else 'plastico',passo=1.,lado=.03,bisel=.001)
    if bus:
        alto=base_.intersection(box(C.xt,-2,xd-.40,2)); de=base_.intersection(box(xd-.40,-2,xd,2)); hs=(z1-z0)/3
        relevo(M,alto.difference(CX),lambda a,b:0*a,(0,0,z1),up,'plastico',passo=1.,lado=.03,bisel=.001)
        for k in range(2): relevo(M,base_.intersection(box(xd-.20*(k+1),-2,xd-.20*k,2)),lambda a,b:0*a,(0,0,z0+hs*(k+1)),up,'plastico',passo=1.,lado=hs,bisel=.004); relevo(M,box(xd-.20*k-.035,-.60,xd-.20*k,.60),lambda a,b:0*a+.002,(0,0,z0+hs*(k+1)),up,'ambar',passo=1.,lado=.004,bisel=.001)
        relevo(M,box(-larg,-hs,larg,0),lambda a,b:0*a,(xd-.40,0,z1),np.array([[0,1.,0],[0,0,1.],[1.,0,0]]),'plastico',passo=1.,lado=.01); relevo(M,box(xd-.435,-.60,xd-.40,.60),lambda a,b:0*a+.002,(0,0,z1),up,'ambar',passo=1.,lado=.004,bisel=.001)
    else:                                                    # dois degraus em cada porta
        for k,p in port.items():
            s=p[1]; xa,xb=max(x for x,_ in p[2]),min(x for x,_ in p[2]); hs=(z0-.37)/2
            for j,(y0,z) in enumerate(((.62,z0-hs),(.86,.37))): relevo(M,box(xb,min(s*y0,s*1.4),xa,max(s*y0,s*1.4)).intersection(planta_(C,max(C.zb,z-.03),.045 if j else .055)),lambda a,b:0*a,(0,0,z),up,'plastico',passo=1.,lado=.03,bisel=.002); relevo(M,box(xb,0,xa,hs),lambda a,b:0*a,(0,s*y0,z),np.array([[-s*1.,0,0],[0,0,1.],[0,s*1.,0]])*[1,1,1] if s>0 else np.array([[1.,0,0],[0,0,1.],[0,-1.,0]]),'plastico',passo=1.,lado=.01) if s<0 else None; relevo(M,box(xb,min(s*(y0+.0),s*(y0+.03)),xa,max(s*y0,s*(y0+.03))),lambda a,b:0*a+.002,(0,0,z+hs if j==0 else z+hs),up,'ambar',passo=1.,lado=.004,bisel=.001)
            for xq,nx in ((xa,-1.),(xb,1.)): yq=[s*(abs(float(C.vai('p',C.lado([xq],[z_],s))[0,1]))-.05) for z_ in (.34,z0)]; V=np.array([(xq,s*.62,.34),(xq,yq[0],.34),(xq,yq[1],z0),(xq,s*.62,z0)]); poe_ori(M,V,np.tile([nx,0,0],(4,1)),np.array([[0,1,2],[0,2,3]]),'painel_claro')
    for g,zt,zf,x,r,s,yi in cxs:
        if zt<=zf+.02: continue
        x0,x1=x-r,x+r; y1=s*(C.w0-.055); ys=s*yi; c_=.03; q=lambda P,n_:poe_ori(M,np.array(P,float),np.tile(np.array(n_,float),(4,1)),np.array([[0,1,2],[0,2,3]]),'painel_claro')          # sem parede do lado de fora: por ali se vê a roda
        q([(x0+c_,ys+s*c_,zt),(x1-c_,ys+s*c_,zt),(x1-c_,y1,zt),(x0+c_,y1,zt)],(0,0,1)); q([(x0+c_,ys,zf),(x1-c_,ys,zf),(x1-c_,ys,zt-c_),(x0+c_,ys,zt-c_)],(0,-s,0)); q([(x0+c_,ys,zt-c_),(x1-c_,ys,zt-c_),(x1-c_,ys+s*c_,zt),(x0+c_,ys+s*c_,zt)],norm(np.array([0,-s,1.])))
        for xx,k in ((x0,-1),(x1,1)): q([(xx,ys+s*c_,zf),(xx,y1,zf),(xx,y1,zt-c_),(xx,ys+s*c_,zt-c_)],(k,0,0)); q([(xx,ys+s*c_,zt-c_),(xx,y1,zt-c_),(xx-k*c_,y1,zt),(xx-k*c_,ys+s*c_,zt)],norm(np.array([k,0,1.]))); q([(xx,ys+s*c_,zf),(xx,ys+s*c_,zt-c_),(xx-k*c_,ys,zt-c_),(xx-k*c_,ys,zf)],norm(np.array([k,-s,0.])))
    # bancos
    fila=[]; larg_b=.415; yj=larg-.215-.02; yc=yj-larg_b-.01; pas=I['bancos_passo']/1000
    def livre(x0,x1,s):
        for k,p in port.items():
            if p[1]==s:
                a,b=min(x for x,_ in p[2]),max(x for x,_ in p[2])
                if x1>a-.05 and x0<b+.05: return False
        for g,zt,zf,x,r,ss,yi in cxs:
            if ss==s and zt>zf+.20 and x1>x-r and x0<x+r: return False
        return True
    for s in (1,-1):
        x=((.50 if bus else 1.05) if s>0 else 2.0)+(d if bus else d-1.05)-(0 if bus else (.35 if s>0 else 1.1)); fimx=C.xt+.62
        while x>fimx+.55:
            if livre(x-.36,x+.32,s) and not (bus and xd-.46<x+.30 and x-.40<xd+.02): fila+=[(x,s*yj,z0 if x>xd or not bus else z1),(x,s*yc,z0 if x>xd or not bus else z1)] if bus or s>0 else [(x,s*yj,z0)]; x-=pas
            else: x-=.04
    zl=z1 if bus else z0; n5=5 if bus else 4; fila+=[(C.xt+.52,y,zl) for y in np.linspace(-(n5-1)/2,(n5-1)/2,n5)*(.44 if bus else .45)]
    M.peca='bancos'; nb=Q.n if Q.n else 2; bq=banco_(nb)
    for x,y,z in fila: M.copia(bq,(x,y,z))
    if Q.n<2:
        for x,y,z in fila[:-n5]: tubo(M,[(x-.02,y,z),(x-.02,y,z+.40)],.020,'aco',n=8); 
        vis=set()
        for x,y,z in fila[:-n5]:                            # pega-mão no encosto do lado do corredor
            if abs(y)<yj-.05 or (not bus and y<0): yy=y-np.sign(y)*.16; tubo(M,[(x-.27,yy,z+.86),(x-.285,yy,z+1.06),(x-.285,yy+np.sign(y)*.30,z+1.06),(x-.27,yy+np.sign(y)*.30,z+.86)],.013,'aco',n=8,raio=.05)
    # motorista: banco, painel, volante, divisória
    q=I['motorista']; xm,ym=q['x']/1000+d,q['y']/1000; zm=q['z_assento']/1000; zp=max(z0+.02,zm-.46); M.peca='posto'
    if bus: relevo(M,box(xm-.50,.18,C.xf-.42,larg-.02).intersection(bz.buffer(-.01)).buffer(-.03).buffer(.03),lambda a,b:0*a,(0,0,zp),up,'plastico',passo=1.,lado=zp-z0,bisel=.006)
    Q_=Q.n; b2=banco_(2 if not Q.n else Q.n); M.copia(b2,(xm,ym,zp+.03)); esculpe(M,lambda p:caixa(p-np.array([xm,ym,zp+.20]),(0,0,0),(.16,.15,.20),.05),(xm-.2,ym-.2,zp-.02),(xm+.2,ym+.2,zp+.42),.03,'plastico')
    xp=(C.xf-.62) if bus else (C.xf-.54); ztp=(1.13 if bus else 1.24); ff_=lambda y:C.vai('p',C.ponta(y,0*y+(1.12 if bus else 1.18),1))[:,0]
    yy=np.linspace(-(C.w0-.12),C.w0-.12,24 if Q.n<3 else 8); ya=-.49 if bus else -.58; yy=np.r_[yy[yy<ya-.03],ya-.03,ya,yy[yy>ya]]; fx=ff_(yy)-.05; xd1=max(x for x,_ in port['d1'][2])+.05; xp_=np.where(yy<ya-.01,np.maximum(xp,xd1),xp); Xf=np.stack([np.c_[fx,yy,0*yy+ztp-.02],np.c_[np.minimum(fx-.05,xp_+.10),yy,0*yy+ztp],np.c_[np.minimum(fx-.08,xp_),yy,0*yy+ztp-.05],np.c_[np.minimum(fx-.08,xp_+.05),yy,0*yy+.62 if bus else 0*yy+z0+.02]],0); V=Xf.reshape(-1,3); F=grade(4,len(yy),False); N=normais(V,F); N*=np.where((N@np.array([-.6,0,.8]))[:,None]<0,-1,1); poe_ori(M,V,N,F,'painel')
    esculpe(M,lambda p:caixa(p-np.array([xp+.02,ym,ztp+.02]),(0,0,0),(.13,.30,.09),.05),(xp-.15,ym-.34,ztp-.10),(xp+.18,ym+.34,ztp+.14),.026,'painel'); e=norm(np.array([-.92,0,.38])); relevo(M,box(-.20,-.05,.20,.05).buffer(-.02).buffer(.02),lambda a,b:0*a+.002,(xp-.108,ym,ztp+.045),base(e),'mostrador',passo=.1,lado=.01)
    for dx in ((-.10,.0,.10) if Q.n<2 else ()): revolve(M,[[(.036,0),(.034,.004),(.032,.001)]],np.array([xp-.112,ym+dx,ztp+.047]),e,'cromado',n=24)
    M.peca='volante'; ov=np.array([xp-.22,ym,ztp-.02]); ev=norm(np.array([-.34,0,.94])); Bv=base(ev); t=np.linspace(0,2*np.pi,49 if Q.n<3 else 13); rv=.225 if bus else .205; varre(M,ov+(np.cos(t)[:,None]*Bv[0]+np.sin(t)[:,None]*Bv[1])*rv,oval(.015,.015,10),'couro',cima=ev,tampas=False); tubo(M,[ov-ev*.02,ov-ev*.25,ov-ev*.45+[.10,0,0]],.030,'painel',n=12); revolve(M,[[(.060,-.02),(.055,.006),(.001,.010)]],ov,ev,'painel',n=20); [varre(M,np.array([ov,ov+(np.cos(a)*Bv[0]+np.sin(a)*Bv[1])*rv*.5,ov+(np.cos(a)*Bv[0]+np.sin(a)*Bv[1])*rv]),oval(.013,.007,8),'painel',cima=ev,tampas=False) for a in (.2,2.94,4.71)]; M.peca='posto'
    if bus: relevo(M,box(-.52,0,.50,1.35).buffer(-.03).buffer(.03),lambda a,b:0*a,(xm-.56,.68,zp),np.array([[0,1.,0],[0,0,1.],[1.,0,0]]),'painel_claro',passo=1.,lado=.02); relevo(M,box(-.52,0,.50,1.35).buffer(-.03).buffer(.03),lambda a,b:0*a,(xm-.58,.68,zp),np.array([[0,-1.,0],[0,0,1.],[-1.,0,0]])*1.,'painel_claro',passo=1.,lado=.02)
    # catraca
    if Q.n<3:
        M.peca='catraca'; yc_=-.30 if bus else .16; cx_,z_=cat,z0; esculpe(M,lambda p:caixa(p-np.array([cx_,yc_,z_+.50]),(0,0,0),(.11,.09,.50),.03),(cx_-.14,yc_-.12,z_-.01),(cx_+.14,yc_+.12,z_+1.03),.026,'cinza'); relevo(M,box(-.05,-.035,.05,.035).buffer(.006),lambda a,b:0*a+.006,(cx_+.02,yc_,z_+1.0),up,'tela',passo=.1,lado=.01)
        M.peca='catraca_giro'; oc=np.array([cx_,yc_+.10,z_+.86]); ec=norm(np.array([0,.80,.60])); Bc=base(ec); revolve(M,[[(.055,-.02),(.055,.03),(.04,.045),(.001,.046)]],oc,ec,'aco',n=22); [tubo(M,[oc+ec*.02,oc+ec*.02+(np.cos(a)*Bc[0]*.75+np.sin(a)*Bc[1]*.75+ec*.62)*.40],.018,'aco',n=10) for a in (np.pi/2*3,np.pi/2*3+2.094,np.pi/2*3-2.094)]
    else: oc=np.zeros(3); ec=np.array([0,0,1.])
    # ferros: balaústres, corrimão no teto com alças
    M.peca='ferros'; hc=lambda x,y:float(C.vai('c',[[x,y]])[0,2])-.085; yf=yc-.30 if bus else .30
    if Q.n<3:
        xa_,xb_=C.xf-(3.3 if bus else 2.6),C.xt+1.1
        for s in (1,-1):
            zr=hc(0,yf)-.16; tubo(M,[(xa_,s*yf,zr+.16),(xa_-.05,s*yf,zr),(xb_+.05,s*yf,zr),(xb_,s*yf,zr+.16)],.016,'aco',n=10,raio=.08)
            for i,x in enumerate(np.arange(xa_-.6,xb_+.3,-1.52)): 
                zf=z0 if x>xd-.40 or not bus else z1; 
                if not any(abs(x-c[3])<c[4] and yf>c[6] for c in cxs) and not (poc.contains(Point(x,s*yf)) if not poc.is_empty else False): tubo(M,[(x,s*yf,zf),(x,s*yf,zr)],.017,'aco',n=10)
                if Q.n<2:
                    for dx in (.35,.75,1.15): xq=x-dx; ALCAS.append([float(xq),float(s*yf),float(zr-.175)]) if not Q.n else None; varre(M,np.array([[xq,s*yf,zr-.01],[xq,s*yf,zr-.13]]),oval(.014,.003,8),'painel',cima=(1,0,0)); t=np.linspace(0,2*np.pi,17); varre(M,np.c_[xq+.045*np.sin(t)*0+0*t+0,s*yf+.045*np.sin(t),zr-.175+.050*np.cos(t)],oval(.006,.006,6),'painel',cima=(1,0,0),tampas=False)
        for k,p in port.items():                            # guarda-corpo vidrado ao lado de cada porta
            s=p[1]; xs=[x for x,_ in p[2]]
            for x in (max(xs)+.064,min(xs)-.064):
                if x>C.xf-.75: continue
                zf=z0 if x>xd-.40 or not bus else z1; y0,y1=s*(.70 if bus else .66),s*(larg-.02); tubo(M,[(x,y0,zf),(x,y0,hc(x,abs(y0)))],.017,'aco',n=10); tubo(M,[(x,y0,zf+.92),(x,y1,zf+.92)],.014,'aco',n=8); relevo(M,box(min(y0,y1)+.03,zf+.18,max(y0,y1)-.03,zf+.86).buffer(-.03).buffer(.03),lambda a,b:0*a,(x,0,0),np.array([[0,1.,0],[0,0,1.],[1.,0,0]]),'vidro',passo=1.,lado=.006,bisel=.001)
        # luz do teto
        M.peca='luz_teto'
        for s in (1,-1):
            for x in np.arange(C.xf-1.6,C.xt+(1.2 if bus else 1.7),-1.5): y=s*(.82 if bus else .70); relevo(M,box(-.60,-.05,.60,.05).buffer(-.01).buffer(.01),lambda a,b:0*a,(x-.6,y,hc(x-.6,y)-.004),np.array([[1.,0,0],[0,-1.,0],[0,0,-1.]]),'bulbo',passo=1.,lado=.02,bisel=.002)
    return dict(bancos=[[x+.0,y,z+.455] for x,y,z in fila],motorista=dict(assento=[xm,ym,zp+.485],olho=[(q['olho'][0]/1000+d),q['olho'][1]/1000,q['olho'][2]/1000],volante=ov.tolist(),eixo_volante=ev.tolist(),raio=rv,pes=[xm+.62,ym,zp+.03]),catraca=dict(pivo=oc.tolist(),eixo=ec.tolist()),piso=[[C.xf-.2,z0],[xd,z0],[xd-.4,z1],[C.xt+.2,z1]] if bus else [[C.xf-.2,z0],[C.xt+.2,z0]],corredor_y=round(2*(yc-larg_b/2),2))
def entrega(id_,niveis,cx,EIX):
    D=np.load(f'/tmp/{id_}.npz'); f=json.load(open(f'/tmp/{id_}-ficha.json')); m=json.load(open(os.path.join(AQUI,'seis.json')))['modelos'][id_]; q=next(x for x in json.load(open(os.path.join(AQUI,'extras.json'))) if x['id']==id_); me=m['medidas_mm']; d,R=f['D'],f['R']
    s2=('interior','catraca','catraca_giro','luz_teto','ferros','limpador','posto','portal','chassi'); t=niveis(id_,D,[190000,0,0,0,0],[(),(),(),('interior','luz_teto','ferros','posto','volante','bancos','portal','limpador'),('limpador',)]); Wp=.275 if id_=='lotado' else .215
    rd={}; 
    for s,l in ((1,'e'),(-1,'d')):
        for k,x,b in (('f',d,me['bitola_diant']),('t',-d,me['bitola_tras'])): rd[f'roda_{k}_{l}']=dict(centro=[round(s*b/2000,4),R,x],raio=R,largura=Wp if k=='f' else round(Wp*2+(.04 if id_=='lotado' else .02),3),aro=round(m['aro']*.0127,4),dupla=k=='t')
    po=[]
    for p in f['portas']: po.append(dict(nome=p['nome'],lado=p['lado'],largura=p['largura'],altura=p['altura'],entra_em=cx([sum(p['x'])/2,p['y'],p['z']]),folhas=[dict(no=a['no'],corre=cx(a['corre'])) if 'corre' in a else dict(no=a['no'],pivo=cx(a['pivo']),eixo=[0,1,0],graus=a['graus']) for a in p['folhas']]))
    mo=f['motorista']; fi=dict(id=id_,nome=q['nome'],tipo=3,len=round(f['comprimento'],3),larg=me['largura']/1000,alt=me['altura']/1000,entre_eixos=2*d,centro_z=round(f['centro'],4),rodas=rd,pivos={**{k:v['centro'] for k,v in rd.items()},'volante':cx(mo['volante']),'catraca_giro':cx(f['catraca']['pivo'])},eixo_volante=cx(mo['eixo_volante']),eixo_catraca=cx(f['catraca']['eixo']),portas=po,ajoelha=.07 if id_=='lotado' else 0,
      motorista=dict(assento=cx(mo['assento']),pes=cx(mo['pes']),raio_volante=mo['raio']),olho=cx(mo['olho']),bancos=[cx(a) for a in f['bancos']],obs_bancos='ponto do quadril no assento, todos olhando para a frente',piso=[[round(x,3),z] for x,z in f['piso']],obs_piso='pares [z para a frente, altura] do piso do corredor',corredor=f['corredor_y'],letreiros=dict(nos=['letreiro_f','letreiro_t'],obs='material `tela`, UV de 0 a 1 na peça inteira: escreva a linha numa textura'),cores=[dict(nome='Branco de frota',hex=m['cor'].upper())],eixos=EIX,triangulos=t)
    if id_=='lotacao': fi['pivos']['porta_motorista']=cx(f['porta_motorista']['pivo']); fi['porta_motorista']=dict(eixo=[0,1,0],graus=f['porta_motorista']['graus'],leva=['macaneta_f_e'])
    json.dump(fi,open(f'saida/{id_}.json','w'),ensure_ascii=False,indent=1); print({k:v for k,v in fi.items() if k in('len','corredor','triangulos')},len(fi['bancos']),'bancos')
