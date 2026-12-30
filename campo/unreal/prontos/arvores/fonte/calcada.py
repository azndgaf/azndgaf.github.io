"""A raiz levantando a calçada: 3,0 x 2,6 m de passeio de concreto em volta da árvore adulta. Placa partida e empinada pela raiz, remendo mais claro, terra, bituca. +Y para a casa, -Y para a rua."""
import os,sys; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,'..','..','carros','comum')]
from forma import *; import arvore as AR
from shapely.ops import voronoi_diagram
from shapely.geometry import MultiPoint
W_,H0,H1=3.0,-.95,1.65
def raizes(d,g):
    """linha de cada raiz que sai da sapopema: anda na superfície, mergulha e volta"""
    L=[]
    for (dr,f) in d['raizes']:
        a=math.atan2(dr[1],dr[0]); p=np.array([dr[0]*.30,dr[1]*.30,.055]); P=[p]; n=int(8+9*f+g.integers(0,5)); r=.062*f
        for i in range(n): a+=g.normal(0,.20); t=(i+1)/n; p=p+np.array([math.cos(a),math.sin(a),0])*.095; q=p.copy(); q[2]=.045*(1-t)**.7*f+.022*math.sin(i*1.1+a)*(1-t)-.075*t**2-.30*max(ss(.95,1.45,abs(p[0])),ss(-.52,-.92,p[1]),ss(1.15,1.6,p[1])); P.append(q)
        L.append((np.array(P),r*(1-.72*np.linspace(0,1,n+1))))
    return L
def altura(L):
    def h(x,y):
        z=np.zeros(np.shape(x))
        for P,r in L: 
            for p,k in zip(P,r): z=np.maximum(z,(max(p[2]+k*.9,0))*np.exp(-((x-p[0])**2+(y-p[1])**2)/(2*(.13+k)**2)))
        return z+.030*np.exp(-(np.asarray(x)**2+np.asarray(y)**2)/.5)
    return h
def faz(d,sem=5):
    g=np.random.default_rng(sem); o=Obra(); o.no='raiz'; R=raizes(d,g); h=altura(R)
    for P,r in R:
        p=suave(P,3); q=np.interp(np.linspace(0,1,len(p)),np.linspace(0,1,len(r)),r); k=20; a=np.arange(k)/k*TAU; T=norm(np.gradient(p,axis=0)); u=norm(np.cross([0,0,1.],T)); v=np.cross(T,u); no=1+.10*np.sin(np.linspace(0,14,len(p)))[:,None]+.05*np.sin(3*a+np.linspace(0,6,len(p))[:,None]); L=p[:,None]+u[:,None]*(np.cos(a)[None,:,None]*(q[:,None]*no)[...,None]*1.12)+v[:,None]*(np.sin(a)[None,:,None]*(q[:,None]*no)[...,None]*.86); L=np.concatenate([L,L[:,:1]],1); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; uv=np.stack(np.broadcast_arrays(np.arange(k+1)[None]/k*.5,s[:,None]/.8),-1); o.pele(L,'M_casca',fora=L-p[:,None],uv=uv)
    # placas: junta de 1,0 m; perto do tronco viram caco
    o.no='calcada'; gola=quina(box(-.52,-.50,.50,.52),.03); todo=box(-W_/2,H0,W_/2,H1); pl=[]
    for i in range(3):
        for j in range(3): c=box(-1.5+i+.0035,-.95+j*.867+.0035,-1.5+i+.9965,-.95+j*.867+.8635).intersection(todo); pl.append(c)
    fx=lambda a,b,s:sum(np.sin(a*k+b*j+f+s)*w for k,j,f,w in ((5.1,3.7,.4,.022),(-7.3,9.1,1.9,.013),(17.,-13.,2.2,.007),(-31.,27.,.7,.0035),(53,41,3,.0016))); torce=lambda e,on:e+np.stack([fx(e[:,0],e[:,1],0.),fx(e[:,0],e[:,1],2.6)],-1)*on; pts=[(r*math.cos(a),r*math.sin(a)) for r,a in zip(np.abs(g.normal(.55,.34,19)),g.uniform(0,TAU,19))]; vor=voronoi_diagram(MultiPoint(pts),envelope=todo.buffer(1)); cac=[]
    for c in pl:
        if c.distance(Point(0,0))>=.62: cac.append((c,0)); continue
        for v in vor.geoms:
            q=c.intersection(v)
            for z in (o.partes(q) if not q.is_empty else []): cac.append((z,1))
    lim=box(-W_/2+.002,H0+.002,W_/2-.002,H1-.002); borda_=todo.exterior
    for c,quebra in cac:
        for q in o.partes(c.difference(gola)):
            if q.area<.004: continue
            dist=q.distance(Point(0,0))
            if q.area<.03 and dist<.75 and g.random()<.30: continue         # caco que sumiu
            if quebra: j=torce(passo_(shapely.geometry.polygon.orient(q,1.).exterior,.028),1.); q=Polygon(j).buffer(0).intersection(lim).buffer(-.0032); q=max(o.partes(q),key=lambda k:k.area,default=None)
            if q is None or q.area<.004: continue
            e=passo_(shapely.geometry.polygon.orient(q,1.).exterior,.08); z=h(e[:,0],e[:,1]); A_=np.c_[e,np.ones(len(e))]; co=np.linalg.lstsq(A_,z,rcond=None)[0]; res=max((z-A_@co).max(),0); m=q.centroid; cx,cy=m.x,m.y; solto_=quebra and q.distance(borda_)>.02; inc=co[:2]*(.95 if solto_ else .28 if quebra else 0); base=(max(co@[cx,cy,1]+res*.5,0) if solto_ else .012 if quebra else 0)+g.uniform(-.002,.002)*quebra
            S=lambda a,b,cx=cx,cy=cy,inc=inc,base=base:np.stack([a,b,base+inc[0]*(a-cx)+inc[1]*(b-cy)],-1); o.chapa(S,q,'concreto',dobra=.004 if quebra else .003,aba=.052,passo=.10,borda=.03,sinal=1.)
    # terra: enche a gola e as frestas
    o.no='terra'; n=64; X,Y=np.meshgrid(np.linspace(-1.5,1.5,n),np.linspace(H0,H1,n)); ru=sum(np.sin(X*a+Y*b+c)*k for a,b,c,k in ((9,4,1,.006),(-6,13,2,.006),(23,17,0,.003),(31,-22,4,.0025))); gg=np.exp(-((np.abs(X)/.55)**6+(np.abs(Y)/.55)**6)); Z=-.040+gg*(.020+ru)+h(X,Y)*.72-(1-gg)*.012; P=np.stack([X,Y,Z],-1); o.pele(P,'terra',fora=np.broadcast_to(np.array([0,0,1.]),P.shape),uv=np.stack([X,Y],-1))
    # miudeza com volume: pedrisco, bituca, graveto
    o.no='miudeza'; zt=lambda x,y:float(np.interp(0,[0],[0]))+(-.040+math.exp(-((abs(x)/.55)**6+(abs(y)/.55)**6))*(.020+sum(math.sin(x*a+y*b+c)*k for a,b,c,k in ((9,4,1,.006),(-6,13,2,.006),(23,17,0,.003),(31,-22,4,.0025))))+float(h(np.array(x),np.array(y)))*.72-(1-math.exp(-((abs(x)/.55)**6+(abs(y)/.55)**6)))*.012); n=0
    while n<150:
        x,y=g.normal(0,.36,2); 
        if math.hypot(x,y)<.27 or abs(x)>.50 or abs(y)>.48: continue
        n+=1; r=.0035+.011*g.random()**2.6; a=np.arange(8)/8*TAU; L=[]; e=g.uniform(.75,1.25,3); Q=Quadro((x,y,zt(x,y)+r*.25),norm([g.normal(0,.4),g.normal(0,.4),1]),cima=(math.sin(n),math.cos(n),0)); f=1+.16*g.normal(size=(5,8))
        for i,(rr,zz) in enumerate(((.35,-.75),(.86,-.40),(1.,.08),(.72,.55),(.25,.78))): L.append(Q(r*rr*f[i]*np.cos(a)*e[0],r*rr*f[i]*np.sin(a)*e[1],np.full(8,r*zz*.75*e[2])))
        L=np.array(L); o.pele(L,'pedra',fecha=True,fora=L-Q(0,0,0)); o.tampa(L[-1],'pedra',Q.w)
    for x,y,a in ((.34,-.20,.6),(-.38,.12,2.1),(.12,-.41,1.2),(-.22,-.36,4.),(.43,.33,5.1),(.40,-.27,2.9)):
        z=zt(x,y)+.0042; d_=norm([math.cos(a),math.sin(a),g.normal(0,.05)]); Q=Quadro((x,y,z),d_); c=g.uniform(.008,.020); o.torno(Q,[(1e-5,0),(.0036,.0003),(.0039,.002),(.0038,.021)],'filtro',n=12); L=np.array([Q(rr*np.cos(q)*(1+.10*np.sin(3*q)),rr*np.sin(q)*.86,np.full(12,zz)) for q in [np.arange(12)/12*TAU] for rr,zz in ((.0039,.021),(.0038,.021+c*.5),(.0035,.021+c))]); o.pele(L,'cigarro',fecha=True,fora=L-L.mean(1,keepdims=True)); o.torno(Q,[(.0035,.021+c),(.0030,.023+c),(1e-5,.0235+c)],'cinza',n=12)
    for i in range(16):
        x,y=g.uniform(-.46,.46,2)
        if math.hypot(x,y)<.30: continue
        a=g.uniform(0,6.28); l=g.uniform(.05,.14); p=[(x+l*t*math.cos(a+.3*math.sin(t*5+i)),y+l*t*math.sin(a+.3*math.sin(t*5+i)),0) for t in np.linspace(0,1,6)]; p=np.array([(u,v,zt(u,v)+.0045) for u,v,_ in p]); o.varre(p,oval(.0019,.0019,6),'graveto',esc=np.linspace(1.2,.6,6))
    return o,h,R
