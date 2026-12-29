# junta todas as batidas num GLB so, cada uma como forma (morph target)
import sys; sys.argv=['x','--']; exec(open('/tmp/feixe/veste.py').read().split("if __name__=='__main__':")[0]); import json,os
CASOS=json.load(open('/tmp/feixe/casos.json')); D={}
for n in CASOS: Q,e=prepara(le(f'/tmp/feixe/c_{n}.bin')); D[n]=(Q,gradiente(Q),e)
emax=np.max([D[n][2] for n in D],0); TT=cKDTree(P0)
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/campo-repo/campo/unreal/exporta/carros/tor-quintal-l0.glb')
tri=0; info={}
DENTRO=('tecido','carpete','forro','couro','painel','motor_bloco','motor_tampa','radiador','reservatorio','plastico','preto','tecido2','aco','bateria_polo'); GUARDA={}; MEIO=('chassi','malas','teto_int','tampao','churrasqueira','porta','banco','centro','painel','cinto')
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
        for alvo in(.10,.052,.034):
            ed=[x for x in bm.edges if (o.matrix_world.to_3x3()@(x.verts[0].co-x.verts[1].co)).length>alvo]
            if ed:
                q=np.array([o.matrix_world@((x.verts[0].co+x.verts[1].co)/2) for x in ed]); _,j=TT.query(q,k=4); lim=.05 if alvo>.04 else .12; ed=[x for x,jj in zip(ed,j) if emax[jj].max()>lim or o.name.startswith('teto_int')]
            if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bm.to_mesh(me); bm.free(); me.validate(); me.update()
    tri+=sum(len(p.vertices)-2 for p in me.polygons); N=len(me.vertices); a=np.empty(N*3); me.vertices.foreach_get('co',a); X=a.reshape(-1,3)@R4[:3,:3].T+R4[:3,3]
    GUARDA[o.name]=dict(o=o,X=X,Ri=Ri,de=dentro(o),Y={n:leva(o.name,X,D[n][0],D[n][1]) for n in D})
def normais(me,Y):
    f=np.empty(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',f); f=f.reshape(-1,3); fn=np.cross(Y[f[:,1]]-Y[f[:,0]],Y[f[:,2]]-Y[f[:,0]]); n=np.zeros_like(Y)
    for c in range(3): np.add.at(n,f[:,c],fn)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
PELE=[g for k,g in GUARDA.items() if k.startswith(('capo','paralama','parachoque','carroceria','porta','tampa_','teto_e','teto_d','parabrisa','vidro_t'))]
for g in PELE:
    me=g['o'].data; me.calc_loop_triangles(); ix={i for i,m in enumerate(me.materials) if m and m.name in('pintura','vidro','preto_liso','pintura_fosca')}; k=np.zeros(len(g['X']),bool)
    for p in me.polygons:
        if p.material_index in ix: k[list(p.vertices)]=True
    n=normais(me,g['X']); eixo=np.stack([g['X'][:,0]*.35,np.clip(g['X'][:,1],-1.35,1.25),np.full(len(k),.62)],1); g['fora']=k&(((g['X']-eixo)*n).sum(1)>.02)
tot=0
for n in D:
    PX=np.concatenate([g['Y'][n][g['fora']] for g in PELE]); PN=np.concatenate([normais(g['o'].data,g['Y'][n])[g['fora']] for g in PELE]); T=cKDTree(PX); mv=0
    for nm,g in GUARDA.items():
        I=np.where(g['de'])[0]
        if not len(I): continue
        Y=g['Y'][n]; 
        for _ in range(4):
            d,j=T.query(Y[I],k=4); v=Y[I][:,None]-PX[j]; s_=(v*PN[j]).sum(2); lat=np.linalg.norm(v-PN[j]*s_[...,None],axis=2); ok=(lat<.030)&(d<.11)&(s_>-.007); s_=np.where(ok,s_,-9); q=s_.argmax(1); a=s_[np.arange(len(I)),q]; r=a>-9
            if not r.any(): break
            Y[I[r]]-=PN[j[r,q[r]]]*(a[r]+.009)[:,None]*.9; mv+=int(r.sum())
    tot+=mv
print('empurrados',tot)
for nm,g in GUARDA.items():
    o,X,Ri=g['o'],g['X'],g['Ri']; me=o.data; N=len(X); o.shape_key_add(name='Basis',from_mix=False); I=nos_da(nm); _,jj=cKDTree(P0[I]).query(X,k=3)
    for n in D:
        Y=g['Y'][n]; d=np.linalg.norm(Y-X,axis=1); q=np.clip((d-.0025)/.004,0,1)[:,None]; Y=X+(Y-X)*q
        if d.max()<.006: continue
        k=o.shape_key_add(name=n,from_mix=False); k.value=0; k.data.foreach_set('co',(Y@Ri[:3,:3].T+Ri[:3,3]).ravel()); info.setdefault(n,{})[nm]=round(float(d.max()),3)
    if me.uv_layers:
        s=np.max([np.abs(np.linalg.svd(D[n][1][I],compute_uv=False)-1).max(1) for n in D],0); mx=np.clip(s[jj].mean(1)*1.4,0,1); uv=me.uv_layers.new(name='dano'); vi=np.empty(len(me.loops),'i4'); me.loops.foreach_get('vertex_index',vi); uv.data.foreach_set('uv',np.stack([mx[vi],np.ones(len(vi))],1).astype('f4').ravel())
print('triangulos',tri,'formas',len(info)); json.dump(info,open('/tmp/feixe/tor-quintal-destruicao.json','w'),indent=0)
bpy.ops.export_scene.gltf(filepath='/tmp/feixe/tor-quintal-destruicao.glb',export_format='GLB',export_morph=True,export_morph_normal=False,export_morph_tangent=False,export_yup=True,export_animations=False,export_try_sparse_sk=True,export_try_omit_sparse_sk=True)
