# O varal dele: molde costurado de verdade (frente e costas), pendurado por pregador, solto no vento e no peso da água. Guarda a queda em /tmp/pf/ft
import bpy,math,numpy as np,os,hashlib,cv2; from lib import *
from mathutils import Vector as Vector_
def V_(d): return Vector_(d).to_track_quat("Z","Y").to_euler()
def dentro_(P,q):   # distância com sinal até o contorno; positivo é pano
    P=np.asarray(P,float); d=1e9; s=False; x,y=q
    for a,b in zip(P,np.roll(P,-1,0)):
        e=b-a; w=np.array([x,y])-a; t=max(0,min(1,(w@e)/(e@e))); d=min(d,np.hypot(*(w-e*t)))
        if(a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: s=not s
    return d if s else -d
def arred(P,k=1,raio=.022):   # canto do molde arredondado, sem encurtar o lado
    P=np.asarray(P,float); o=[]
    for a,b,c in zip(np.roll(P,1,0),P,np.roll(P,-1,0)): u,w=a-b,c-b; lu,lw=np.linalg.norm(u),np.linalg.norm(w); q=min(raio,lu*.4,lw*.4); p0,p1=b+u/lu*q,b+w/lw*q; o+=[(1-t)**2*p0+2*t*(1-t)*b+t*t*p1 for t in(0,.33,.67,1)]
    return np.array(o)
def malha_molde(P,h):   # malha triangulada que respeita o contorno (Delaunay com borda)
    from scipy.spatial import Delaunay
    P=np.asarray(P,float); B=[]
    for a,b in zip(P,np.roll(P,-1,0)): n=max(1,int(round(np.linalg.norm(b-a)/h))); B+=[a+(b-a)*i/n for i in range(n)]
    B=np.array(B); keep=[0]; [keep.append(i) for i in range(1,len(B)) if np.linalg.norm(B[i]-B[keep[-1]])>h*.45]; B=B[keep]; x0,y0=P.min(0); x1,y1=P.max(0); G=[]
    for j,y in enumerate(np.arange(y0+h/2,y1,h*.866)):
        for x in np.arange(x0+(h/2 if j%2 else 0),x1,h):
            if dentro_(P,(x,y))>h*.55: G.append((x,y))
    V=np.vstack([B,np.array(G,float).reshape(-1,2)]); t=Delaunay(V); F=[tuple(s) for s in t.simplices if dentro_(P,V[s].mean(0))>1e-4]; cz=lambda a,b:a[0]*b[1]-a[1]*b[0]; F=[tuple(int(i) for i in f) for f in F]; F=[f if cz(V[f[1]]-V[f[0]],V[f[2]]-V[f[0]])>0 else f[::-1] for f in F]; return V,F,len(B)
def veste(nome,P,abre,h,pinos,linha,uvc,p,quadros=70,vento=(.0,.0),massa_=.28,dobra=.25,solta=.02,gira=0.,seed=0,obst=(),topo=None):
    """P: contorno (u, v) com v para baixo a partir do varal; abre(u,v)=True onde a borda fica aberta; pinos: [u] presos; linha(t)->ponto no varal"""
    V,F,nb=malha_molde(P,h); n=len(V); r=np.random.default_rng(seed); seam=np.array([i<nb and not abre(*V[i]) for i in range(n)]); mp=np.where(seam,np.arange(n),-1); k=n; idx=np.arange(n).copy(); vs=list(range(n)); back=np.empty(n,int); nv=[]
    for i in range(n):
        if seam[i]: back[i]=i
        else: back[i]=k; nv.append(i); k+=1
    A=np.vstack([V,V[nv]]); tr=np.r_[np.zeros(n),np.ones(len(nv))]; L=np.array([linha(u) for u in A[:,0]]); d=np.array(linha(1.))-np.array(linha(0.)); d/=np.linalg.norm(d); nn=np.cross(d,(0,0,1)); nn/=np.linalg.norm(nn)
    meio=np.array([0 if (i<n and seam[i]) else 1 for i in range(len(A))]); W=L+np.array([0,0,-1.])*A[:,1:2]+nn*((np.where(tr>0,1,-1)*meio*(.007))+.010*np.sin(A[:,0]*23+seed)*np.minimum(1,A[:,1]*6))[:,None]; FF=F+[tuple(back[j] for j in f[::-1]) for f in F]
    top=[i for i in range(len(A)) if A[i,1]<(topo or h*.8)]; pin=[i for i in top for u in pinos if abs(A[i,0]-u)<h*.9]
    # pregador junta o pano: quem está preso chega um pouco mais perto do vizinho, e o meio afunda
    for i in pin: u=min(pinos,key=lambda q:abs(q-A[i,0])); c=np.mean(pinos); u2=c+(u-c)*(1-solta*2)+(A[i,0]-u); W[i]=np.array(linha(u2))+nn*(.004 if tr[i]>0 else -.004)-np.array([0,0,A[i,1]])
    ch='/tmp/pf/ft/v_'+nome+hashlib.md5((repr(W.round(4).tolist())+repr((quadros,vento,massa_,dobra,gira)+((len(obst),topo) if obst else ()))).encode()).hexdigest()[:8]+'.npy'
    if os.path.exists(ch): R=np.load(ch)
    else:
        sc=bpy.context.scene; sc.use_gravity=True; me=bpy.data.meshes.new('v'); me.from_pydata(W.tolist(),[],FF); o=bpy.data.objects.new('v',me); sc.collection.objects.link(o); g=o.vertex_groups.new(name='pin'); g.add([int(i) for i in pin],1,'REPLACE'); c=o.modifiers.new('c','CLOTH'); s=c.settings; s.quality=8; s.mass=massa_; s.tension_stiffness=s.compression_stiffness=18; s.shear_stiffness=8; s.bending_stiffness=dobra; s.air_damping=1.2; s.vertex_group_mass='pin'; k_=c.collision_settings; k_.use_collision=bool(obst); k_.distance_min=.006; k_.collision_quality=3; k_.use_self_collision=True; k_.self_distance_min=.003; c.point_cache.frame_start=1; c.point_cache.frame_end=quadros; sc.frame_end=quadros; fs=[]
        for ov,of in obst: om=bpy.data.meshes.new('ob'); om.from_pydata([tuple(q) for q in ov],[],of); om.validate(); ob_=bpy.data.objects.new('ob',om); sc.collection.objects.link(ob_); ob_.modifiers.new('c','COLLISION'); ob_.collision.thickness_outer=.008; ob_.collision.cloth_friction=20; fs.append(ob_)
        if vento[0]:
            e=bpy.data.objects.new('w',None); sc.collection.objects.link(e); bpy.context.view_layer.update(); 
            with bpy.context.temp_override(object=e,active_object=e): bpy.ops.object.forcefield_toggle()
            e.field.type='WIND'; e.field.strength=vento[0]; e.field.noise=2.; e.field.seed=seed; e.rotation_euler=V_(vento[1]); fs.append(e)
        for f in range(1,quadros+1): sc.frame_set(f)
        ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); R=np.array([tuple(v.co) for v in ev.data.vertices]); [bpy.data.objects.remove(q) for q in fs+[o]]; sc.frame_set(1); np.save(ch,R); print('caiu',nome,len(R),R.min(0).round(2),R.max(0).round(2),flush=True)
    nb_=[[] for _ in A]; [ (nb_[f[a]].append(f[(a+1)%3]),nb_[f[a]].append(f[(a+2)%3])) for f in FF for a in range(3)]; fx=set(pin)
    for _ in range(2): R=np.array([R[i] if i in fx or i<nb or not nb_[i] else R[i]*.6+R[nb_[i]].mean(0)*.4 for i in range(len(R))])
    # contorno: alisa ao longo da costura, para a borda não sair em degrau
    for _ in range(14):
        B_=R[:nb].copy(); m_=.5*B_+.25*(np.roll(B_,1,0)+np.roll(B_,-1,0))
        for i in range(nb):
            if i not in set(pin) and A[i,1]>.004: R[i]=m_[i]
    p.add(R,FF,'roupa','#ffffff',[[uvc(*A[j],0 if q<len(F) else 1) for j in f] for q,f in enumerate(FF)],True,0); return R,pin,A


def pregador(p,c,d,seed=0,cor='#c2a679'):   # duas pernas de madeira e a mola
    r=random.Random(seed); d=np.array(d,float); d/=np.linalg.norm(d); a=math.atan2(d[1],d[0]); t=r.gauss(0,.10)
    for s in(-1,1): bx(p,np.array(c)+Rz(a)@np.array([0,s*.0058,.012]),(.0095,.0058,.072),'madeira',lin(cor)*r.uniform(.7,1.1),.0012,Rz(a)@Ry(t)@Rx(s*.075),suja=.5)
    tb(p,[np.array(c)+Rz(a)@np.array([.0055*math.cos(q),.0095*math.sin(q),.012+.0012*q/3]) for q in np.linspace(0,12.5,30)],.0007,'zinco','#ffffff',4,suja=0)
def pinta_roupa(S):   # um atlas só, 2048: camiseta, calça, toalha, meias. Costura, desbotado, barra encharcada
    n=2048; R=np.random.default_rng(3); im=np.zeros((n,n,3),'f4'); Y,X=np.mgrid[0:n,0:n].astype('f4'); q=n/2; ru=lambda s,k:cv2.normalize(cv2.GaussianBlur(np.random.default_rng(k).standard_normal((n//4,n//4)).astype('f4'),(0,0),s/4,borderType=cv2.BORDER_REFLECT),None,0,1,cv2.NORM_MINMAX); L=lambda h:lin(h).astype('f4'); lp=lambda x,c,w:np.exp(-((x-c)/w)**2); up=lambda a:cv2.resize(a,(n,n),interpolation=cv2.INTER_CUBIC); a,b=up(ru(90,1)),up(ru(22,2)); alt=np.zeros((n,n),'f4')
    esc=q/1.12; u=(X%q)/esc-.56; v=(Y%q)/esc-.03; cel=(X>=q)*1+(Y>=q)*2; L=lambda h:lin(h).astype('f4'); lp=lambda x,c,w:np.exp(-((x-c)/w)**2)
    im[...]=(L('#5f3733')*(.80+.34*a[...,None])); gola=lp(np.hypot(u/.092,(v+.005)/.088),1.13,.10)*(v<.13); im*=(1-.35*gola[...,None]); 
    jeans=cel==1; fi=.5+.5*np.sin((X*1.0+Y*1.0)*np.pi/2.0); c=L('#46546a')*(.78+.3*b[...,None]); gas=np.clip(1.25*np.exp(-((np.abs(u)-.115)/.055)**2)*np.exp(-((v-.42)/.30)**2)+.5*lp(v,.05,.03),0,1); c=c*(1-gas[...,None])+L('#949ca6')*gas[...,None]; c=c*(.86+.28*fi[...,None]); cost=np.maximum.reduce([lp(np.abs(u),.232-.035*np.clip(v,0,1),.0016),lp(v,.040,.0014)]); c=c*(1-cost[...,None]*.8)+L('#a8753a')*cost[...,None]*.8; bol=np.maximum.reduce([lp(np.hypot((np.abs(u)-.20),(v-.035)/1.25),.095,.0016)*(np.abs(u)<.205)*(v>.04),lp(u,.018,.0016)*(v<.19)*(v>.045),lp(v,.955,.0015)]); c=c*(1-bol[...,None]*.85)+L('#a8753a')*bol[...,None]*.85
    rz=lambda k,a,b:(lambda q:q/q.max())(np.abs(up(cv2.GaussianBlur(np.random.default_rng(k).standard_normal((n//4,n//4)).astype('f4'),(0,0),sigmaX=a,sigmaY=b)))); rb=rz(31,26,7); jo=np.exp(-((v-.55)/.13)**2)+np.exp(-((v-.24)/.07)**2)+.8*np.exp(-((v-.90)/.07)**2)+.25; ru_=np.clip(1-rb*4.5,0,1)*jo; c=c*(1+.25*ru_[...,None]); c=c*(1-.35*lp(np.abs(u),.012+.0*v,.004)*(v>.27))[...,None]; im[jeans]=c[jeans]; alt+=jeans*(fi*.00012+ru_*.0020-bol*.0006)
    am=rz(32,8,24); am2=rz(33,5,7); alt+=(cel==0)*(np.clip(1-am*5,0,1)*.0012+np.clip(1-am2*5,0,1)*.0005)+(cel>=2)*np.clip(1-am*5,0,1)*.0006
    toa=cel==2; c=np.where((np.abs(v%1.)<9)[...,None],L('#c9c2b0'),0)*(.86+.2*b[...,None]); 
    for k,(z,w,h) in enumerate(((.10,.030,'#44606b'),(.16,.008,'#44606b'),(.86,.030,'#44606b'),(.80,.008,'#44606b'),(.50,.004,'#8d3b30'))): m=np.clip((w-np.abs(v-z))/.002,0,1); c=c*(1-m[...,None])+L(h)*(.8+.3*b[...,None])*m[...,None]
    im[toa]=c[toa]; fel=R.random((n,n)).astype('f4'); fel=cv2.GaussianBlur(fel,(0,0),1.4); alt+=toa*(fel-.5)*.004
    mei=cel==3; c=L('#b9b6ad')*(.85+.2*b[...,None]); ca=np.clip((v-.20)/.004,0,1)*0; c=c*(1-lp(v,.03,.012)[...,None]*.7)+L('#7a2f2a')*lp(v,.03,.012)[...,None]*.7; im[mei]=c[mei]
    cam=cel==0; mal=.5+.5*np.sin(X*np.pi/1.5)*np.sin(Y*np.pi/1.9); alt+=cam*mal*.00008+mei*mal*.0002; cs=np.maximum.reduce([lp(v,.678,.0011),lp(v,.684,.0011),lp(np.abs(u)*.80+v*.60,.4555,.0011)]); im*=(1-.45*(cs*cam)[...,None]); es=np.clip((a-.45)*3,0,1); im[cam]*=(1-.10*es[...,None])[cam]
    # úmido: a água desce e junta na barra
    um=np.clip((v-.45)/.45+.8*(b-.5),0,1)*(1-mei*.4); im*=(1-.38*um[...,None]); rug=np.clip(.90-.22*um,.5,1); im=np.clip(im,0,1); s=np.where(im<=.0031308,im*12.92,1.055*im**(1/2.4)-.055); g=lambda k,A:cv2.imwrite(f'{S}T_pf_roupa_{k}.jpg',(np.clip(A,0,1)[...,::-1]*255+.5).astype('u1'),[1,91]); g('cor',s); px=1.12/q; gx=cv2.Sobel(alt,5,1,0)/8/px; gy=cv2.Sobel(alt,5,0,1)/8/px; N=np.dstack([-gx,gy,np.ones_like(gx)]); g('normal',N/np.linalg.norm(N,axis=2,keepdims=True)*.5+.5); g('orm',np.dstack([np.ones_like(rug),rug,rug*0]))
UVR=lambda cel:(lambda u,v,lado:(((u+.56)/1.12+(cel%2))/2,1-(((v+.03)/1.12)+(cel//2))/2))
