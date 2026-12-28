# Superfície da carroceria: função implícita + cartas de projeção + painéis recortados
import numpy as np, triangle as tr
from scipy.interpolate import PchipInterpolator, CubicSpline
from shapely.geometry import Polygon, MultiPolygon, LineString, Point
from shapely.ops import unary_union
def sp(p,suave=True):
    p=sorted(p); x=np.array([a for a,_ in p],float); y=np.array([b for _,b in p],float)
    f=CubicSpline(x,y,bc_type='natural') if suave else PchipInterpolator(x,y)
    a,b=x[0],x[-1]; fa,fb=f(a),f(b); da,db=f(a,1),f(b,1)
    return lambda t:np.where(t<a,fa+da*(t-a),np.where(t>b,fb+db*(t-b),f(np.clip(t,a,b))))
P=2.5
def rmax(a,b,r):
    A=np.maximum(a+r,0); B=np.maximum(b+r,0); e=1e-12
    k=(A**P+B**P+e)**(1/P)-r
    return np.where((a>-r)&(b>-r),k,np.maximum(a,b))
def rmin(a,b,r): return -rmax(-a,-b,r)
def rampa(t,e): return .5*(t+np.sqrt(t*t+e*e))          # max(0,t) com canto de raio ~e
def degrau(t): t=np.clip(t,0,1); return t*t*t*(t*(6*t-15)+10)
class Casca:
    """c: dict de projeto. f(p)<0 dentro."""
    def __init__(s,c): s.c=c; s.k={k:sp(v) for k,v in c['curvas'].items()}
    def lado(s,x,z):
        c=s.c; k=s.k; y=k['planta'](x)+k['perfil'](z)
        for v in c.get('vincos',[]):                     # vinco: a chapa muda de ângulo acima (ou abaixo) da linha
            zl=sp(v['linha'])(x); m=degrau((x-v['ini'])/v['some'])*degrau((v['fim']-x)/v['some'])
            y=y-m*v['forca']*rampa((z-zl)*v.get('lado',1),v.get('raio',.006))*np.exp(-np.maximum((z-zl)*v.get('lado',1),0)/v.get('alcance',9))
        for a in c.get('calhas',[]):                     # calha: rebaixo suave que pega luz
            zl=sp(a['linha'])(x); m=degrau((x-a['ini'])/a['some'])*degrau((a['fim']-x)/a['some']); y=y-m*a['fundo']*np.exp(-((z-zl)/a['larg'])**2)
        for (a,b,ra,rb,pr) in c.get('conchas',[]): y=y-pr*np.exp(-(((x-a)/ra)**2+((z-b)/rb)**2)**2)
        for xe in (c['ed'],c['et']):                     # boca do para-lama
            d=np.hypot(x-xe,z-c['rz']); y=y+c['boca']*np.exp(-((d-c['ra'])/.075)**2)*degrau((z-.12)/.2)
        return y
    def baixo(s,p):
        x,y,z=p[...,0],np.abs(p[...,1]),p[...,2]; c=s.c; k=s.k; r=c['raios']
        fl=(y-s.lado(x,z))*.99
        ff=x-(k['frente'](z)-c['cf'][0]*y**2-c['cf'][1]*y**4)
        ft=-x+(k['tras'](z)+c['ct'][0]*y**2+c['ct'][1]*y**4)
        zc=k['capo'](x)-c['coroa']*y**2
        for v in c.get('vincos_capo',[]): 
            yl=sp(v['linha'])(x); m=degrau((x-v['ini'])/v['some'])*degrau((v['fim']-x)/v['some']); zc=zc-m*v['forca']*rampa((y-yl)*v.get('lado',1),v.get('raio',.006))*np.exp(-np.maximum((y-yl)*v.get('lado',1),0)/v.get('alcance',9))
        fc=(z-zc)*.96
        a=rmax(fl,ff,r['quina_f']); a=rmax(a,ft,r['quina_t']); ro=r['ombro']
        if 'ombro_t' in r: ro=ro+(r['ombro_t']-ro)*degrau((c['et']-.18-x)/.28)
        return rmax(a,fc,ro)
    def cima(s,p):
        x,y,z=p[...,0],np.abs(p[...,1]),p[...,2]; c=s.c; k=s.k; r=c['raios']; h=z-.95
        h0=k['capo'](x)-c['coroa']*.5-.962; ex=np.maximum(h0-h,0); hm=np.maximum(h,h0); fs=(y-(k['cabine'](x)-c['queda'][0]*hm-c['queda'][1]*hm*hm-1.2*ex))*np.where(ex>0,.64,.94)
        def plano(a,b,cv,s_):
            (x0,z0),(x1,z1)=a,b; dx,dz=x1-x0,z1-z0; L=np.hypot(dx,dz); nx,nz=dz/L*s_,-dx/L*s_
            t=((x-x0)*dx+(z-z0)*dz)/L**2; bo=c.get('bojo',.018)*4*np.clip(t,0,1)*(1-np.clip(t,0,1))
            return nx*(x-x0+s_*cv*y*y)+nz*(z-z0)-bo
        fp=plano(c['parabrisa'][0],c['parabrisa'][1],c['parabrisa'][2],1)
        (xb,zb),(xt,zt),cv=c['vigia']; L=np.hypot(xt-xb,zt-zb); t=((x-xb)*(xt-xb)+(z-zb)*(zt-zb))/L**2; bo=c.get('bojo',.018)*4*np.clip(t,0,1)*(1-np.clip(t,0,1))
        fv=(-(zt-zb)*(x-xt-cv*y*y)+(xt-xb)*(z-zt))/L-bo
        ft=z-(k['teto'](x)-c['abaula']*y*y)
        zt_=k['capo'](x)-c['coroa']*y**2-.012; rec=1.3*np.maximum(zt_-z,0); fp=fp+rec; fv=fv+rec
        a=rmax(fs,ft,r['teto']); a=rmax(a,fp,r['coluna_a']); a=rmax(a,fv,r['coluna_c']); return np.maximum(a,(k['capo'](x)-c['coroa']*y**2-min(.05,c['raios']['ombro']*.9+.012)-z)*.96)
    def f(s,p): return rmin(s.baixo(p),s.cima(p),s.c['raios']['cinta'])
    def n(s,p,h=4e-4,f=None):
        f=f or s.f; g=np.stack([f(p+np.eye(3)[i]*h)-f(p-np.eye(3)[i]*h) for i in range(3)],-1); return g/np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-9)
    def raio(s,o,d,tm=3.,f=None):
        f=f or s.f; a=np.zeros(len(o)); b=np.full(len(o),tm)
        for _ in range(44):
            m=(a+b)/2; v=f(o+d*m[:,None])>0; b=np.where(v,m,b); a=np.where(v,a,m)
        # a conta pode achar um 'dentro' falso lá longe: se algum ponto antes já estava fora, refaz a busca só até ele
        fr_=np.linspace(.30,.98,12); fora=np.stack([f(o+d*(a*k)[:,None])>1e-6 for k in fr_]); mau=np.where(fora.any(0))[0]
        if len(mau):
            i=fora[:,mau].argmax(0); o2,d2=o[mau],d[mau]; b2=a[mau]*fr_[i]; a2=np.zeros(len(mau))
            for _ in range(40):
                m=(a2+b2)/2; v=f(o2+d2*m[:,None])>0; b2=np.where(v,m,b2); a2=np.where(v,a2,m)
            a[mau]=a2
        return o+d*a[:,None]
    # cartas: 'l' longitudinal (x,teta), 'f' esférica da frente, 't' esférica da traseira
    def vai(s,ch,q):
        q=np.asarray(q,float)
        if ch=='l':
            t=q[:,1]/.8; x0=np.clip(q[:,0],s.c['centro']['t'][0],s.c['centro']['f'][0]); a=(q[:,0]-x0)/.8; o=np.stack([x0,0*t,0*t+s.c['eixo']],-1); d=np.stack([np.sin(a),np.cos(a)*np.cos(t),np.cos(a)*np.sin(t)],-1)
        else:
            C=np.array(s.c['centro'][ch]); a,e=q[:,0]/.8,q[:,1]/.8; sg=1 if ch=='f' else -1; o=np.repeat(C[None],len(q),0); d=np.stack([sg*np.cos(a)*np.cos(e),np.sin(a)*np.cos(e),np.sin(e)],-1)
        return s.raio(o,d)
    def volta(s,ch,p):
        p=np.asarray(p,float)
        if ch=='l':
            x0=np.clip(p[:,0],s.c['centro']['t'][0],s.c['centro']['f'][0]); r=np.hypot(p[:,1],p[:,2]-s.c['eixo']); return np.stack([x0+.8*np.arctan2(p[:,0]-x0,r),.8*np.arctan2(p[:,2]-s.c['eixo'],p[:,1])],-1)
        v=p-np.array(s.c['centro'][ch]); sg=1 if ch=='f' else -1
        return np.stack([.8*np.arctan2(v[:,1],sg*v[:,0]),.8*np.arctan2(v[:,2],np.hypot(v[:,0],v[:,1]))],-1)
    # desenhos nas vistas -> 3D
    def da_lateral(s,xz): xz=np.asarray(xz,float); o=np.stack([xz[:,0],0*xz[:,0],xz[:,1]],-1); return s.raio(o,np.tile([0,1.,0],(len(o),1)))
    def de_cima(s,xy): xy=np.asarray(xy,float); o=np.stack([xy[:,0],xy[:,1],0*xy[:,0]+s.c['eixo']],-1); return s.raio(o,np.tile([0,0,1.],(len(o),1)))
    def da_ponta(s,yz,sg): yz=np.asarray(yz,float); o=np.stack([0*yz[:,0]+sg*.9,yz[:,0],yz[:,1]],-1); return s.raio(o,np.tile([sg*1.,0,0],(len(o),1)))
def _q(s,ch,az):
    az=np.asarray(az,float); a=np.radians(az[:,0]); C0=s.c['centro'][ch]; g=1 if ch=='f' else -1; return s.raio(np.stack([0*a+C0[0],0*a,az[:,1]],-1),np.stack([g*np.cos(a),np.sin(a),0*a],-1))
Casca.volta_em=_q      # desenho 'enrolado' na ponta: (ângulo em graus, altura)
def densa(pts,passo=.012,fecha=True,suave=0):
    """polilinha densa; suave>0: arredonda os cantos com esse raio (via buffer)."""
    p=np.asarray(pts,float)
    if suave and fecha: g=Polygon(p).buffer(-suave,join_style=1,quad_segs=10).buffer(2*suave,join_style=1,quad_segs=10).buffer(-suave,join_style=1,quad_segs=10); g=max(g.geoms,key=lambda a:a.area) if g.geom_type!='Polygon' else g; p=np.array(g.exterior.coords)
    elif fecha: p=np.vstack([p,p[:1]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; o=[]
    for i in range(len(p)-1):
        n=max(1,int(np.ceil((d[i+1]-d[i])/passo))); o+= [p[i]+(p[i+1]-p[i])*j/n for j in range(n)]
    if not fecha: o.append(p[-1])
    return np.array(o)
def curva(pts,n=40):
    p=np.asarray(pts,float)
    if len(p)>2:
        for ax in (0,1):
            for ini in (True,False):
                q=p if ini else p[::-1]
                if abs(q[0,ax])<1e-9 and np.all(q[1:,ax]>1e-6):
                    e=np.ones(2); e[ax]=-1; w=np.vstack([(q[1:]*e)[::-1],q]); d=np.hypot(*np.diff(w,axis=0).T)**.6; t=np.r_[0,np.cumsum(d)]; m=t[len(q)-1]; r=CubicSpline(t,w)(np.linspace(m,t[-1],n)); r[0]=q[0]; return r if ini else r[::-1]
    t=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T)**.6)]; f=CubicSpline(t,p); return f(np.linspace(0,t[-1],n))
def limpa(a,mn):
    o=[a[0]]
    for q in a[1:]:
        if np.linalg.norm(q-o[-1])>mn: o.append(q)
    if np.linalg.norm(o[-1]-o[0])<mn: o.pop()
    return np.array(o)
class Malha:
    def __init__(s): s.v=[];s.n=[];s.uv=[];s.f=[];s.m=[];s.p=[];s.k=0;s.peca='carroceria'
    def poe(s,v,n,f,m,uv=None):
        v=np.asarray(v,float); s.v.append(v); s.n.append(np.asarray(n,float)); s.uv.append(np.zeros((len(v),2)) if uv is None else np.asarray(uv,float)); f=np.asarray(f,int); s.f.append(f+s.k); s.m+= [m]*len(f); s.p+=[s.peca]*len(f); s.k+=len(v)
    def junta(s): return np.vstack(s.v),np.vstack(s.n),np.vstack(s.uv),np.vstack(s.f),s.m
    def espelha(s):
        v,n,uv,f,m=s.junta(); m=list(m); p=list(s.p); s.poe(v*[1,-1,1],n*[1,-1,1],f[:,::-1]-0,m[0],uv); s.m[len(f):]=list(m); s.p=[a+'_e' for a in p]+[a+'_d' for a in p]
def _laco(q,guarda=True):
    """pontos do contorno que ficam dentro de um laço curto (o contorno cruza a si mesmo); guarda: poupa o ponto da quina, para ela não virar chanfro"""
    from shapely import STRtree, linestrings
    n=len(q); L=linestrings(np.stack([q,np.roll(q,-1,0)],1)); a,b=STRtree(L).query(L,predicate='intersects'); m=np.zeros(n,bool); viva=[]
    for i,j in zip(a,b):
        if j-i<2 or (i==0 and j==n-1): continue
        if j-i<=n-(j-i): k=np.arange(i+1,j+1)
        else: k=np.r_[np.arange(j+1,n),np.arange(0,i+1)]
        if len(k)<n*.25 and (len(k)<3 or Polygon(q[k]).area<2e-4): m[k]=True; viva.append(k)          # laço grande é pedaço de chapa, não sobra
    if guarda is not True and guarda is not False:
        d=guarda-np.roll(guarda,1,0); d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-9); giro=1-np.sum(d*np.roll(d,-1,0),1)
        for k in viva:
            u=k[np.argmax(giro[k])]
            if giro[u]>.12 and len(k)>1: m[u]=False
    return m
def painel(C,ch,pol,M,mat,vao=.0018,passo=.03,dobra=.0016,aba=.016,fundo=0.,meio=False,linhas=(),mat_aba=None,f=None,espessura=False,aneis=(.009,.021)):
    """recorta 'pol' (na carta ch) da superfície, com vão, canto dobrado e aba para dentro. meio=True: encosta em y=0 e será espelhado"""
    def abre(g,t):
        g=g.buffer(-t,join_style=2).buffer(t,join_style=2); return g
    if not hasattr(pol,'geoms') or len(pol.geoms): pol=abre(pol,max(.0012,(vao+dobra)*(1.05 if dobra<.004 else .75))).intersection(pol).buffer(0)
    lista=[g for g in (pol.geoms if hasattr(pol,'geoms') else [pol]) if g.geom_type=='Polygon']
    for g in lista:
        if g.area<2e-5: continue
        an=[]; 
        for r in [g.exterior,*g.interiors]:
            q=limpa(densa(np.array(r.coords)[:-1],min(passo,.014)),.003)
            if len(q)<4: continue
            hor=Polygon(q).exterior.is_ccw; ext=r is g.exterior or r.equals(g.exterior)
            if hor!=ext: q=q[::-1]                     # material sempre à esquerda
            p3=C.vai(ch,q); an.append(p3)
        sg=1.
        # orientação: (carta u,v) x normal
        t=an[0]; nn=C.n(t); ta=np.roll(t,-1,0)-np.roll(t,1,0); ta/=np.maximum(np.linalg.norm(ta,axis=1,keepdims=True),1e-9); de=np.cross(nn,ta); ce=C.vai(ch,np.array([g.representative_point().coords[0]]))
        q0=C.volta(ch,t+de*.004); dentro=np.mean([g.contains(Point(a)) for a in q0[::max(1,len(q0)//40)]]); sg=1. if dentro>.5 else -1.
        rs=[]; segs=[]; pts=[]; k=0
        for p3 in an:
          p0=p3
          for volta_ in range(18):                      # o recuo cria laço em canto fechado: tira os pontos do laço e refaz, sem perder o vão
              nn=C.n(p3); ta=np.roll(p3,-1,0)-np.roll(p3,1,0); ta/=np.maximum(np.linalg.norm(ta,axis=1,keepdims=True),1e-9); de=np.cross(nn,ta)*sg
              cen=(np.abs(p3[:,1])<1e-3) if meio else np.zeros(len(p3),bool)
              if meio: de=np.where((np.abs(p3[:,1:2])<2e-3)&~cen[:,None],de*[1,0,1],de)
              # canto no meio do carro: recua junto com o vizinho; parado, deixava um bico de 2 mm no centro de toda emenda
              ca_=[(i,j) for i in np.where(cen)[0] for j in ((i+1)%len(p3),i-1) if not cen[j]]
              for i,j in ca_: v_=de[j]*[1,0,1]; de[i]=v_/max(np.linalg.norm(v_),1e-9)
              mv_=np.zeros(len(p3),bool); mv_[[i for i,_ in ca_]]=True; off=np.where(cen&~mv_,0,1.)[:,None]
              def anel(d,h):
                  q=p3+de*(vao+d)*off
                  if meio: q[cen,1]=0
                  q=C.vai(ch,C.volta(ch,q)); 
                  if meio: q[cen,1]=0
                  m=C.n(q); return q,m,h
              e0,m0,_=anel(dobra,0)
              ruim=_laco(C.volta(ch,e0),p3 if volta_<8 else False)&~cen
              if not ruim.any() or (~ruim).sum()<6: break
              p3=p3[~ruim] if volta_<16 and (~ruim).sum()>len(p0)*.6 else p0
              if p3 is p0 and volta_>16: break
          q2=C.volta(ch,e0); rs.append((p3,e0,m0,de,cen,off)); n=len(q2); pts.append(q2); segs.append(np.stack([np.arange(n),(np.arange(n)+1)%n],-1)+k); k+=n
        bor=np.vstack(pts); region=Polygon(pts[0],[a for a in pts[1:]])
        if not region.is_valid:                         # laço no contorno: usa o recorte sem recuo
            from shapely.validation import explain_validity
            k=0; pts=[]; segs=[]; rs2=[]
            for (p3,e0,m0,de,cen,off) in rs:
                q2=C.volta(ch,p3); 
                if not Polygon(q2).is_valid: q2=np.array([a for a in q2]); 
                rs2.append((p3,p3.copy(),C.n(p3),de*0,cen,off)); n=len(q2); pts.append(q2); segs.append(np.stack([np.arange(n),(np.arange(n)+1)%n],-1)+k); k+=n
            region=Polygon(pts[0],pts[1:])
            if not region.is_valid: print('PAINEL RUIM',mat,ch,explain_validity(region),np.round(C.vai(ch,np.array([g.centroid.coords[0]]))[0],2)); continue
            rs=rs2; bor=np.vstack(pts)
        x0,y0,x1,y1=region.bounds; h=passo*.866; ys=np.arange(y0,y1,h); gr=[]
        for i,yy in enumerate(ys): xs=np.arange(x0-(i%2)*passo/2,x1,passo); gr.append(np.stack([xs,0*xs+yy],-1))
        gr=np.vstack(gr); import shapely; ins=shapely.contains_xy(region.buffer(-passo*.42),gr[:,0],gr[:,1]); gr=gr[ins]
        ex=[]; es=[]; kk=len(bor)
        if aneis and passo>.013 and region.area>.004:
            ra_=[]
            for dd in aneis:
                gi=region.buffer(-dd); 
                for a in (gi.geoms if hasattr(gi,'geoms') else [gi]):
                    if a.is_empty: continue
                    for l_ in [a.exterior,*a.interiors]:
                        n=max(3,int(l_.length/max(.012,dd*1.1))); ra_.append(np.array([l_.interpolate(i/n,normalized=True).coords[0] for i in range(n)]))
            if ra_:
                ra_=np.vstack(ra_); 
                if meio: ra_=ra_[np.abs(C.vai(ch,ra_)[:,1])>.004]
                from scipy.spatial import cKDTree
                if len(gr) and len(ra_): d,_=cKDTree(ra_).query(gr); gr=np.vstack([gr[d>.011],ra_])
        if len(linhas):                                 # linhas de vinco viram arestas da malha (com nós nos cruzamentos)
            U=unary_union([LineString(l).simplify(1e-4) for l in linhas]).intersection(region.buffer(-.004)); acc=[]; sg_=[]
            for a in (U.geoms if hasattr(U,'geoms') else [U]):
                if a.is_empty or a.geom_type!='LineString' or a.length<.006: continue
                n=max(1,int(round(a.length/(passo*.7)))); q=np.array([a.interpolate(t,normalized=True).coords[0] for t in np.linspace(0,1,n+1)]); sg_.append(np.stack([np.arange(n),np.arange(1,n+1)],-1)+sum(map(len,acc))); acc.append(q)
            if acc:
                q=np.vstack(acc); _,pi,inv=np.unique(np.round(q/.0015).astype(int),axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1); g_=inv[np.vstack(sg_)]; g_=g_[g_[:,0]!=g_[:,1]]; g_=np.unique(np.sort(g_,1),axis=0); ex.append(q[pi]); es.append(g_+kk)
        if ex and len(gr):
            from scipy.spatial import cKDTree; d,_=cKDTree(np.vstack(ex)).query(gr); gr=gr[d>passo*.45]
        al=np.vstack([bor,*ex,gr]); se=np.vstack(segs+es); D=dict(vertices=al,segments=se)
        ho=[list(Polygon(a).representative_point().coords[0]) for a in pts[1:]]
        if ho: D['holes']=np.array(ho)
        T=tr.triangulate(D,'pQ'); V=T['vertices']; F=T['triangles']; W=C.vai(ch,V); W[:len(bor)]=np.vstack([r[1] for r in rs]); N=C.n(W)
        g3=np.cross(W[F[:,1]]-W[F[:,0]],W[F[:,2]]-W[F[:,0]]); 
        if np.sum(g3*N[F[:,0]])<0: F=F[:,::-1]
        if fundo: W=W-N*fundo
        M.poe(W,N,F,mat,V)
        # dobra da chapa: quarto de volta + aba
        for (p3,e0,m0,de,cen,off) in rs:
            m0=C.n(e0); n=len(e0); A=[]; Na=[]
            for ang in (0,.26,.52,.79,1.05,1.31,1.5708): A.append(e0-de*off*dobra*np.sin(ang)-m0*(dobra*(1-np.cos(ang))+fundo)); Na.append(m0*np.cos(ang)-de*np.sin(ang))
            A.append(A[-1]-m0*aba*.45);Na.append(Na[-1]); A.append(A[-1]-m0*aba*.55);Na.append(Na[-1])
            if meio:
                for a in A: a[cen,1]=0
            L=len(A); i=np.arange(n); j=(i+1)%n; ok=~(cen&np.roll(cen,-1)); Q=[]
            for l in range(L-1):
                a,b,c,d=i+l*n,j+l*n,j+(l+1)*n,i+(l+1)*n; Q.append(np.stack([a,b,c],-1)[ok]); Q.append(np.stack([a,c,d],-1)[ok])
            Q=np.vstack(Q); X=np.vstack(A); Y=np.vstack(Na); g3=np.cross(X[Q[:,1]]-X[Q[:,0]],X[Q[:,2]]-X[Q[:,0]]); 
            if np.sum(g3*Y[Q[:,0]])<0: Q=Q[:,::-1]
            M.poe(X,Y,Q,mat_aba or mat)
