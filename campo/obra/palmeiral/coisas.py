# O que cada um pôs na porta: planta em lata, moto coberta, varal, tijolo de obra parada
from casas import *
def bloco(p,c,rot=None,cor='#ffffff',furo=True,l=.19,h=.19,e=.09):   # bloco baiano 9x19x19, oito furos no comprimento X
    if not furo: return bx(p,c,(l,e,h),'tijolo',cor,.004,rot)
    ey=[0,.008,.041,.049,.082,.090]; ez=[0,.008]; [ez.extend([ez[-1]+.0375,ez[-1]+.0455]) for _ in range(4)]; ez=np.array(ez)*(h/ez[-1]); ey=np.array(ey)*(e/.09); ny,nz=len(ey),len(ez); vs=[];f=[]
    for x in(-l/2,l/2): vs+=[(x,y-e/2,z-h/2) for y in ey for z in ez]
    g=lambda s,i,j:s*ny*nz+i*nz+j
    for i in range(ny-1):
        for j in range(nz-1):
            if i%2==1 and j%2==1: f+=[(g(0,i,j),g(1,i,j),g(1,i+1,j),g(0,i+1,j)),(g(0,i,j+1),g(0,i+1,j+1),g(1,i+1,j+1),g(1,i,j+1)),(g(0,i,j),g(0,i,j+1),g(1,i,j+1),g(1,i,j)),(g(0,i+1,j),g(1,i+1,j),g(1,i+1,j+1),g(0,i+1,j+1))]
            else: f+=[(g(0,i,j),g(0,i,j+1),g(0,i+1,j+1),g(0,i+1,j)),(g(1,i,j),g(1,i+1,j),g(1,i+1,j+1),g(1,i,j+1))]
    a,b,q,r=(0,0),(ny-1,0),(ny-1,nz-1),(0,nz-1)
    for u,v in((a,b),(b,q),(q,r),(r,a)): f.append((g(0,*u),g(0,*v),g(1,*v),g(1,*u)))
    v=np.array(vs); v=v@np.array(rot).T if rot is not None else v; p.add(v+np.array(c),f,'tijolo',cor,None,False)
def massa(p,a,b,z,e,seed):   # junta de argamassa que vazou
    a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([d[1],-d[0]]); k=int(L/.022)
    for s in(-1,1): gr(p,lambda u,v:(lambda w,o:(w[0]+n[0]*s*o,w[1]+n[1]*s*o,z+(v-.5)*.020*(1+.5*dn((u*L*12,seed,1)))))(a+d*L*u,e/2-.002+(.010*max(0,.35+dn((u*L*16,z*3,seed+s)))*math.sin(pi*v))),k,3,'cimento','#cfc8bb')
def parede_bloco(p,a,b,z0,alt,seed,fura=None):   # alt(u) -> altura pronta em cada ponto; fiada por fiada
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; ro=Rz(math.atan2(d[1],d[0])); r=random.Random(seed); i=0; p_=.202
    while True:
        z=z0+i*p_; x=-(.10 if i%2 else 0); algum=False; seg=None
        while x<L-.02:
            u0,u1=max(0,x),min(L,x+.19); m=(u0+u1)/2; ok=u1-u0>.05 and z+.15<z0+alt(m) and not(fura and fura(m,z+.1))
            if ok:
                q=a+d*m; c=lin('#ffffff')*r.uniform(.72,1.08); c=c*np.array([1,r.uniform(.93,1.05),r.uniform(.88,1.05)]); bx(p,(q[0]+r.gauss(0,.0015),q[1]+r.gauss(0,.002),z+.095),(u1-u0,.09,.19),'tijolo',np.minimum(c,1),.004,ro@Ry(r.gauss(0,.004)),suja=.3); algum=True; seg=(seg[0],u1) if seg else(u0,u1); jx=a+d*min(L,x+.196); bx(p,(jx[0],jx[1],z+.095),(.012,.080,.186),'cimento','#cfc8bb',.001,ro)
            if(not ok or x+.202>=L-.02) and seg: massa(p,a+d*seg[0],a+d*seg[1],z-.004,.09,seed+i); bx(p,(*(a+d*(seg[0]+seg[1])/2),z-.005),(seg[1]-seg[0],.078,.014),'cimento','#cfc8bb',.001,ro); seg=None
            x+=.202
        i+=1
        if not algum or i>14: break
def folha(p,b,dirz,L,w,cai,cor,torce=0.,n=8,forma='fita',fecha_=.25):   # b: base; dirz: direção; cai: quanto dobra
    b=np.array(b,float); d=np.array(dirz,float); d/=np.linalg.norm(d); s=np.cross(d,(0,0,1)); s=s/(np.linalg.norm(s)+1e-9) if np.linalg.norm(s)>.05 else np.array([1.,0,0]); P=[b];D_=[d]
    for i in range(n): d=d+np.array([0,0,-cai/n*(1+i/n)]); d/=np.linalg.norm(d); P.append(P[-1]+d*L/n); D_.append(d)
    c0=lin(cor); vs=[];cs=[];uv=[]
    for i,(q,t) in enumerate(zip(P,D_)):
        u=i/n; ww=w*({'fita':(1-u**2.6)**.7*(.72+.28*min(1,u*4)),'coracao':max(.02,math.sin(pi*min(1,u*.93+.07))**.75*(1.15-.55*u)),'oval':max(.02,math.sin(pi*(u*.96+.02))**.65)}[forma]); a=torce*u; s2=s*math.cos(a)+np.cross(t,s)*math.sin(a); up=np.cross(s2,t); vs+=[q-s2*ww/2+up*ww*fecha_*.5,q,q+s2*ww/2+up*ww*fecha_*.5]; k=(.75+.35*u); cs+=[c0*k,c0*k*1.05,c0*k]
    f=[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(n) for j in(0,1)]; uv=[[(j/2,i/n*L/.12*.3),((j+1)/2,i/n*L/.12*.3),((j+1)/2,(i+1)/n*L/.12*.3),(j/2,(i+1)/n*L/.12*.3)] for i in range(n) for j in(0,1)]; p.add(vs,f,'folha',np.minimum(np.array(cs),1),uv,True,0); return P
def terra(p,c,r,z): gr(p,lambda u,v:(c[0]+r*u*math.cos(2*pi*v),c[1]+r*u*math.sin(2*pi*v),z+.006*dn((c[0]*9+u*6*math.cos(6.28*v),c[1]*9+u*6*math.sin(6.28*v),1))-.004*u),5,20,'cimento','#4a3a2c',suja=0)
def lata(p,c,r,h,cor,seed=0,faixa=None):   # lata de tinta ou de óleo virada vaso: friso, amasso, ferrugem no pé
    x,y,z=c; rr=random.Random(seed); am=(rr.uniform(0,6.28),rr.uniform(.2,.8)*h)
    def fn(u,v): a=2*pi*u; w=v*h; q=r+.0022*(math.sin(w/h*pi*10)>.93)+(.0035 if v<.02 or v>.98 else 0)-.010*math.exp(-((((a-am[0]+pi)%(2*pi)-pi)/.45)**2+((w-am[1])/.05)**2)); return (x+q*math.cos(a),y+q*math.sin(a),z+w)
    c0=lin(cor); fe=lin('#7a4426'); vs=[fn(i/36,j/22) for i in range(37) for j in range(23)]; cs=[]
    for i in range(37):
        for j in range(23): v=j/22; k=max(0,1-v/.16)*.8+max(0,(v-.93)/.07)*.5+.6*max(0,dn((i*.35,j*.4,seed))-.25); q=lin(faixa) if faixa and .30<v<.68 else c0; k=min(1,max(0,k)); cs.append(q*(1-k)+fe*k)
    p.add(vs,[(i*23+j,(i+1)*23+j,(i+1)*23+j+1,i*23+j+1) for i in range(36) for j in range(22)],'ferro',np.array(cs)); gr(p,lambda u,v:(x+(r-.003)*math.cos(2*pi*u),y+(r-.003)*math.sin(2*pi*u),z+h*(.75+.25*v)),30,1,'ferro',lin(cor)*.5); gr(p,lambda u,v:(x+r*v*math.cos(2*pi*u),y+r*v*math.sin(2*pi*u),z+.002),24,1,'ferro','#5a3a28'); terra(p,(x,y),r-.003,z+h*.86); return z+h*.86
def vaso(p,c,r,h,cor='#ffffff'):
    x,y,z=c; tor(p,[(0,0),(0,r*.68),(h*.78,r*.94),(h*.79,r*1.06),(h*.98,r*1.10),(h,r*1.07),(h*.99,r*.98),(h*.80,r*.93)],(x,y,z),(0,0,1),'barro',cor,30); terra(p,(x,y),r*.95,z+h*.86); tor(p,[(-.0,0),(0,r*.95),(.022,r*1.12),(.026,r*1.10),(.008,r*.9),(.006,0)],(x,y,z-.004),(0,0,1),'barro',lin(cor)*.9,30); return z+h*.86
def espada(p,c,z,n,L,seed):
    r=random.Random(seed)
    for _ in range(n):
        a=r.uniform(0,6.28); d=r.uniform(0,.045); l=L*r.uniform(.45,1.05); k=len(p.b); folha(p,(c[0]+d*math.cos(a),c[1]+d*math.sin(a),z-.02),(math.cos(a)*.16,math.sin(a)*.16,1),l,r.uniform(.045,.065),.06,'#7f9a55',r.uniform(-1.6,1.6),16,'fita',.5)
        v,f,m,cs,uv,li,su=p.b[-1]; cs=cs.copy(); [cs.__setitem__(slice(i*3,i*3+3),cs[i*3:i*3+3]*(.42 if math.sin(i*1.9+a*3+.7*math.sin(i))>.1 else 1.)) for i in range(17)]; cs[::3]=lin('#c9bd62'); cs[2::3]=lin('#c9bd62'); p.b[-1]=(v,f,m,cs,uv,li,su)
def samambaia(p,c,z,n,L,seed):
    r=random.Random(seed)
    for q in range(n):
        a=q*2.399+r.uniform(-.3,.3); l=L*r.uniform(.6,1.1); d=np.array([math.cos(a),math.sin(a),r.uniform(.5,1.5)]); d/=np.linalg.norm(d); P=[np.array([c[0]+.02*math.cos(a),c[1]+.02*math.sin(a),z])]; k=26
        for i in range(k): d=d+np.array([0,0,-.11*(1+i/k)]); d/=np.linalg.norm(d); P.append(P[-1]+d*l/k)
        tb(p,P,[.0018*(1-.7*i/k) for i in range(k+1)],'folha','#6d7a3c',4,suja=0); g=r.uniform(.75,1.15); s=np.array([-math.sin(a),math.cos(a),0])
        for i in range(2,k):
            u=i/k; w=.062*math.sin(pi*min(1,u*.9+.12))**.8; t=P[i]-P[i-1]; t/=np.linalg.norm(t); up=np.cross(s,t)
            for e in(-1,1): b=P[i]; o=b+s*e*w+t*w*.22-np.array([0,0,w*.30]); h=t*.0065; m_=(b+o)/2; col=lin('#6f9a3f')*g*(.8+.3*u); p.add([b,m_-h*1.1+up*.003,o,m_+h*1.1+up*.003],[(0,1,2,3)],'folha',np.minimum(col,1),[[(0.1,0),(.3,.2),(.5,.4),(.7,.2)]],True,0)
def geranio(p,c,z,seed,flor='#c8262e',n=30):
    r=random.Random(seed)
    for _ in range(n):
        a=r.uniform(0,6.28); q=r.uniform(.02,.13); h=r.uniform(.06,.24); t=np.array([c[0]+q*math.cos(a),c[1]+q*math.sin(a),z+h]); tb(p,curva([(c[0]+q*.25*math.cos(a),c[1]+q*.25*math.sin(a),z-.01),(c[0]+q*.6*math.cos(a),c[1]+q*.6*math.sin(a),z+h*.6),t],4),.0022,'folha','#7d8a4a',5,suja=0); R0=r.uniform(.020,.036); tl=np.array([math.cos(a)*.5,math.sin(a)*.5,1]); tl/=np.linalg.norm(tl); u=np.cross(tl,(0,1,.2)); u/=np.linalg.norm(u); w=np.cross(tl,u); col=lin('#6c9445')*r.uniform(.7,1.15); m=18; vs=[t]+[t+(u*math.cos(k)+w*math.sin(k))*R0*(1+.10*math.cos(k*7))*(.55 if ring==0 else 1)+tl*(.006*math.cos(k*7)*(ring)+(.004 if ring==0 else .012)) for ring in(0,1) for k in np.linspace(.25,6.05,m)]; f=[(0,1+k,2+k) for k in range(m-1)]+[(1+k,1+m+k,2+m+k,2+k) for k in range(m-1)]; cs=np.array([col*1.1]+[col*.7]*m+[col*1.08]*m); p.add(vs,f,'folha',np.minimum(cs,1),[[(.5,.5)]*len(x) for x in f],True,0)
    for _ in range(5):
        a=r.uniform(0,6.28); q=r.uniform(.03,.10); t=np.array([c[0]+q*math.cos(a),c[1]+q*math.sin(a),z+r.uniform(.24,.33)]); tb(p,curva([(c[0],c[1],z),(c[0]+q*.5*math.cos(a),c[1]+q*.5*math.sin(a),z+.14),t],4),.002,'folha','#8a8a55',5,suja=0)
        for k in range(13):
            o=np.array([r.gauss(0,.013),r.gauss(0,.013),r.uniform(0,.018)]); cc=t+o; n_=o+np.array([0,0,.012]); n_/=np.linalg.norm(n_); u=np.cross(n_,(1,.1,.2)); u/=np.linalg.norm(u); w=np.cross(n_,u); vs=[cc];f=[]
            for j in range(5): g=j*1.2566; e=u*math.cos(g)+w*math.sin(g); s=u*math.cos(g+1.57)+w*math.sin(g+1.57); b=len(vs); vs+=[cc+e*.008-s*.0045+n_*.002,cc+e*.0125+n_*.001,cc+e*.008+s*.0045+n_*.002]; f.append((0,b,b+1,b+2))
            p.add(vs,f,'folha',np.minimum(lin(flor)*r.uniform(.8,1.3),1),[[(.5,.5)]*4 for _ in f],True,0)
def jiboia(p,c,z,ramos,seed):
    r=random.Random(seed)
    for P in ramos:
        Q=curva(P,7); tb(p,Q,.0028,'folha','#7c8a45',5,suja=0)
        for i in range(1,len(Q),2): d=np.array([r.uniform(-1,1),r.uniform(-1.2,-.1),r.uniform(-.3,.5)]); e=Q[i]+d/np.linalg.norm(d)*.045; tb(p,[Q[i],(Q[i]+e)/2+np.array([0,0,.008]),e],.0014,'folha','#8a9550',4,suja=0); col=lin('#86a843')*r.uniform(.7,1.2); folha(p,e,(d[0]*.6,d[1]*.6,-.35),r.uniform(.07,.12),r.uniform(.055,.085),.8,np.minimum(col*(np.array([1.5,1.35,1.3]) if r.random()<.2 else 1),1),r.uniform(-.5,.5),7,'coracao',.3)
def babosa(p,c,z,seed,n=16,L=.26):
    r=random.Random(seed)
    for k in range(n): a=k*2.399; l=L*(.55+.5*k/n); folha(p,(c[0]+.012*math.cos(a),c[1]+.012*math.sin(a),z-.01),(math.cos(a),math.sin(a),.55+1.1*(1-k/n)),l,.042,-.55,'#8fab86',0,9,'fita',.9)
def capim(p,c,n,h,seed,cor='#6f8a3a'):
    r=random.Random(seed)
    for _ in range(n): a=r.uniform(0,6.28); folha(p,(c[0]+r.gauss(0,.018),c[1]+r.gauss(0,.018),c[2]-.004),(math.cos(a)*.6,math.sin(a)*.6,1),h*r.uniform(.4,1.2),r.uniform(.003,.006),r.uniform(.4,1.5),lin(cor)*r.uniform(.6,1.2),r.uniform(-1,1),4,'fita',.3)
def roda(p,c,R0=.285,seed=0):   # roda de moto pequena, eixo em Y
    c=np.array(c); 
    def pn(u,v):
        a=2*pi*u; b=2*pi*v; r=.043; q=r*(1+(.09 if abs(((u*62+abs(math.sin(b))*.5)%1)-.5)<.30 and math.cos(b)>.25 else 0)); return c+np.array([math.cos(a)*(R0-r+q*math.cos(b)),q*math.sin(b)*.95,math.sin(a)*(R0-r+q*math.cos(b))])
    gr(p,pn,186,14,'casca','#26262a',suja=1.4); aro=R0-.075; tor(p,[(-.022,aro+.006),(-.020,aro-.004),(-.008,aro-.012),(.008,aro-.012),(.020,aro-.004),(.022,aro+.006)],c,(0,1,0),'cromo','#ffffff',48); tor(p,[(-.045,0),(-.045,.030),(-.030,.040),(.030,.040),(.045,.030),(.045,0)],c,(0,1,0),'zinco','#ffffff',22)
    for k in range(18):
        for s in(-1,1): a=2*pi*(k+.25*s)/18; b=a+.55*s*(1 if k%2 else -1); tb(p,[c+np.array([.036*math.cos(b),s*.026,.036*math.sin(b)]),c+np.array([(aro-.010)*math.cos(a),0,(aro-.010)*math.sin(a)])],.0013,'cromo','#ffffff',4)
def simula(vs,fs,pin,obst,quadros,massa_=.35,dobra=.6,atr=12,esp=.004,auto=True,vel=.0,qual=7):   # pano que cai de verdade
    me=bpy.data.meshes.new('sim'); me.from_pydata([tuple(q) for q in vs],[],fs); o=bpy.data.objects.new('sim',me); sc=bpy.context.scene; sc.collection.objects.link(o); cs=[]
    for v,f in obst: m=bpy.data.meshes.new('ob'); m.from_pydata([tuple(q) for q in v],[],f); m.validate(); b=bpy.data.objects.new('ob',m); sc.collection.objects.link(b); k=b.modifiers.new('c','COLLISION'); b.collision.thickness_outer=.006; b.collision.cloth_friction=atr; cs.append(b)
    g=o.vertex_groups.new(name='pin'); pin and g.add(list(pin),1,'REPLACE'); c=o.modifiers.new('c','CLOTH'); s=c.settings; s.quality=qual; s.mass=massa_; s.tension_stiffness=s.compression_stiffness=25; s.shear_stiffness=12; s.bending_stiffness=dobra; s.air_damping=1.5
    if pin: s.vertex_group_mass='pin'
    k=c.collision_settings; k.use_collision=bool(obst); k.distance_min=esp; k.use_self_collision=auto; k.self_distance_min=esp; k.collision_quality=3; c.point_cache.frame_start=1; c.point_cache.frame_end=quadros; sc.frame_end=quadros
    for f in range(1,quadros+1): sc.frame_set(f)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); r=np.array([tuple(v.co) for v in e.data.vertices]); [bpy.data.objects.remove(q) for q in cs+[o]]; sc.frame_set(1); return r
def pano(p,vs,nu,nv,m,cor,L,H,suja=.6): f=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]; e=ESC[m]; p.add(vs,f,m,cor,[[(L*a/nu/e,H*b/nv/e) for a,b in((i,j),(i+1,j),(i+1,j+1),(i,j+1))] for i in range(nu) for j in range(nv)],True,suja)
def moto(p,c):   # só o que aparece embaixo da capa, e a forma que segura a capa
    x,y,z=c; O=lambda *q:(x+q[0],y+q[1],z+q[2]); roda(p,O(-.63,0,.285)); roda(p,O(.62,0,.285))
    for s in(-1,1): tb(p,[O(-.63,s*.075,.285),O(-.50,s*.085,.62),O(-.44,s*.085,.80)],[.021,.021,.017],'zinco','#ffffff',12); tb(p,[O(.62,s*.085,.285),O(.30,s*.10,.33),O(.12,s*.10,.36)],.016,'ferro','#1d1d20',10); tb(p,[O(.60,s*.12,.33),O(.50,s*.125,.62)],.026,'casca','#1a1a1c',12); [tor(p,[(-.004,.036),(.004,.036)],O(.60-.10*k/7,s*.12+s*.005*k/7,.35+.25*k/7),(-.33,0,1),'cromo','#ffffff',16) for k in range(8)]
    for k in range(9): bx(p,O(-.04,0,.40+.018*k),(.20-.004*k,.20-.004*k,.008),'zinco','#c9c9c9',.002)
    bx(p,O(-.02,0,.30),(.34,.24,.20),'zinco','#bdbdbd',.03); tor(p,[(0,.07),(.012,.075),(.02,.06),(.022,0)],O(.04,-.12,.29),(0,-1,0),'zinco','#d9d9d9',26); tb(p,curva([O(-.12,-.09,.40),O(-.20,-.11,.30),O(-.12,-.14,.20),O(.20,-.155,.20),O(.40,-.150,.26),O(.66,-.150,.33)],6),[.017]*19+[.034]*12 if 0 else .024,'cromo','#ffffff',14); tb(p,[O(.36,-.150,.255),O(.70,-.150,.34)],.036,'zinco','#e0e0e0',16); tb(p,curva([O(.02,-.10,.20),O(.02,-.24,.09),O(.05,-.30,.008)],4),.010,'ferro','#1d1d20',8); bx(p,O(.055,-.305,.006),(.07,.05,.008),'ferro','#1d1d20',.002)
    gr(p,lambda u,v:O(-.63+.325*math.cos(.35+2.1*u),(v-.5)*.13,.285+.325*math.sin(.35+2.1*u)-.018*abs(v-.5)*2),20,5,'casca','#23262b')
    from scipy.spatial import ConvexHull   # a capa cai sobre duas cascas: guidão com a roda da frente, banco com a de trás
    ob=[]
    def el(c,r,n=16): return [(c[0]+r[0]*math.cos(a)*math.sin(b),c[1]+r[1]*math.sin(a)*math.sin(b),c[2]+r[2]*math.cos(b)) for a in np.linspace(0,2*pi,n+1)[:-1] for b in np.linspace(.02,pi-.02,9)]
    for g in((((-.42,0,.98),(.07,.37,.045)),((-.46,0,.82),(.14,.13,.16)),((-.63,0,.42),(.33,.085,.20)),((-.16,0,.80),(.10,.15,.12))),(((-.20,0,.80),(.27,.16,.15)),((.32,0,.76),(.44,.15,.09)),((.72,0,.79),(.17,.12,.07)),((.62,0,.42),(.33,.10,.20)),((.52,-.15,.30),(.26,.075,.09)),((0,0,.42),(.30,.19,.22))),(((-.41,-.33,1.12),(.035,.075,.05)),((-.41,-.31,.98),(.02,.03,.03))),(((-.41,.33,1.12),(.035,.075,.05)),((-.41,.31,.98),(.02,.03,.03)))):
        q=np.array([p_ for c_,r_ in g for p_ in el(O(*c_),r_)]); h=ConvexHull(q); us=np.unique(h.simplices); mp={a:b for b,a in enumerate(us)}; ce=q[us].mean(0); fs=[]
        for t in h.simplices: a,b,c_=q[t]; n_=np.cross(b-a,c_-a); t=t if n_@(a-ce)>0 else t[::-1]; fs.append(tuple(mp[k] for k in t))
        ob.append((q[us],fs))
    ob.append(([(x-3,y-3,z),(x+3,y-3,z),(x+3,y+3,z),(x-3,y+3,z)],[(0,1,2,3)])); return ob
