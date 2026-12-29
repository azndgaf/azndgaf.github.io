# junta todas as batidas num GLB so, cada uma como forma (morph target).  CARRO=48x python3 exporta.py [casos]
from veste import *; import veste,json,os; from mathutils import Matrix,Euler; ARG=sys.argv[1:]
CASOS=json.load(open(W+'/casos.json')); CASOS=ARG or list(CASOS); D={}
for n in CASOS: Q,e=prepara(le(f'{W}/c_{n}.bin'),n); D[n]=(Q,gradiente(Q),e)
emax=np.max([D[n][2] for n in D],0); TT=cKDTree(P0)
abre(); ME=mede()
tri=0; info={}
DENTRO=('tecido','carpete','forro','couro','painel','motor_bloco','motor_tampa','radiador','reservatorio','plastico','preto','tecido2','aco','bateria_polo','pintura_fosca'); GUARDA={}; MEIO=('tampa','capo','cofre','chassi','malas','teto_int','tampao','churrasqueira','porta','banco','centro','painel','cinto')
def dentro(o):
    me=o.data; n=len(me.vertices); k=np.zeros(n,bool)
    if not o.name.startswith(MEIO): return k
    ix={i for i,m in enumerate(me.materials) if m and m.name in DENTRO}
    for p in me.polygons:
        if p.material_index in ix: k[list(p.vertices)]=True
    for p in me.polygons:
        if p.material_index not in ix: k[list(p.vertices)]=False
    return k
for o in [o for o in bpy.data.objects if o.type=='MESH']:
    me=o.data; R4=np.array(o.matrix_world); Ri=np.linalg.inv(R4)
    if o.name.startswith(('capo','paralama','parachoque','carroceria','porta','tampa_','grade','teto_e','teto_d','teto_int','chassi','malas')):
        bm=bmesh.new(); bm.from_mesh(me)
        for alvo in(.10,.052,.036):
            ed=[x for x in bm.edges if (o.matrix_world.to_3x3()@(x.verts[0].co-x.verts[1].co)).length>alvo]
            if ed:
                q=np.array([o.matrix_world@((x.verts[0].co+x.verts[1].co)/2) for x in ed]); _,j=TT.query(q,k=4); lim=.05 if alvo>.04 or o.name.startswith('chassi') else .12; ed=[x for x,jj in zip(ed,j) if emax[jj].max()>lim or o.name.startswith('teto_int')]
            if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bm.to_mesh(me); bm.free(); me.validate(); me.update()
    tri+=sum(len(p.vertices)-2 for p in me.polygons); N=len(me.vertices); a=np.empty(N*3); me.vertices.foreach_get('co',a); X=a.reshape(-1,3)@R4[:3,:3].T+R4[:3,3]
    GUARDA[o.name]=dict(o=o,X=X,Ri=Ri,de=dentro(o),Y={n:leva(o.name,X,D[n][0],D[n][1]) for n in D})
# roda, motor, bateria, emblema, volante e retrovisor nao viram borracha: acham a posicao e o giro que melhor acompanham os nos
def letras(X):   # separa por vao de 6 mm na largura: cada letra e o escudo andam inteiros
    o=np.argsort(X[:,0]); q=np.zeros(len(X),int); q[o]=np.concatenate([[0],np.cumsum(np.diff(X[o,0])>.006)]); return q
def rigido(X,Y):
    a,b=X.mean(0),Y.mean(0); U,_,Vt=np.linalg.svd((X-a).T@(Y-b)); return Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T,a,b
RODA={n:{} for n in D}
for nm,g in GUARDA.items():
    if not nm.startswith(('roda','motor','bateria','emblema','volante','retrovisor')): continue
    X=g['X']; partes=[np.arange(len(X))]
    if nm.startswith('emblema'): q=letras(X); partes=[np.where(q==v)[0] for v in np.unique(q)]   # cada letra e uma peca
    for n in D:
        Y=g['Y'][n]
        for I in partes:
            if len(I)<4: continue
            R,a,b=rigido(X[I],Y[I])
            if nm.startswith('retrovisor'):   # anda com o pedaco da porta em que esta preso
                J=np.where(G==nomes.index('porta_f'+nm[-2:]))[0]; pe=X[np.abs(X[:,0]).argmin()]; J=J[np.argsort(np.linalg.norm(P0[J]-pe,axis=1))[:26]]; R,a,b=rigido(P0[J],D[n][0][J])
            if nm.startswith('roda'):
                c=RODAS[nm][0]; dc=R@(c-a)+b-c; dc=np.array([0,np.clip(dc[1],0,.15) if nm.startswith('roda_f') else np.clip(dc[1],-.10,0),0])*(n!='capotou'); R=np.eye(3)   # altura e cambagem sao da suspensao do jogo
                a=c; b=c+dc; RODA[n][nm]=(R,a,b)
            Y[I]=(X[I]-a)@R.T+b
# motor e bateria nao furam o capo: descem no cofre o quanto for preciso
for nm in('motor','bateria'):
    m=GUARDA[nm]; I=np.where(m['X'][:,2]>np.percentile(m['X'][:,2],40))[0]
    for n in D:
        C=np.concatenate([GUARDA[c]['Y'][n] for c in('capo_e','capo_d')]); T2=cKDTree(C[:,:2]); Y=m['Y'][n]; ex=0
        for i,js in zip(I,T2.query_ball_point(Y[I][:,:2],.032)):
            if js: ex=max(ex,Y[i,2]-C[js,2].min()+.012)
        Y[:,2]-=min(ex,.22)
def normais(me,Y):
    f=np.empty(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',f); f=f.reshape(-1,3); fn=np.cross(Y[f[:,1]]-Y[f[:,0]],Y[f[:,2]]-Y[f[:,0]]); n=np.zeros_like(Y)
    for c in range(3): np.add.at(n,f[:,c],fn)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
PELE=[g for k,g in GUARDA.items() if k.startswith(('capo','paralama','parachoque','carroceria','porta','tampa_','teto_e','teto_d','parabrisa','vidro_t'))]
for g in PELE:
    me=g['o'].data; me.calc_loop_triangles(); ix={i for i,m in enumerate(me.materials) if m and m.name in('pintura','vidro','preto_liso')}; k=np.zeros(len(g['X']),bool)
    for p in me.polygons:
        if p.material_index in ix: k[list(p.vertices)]=True
    n=normais(me,g['X']); eixo=np.stack([g['X'][:,0]*.35,np.clip(g['X'][:,1],ME.yf+.70,ME.yb-.60),np.full(len(k),.62)],1); g['fora']=k&(((g['X']-eixo)*n).sum(1)>.02)
tot=0
for n in D:
    PX=np.concatenate([g['Y'][n][g['fora']] for g in PELE]); PN=np.concatenate([normais(g['o'].data,g['Y'][n])[g['fora']] for g in PELE]); T=cKDTree(PX); mv=0
    for nm,g in GUARDA.items():
        I=np.where(g['de'])[0]
        if not len(I): continue
        Y=g['Y'][n]; 
        for _ in range(8):
            d,j=T.query(Y[I],k=4); v=Y[I][:,None]-PX[j]; s_=(v*PN[j]).sum(2); lat=np.linalg.norm(v-PN[j]*s_[...,None],axis=2); ok=(lat<.045)&(d<.15)&(s_>-.013); s_=np.where(ok,s_,-9); q=s_.argmax(1); a=s_[np.arange(len(I)),q]; r=a>-9
            if not r.any(): break
            Y[I[r]]-=PN[j[r,q[r]]]*(a[r]+.015)[:,None]*.9; mv+=int(r.sum())
    tot+=mv
print('empurrados',tot)
# lata que a batida jogou para dentro do pneu volta para fora dele
def tira():
    fora=0
    for n in D:
        for nm,g in GUARDA.items():
            if nm.startswith('roda'): continue
            X,Y=g['X'],g['Y'][n]
            for w,(R,a,b) in RODA[n].items():
                _,r,l=RODAS[w]; q=(Y-b)@R; p=X-a; ro=np.hypot(q[:,1],q[:,2]); r0=np.hypot(p[:,1],p[:,2]); F0=r+.022; H=l/2+.020
                # chapa que passou por fora da roda nao cobre a roda
                c_=(r0>r)&(np.abs(q[:,0])>=H)&(np.abs(q[:,0])<H+.22)&(q[:,0]*a[0]>0)&(ro<.80*r)
                if c_.any(): u=(ro[c_]/r)[:,None]; di=q[c_,1:]/np.maximum(ro[c_],1e-4)[:,None]*u+p[c_,1:]/r0[c_][:,None]*(1-u); q[c_,1:]=di/(np.linalg.norm(di,axis=1,keepdims=True)+1e-9)*(.72*r+.1*ro[c_][:,None]); Y[c_]=q[c_]@R.T+b
                k=(ro<F0)&(np.abs(q[:,0])<H)&~((r0<r)&(np.abs(p[:,0])<l/2))
                if not k.any(): continue
                # sai por onde entrou: quem estava ao lado do pneu sai de lado, quem estava em volta sai em raio
                lado=k&(np.abs(p[:,0])>l/2-.004)&(r0<r+.01); q[lado,0]=np.sign(p[lado,0])*H; ra=k&~lado
                u=(ro[ra]/F0)[:,None]; di=q[ra,1:]/np.maximum(ro[ra],1e-4)[:,None]*u+p[ra,1:]/np.maximum(r0[ra],1e-4)[:,None]*(1-u); q[ra,1:]=di/(np.linalg.norm(di,axis=1,keepdims=True)+1e-9)*F0; Y[k]=q[k]@R.T+b; fora+=int(k.sum())
            Y[:,2]=np.maximum(Y[:,2],np.minimum(X[:,2],.03))   # nada afunda no asfalto
    return fora
print('tirados do pneu',tira())
# ultima conferencia, triangulo por triangulo: o que e de dentro fica do lado de dentro da lata
from mathutils.bvhtree import BVHTree
def tris(me): f=np.empty(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',f); return f.reshape(-1,3)
FP=[]; 
for g in PELE: f=tris(g['o'].data); FP.append(f[g['fora'][f].all(1)])
DD=[]
for g in GUARDA.values():
    if g['de'].any() and g['o'].name.startswith(('chassi','porta','cofre','malas','tampa','capo')): g['o'].data.calc_loop_triangles(); f=tris(g['o'].data); DD.append((g,f[g['de'][f].all(1)]))
TB=BVHTree.FromPolygons(np.concatenate([g['X'] for g in PELE]).tolist(),np.concatenate([f+s for f,s in zip(FP,np.cumsum([0]+[len(g['X']) for g in PELE])[:-1])]).tolist())
cor=0
for n in D:
    V_=[];F_=[];s0=0
    for g,f in zip(PELE,FP): V_.append(g['Y'][n]); F_.append(f+s0); s0+=len(g['X'])
    B=BVHTree.FromPolygons(np.concatenate(V_).tolist(),np.concatenate(F_).tolist())
    for nm in('placa_f','placa_t','emblema_f','emblema_t'):   # placa e letra ficam por fora da lata, inteiras
        g=GUARDA[nm]; X,Y=g['X'],g['Y'][n]; q_=letras(X) if nm.startswith('emb') else np.zeros(len(X),int)
        for v_ in np.unique(q_):
            I=np.where(q_==v_)[0]
            if np.abs(Y[I]-X[I]).max()<.004: continue
            ns=[]; fu=0.
            if nm.startswith('placa'):   # chapa: olha a face inteira, nao so a borda
                u_=np.linspace(0,1,9); a0,a1=X.min(0),X.max(0); gr=np.array([[a0[0]+(a1[0]-a0[0])*p,(a0[1]+a1[1])/2,a0[2]+(a1[2]-a0[2])*r] for p in u_ for r in u_[::2]]); A_=np.c_[X,np.ones(len(X))]; T_=np.linalg.lstsq(A_,Y,rcond=1e-3)[0]; PA=list(zip(gr,np.c_[gr,np.ones(len(gr))]@T_))
            else: PA=[(X[i],Y[i]) for i in I[::max(1,len(I)//60)]]
            for x_,y_ in PA:
                l,nn,_i,dd=B.find_nearest(y_,.08); l0,n0=TB.find_nearest(x_,.06)[:2]
                if l is None or l0 is None: continue
                ns.append(np.array(nn)); fu=max(fu,max(.003,min((x_-np.array(l0))@np.array(n0),.012))-(y_-np.array(l))@ns[-1])
            if ns and fu>.001: m_=np.mean(ns,0); Y[I]+=m_/(np.linalg.norm(m_)+1e-9)*min(fu,.07)
    for g,f in DD:
        X,Y=g['X'],g['Y'][n]; mex=np.linalg.norm(Y-X,axis=1)>.004; cy=X[f].mean(1)[:,1]; f=f[mex[f].any(1)&(cy>ME.ef-.25)&(cy<ME.et+.25)]   # nas pontas, dobra sobre dobra confunde o lado
        for _ in range(3):
            emp=np.zeros_like(Y); pes=np.zeros(len(Y)); w3=np.array([[1,0,0],[0,1,0],[0,0,1],[.5,.5,0],[0,.5,.5],[.5,0,.5],[1/3]*3])
            for t in f:
                for q in w3@Y[t]:
                    l,nn,_i,dd=B.find_nearest(q,.05)
                    if l is None or q[2]<.28: continue
                    v=q-np.array(l); nn=np.array(nn); s=v@nn
                    if not -.006<s<.04 or np.linalg.norm(v-nn*s)>.006: continue
                    m=s+.012
                    for i in t:
                        if m>pes[i]: pes[i]=m; emp[i]=-nn*m
            if not pes.any(): break
            Y+=emp; cor+=int((pes>0).sum())
print('recolhidos',cor,'e do pneu',tira(),tira())
for nm,g in GUARDA.items():
    o,X,Ri=g['o'],g['X'],g['Ri']; me=o.data; N=len(X); o.shape_key_add(name='Basis',from_mix=False); I=nos_da(nm); _,jj=cKDTree(P0[I]).query(X,k=3)
    for n in D:
        Y=g['Y'][n]; d=np.linalg.norm(Y-X,axis=1); q=np.clip((d-.0025)/.004,0,1)[:,None]; Y=X+(Y-X)*q
        if d.max()<.006: continue
        k=o.shape_key_add(name=n,from_mix=False); k.value=0; k.data.foreach_set('co',(Y@Ri[:3,:3].T+Ri[:3,3]).ravel()); info.setdefault(n,{})[nm]=round(float(d.max()),3)
    if me.uv_layers:
        s=np.max([np.abs(np.linalg.svd(D[n][1][I],compute_uv=False)-1).max(1) for n in D],0); mx=np.clip(s[jj].mean(1)*1.4,0,1); uv=me.uv_layers.new(name='dano'); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); uv.data.foreach_set('uv',np.stack([mx[vi],np.ones(len(vi))],1).astype('f4').ravel())
for n in D:   # quanto cada roda anda em Z (frente +), em metros: para mover o osso
    info.setdefault(n,{})['_rodas']={w:round(float(-(b-a)[1]),3) for w,(R,a,b) in RODA[n].items()}
print('triangulos',tri,'formas',len(info)); json.dump(info,open(f'{W}/{ID}-destruicao.json','w'),separators=(',',':'))
bpy.ops.export_scene.gltf(filepath=f'{W}/{ID}-destruicao.glb',export_format='GLB',export_morph=True,export_morph_normal=False,export_morph_tangent=False,export_yup=True,export_animations=False,export_try_sparse_sk=True,export_try_omit_sparse_sk=True); print('MB',round(os.path.getsize(f'{W}/{ID}-destruicao.glb')/1e6,1))
