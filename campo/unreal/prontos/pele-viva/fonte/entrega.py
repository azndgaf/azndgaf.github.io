"""entrega.py -> mapas/ (PNG e JPG para a Unreal), pele_viva_braco.glb, e o pacote da página"""
import numpy as np,cv2,os,sys; from scipy.spatial import cKDTree
O='/tmp/pv/m/'; M='../mapas/'; WB='/tmp/pv/web/'; os.makedirs(WB,exist_ok=True); f=np.load(O+'forma.npz'); X,F,uv,N,VP,VW,D=[f[k] for k in('X','F','uv','N','VP','VW','D')]; nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
CMT=dict(mao=41.5,ante=46.9,bra0=46.9,bra1=44.9)
if 'mapas' in sys.argv:
    for p in CMT:
        gr=p in('mao','ante'); R=4096 if gr else 1024; h=cv2.imread(O+p+'_relevo.png',-1).astype('f4')/65535*2-1; h=cv2.resize(h,(R,R),interpolation=cv2.INTER_AREA); mm=CMT[p]*10/R
        gx=np.zeros_like(h);gy=np.zeros_like(h); gx[:,1:-1]=(h[:,2:]-h[:,:-2])/(2*mm); gy[1:-1]=(h[2:]-h[:-2])/(2*mm); n=np.stack([-gx,-gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); n=((n*.5+.5)*255+.5).astype('u1')[...,::-1]; cv2.imwrite(f'{M}T_{p}_n.jpg',n,[1,95]); cv2.imwrite(f'{WB}{p}_n.webp',cv2.resize(n,(4096 if p=='mao' else 2048 if gr else 512,)*2,interpolation=3),[64,80])
        for s in('mse','opp','vul','ccl'): a=cv2.imread(f'{O}{p}_{s}.png'); q=2048 if gr else 512; a=cv2.resize(a,(q,q),interpolation=3); cv2.imwrite(f'{M}T_{p}_{s}.png',a); cv2.imwrite(f'{WB}{p}_{s}.webp',cv2.resize(a,(2048 if p=='mao' else 1024 if gr else 256,)*2,interpolation=3),[64,82 if s!='mse' else 88])
    cv2.imwrite(M+'T_mao_relevo_16.png',cv2.resize(cv2.imread(O+'mao_relevo.png',-1),(2048,2048),interpolation=3))
dv,iv=cKDTree(VP).query(X); X=X+N*(VW[iv]*(.080-.022*sm(86,96,X[:,2]))*np.exp(-(dv/.17)**2))[:,None]
E0,E1=np.array([-203.6,.7,119.4]),np.array([-205.6,-.2,136.]); eu=nor(E1-E0); q=X-E0; k=~((q@eu)>2.4)[F].any(1)&(X[F][:,:,2].max(1)<134); F,uv=F[k],uv[k]; til=np.floor(uv.mean(1)).astype(int); P4=[('mao',(2,2)),('ante',(3,2)),('bra0',(0,3)),('bra1',(1,3))]
import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); B=bpy.data; me=B.meshes.new('pele_viva_braco'); C0=np.array([-187.,-9.,83.])
me.from_pydata((X*.01).tolist(),[],F.tolist()); me.shade_smooth(); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',(uv-til[:,None]).astype('f4').ravel()); idx=np.zeros(len(F),int)
for i,(p,t) in enumerate(P4): idx[(til==t).all(1)]=i; me.materials.append(B.materials.new('M_pele_'+p))
me.polygons.foreach_set('material_index',idx); o=B.objects.new('pele_viva_braco',me); bpy.context.scene.collection.objects.link(o); bpy.ops.export_scene.gltf(filepath=os.path.abspath('../pele_viva_braco.glb'),export_format='GLB',export_draco_mesh_compression_enable=False)
# ---- pacote da página: posição 16 bits, normal 8, uv 16, espessura e curva 8
usa=np.unique(F); X0,X1=X[usa].min(0)-8,X[usa].max(0)+8; Q=lambda A:np.clip((A-X0)/(X1-X0)*65535,0,65535).astype('<u2'); from mathutils.bvhtree import BVHTree; bv=BVHTree.FromPolygons(X.tolist(),F.tolist()); blob=b''; meta=dict(min=[X0[0],X0[1],X0[2]],max=[X1[0],X1[1],X1[2]],partes=[])
import json
n_=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]); NN=np.zeros_like(X); [np.add.at(NN,F[:,i],n_) for i in range(4)]; NN=nor(NN)
e=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]; c=np.maximum(np.bincount(e.ravel(),minlength=len(X)),1)
def alisa(v,k):
    for _ in range(k): v=.5*v+.5*(np.bincount(e[:,0],v[e[:,1]],len(X))+np.bincount(e[:,1],v[e[:,0]],len(X)))/c
    return v
es=np.zeros(len(X)); es[usa]=[(lambda h:h[3] if h[0] is not None else 9.)(bv.ray_cast((X[i]-NN[i]*.03).tolist(),(-NN[i]).tolist(),9.)) for i in usa]; es=alisa(es,5)
def pad(b): return b+b'\0'*(-len(b)%4)
for p,t in P4:
    m=(til==t).all(1); ch=np.c_[F[m].ravel(),np.round((uv[m]-t).reshape(-1,2)*65535)].astype(np.int64); un,inv=np.unique(ch,axis=0,return_inverse=True); inv=inv.ravel().reshape(-1,4); T=np.r_[inv[:,[0,1,2]],inv[:,[0,2,3]]].astype('<u4'); vi=un[:,0]
    a=[pad(Q(X[vi]).tobytes()),pad(np.c_[(NN[vi]*127).round(),np.zeros(len(vi))].astype('i1').tobytes()),pad(un[:,1:].clip(0,65535).astype('<u2').tobytes()),pad(np.c_[(es[vi]/6*255).clip(0,255)].astype('u1').tobytes()),T.tobytes()]; meta['partes'].append(dict(n=p,v=len(vi),i=T.size,o=[len(blob)+sum(map(len,a[:j])) for j in range(5)])); blob+=b''.join(a)
if os.path.exists(O+'web_pelo.npz'):
    z=np.load(O+'web_pelo.npz'); pt=z['pt'][:,[0,2,4,6]]; ra=z['ra']; a=pad(Q(pt.reshape(-1,3)).tobytes()); b=pad((ra/.003*255).clip(1,255).astype('u1').tobytes()); meta['pelo']=dict(n=len(pt),o=[len(blob),len(blob)+len(a)]); blob+=a+b
    Pa,f_=z['Pa'],z['f']; a=pad(Q(Pa).tobytes()); b=f_.astype('<u4').tobytes(); meta['manga']=dict(v=len(Pa),i=f_.size,o=[len(blob),len(blob)+len(a)],w=[int(x) for x in z['wh']]); blob+=a+b
open(WB+'b.bin','wb').write(blob); json.dump(meta,open(WB+'b.json','w')); print('pacote',len(blob),[ (x['n'],x['v']) for x in meta['partes']])
