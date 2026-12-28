"""Da base CC0 do Blender Studio a um rosto nosso. python3 rosto.py ela|ele [niveis extras 0..2]  -> /home/claude/tmp/<nome>.npz"""
import numpy as np,sys,os,ctypes,bpy
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
A=os.path.dirname(os.path.abspath(__file__));NOME=sys.argv[1];NIV=int(sys.argv[2]) if len(sys.argv)>2 else 0;ELA=NOME=='ela'
# medidas da base que mudam de um para o outro (cm)
K_=dict(ela=dict(boca=-6.92,cx=2.62,su=[-5.95,-5.84,-5.74,-5.95,-6.42,-6.95],sb=[-7.9,-7.84,-7.62,-7.30,-6.95],dy=0,palp=.345,bai=-.50),ele=dict(boca=-7.25,cx=2.98,su=[-6.56,-6.38,-6.28,-6.48,-6.88,-7.25],sb=[-8.15,-8.10,-7.95,-7.65,-7.25],dy=-.35,palp=.215,bai=-.50))[NOME]
d=np.load('/home/claude/tmp/base_%s.npz'%('female' if ELA else 'male'));X=d['X'];F=d['F'];UV=d['uv']
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
fr=np.nonzero((X[:,2]>-1.5)|((X[:,1]<-10.5)&(X[:,2]>-12))|((X[:,1]>6)&(X[:,2]>-9)))[0]
def frente(x,y):
    """ponto da frente da pele em (x,y)"""
    q=fr[np.hypot(X[fr,0]-x,X[fr,1]-y)<.12];return X[q[X[q,2].argmax()]].copy()
def lado(y,z):
    q=np.nonzero((np.abs(X[:,1]-y)<.12)&(np.abs(X[:,2]-z)<.15)&(X[:,0]>0))[0];return X[q[X[q,0].argmax()]].copy()
P=[];D=[]
def meio(y,dy=0,dz=0,dx=0): p=frente(0,y);P.append(p);D.append([dx,dy,dz])
def par(p,dx=0,dy=0,dz=0,ass=(0,0,0)):
    """ass: diferença entre os lados, somada na esquerda dela e tirada na direita"""
    for s in(1,-1): P.append(np.array([p[0]*s,p[1],p[2]]));D.append([dx*s+ass[0],dy+ass[1]*s,dz+ass[2]*s])
# marcos de cada um: ponto da base e quanto anda, em cm
if NOME=='ela':
    # --- linha do meio
    meio(8,-.42,-.12);meio(5,-.20,.04);meio(2.2,0,-.06);meio(.75,-.05,-.10);meio(-.7,0,.10,.03);meio(-1.9,.05,.06,.05);meio(-3.1,.36,-.24,.07);meio(-4.6,.22,-.02,.03)
    meio(-5.75,.27,.06,.02);meio(-6.6,.32,.03,-.01);meio(-7.6,.29,.08,-.02);meio(-8.35,.15,-.02,-.02);meio(-9.7,.14,.04,-.04);meio(-11.0,.40,-.02,-.05)
    # --- pares
    par(frente(1.80,-.10),-.03,-.05,0,(0,.01,0));par(frente(4.80,-.05),.08,.17,-.02,(0,.03,0))             # cantos do olho: de fora mais alto
    par(frente(3.3,.95),0,.05,.0,(0,.03,0));par(frente(3.4,-.75),0,.03,.05)
    par(frente(3.2,2.0),.0,-.14,.10,(0,.06,0));par(frente(5.0,1.7),-.06,-.04,-.04,(0,.05,0));par(frente(1.4,1.9),.0,-.16,.05)  # sobrancelha
    par(frente(1.72,-3.75),-.08,.14,.02,(.03,.02,0));par(frente(.9,-3.0),-.08,.26,-.12)                              # asa e ponta
    par(frente(2.60,-6.92),-.06,.49,.06,(.02,.055,-.02));par(frente(1.4,-5.95),-.05,.25,.05,(0,.02,0));par(frente(1.5,-7.6),-.05,.29,.04)
    par(frente(5.0,-2.1),.0,.16,.10,(0,.05,.03));par(lado(-1.8,-2.6),-.34,.12,.10);par(lado(-1.8,-4.6),-.36,0,0);par(lado(-5.2,-4.4),-.26,.05,0);par(frente(4.6,-5.6),-.28,.10,-.10)       # maçã e cavado
    par(lado(-8.0,-4.0),-.62,.32,.05,(.03,0,0));par(lado(-7.2,-6.0),-.50,.20,.05);par(frente(3.0,-9.6),-.50,.26,-.05);par(frente(1.6,-10.3),-.36,.30,-.03)     # mandíbula e queixo
    par(lado(2.5,-6.0),-.52,-.05,0);par(lado(6.0,-7.5),-.62,-.30,0);par(frente(4.2,5.6),-.34,-.22,-.02);par(frente(3.2,8.4),-.30,-.42,-.10);par(lado(2.5,-1.8),-.24,0,.08)                               # crânio
else:
    # --- linha do meio
    meio(8.5,-.25,-.05);meio(5,-.05,.16);meio(2.0,0,.05);meio(.45,-.02,.02,.02);meio(-1.0,0,.16,.04);meio(-2.1,.02,.10,.07);meio(-3.3,.16,-.06,.05);meio(-4.75,.14,.06,.02)
    meio(-6.4,.33,.05,.0);meio(-7.05,.20,.06);meio(-7.8,.06,.17);meio(-8.6,.08,-.06);meio(-10.0,.0,.20,.03);meio(-11.35,-.06,.08,.04)
    par(frente(1.88,-.45),-.04,.10,.0,(0,-.01,0));par(frente(4.80,-.15),.02,.10,-.06,(0,-.03,0))
    par(frente(3.3,.70),0,.0,.02,(0,.03,0));par(frente(3.4,-.85),0,.06,.03)
    par(frente(3.2,1.9),.0,-.04,.12,(0,-.05,0));par(frente(5.0,1.6),.05,.02,.02,(0,-.04,0));par(frente(1.4,1.7),.0,-.08,.12)
    par(frente(1.85,-4.05),.02,.06,.02,(.03,-.02,0));par(frente(.95,-3.3),.0,.10,-.04)
    par(frente(2.95,-7.25),-.27,.33,.0,(-.02,-.075,.02));par(frente(1.4,-6.6),-.03,.27,.08,(0,.02,0));par(frente(1.6,-7.9),-.05,.17,.05)
    par(frente(5.1,-2.3),.10,.10,.12,(0,-.02,.02));par(lado(-1.8,-2.6),.0,.05,.08);par(frente(4.6,-5.8),-.20,.05,-.16)
    par(lado(-8.4,-4.2),.10,-.02,.10,(.03,0,0));par(lado(-7.6,-6.2),.16,-.05,0);par(frente(3.0,-10.0),.10,-.02,.12);par(frente(1.6,-10.8),.08,-.04,.12)
    par(lado(2.5,-6.0),-.34,0,0);par(lado(6.0,-7.5),-.34,-.10,0);par(lado(2.5,-1.8),-.18,0,.06);par(frente(4.2,5.6),-.10,-.10,.06)
for y,z_ in((9,-15),(3,-17.2),(-3,-15.5)):
    q=np.nonzero((np.abs(X[:,1]-y)<.2)&(np.abs(X[:,0])<.2))[0]
    if len(q):P.append(X[q[X[q,2].argmin()]].copy());D.append([0,0,0])
for yy in(-14,-18,-24): meio(yy);par(frente(3.5,yy))
par(lado(-14,-7.5));par([17,-19,-7]);
P=np.array(P);D=np.array(D,float);_,iu=np.unique(P.round(2),axis=0,return_index=True);P=P[iu];D=D[iu];K=cdist(P,P)+np.eye(len(P))*.10;P1=np.c_[np.ones(len(P)),P]
w=np.linalg.solve(np.block([[K,P1],[P1.T,np.zeros((4,4))]]),np.r_[D,np.zeros((4,3))])
def campo(Y): return np.concatenate([cdist(Y[i:i+20000],P)@w[:len(P)]+np.c_[np.ones(len(Y[i:i+20000])),Y[i:i+20000]]@w[len(P):] for i in range(0,len(Y),20000)])*sm(-24,-13,Y[:,1])[:,None]
def pinc(Y,c,r,v,s=True,e=1.,dd=1.):
    o=np.zeros_like(Y)
    for k,f in((1,e),(-1,dd)) if s else ((1,1.),): o+=f*np.exp(-1.4*(((Y-np.array([c[0]*k,c[1],c[2]]))/np.array(r))**2).sum(1))[:,None]*np.array([v[0]*k,v[1],v[2]])
    return o
Q=X+campo(X)
z=lambda x,y:frente(x,y)[2]
if ELA:
    Q+=pinc(X,[4.9,-1.9,z(4.9,-1.9)],[2.0,1.25,2.2],[.05,.03,.07],e=1.06,dd=.96)      # osso da maçã
    Q+=pinc(X,[4.4,-4.6,z(4.4,-4.6)],[1.6,1.9,2.0],[-.04,0,-.05])
    Q+=pinc(X,[0,-1.0,z(0,-1.0)],[.42,.75,.9],[.01,0,.035],False)                      # giba leve do nariz
    Q+=pinc(X,[0,-7.35,z(0,-7.35)],[1.5,.42,1.],[0,0,.05],False)+pinc(X,[.65,-6.25,z(.65,-6.25)],[.8,.32,1.],[0,0,.08])
    Q+=pinc(X,[.34,-5.25,z(.34,-5.25)],[.17,.62,.7],[0,0,.060])+pinc(X,[0,-5.25,z(0,-5.2)],[.20,.62,.7],[0,0,-.055],False)
    Q+=pinc(X,[0,-9.6,z(0,-9.6)],[.28,.7,.8],[0,0,-.025],False)                       # sinal de furinho
    Q+=pinc(X,[3.4,1.25,z(3.4,1.35)],[1.45,.42,.9],[0,-.21,.09],e=1.08,dd=.94)          # prega da pálpebra um pouco mais cheia de um lado
    Q+=pinc(X,[2.95,-7.2,z(2.95,-7.2)],[.45,.5,.8],[.02,0,-.06],e=1.3,dd=.8)         # covinha do canto da boca
    Q+=pinc(X,[3.3,.60,z(3.3,.72)],[1.25,.24,.8],[0,-.15,.015],e=1.12,dd=.88)+pinc(X,[3.35,-.55,z(3.35,-.66)],[1.2,.22,.8],[0,.045,.0])
else:
    Q+=pinc(X,[0,-1.2,z(0,-1.2)],[.5,.9,.9],[.05,0,.05],False)                              # dorso com desvio pequeno
    Q+=pinc(X,[2.6,1.55,z(2.6,1.6)],[1.7,.5,1.2],[0,-.05,.10],e=1.1,dd=.95)                  # osso da sobrancelha
    Q+=pinc(X,[4.6,-5.0,z(4.6,-5.0)],[1.5,1.8,1.8],[-.07,0,-.09])+pinc(X,[0,-10.3,z(0,-10.3)],[1.5,.9,1.],[0,0,.10],False)
    Q+=pinc(X,[0,-10.1,z(0,-10.1)],[.22,.8,.8],[0,0,-.04],False)
    Q+=pinc(X,[3.4,.95,z(3.4,1.0)],[1.4,.40,.9],[0,-.16,.08],e=1.0,dd=1.15)                  # pálpebra um pouco caída
    Q+=pinc(X,[.36,-5.7,z(.36,-5.7)],[.18,.62,.7],[0,0,.075])+pinc(X,[0,-5.75,z(0,-5.7)],[.21,.62,.7],[0,0,-.042],False)
    # lábio dele com volume no meio: gota no de cima, dois gomos no de baixo, arco com dois picos
    Q+=pinc(X,[0,-6.95,z(0,-6.95)],[.42,.30,.8],[0,-.07,.10],False)+pinc(X,[.60,-7.72,z(.6,-7.72)],[.62,.34,.9],[0,-.02,.12])+pinc(X,[.52,-6.38,z(.52,-6.38)],[.30,.22,.8],[0,.09,.02])+pinc(X,[0,-6.40,z(0,-6.40)],[.22,.20,.8],[0,-.05,-.01],False)
    Q+=pinc(X,[0,-12.6,frente(0,-12.6)[2]],[.9,.8,1.6],[0,0,.22],False)                       # pomo
# pescoço mais fino, com o esterno e a base no lugar
kn=(sm(-9.5,-13,X[:,1]+np.clip(-X[:,2]-3,0,8)*.35)*sm(-20.5,-16.5,X[:,1])*sm(9.5,6.5,np.abs(X[:,0])))[:,None];Q[:,[0]]*=1-(.20 if ELA else .03)*kn;Q[:,[2]]+=(-7.5-Q[:,[2]])*.05*kn
# pescoço de gente: esternocleidomastóideo, fúrcula, clavícula e a cova acima dela
def corda(pts,rr,h,ini=.0,fim=.0):
    pts=[np.array([x_,y_,frente(x_,y_)[2]]) if len(p_)==2 else np.array(p_,float) for p_ in pts for x_,y_ in[p_[:2]]];Y=X*[1,1,1];Y=np.c_[np.abs(X[:,0]),X[:,1:]];dm=np.full(len(X),99.);am=np.zeros(len(X));n_=len(pts)-1
    for k_,(a_,b_) in enumerate(zip(pts[:-1],pts[1:])):
        dd=b_-a_;t=np.clip(((Y-a_)@dd)/(dd@dd),0,1);e_=np.linalg.norm(Y-a_-t[:,None]*dd,axis=1);u_=(k_+t)/n_;k=e_<dm;dm[k]=e_[k];am[k]=(sm(0,ini,u_[k]) if ini else 1)*(sm(1,1-fim,u_[k]) if fim else 1)
    return h*am*np.exp(-(dm/rr)**2)
nx=np.zeros_like(X);fx_=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]])
for i_ in range(3):
    for j_ in range(4): nx[:,i_]+=np.bincount(F[:,j_],fx_[:,i_],len(X))
nx/=np.linalg.norm(nx,axis=1,keepdims=True)+1e-9;dc=0 if ELA else -.9;f_=.85 if ELA else 1.25
ecm=[(6.3,-8.6,-8.8),(5.0,-11.2,-7.4) if ELA else (5.6,-11.2,-7.2),(3.9,-13.6),(2.5,-16.1+dc*.5),(1.15,-18.5+dc)];cla=[(1.5,-19.3+dc),(3.6,-19.5+dc),(6.0,-18.9+dc),(8.8,-18.2+dc)]
rel=corda(ecm,.62,.27*f_,.25,.0)+corda([(p_[0]-1.0,)+tuple(p_[1:2]) for p_ in ecm[2:]],.50,-.13*f_,.2,.2)+corda([(2.8,-17.7+dc),(1.7,-18.6+dc)],.30,.10*f_)+corda(cla,.42,.30*f_,.0,.15)+corda([(3.2,-18.2+dc),(5.6,-17.6+dc)],.70,-.30*f_,.2,.2)+corda([(2.5,-20.6+dc),(6.0,-20.1+dc)],.7,-.12*f_,.2,.3)
rel+=-.30*f_*np.exp(-(X[:,0]/.62)**2-((X[:,1]+18.7-dc)/.62)**2)*(X[:,2]>-8)+.10*f_*np.exp(-(X[:,0]/.75)**2-((X[:,1]+14.6)/2.2)**2)*(X[:,2]>-7)
Q+=nx*rel[:,None]
# orelha menor e mais junto da cabeça
ko=sm(6.75,7.5,np.abs(X[:,0]))*sm(-6.6,-5.4,X[:,1])*sm(1.9 if not ELA else 1.2,.9 if not ELA else .2,X[:,1])*sm(-4.6,-5.8,X[:,2])*sm(-11.5,-10,X[:,2]);ko=ko[:,None];ex=np.abs(Q[:,[0]])-6.9
Q[:,[0]]-=np.sign(Q[:,[0]])*np.clip(ex,0,9)*(.26 if ELA else .20)*ko;Q[:,1:]+=(np.array([-2.5,-7.6])-Q[:,1:])*.075*ko
def olho(k):
    v=d[k];c=v.mean(0);return v+campo(c[None])[0]
OL=[olho('eL'),olho('eR')]
# olho um pouco maior: globo e pele em volta crescem juntos
for i_,v in enumerate(OL):
    c=v.mean(0);w=sm(2.7,.9,np.linalg.norm(Q-c,axis=1))[:,None];f_=.065 if ELA else .035;Q=c+(Q-c)*(1+f_*w);OL[i_]=c+(v-c)*(1+f_)
# pálpebra de cima desce até cobrir um pedaço da íris, medida no centro do olho; depois a pele passa por fora do globo e da córnea
RG=[np.linalg.norm(v-v.mean(0),axis=1).mean() for v in OL]
def borda(c,R,s_,cima):
    q=Q-c;dd=np.linalg.norm(q,axis=1);k=(np.abs(q[:,0])<.14)&(q[:,2]>.6)&(dd<R+.17)&((q[:,1]>0)==cima);return (q[k,1].min() if cima else q[k,1].max())
for v,R,s_ in zip(OL,RG,(1,-1)):
    c=v.mean(0);b0=borda(c,R,s_,True);b1=borda(c,R,s_,False);dy=K_['palp']+.03*s_-b0
    q=Q-c;lx=q[:,0]/1.35;m=np.clip(1-lx**2,0,1)*np.where(q[:,1]>b0-.05,np.exp(-((q[:,1]-b0)/.42)**2),0)*(q[:,2]>-.2)*sm(R+.9,R+.3,np.linalg.norm(q,axis=1));Q[:,1]+=dy*m
    q=Q-c;m=np.clip(1-(q[:,0]/1.35)**2,0,1)*np.where(q[:,1]<b1+.05,np.exp(-((q[:,1]-b1)/.38)**2),0)*(q[:,2]>-.2)*sm(R+.9,R+.3,np.linalg.norm(q,axis=1));Q[:,1]+=(K_['bai']-b1)*m       # a de baixo encosta na íris
    q=Q-c;dd=np.linalg.norm(q,axis=1);n_=q/dd[:,None];th=np.arccos(np.clip(n_[:,2],-1,1));Rc=R+.02+.085*np.exp(-(th/.52)**4);m=(n_[:,2]>.45)&(dd>R-.25)&(dd<Rc)&(np.abs(q[:,0])<1.25);Q[m]=c+n_[m]*Rc[m][:,None]
    nq=np.zeros_like(Q);fn=np.cross(Q[F[:,2]]-Q[F[:,0]],Q[F[:,3]]-Q[F[:,1]])
    for i_ in range(3):
        for j_ in range(4): nq[:,i_]+=np.bincount(F[:,j_],fn[:,i_],len(Q))
    q=Q-c;dd=np.linalg.norm(q,axis=1);n_=q/dd[:,None];nq/=np.linalg.norm(nq,axis=1,keepdims=True)+1e-9;m=((nq*n_).sum(1)<-.35)&(n_[:,2]>.2)&(dd<R+.22)&(np.abs(q[:,0])<1.2);Q[m]=c+n_[m]*(R-.10)          # o avesso da pálpebra fica escondido atrás do globo
    print('pálpebra',s_,'cima %.2f -> %.2f'%(b0,borda(c,R,s_,True)),'baixo %.2f'%b1,'íris vai de -.58 a .58')
# pálpebra encosta no globo nos cantos; carúncula no canto de dentro
CAR=[]
for v,s_ in zip(OL,(1,-1)):
    c=v.mean(0);R=np.linalg.norm(v-c,axis=1).mean();q=Q-c;dd=np.linalg.norm(q,axis=1);lx=q[:,0]*s_;we=sm(.75,1.12,lx)*sm(R+.75,R+.15,dd)*sm(.75,.35,np.abs(q[:,1]))*(q[:,2]>-.6)
    alvo=np.minimum(dd,R+.015+np.clip(dd-R,-.3,9)*.45);Q+=q/dd[:,None]*((alvo-dd)*we)[:,None]
    m=np.nonzero((np.abs(Q[:,0]*s_-1.80)<.10)&(np.abs(Q[:,1]+.14)<.14)&(Q[:,2]>-1))[0];p0=Q[m].mean(0) if len(m) else np.array([1.8*s_,-.14,.6]);print('canto',p0.round(2),len(m),'olho',c.round(2),round(R,3))
    CAR.append(np.array([p0[0]+.20*s_,p0[1]-.0,p0[2]-.27]))
# --- malha mais densa
me=bpy.data.meshes.new('e');sel=X[F][:,:,1].min(1)>-30;F2=F[sel];U2=UV[sel];us=np.unique(F2);nv=np.full(len(X),-1);nv[us]=np.arange(len(us))
me.vertices.add(len(us));me.vertices.foreach_set('co',Q[us].astype('f4').ravel());me.loops.add(len(F2)*4);me.loops.foreach_set('vertex_index',nv[F2].astype('i4').ravel());me.polygons.add(len(F2));me.polygons.foreach_set('loop_start',np.arange(0,len(F2)*4,4,dtype='i4'));me.update();ul=me.uv_layers.new(name='u');ul.data.foreach_set('uv',U2.astype('f4').ravel())
a=me.attributes.new('ref','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',X[us].astype('f4').ravel())
ob=bpy.data.objects.new('e',me);bpy.context.scene.collection.objects.link(ob)
if NIV: m=ob.modifiers.new('s','SUBSURF');m.levels=NIV;m.uv_smooth='NONE'
e=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;n=len(e.vertices);V=np.empty(n*3,'f4');e.vertices.foreach_get('co',V);V=V.reshape(-1,3);N=np.empty(n*3,'f4');e.vertices.foreach_get('normal',N);N=N.reshape(-1,3);r=np.empty(n*3,'f4');e.attributes['ref'].data.foreach_get('vector',r);r=r.reshape(-1,3);L=np.empty(len(e.loops),'i4');e.loops.foreach_get('vertex_index',L);L=L.reshape(-1,4);uvd=np.empty(len(L)*8,'f4');e.uv_layers[0].data.foreach_get('uv',uvd);uvd=uvd.reshape(-1,4,2)
# --- detalhe, sempre no quadro da base (r), que não muda se o rosto mudar
C_=ctypes.CDLL('/home/claude/tmp/ruido.so');pt=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def gr(p,s=1): p=np.ascontiguousarray(p,'f4');o=np.empty(len(p),'f4');C_.grad(len(p),pt(p),pt(o),s);return o
def cel(p,s=1): p=np.ascontiguousarray(p,'f4');o=[np.empty(len(p),'f4') for _ in range(3)];C_.cel(len(p),pt(p),*[pt(q) for q in o],s);return o
x,y,zz=r.T;ax=np.abs(x);H=np.zeros(n,'f4');cab=sm(-12.2,-10.8,y+np.clip(-zz-1,0,6)*.6);dent=(zz<0)&(ax<1.2)&(y<-3)&(y>-9)
su=np.interp(ax,np.array([0,.3,.6,1.2,1.9,2.62])*K_['cx']/2.62,K_['su']);sb=np.interp(ax,np.array([0,.8,1.5,2.1,2.62])*K_['cx']/2.62,K_['sb'])
lab=sm(-.05,.06,su-y)*sm(-.05,.06,y-sb)*(ax<K_['cx']+.04)*(zz>(1.2 if ELA else .8));seco=1-lab
wz=gr(r*1.1,3);lin=np.sin((x*5.0+wz*.9+gr(r*.9,5)*1.3)*2*np.pi*.95)*.5+np.sin((x*9.7+gr(r*1.3,8)*1.6+y*.5)*2*np.pi)*.3
forca=np.clip(.55+1.1*gr(r*np.array([1.3,1.6,1]),41),.38,1.0)
H+=lab*(-.0092*forca*np.clip(lin*.6+gr(r*np.array([6,1.6,2.5]),9)*2.2+gr(r*np.array([11,3.4,4]),19)*1.2,-.5,1.2)*sm(.02,.35,np.minimum(su-y,y-sb))*sm(2.45,1.7,ax)*np.where(y<K_['boca']+.12,1.15,.85))
bor=np.minimum(np.abs(su-y),np.abs(y-sb));H+=.011*np.exp(-((bor)/.075)**2)*(zz>1.0)*(ax<2.4)*np.where(np.abs(su-y)<np.abs(y-sb),1.,.55)   # filete da borda
def sulco(pts,rr,h):
    o=np.zeros(n,'f4');pts=np.array(pts,float)
    dm=np.full(n,9.,'f4')
    for a_,b_ in zip(pts[:-1],pts[1:]): dd=b_-a_;t=np.clip(((ax-a_[0])*dd[0]+(y-a_[1])*dd[1])/(dd@dd),0,1);dm=np.minimum(dm,np.hypot(ax-a_[0]-t*dd[0],y-a_[1]-t*dd[1]))
    return h*np.exp(-(dm/rr)**2)*(zz>-3)
H+=sulco([[1.98,-3.9+K_['dy']],[2.35,-4.7+K_['dy']],[2.95,-5.8+K_['dy']],[3.25,-6.6+K_['dy']]],.30,-.030 if ELA else -.042)*np.where(x>0,1.12,.9)       # bigode chinês, de leve
H+=sulco([[1.85,-.55],[2.3,-1.05],[2.9,-1.45]],.22,-.018)                                       # olheira
an=lambda sx,sy,s:gr(np.stack([x*sx,y*sy,zz*sx],1),s)
H+=(.0065 if ELA else .0095)*an(.55,3.3,11)*sm(1.6,3.2,y)*sm(8.5,6,y)*(ax<5.5)
for yr,am in((3.5,.010),(4.4,.012),(5.3,.008)): H-=am*(.7 if ELA else 1.5)*np.exp(-((y-yr-.25*np.cos(ax*.7)-.22*gr(r*np.array([.6,.1,.3]),int(yr*10)))/.075)**2)*np.clip(.35+1.6*gr(np.stack([x*.45,y*0+yr,zz*0],1),77),0,1)*sm(5,3.4,ax)*(zz>-3)                                       # testa
pal=sm(1.55,1.15,y)*sm(-1.7,-1.0,y)*sm(1.35,1.8,ax)*sm(5.6,4.9,ax)*(zz>-2.5);H+=pal*(.0030*an(1.3,8,12)+.0020*an(3,16,13)+.0022*gr(r*9,15)) # pálpebra
le=np.arctan2(y+.05,ax-3.9);H+=-.0060*np.clip(np.sin(le*15+gr(r*1.5,14)*2),0,1)*sm(4.75,5.1,ax)*sm(6.3,5.4,ax)*sm(1.1,.5,np.abs(y+.15))*(zz>-3)
for y0,am,fa,se in((-13.3,.020,0,61),(-15.6,.015,.6,62)):
    q=gr(np.stack([x*.5,y*0+se,zz*.3],1),se);H-=am*np.exp(-((y-y0+.45*np.cos(x*.42+fa)+.45*q)/.24)**2)*np.clip(.5+1.6*gr(np.stack([x*.35,y*0,zz*.35],1),se+5),0,1)*(zz>-8)*sm(5.5,2,ax)
H+=.011*gr(r*.75,21)+.0065*gr(r*2.1,22)+.0052*gr(r*5.,23)*seco+.0046*gr(r*9.5,24)*seco                                     # pele nunca é lisa
sx=[1.15,1.7,2.6,3.6,4.6,5.45];ey=np.interp(ax,sx,[1.72,1.92,2.18,2.40,2.36,1.98])+np.where(x>0,.07,-.02);lg=np.interp(ax,sx,[.20,.33,.31,.25,.17,.05]);sob=np.exp(-((y-ey)/lg)**4)*sm(1.0,1.35,ax)*sm(5.6,5.0,ax)*(zz>-3)
tx=np.linspace(1,5.7,200);G=np.cumsum(np.interp(tx,[1.1,1.5,2.1,3,4.4,5.5],[2.6,1.6,.75,.30,.06,-.10]))*(tx[1]-tx[0]);dy_=(y-ey)/np.maximum(lg,.05)
fv=(y-ey)-np.interp(ax,tx,G)*(1-.45*np.clip(dy_,-.4,1));uu=ax+.4*y
H+=.25*sob*(.012+.052*np.clip(gr(np.stack([uu*1.1,fv*9,zz*0],1),51)+.7*gr(np.stack([uu*1.9,fv*17,zz*0],1),52),-.4,.75))
if NIV:
    nar=np.exp(-((ax/1.9)**2+((y+3.0)/1.6)**2))*(zz>1.0);boc=sm(5.2,2.0,ax)*sm(-6.0,-2.0,y)*sm(.0,-1.2,y)*(zz>-1);tes=sm(1.8,3.,y)*sm(5.5,3,ax);po=np.clip(.42+.75*nar+.40*boc+.18*tes+.15*sm(-7.5,-9,y),0,1.25)*cab*seco*(1-pal*.75)
    f1,f2,i_=cel(r*11.5,31);H-=po*(.0125*(.35+.65*i_))*np.exp(-(f1/.30)**2)*(i_>.15)              # poro, uns 0,9 mm de passo
    f1,f2,i_=cel(np.stack([x*17,y*15,zz*17],1),33);H-=.0022*np.exp(-((f2-f1)/.14)**2)*seco*sm(-26,-16,y)*(.6+.6*cab)   # malha fina entre os poros
    H+=.0016*gr(r*24,34)*seco
S=V+N*H[:,None]
np.savez('/home/claude/tmp/%s.npz'%NOME,V=S.astype('f4'),F=L,ref=r,uv=uvd,H=H.astype('f4'),eL=OL[0],eR=OL[1],eF=d['eF'],P=P,D=D,car=np.array(CAR),baixo=Q.astype('f4'));print(NOME,n,'vértices',len(L)*2,'triângulos; deslocamento de forma médio %.2f máx %.2f cm'%(np.linalg.norm(Q-X,axis=1)[X[:,1]>-11].mean(),np.linalg.norm(Q-X,axis=1).max()))
