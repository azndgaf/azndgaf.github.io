"""Costura e simula: python3 roupa_sim.py ela|ele. Sai sim_<nome>.npz com camiseta e casaco: ponto antes e depois, faces, campos das costuras."""
import bpy,numpy as np,sys,time
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
n=sys.argv[1];ELA=n=='ela';T='/home/claude/tmp/ret/';d=np.load(T+f'corpo2_{n}.npz');X,F=d['X'].astype(float),d['F'];nor=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));t0=time.time()
def normais(V,F):
    f=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]]);o=np.zeros_like(V)
    for a in range(3):
        for c in range(F.shape[1]): o[:,a]+=np.bincount(F[:,c],f[:,a],len(V))
    return nor(o)
# o busto esculpido manda onde existe
b=np.load(T+f'base_{n}.npz');k=cKDTree(b['X']);e,i=k.query(X);X=np.where((e<.3)[:,None],X+(b['Q'][i]-b['X'][i])*sm(.3,.0,e)[:,None],X);N=normais(X,F);KB=cKDTree(X)
def cola(p): e,i=KB.query(p,k=3);w=1/(e+.01);w/=w.sum(1,keepdims=True);nn=nor((N[i]*w[...,None]).sum(1));q=(X[i]*w[...,None]).sum(1);return p-nn*((p-q)*nn).sum(1,keepdims=True)
def gola(yn): return lambda p:p[:,1]-np.interp(np.degrees(np.arctan2(np.abs(p[:,0]),p[:,2]+10.)),[0,35,70,100,140,180],yn)
def corta(gs,ymin):
    """guarda as faces onde todo g<0 e leva a borda para cima de g=0"""
    k=np.all([g(X)<.22 for g in gs],0)&(X[:,1]>ymin);Fk=F[k[F].all(1)];
    for _ in range(2):       # tira face pendurada por um ponto só
        c=np.bincount(Fk.ravel(),minlength=len(X));Fk=Fk[(c[Fk]>1).all(1)]
    us=np.unique(Fk);nv=np.full(len(X),-1);nv[us]=np.arange(len(us));Fk=nv[Fk];P=X[us].copy();E=np.sort(np.concatenate([Fk[:,[0,1]],Fk[:,[1,2]],Fk[:,[2,3]],Fk[:,[3,0]]]),1);u,c=np.unique(E,axis=0,return_counts=True);bo=np.unique(u[c==1]);marca=np.full(len(P),-1)
    G=np.stack([g(P[bo]) for g in gs]);qual=np.argmax(G,0);per=G.max(0)>-.9;marca[bo]=np.where(per,qual,-1)
    for _ in range(6):
        for j,g in enumerate(gs):
            m=bo[per&(qual==j)];p=P[m];g0=g(p);gr=np.stack([(g(p+h)-g0)/.05 for h in np.eye(3)*.05],1);p=cola(p-gr*(g0/np.maximum((gr**2).sum(1),.05))[:,None]);P[m]=p
    # beira lisa: anda ao longo da linha até os pontos ficarem espaçados por igual, e a malha de perto acompanha
    be=u[c==1];Ea=u;nb=np.bincount(be.ravel(),minlength=len(P)).astype(float);na=np.bincount(Ea.ravel(),minlength=len(P)).astype(float);bm=np.zeros(len(P),bool);bm[bo]=True;perto=np.zeros(len(P));perto[bo]=1
    for _ in range(5): v=np.zeros(len(P));np.maximum.at(v,Ea[:,0],perto[Ea[:,1]]);np.maximum.at(v,Ea[:,1],perto[Ea[:,0]]);perto=np.maximum(perto,v*.8)
    perto[perto<.3]=0
    for it in range(30):
        def media(e_,q): o=np.zeros_like(P);np.add.at(o,e_[:,0],P[e_[:,1]]);np.add.at(o,e_[:,1],P[e_[:,0]]);return o/np.maximum(q,1)[:,None]
        mb,ma=media(be,nb),media(Ea,na);P=np.where(bm[:,None],np.where((nb>1)[:,None],P*.5+mb*.5,P),P+(ma-P)*(perto*.5)[:,None]);t=perto>0;P[t]=cola(P[t])
        for j,g in enumerate(gs):
            m=bo[per&(qual==j)];p=P[m];g0=g(p);gr=np.stack([(g(p+h)-g0)/.05 for h in np.eye(3)*.05],1);P[m]=p-gr*(g0/np.maximum((gr**2).sum(1),.05))[:,None]
    return P,Fk,marca,u[c==1]
def simula(nome,P0,Fc,colisor,quadros,massa,tra,dob,folga,grosso,pino,auto=True):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.frame_start=1;S.frame_end=quadros;V3=lambda P:np.stack([P[:,0],-P[:,2],P[:,1]],1)/100
    def mk(nm,V,Q_):
        m=bpy.data.meshes.new(nm);m.from_pydata(V3(V).tolist(),[],Q_.tolist());m.update();o=bpy.data.objects.new(nm,m);S.collection.objects.link(o);return o
    for j,(V,Q_) in enumerate(colisor): o=mk(f'c{j}',V,Q_);o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.002;o.collision.thickness_inner=.01;o.collision.cloth_friction=12
    o=mk(nome,P0,Fc);g=o.vertex_groups.new(name='pino')
    for w in np.unique(pino[pino>0]): g.add(np.nonzero(pino==w)[0].tolist(),float(w),'REPLACE')
    m=o.modifiers.new('t','CLOTH');s=m.settings;s.quality=6;s.mass=massa;s.tension_stiffness=s.compression_stiffness=tra;s.shear_stiffness=tra*.4;s.bending_stiffness=dob;s.tension_damping=s.compression_damping=8;s.bending_damping=.6;s.air_damping=2;s.vertex_group_mass='pino';s.shrink_min=-folga;s.time_scale=1.
    c=m.collision_settings;c.distance_min=grosso;c.collision_quality=2;c.use_self_collision=auto;c.self_distance_min=grosso*.9;c.self_friction=4;m.point_cache.frame_end=quadros
    for f in range(1,quadros+1):
        S.frame_set(f)
        if f%5==0: print(nome,len(P0),'quadro',f,'%.0f s'%(time.time()-t0),flush=True)
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;V=np.empty(len(e.vertices)*3,'f4');e.vertices.foreach_get('co',V);V=V.reshape(-1,3)*100;print(nome,len(V),'pontos, andou',np.linalg.norm(V3(P0)*100-V,axis=1).mean().round(2),'cm, %.0f s'%(time.time()-t0));return np.stack([V[:,0],V[:,2],-V[:,1]],1)
o={}
# ---- camiseta: gola redonda com ribana
gc=gola([-21.6,-20.4,-16.2,-14.9,-14.2,-14.1] if ELA else [-19.8,-19.0,-15.6,-14.7,-14.5,-14.5]);P,Fc,mk_,_=corta([gc],-60);Nn=normais(P,Fc);bra=np.abs(P[:,0])-np.interp(P[:,1],[-60,-40,-30,-24],[15,14.5,15.2,16.5]);k=(bra[Fc]<0).all(1);Fc=Fc[k];us=np.unique(Fc);nv=np.full(len(P),-1);nv[us]=np.arange(len(us));Fc=nv[Fc];P,Nn,mk_=P[us],Nn[us],mk_[us]
P0=P+Nn*.45;pin=np.where((P[:,1]<-57)|(np.abs(P[:,0])>np.interp(P[:,1],[-60,-40,-30,-24],[14,13.5,14.2,15.5])),1.,0);pin[mk_==0]=.35
V=simula('camiseta',P0,Fc,[(X,F)],30,.20,14,.8,.022,.0022,pin,False);o.update(t_r=P,t_v=V,t_f=Fc,t_m=mk_,t_g=gc(P))
# ---- casaco aberto na frente
gj=gola([-22.5,-21.3,-16.6,-14.6,-13.4,-13.2] if ELA else [-22.0,-20.8,-16.4,-14.8,-14.0,-13.9]);xo=lambda y:np.interp(y,[-60,-40,-22],[7.6,6.6,5.0] if ELA else [7.8,6.8,5.0]);gf=lambda p:np.where(p[:,2]>-9.,(xo(p[:,1])-np.abs(p[:,0])),-9.)
P,Fc,mk_,E=corta([gj,gf],-59);Nn=normais(P,Fc);sx=np.sign(P[:,0]);dentro=sm(.15,.75,-Nn[:,0]*sx)*sm(-27,-33,P[:,1])*(np.abs(P[:,0])>9);lat=sm(.3,.9,Nn[:,0]*sx)*sm(-27,-33,P[:,1])*(np.abs(P[:,0])<16.5);ea=(1.05+1.0*sm(-24,-40,P[:,1]))*(1-.62*np.maximum(dentro,lat));ea*=1+.35*np.exp(-((P[:,1]+30)/8)**2)*(P[:,2]<-10);P0=P+Nn*ea[:,None]
# molde liso: o pano não copia a dobra da axila, passa por cima dela
Ej=np.sort(np.concatenate([Fc[:,[0,1]],Fc[:,[1,2]],Fc[:,[2,3]],Fc[:,[3,0]]]),1);Ej=np.unique(Ej,axis=0);nj_=np.bincount(Ej.ravel(),minlength=len(P)).astype(float);fixo=np.zeros(len(P),bool);fixo[np.unique(E)]=True
for it in range(90):
    M=np.zeros_like(P0);np.add.at(M,Ej[:,0],P0[Ej[:,1]]);np.add.at(M,Ej[:,1],P0[Ej[:,0]]);M/=nj_[:,None];Q0=P0+(M-P0)*(.6 if it%2==0 else -.42);Q0[fixo]=P0[fixo];e,i=KB.query(Q0,k=3);nn=nor(N[i].mean(1));dd=((Q0-X[i].mean(1))*nn).sum(1);P0=Q0+nn*np.clip(.75-dd,0,.5)[:,None]
# gola: fileiras que sobem e viram; a de fora pousa no ombro
viz={}
for a,c in E: viz.setdefault(a,[]).append(c);viz.setdefault(c,[]).append(a)
nk={p for p in viz if abs(gj(P[[p]])[0])<.30 and P[p,1]>-30}
def anda(p):
    cd=[p]
    while True:
        q=[q for q in viz[cd[-1]] if q in nk and q not in cd]
        if not q: return cd
        cd.append(q[0])
melhor=[]
for p in nk:
    if sum(q in nk for q in viz[p])<=1:
        q=anda(p);melhor=q if len(q)>len(melhor) else melhor
cad=melhor if P[melhor[0],0]>0 else melhor[::-1]
cad=np.array(cad);C=P0[cad];assert len(cad)>100,len(cad);print('gola',len(cad),'pontos',P[cad[0]].round(1),P[cad[-1]].round(1),P[cad[len(cad)//2]].round(1));s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))];s_/=s_[-1];fr=np.abs(s_-.5)*2;for_=C-np.array([0,0,-10.]);for_[:,1]=0;for_=nor(for_);for_=nor(gaussian_filter1d(for_,4,axis=0,mode='nearest'));tan=nor(np.gradient(C,axis=0));AL=1. if ELA else 1.08
perfil=np.array([(0,0),(.8,.02),(1.6,.06),(2.4,.16),(3.0,.40),(3.15,.80),(2.75,1.15),(2.1,1.42),(1.4,1.70),(.7,1.98),(0,2.25),(-.7,2.5),(-1.4,2.8),(-2.1,3.1)])*AL;KC=cKDTree(P0);linhas=[cad];VV=[P0];cont=len(P0);cresce=np.linspace(0,1,len(perfil))
for j,(alt,fora) in enumerate(perfil[1:],1):
    hj=alt*np.interp(fr,[0,.6,1],[1,.92,.70]) if alt>0 else alt;L=C+np.array([0,1.,0])*np.asarray(hj)[...,None]+for_*fora
    if j>5: ab=(j-5)/(len(perfil)-6);L+=tan*(np.where(s_<.5,-1,1)*sm(.80,1.,fr)*ab*1.3)[:,None]+np.array([0,-1.,0])*(sm(.72,1.,fr)*ab*.9)[:,None]
    e,i=KC.query(L);g=((L-P0[i])*Nn[i]).sum(1);
    if j>5: L+=Nn[i]*np.maximum(0,.50-g)[:,None]
    VV.append(L);linhas.append(np.arange(cont,cont+len(L)));cont+=len(L)
gi=np.stack(linhas);Fg=np.concatenate([np.stack([gi[j,:-1],gi[j,1:],gi[j+1,1:],gi[j+1,:-1]],1) for j in range(len(gi)-1)]);
# sentido igual ao do casaco
e0=set(map(tuple,np.concatenate([Fc[:,[0,1]],Fc[:,[1,2]],Fc[:,[2,3]],Fc[:,[3,0]]])))
if (gi[0,0],gi[0,1]) in e0: Fg=Fg[:,::-1]
PA=np.concatenate(VV);FA=np.concatenate([Fc,Fg]);pin=np.where(PA[:,1]<-56.5,1.,0.);pin[cad]=.45;pin[len(P):]=np.repeat(np.interp(np.arange(1,len(perfil)),[1,5,9,13],[.55,.55,.30,.22]),len(cad)).round(2);Vt=o['t_v'];Nt=normais(Vt,o['t_f'])
VA=simula('casaco',PA,FA,[(X+N*.30,F)],34,.5,30,45. if ELA else 28.,.008,.0032,pin,True)
gl=np.zeros((len(PA),2));gl[:]=-1
for j in range(1,len(gi)): gl[gi[j]]=np.stack([np.full(len(cad),j),s_],1)
gl[cad]=np.stack([0*s_,s_],1);R=np.concatenate([P,PA[len(P):]]);o.update(j_r=R,j_p=PA,j_v=VA,j_f=FA,j_m=np.concatenate([mk_,np.full(len(PA)-len(P),-2)]),j_gf=np.concatenate([gf(P),np.full(len(PA)-len(P),-9.)]),j_gg=np.concatenate([gj(P),np.full(len(PA)-len(P),0.)]),j_gl=gl,j_nf=len(Fc),j_nj=len(perfil),j_n=np.concatenate([Nn,np.zeros((len(PA)-len(P),3))]))
np.savez(T+f'sim_{n}.npz',**o)
# prova em barro
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mk(nm,V,Q_,cor,sub=1):
    m=bpy.data.meshes.new(nm);m.from_pydata((np.stack([V[:,0],-V[:,2],V[:,1]],1)/100).tolist(),[],Q_.tolist());m.update();m.shade_smooth();a=bpy.data.objects.new(nm,m);S.collection.objects.link(a);M=bpy.data.materials.new(nm);M.use_nodes=True;M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*cor,1);m.materials.append(M);a.modifiers.new('s','SUBSURF').render_levels=sub
mk('corpo',X,F,(.35,.25,.2),0);mk('camiseta',o['t_v'],o['t_f'],(.6,.6,.6));mk('casaco',VA,FA,(.25,.3,.4))
from mathutils import Vector
def luz(p,e,t): l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=t;a=bpy.data.objects.new('l',l);S.collection.objects.link(a);a.location=p;a.rotation_euler=(Vector((0,0,-.25))-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((-1.1,-1.1,.5),25,.3);luz((1.4,-.4,0),5,.6);w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.2,.2,.2,1);c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.lens=60;S.render.engine='CYCLES';S.cycles.samples=16;S.cycles.use_denoising=True;S.render.resolution_x=520;S.render.resolution_y=560
for v,p in(('f',(.25,-1.35,-.15)),('t',(-.95,-.95,.05))): co.location=p;co.rotation_euler=(Vector((0,.05,-.27))-Vector(p)).to_track_quat('-Z','Y').to_euler();S.render.filepath=T+f's_{n}_{v}.png';bpy.ops.render.render(write_still=True)
