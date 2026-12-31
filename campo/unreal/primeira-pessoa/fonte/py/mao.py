"""Mão que fecha por contato. Tudo no espaço da arma (mm, x frente, y esquerda, z cima)."""
import bpy,numpy as np,json,base64,os; from mathutils.bvhtree import BVHTree; from scipy.optimize import least_squares; from scipy.spatial.transform import Rotation as Ro; from scipy.ndimage import map_coordinates
z=np.load('/home/claude/pov/osso.npz'); X=z['X']*10; F=z['F']; W=z['W']; N=[str(a) for a in z['N']]; H=z['H']*10; T=z['T']*10; P=z['P']; nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
K=['polegar','indicador','medio','anelar','minimo']; IM=N.index('mao'); H0=H[IM].copy()
l=np.load('/tmp/pv/linhas.npz'); TH=dict(zip(K,[92,15,22,10,-17])); VN=l['N']
u_h=nor(T[IM]-H0); row=H[N.index('minimo_a')]-H[N.index('indicador_a')]; row=nor(row-u_h*(row@u_h)); dor=np.cross(row,u_h); DM=z['DM']; sinal=np.sign(dor@DM); dor=dor*sinal      # moldura da mão: dedos, indicador->mínimo, dorso
AX={}; LEQUE={}      # eixos: a base dobra em torno da fileira de nós; o meio e a ponta, no mesmo plano, depois de tirar o leque da mão aberta
CONV=dict(indicador=-3.,medio=1.,anelar=7.,minimo=15.)      # graus: os dedos fechados apontam para o mesmo ponto do pulso
def gira(v,e,a): return Ro.from_rotvec(np.asarray(e)*a).apply(v)
sg=1.
for k in K:
    P_=l[k]*10; ax=nor(P_[1]-P_[8]); e1=nor(np.array([1.,0,.1])-ax*(ax@np.array([1.,0,.1]))); e2=np.cross(ax,e1); a=np.radians(TH[k]); d=e1*np.cos(a)+e2*np.sin(a)
    if k=='polegar':
        for s in 'abc': i=N.index(k+'_'+s); dr=nor(T[i]-H[i]); do=nor(d-dr*(d@dr)); AX[i]=(np.cross(do,dr),do,dr)
        continue
    i=N.index(k+'_a'); dr=nor(T[i]-H[i]); LEQUE[k]=np.arctan2(np.cross(u_h,dr)@dor,(dr@u_h)); eixo=np.cross(dor,u_h); eixo=gira(eixo,dor,np.radians(CONV[k])); AX[i]=(eixo,dor,dr)
    ev=gira(eixo,dor,LEQUE[k])      # o mesmo eixo, visto no dedo aberto
    for s in 'bc': i=N.index(k+'_'+s); dr=nor(T[i]-H[i]); e=nor(ev-dr*(ev@dr)); AX[i]=(e,np.cross(dr,e),dr)
MAOS=[IM]+[N.index(k+'_'+s) for k in K for s in 'abc']
def quats(p):
    """p: 6 da raiz + 4 por dedo (dobra a, abre, dobra b, dobra c) + 5 do polegar (dobra a, abre, gira, dobra b, dobra c)"""
    R={}; R['raiz']=(p[:3],Ro.from_rotvec(p[3:6])); j=6
    for k in K:
        a,b,c=[N.index(k+'_'+s) for s in 'abc']
        if k=='polegar': f,ab,tw,g,h=p[j:j+5]; j+=5; R[a]=Ro.from_rotvec(AX[a][1]*ab)*Ro.from_rotvec(AX[a][2]*tw)*Ro.from_rotvec(AX[a][0]*f)
        else: f,ab,g,h=p[j:j+4]; j+=4; R[a]=Ro.from_rotvec(AX[a][0]*f)*Ro.from_rotvec(AX[a][1]*(ab-LEQUE[k]))
        R[b]=Ro.from_rotvec(AX[b][0]*g); R[c]=Ro.from_rotvec(AX[c][0]*h)
    return R
def fk(p):
    R=quats(p); M=np.zeros((len(N),3,4)); t,r=R['raiz']; A=r.as_matrix(); M[:,:,:3]=np.eye(3); M[IM,:,:3]=A; M[IM,:,3]=t-A@H0
    for i in MAOS[1:]:
        q=M[P[i]]; r=R[i].as_matrix(); A=q[:,:3]@r; M[i,:,:3]=A; M[i,:,3]=q[:,:3]@H[i]+q[:,3]-A@H[i]
    for i in range(len(N)):
        if i not in MAOS: M[i]=M[IM]
    return M
def pele(M,x,w): return np.einsum('vb,bij,vj->vi',w,M[:,:,:3],x)+w@M[:,:,3]
# ---- obstáculo em grade
class Grade:
    def __init__(s,V,Fc,o,n,h):
        s.o=np.array(o,float); s.h=h; s.n=n; b=BVHTree.FromPolygons(V.tolist(),Fc.tolist()); g=np.stack(np.meshgrid(*[np.arange(k)*h+q for k,q in zip(n,o)],indexing='ij'),-1).reshape(-1,3); d=np.empty(len(g),'f4')
        for i,c in enumerate(g):
            r=b.find_nearest(c,30.)
            if r[0] is None: d[i]=30; continue
            e=c-np.array(r[0]); d[i]=r[3]*(1 if e@np.array(r[1])>=0 else -1)
        s.d=d.reshape(n)
    def __call__(s,x): return map_coordinates(s.d,((x-s.o)/s.h).T,order=1,mode='nearest')
def v9(pecas):
    j=json.loads(open('/home/claude/campo-repo/campo/armas/gecko-g9/ver/malha.js').read().split('=',1)[1].rstrip().rstrip(';')); V=[];I=[];q=0
    for n in pecas:
        m=j[n]; v=np.frombuffer(base64.b64decode(m['v']),'i2').reshape(-1,14)[:,:3]/32767*m['e']+np.array(m['c']); i=np.frombuffer(base64.b64decode(m['i']),'u2').reshape(-1,3).astype(int)
        if n=='gatilho': v=v
        V.append(v); I.append(i+q); q+=len(v)
    return np.concatenate(V),np.concatenate(I)
# ---- pontos da mão
Wm=W[:,MAOS].sum(1); rng=np.random.default_rng(4); cand=np.nonzero((Wm>.35))[0]; S=rng.choice(cand,3600,replace=False); dono=W.argmax(1)
def polpa(nome,frac=(.25,.95),lim=.55):      # pele do lado da palma nesse osso
    i=N.index(nome); a,b=H[i],T[i]; t=((X-a)@(b-a))/((b-a)@(b-a)); m=(dono==i)&(t>frac[0])&(t<frac[1])&((VN@AX[i][1])<-lim); return np.nonzero(m)[0]
def palma(cu,cr,raio):      # disco na palma, em mm da moldura da mão
    c=H0+u_h*cu+row*cr; q=(X-c); r=np.hypot(q@u_h,q@row); return np.nonzero((r<raio)&((VN@dor)<-.4)&(dono==IM))[0]
# dobra que a mão parada já tem, para falar em ângulo de verdade
REP={}
for k in K[1:]:
    a,b,c=[N.index(k+'_'+q) for q in 'abc']; g=lambda x,y,i:np.arctan2(np.cross(x,y)@AX[i][0],x@y); REP[k]=(g(u_h,gira(AX[a][2],dor,-LEQUE[k]),a),g(AX[a][2],AX[b][2],b),g(AX[b][2],AX[c][2],c))
def natural(p,alvo,w=1.):
    """Lei da mão. alvo por dedo em graus: base, meio, ponta. 1) ninguém dobra sozinho: a diferença entre vizinhos segue a do alvo; 2) a ponta faz uns 65% do meio; 3) dedo fechado não abre para o lado (ligamento esticado); 4) dentro do que a junta alcança"""
    V=[];A=[];B=[]
    for i,k in enumerate(K[1:]): q=p[11+i*4:15+i*4]; V.append(np.array([q[0],q[2],q[3]])+REP[k]); A.append(np.radians(alvo[k])); B.append(q[1])
    V=np.array(V);A=np.array(A);B=np.array(B); r=[((V-A)*np.array([1.5,1.7,1.2])*w).ravel()]; lk=alvo.get('_solto',())
    for i in range(3):
        if i in lk: continue
        r.append(((V[i+1]-V[i])-(A[i+1]-A[i]))*np.array([5.5,5.5,4.]))
    r.append((V[:,2]-(A[:,2]/np.maximum(A[:,1],.2))*V[:,1])*4.5); r.append(B*(np.array([1.2,9,9,9])+np.array([14,9,9,9])*np.clip(V[:,0]-np.array([.6,0,0,0]),0,1.4))); r.append((p[6:11]-np.array(alvo.get('_pol',(.05,.05,0,.2,.2))))*np.array([.8,.8,1.6,3.2,3.2])); r.append(np.minimum(V[:,1]-np.radians(8),0)*8); r.append(np.maximum(V[:,0]-np.radians(80),0)*12)
    return np.concatenate(r)
SA=dict(f=(-.15,1.75),ab=(-.30,.30),g=(0.,1.95),h=(0.,1.35)); SP=[(-.7,1.0),(-.9,.9),(-.55,.55),(-.12,1.0),(-.2,1.3)]
lo=[-400]*3+[-7]*3+[a for a,b in SP]+[-.45,-.32,-.25,-.2]+[-.45,-.14,-.25,-.2]*3; hi=[400]*3+[7]*3+[b for a,b in SP]+[1.45,.32,1.8,1.2]+[1.45,.14,1.8,1.2]*3
def resolve(p0,sdf,cont,extra=lambda M,p:[],prior=None,w_pr=.6,folga=1.2,it=60,verb=1):
    p0=np.clip(p0,np.array(lo)+1e-3,np.array(hi)-1e-3); prior=p0.copy() if prior is None else prior; es=np.array([14.]*3+[.22]*3+[.5]*5+[.6,.10,.6,.5]*4); xs,ws=X[S],W[S]; ci=[(rng.choice(c,min(len(c),24),replace=False) if len(c)>24 else c,al,k) for c,al,k in cont]
    def f(p):
        M=fk(p); d=sdf(pele(M,xs,ws)); r=[np.minimum(d+folga,0)*.55]
        for c,al,k in ci: q=pele(M,X[c],W[c]); r.append((np.clip(sdf(q),-3,25)-al)*k/np.sqrt(len(c))*2.2)
        # DIP acompanha a PIP
        pass
        r.append((p-prior)/es*w_pr); r+= [np.atleast_1d(e) for e in extra(M,p)]; return np.concatenate(r)
    s=least_squares(f,p0,bounds=(lo,hi),max_nfev=it,x_scale=es,diff_step=1e-3,loss='linear'); M=fk(s.x); Y=pele(M,X[cand],W[cand]); d=sdf(Y)
    if verb: print('custo %.1f  atravessa: pior %.1f mm, %.2f%% dos pontos além de 2 mm'%(s.cost,-d.min(),(d<-2).mean()*100),' contato mm',[round(float(np.median(sdf(pele(M,X[c],W[c])))),1) for c,_,_ in cont])
    return s.x
def raiz(u,r,pos_mcp):      # leva a moldura da mão para (dedos=u, fileira=r) com o nó do médio em pos
    u=nor(np.array(u,float)); r=np.array(r,float); r=nor(r-u*(r@u)); n=np.cross(r,u)*sinal; A=np.stack([u,r,n],1)@np.stack([u_h,row,dor],1).T; 
    assert abs(np.linalg.det(A)-1)<1e-6; m=N.index('medio_a'); return np.r_[np.array(pos_mcp)-A@(H[m]-H0),Ro.from_matrix(A).as_rotvec()]
# ---- foto de prova
def foto(nome,malhas,vistas,larg=700):
    import bpy; from mathutils import Vector; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; B=bpy.data
    for V,Fc,cor,ru in malhas:
        me=B.meshes.new('m'); me.from_pydata((V/100).tolist(),[],Fc.tolist()); me.shade_smooth(); o=B.objects.new('m',me); sc.collection.objects.link(o); m=B.materials.new('m'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*cor,1); b.inputs['Roughness'].default_value=ru; me.materials.append(m)
    w=B.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); ou=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.5,.52,.56,1); bg.inputs[1].default_value=.7
    L=B.lights.new('l','AREA'); L.size=3; L.energy=500; lo_=B.objects.new('l',L); lo_.location=(-1,3,5); lo_.rotation_euler=(Vector((0,0,0))-lo_.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(lo_)
    ca=B.cameras.new('c'); co=B.objects.new('c',ca); sc.collection.objects.link(co); sc.camera=co; sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.resolution_x=larg; sc.render.resolution_y=int(larg*.8); sc.view_settings.view_transform='AgX'; out=[]
    import cv2
    for i,(d,alvo,dist,ln) in enumerate(vistas):
        a=Vector(np.array(alvo)/100); p=a+Vector(d).normalized()*dist/100; co.location=p; co.rotation_euler=(a-p).to_track_quat('-Z','Y').to_euler(); ca.lens=ln; sc.render.filepath=f'/tmp/r/{nome}{i}.png'; bpy.ops.render.render(write_still=True); out.append(cv2.imread(f'/tmp/r/{nome}{i}.png')[...,:3])
    n=2 if len(out)>1 else 1; out+= [out[-1]*0]*(-len(out)%n); cv2.imwrite(f'/tmp/r/{nome}.jpg',np.vstack([np.hstack(out[k:k+n]) for k in range(0,len(out),n)]),[1,90])
