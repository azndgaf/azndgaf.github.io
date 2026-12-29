# leva o resultado dos nos para a malha de verdade. python3 veste.py -- resultado.bin angulo saida.png [amostras]
import bpy,sys,numpy as np,bmesh,math; from scipy.spatial import cKDTree; from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]
Z=np.load('/tmp/feixe/carro.npz'); P0=Z['P']; G=Z['G']; nomes=list(Z['nomes']); M=Z['M']
def le(f):
    b=open(f,'rb').read(); n=np.frombuffer(b,'i4',1)[0]; p=np.frombuffer(b,'f4',n*3,4).reshape(-1,3).astype(float); return p
def prepara(P1):
    # tira o movimento do carro inteiro: alinha pela parte que menos deformou (cabine/traseira, por minimos quadrados com pesos)
    w=M.copy(); 
    for _ in range(6):
        c0=(P0*w[:,None]).sum(0)/w.sum(); c1=(P1*w[:,None]).sum(0)/w.sum(); U,S,Vt=np.linalg.svd(((P0-c0)*w[:,None]).T@(P1-c1)); d=np.sign(np.linalg.det(Vt.T@U.T)); Rr=Vt.T@np.diag([1,1,d])@U.T; Q=(P1-c1)@Rr+c0; e=np.linalg.norm(Q-P0,axis=1); w=M/(1+(e/.015)**2)
    return Q,e
def gradiente(Q,viz=10):
    # deformacao local de cada no (F) por minimos quadrados com os vizinhos da mesma peca
    F=np.tile(np.eye(3),(len(P0),1,1))
    for g in range(len(nomes)):
        I=np.where(G==g)[0]
        if len(I)<6: continue
        T=cKDTree(P0[I]); d,j=T.query(P0[I],k=min(viz,len(I))); a=P0[I][j]-P0[I][:,None]; b=Q[I][j]-Q[I][:,None]; w=np.exp(-(d/.085)**2)[...,None]; C=np.einsum('nki,nkj->nij',a*w,a)+np.eye(3)*2.5e-5; D=np.einsum('nki,nkj->nij',b*w,a)+np.eye(3)*2.5e-5; F[I]=D@np.linalg.inv(C)
        U,S,Vt=np.linalg.svd(F[I]); S=np.clip(S,.35,1.25); F[I]=(U*S[:,None])@Vt
    return F
DE={'vidro_l0':'porta_f','vidro_l1':'porta_f','vidro_l2':'porta_t','vidro_l3':'porta_t','tampao':'malas','quadro':'painel','volante':'painel','cinto':'banco','limpador':'cofre'}
def nos_da(nome):
    b=nome[:-2] if nome[-2:] in('_e','_d') else nome; s=nome[-2:] if nome[-2:] in('_e','_d') else ''
    for k,v in DE.items():
        if nome.startswith(k): b=v
    for c in(b+s,b): 
        if c in nomes: return np.where(G==nomes.index(c))[0]
    if nome.startswith('teto_int'): return np.where(np.isin(G,[k for k,x in enumerate(nomes) if x.startswith(('teto','carroceria','porta','v_coluna'))]))[0]
    if b.startswith('banco'): return np.where(G==nomes.index('banco'))[0]
    return np.arange(len(P0))
CACHE={}
CASCA=None
def leva(nome,X,Q,F,k=9):
    # peca de dentro colada na chapa anda com a chapa: nada fura a lata
    global CASCA
    Y=_leva(nome,X,Q,F,k)
    if nome.startswith(('chassi','malas','teto_int','tampao','centro','cinto','banco','painel','console','churrasqueira')):
        if CASCA is None:
            I=np.where(np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('carroceria','porta','tampa','parachoque','capo','paralama','teto','parabrisa','vidro_t'))]))[0]; CASCA=(I,cKDTree(P0[I]))
        I,T=CASCA; d,j=T.query(X,k=8); w=np.exp(-(d/.05)**2)+1e-9; w/=w.sum(1,keepdims=True); J=I[j]; Z_=((Q[J]+np.einsum('nkij,nkj->nki',F[J],X[:,None]-P0[J]))*w[...,None]).sum(1); a=np.clip((.22-d[:,0])/.12,0,1)[:,None] if not nome.startswith('teto_int') else np.clip((.40-d[:,0])/.1,0,1)[:,None]; Y=Y*(1-a)+Z_*a
    return Y
TUDO=cKDTree(P0)
def _leva(nome,X,Q,F,k=9):
    Y=_leva0(nome,X,Q,F,k); d0=CACHE[nome].query(X)[0]; r=d0>.075
    if nome.startswith('porta'):  # para-sol que mora na malha da porta: segue o teto
        s_=(np.abs(X[:,0])<.56)&(X[:,2]>1.15)
        if s_.any():
            I=np.where(np.isin(G,[i for i,x in enumerate(nomes) if x.startswith(('teto','carroceria','v_teto'))]))[0]; d,j=cKDTree(P0[I]).query(X[s_],k=9); J=I[j]; w=np.exp(-(d/np.maximum(d[:,5:6],.03))**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); Y[s_]=((Q[J]+np.einsum('nkij,nkj->nki',F[J],X[s_][:,None]-P0[J]))*w[...,None]).sum(1); r&=~s_
    if r.any():
        d,j=TUDO.query(X[r],k=9); w=np.exp(-(d/np.maximum(d[:,5:6],.03))**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); Z_=((Q[j]+np.einsum('nkij,nkj->nki',F[j],X[r][:,None]-P0[j]))*w[...,None]).sum(1); a=np.clip((d0[r]-.075)/.05,0,1)[:,None]; Y[r]=Y[r]*(1-a)+Z_*a
    return Y
def _leva0(nome,X,Q,F,k=9):
    I=nos_da(nome); T=CACHE.setdefault(nome,cKDTree(P0[I])); d,j=T.query(X,k=min(k,len(I))); h=np.maximum(d[:,min(5,d.shape[1]-1)][:,None],.03); w=np.exp(-(d/h)**2*1.6)+1e-9; w/=w.sum(1,keepdims=True); J=I[j]; dx=X[:,None]-P0[J]; Y=Q[J]+np.einsum('nkij,nkj->nki',F[J],dx); return (Y*w[...,None]).sum(1)
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/home/claude/campo-repo/campo/unreal/exporta/carros/tor-quintal-l0.glb')
    Q,e=prepara(le(A[0])); F=gradiente(Q); print('no mais mexido %.2f m; mediana %.3f'%(e.max(),np.median(e)))
    for o in [o for o in bpy.data.objects if o.type=='MESH']:
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.transform(o.matrix_world)
        if o.name.startswith(('capo','paralama','parachoque','carroceria','porta','tampa','grade','teto','chassi','parabrisa')):
            for alvo in(.09,.045,.024):
                ed=[x for x in bm.edges if x.calc_length()>alvo and np.linalg.norm(0)==0]
                if alvo<.04: 
                    T=cKDTree(P0); mx=[x for x in ed]; q=np.array([(x.verts[0].co+x.verts[1].co)/2 for x in mx]) if mx else np.zeros((0,3)); 
                    if len(q): _,j=T.query(q); ed=[x for x,jj in zip(mx,j) if e[jj]>.03]
                if ed: bmesh.ops.subdivide_edges(bm,edges=ed,cuts=1); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>3])
        bm.to_mesh(me); bm.free(); o.matrix_world=__import__('mathutils').Matrix.Identity(4); X=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',X); X=X.reshape(-1,3); Y=leva(o.name,X,Q,F); me.vertices.foreach_set('co',Y.ravel()); dd=np.linalg.norm(Y-X,axis=1)
        T=CACHE[o.name]; at=me.attributes.new('dano','FLOAT','POINT'); I=nos_da(o.name); s=np.abs(np.linalg.svd(F[I],compute_uv=False)-1).max(1); _,j=T.query(X,k=3); at.data.foreach_set('value',np.clip(s[j].mean(1)*1.6,0,1).astype('f4'))
        if me.attributes.get('custom_normal'): me.attributes.remove(me.attributes['custom_normal'])
        me.update(); 
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(42))
    src=open('/home/claude/campo-repo/campo/carros/batido/faz.py').read(); CASO='x'; ANG=A[1]; SAI=A[2]
    ns=globals(); ns.update(CASO=CASO,ANG=ANG,SAI=SAI); i=src.index("def mat(nm"); j=src.index("if CASO!='leve'"); k=src.index("mat('vidro',",j); s=src[i:j]+src[k:]
    s=s.replace("samples=48","samples="+(A[3] if len(A)>3 else '32')).replace("P={'34'","P={'tras':((2.9,4.1,1.6),(.1,1.0,.65),42),'lado':((4.6,-1.6,1.5),(.3,0,.62),40),'cima':((2.2,-3.2,3.0),(0,-1.1,.6),45),'34'").replace("if CASO=='poste'","if False"); exec(s)
