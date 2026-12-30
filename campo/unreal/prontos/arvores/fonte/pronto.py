"""python3 pronto.py assa | longe PORTE | junta PORTE ...   Sai em ../sibipiruna/"""
from cena import *
sys.path[:0]=[os.path.join(AQ,'..','..','carros','comum')]
import calcada,monta_base as MB,nos,assa as AS,materiais as MT,json,shutil
ESP=os.environ.get('ARV_ESP','sibipiruna'); DEST=os.path.join(AQ,'..',ESP)+'/'
def tri(V,N,U,F,K,M): F=np.asarray(F,int).ravel(); return dict(P=np.asarray(V)[F],N=np.asarray(N)[F],UV=np.asarray(U)[F],C=np.asarray(K)[F].astype(np.float32),M=np.asarray(M))
def cor(n,rgb,rug=.85): m=MT.simples(n,rgb,rug); return m
def assar():
    d=A.faz('adulta'); bpy.ops.wm.read_factory_settings(use_empty=True); nos.TREM_LIGADO[:]=[1]; o,h,R=calcada.faz(d); O=MB.objetos(o,{m:cor(m,(.1,.09,.08)) if m=='M_casca' else nos.faz(m) for m in {p['mat'] for p in o.p}}); AS.assa('sib_calcada',[x for x in O.values() if x.name!='raiz'],SAI,4096,2048,am=(5,3,10),ao_d=.12)
def folhagem(d,est,leve=0):
    g=np.random.default_rng(17); c=d['c']; mix,den=MIX[est]; O=d['O'][::3] if leve else d['O']; r=g.random(len(O)); O=[o for o,k in zip(O,r) if k<den]; q=A.monta_folhas(O,g,c['H'],d['zc'],c['R'],mix,leve); return tri(*q,np.full(len(q[3]),'M_folha'))
def tufos(d,est):
    if est not in('primavera','inverno'): return None
    g=np.random.default_rng(3); c=d['c']; q=A.cachos(d['O'],d['pont'],g,c['H'],d['zc'],c['R'],1. if est=='primavera' else .22,'cacho' if est=='primavera' else 'vagem1'); return tri(*q,np.full(len(q[3]),'M_folha'))
CLONGE=('verao','primavera','inverno')
def retrata(R,L):
    """dois lados, sem luz, com a sombra de dentro da copa: 1024 x 2048"""
    from PIL import Image
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; fo=np.zeros((2048,1024,4),np.uint8)
    def em(n,arq,alfa):
        m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; o=t.nodes['Material Output']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(SAI+arq); e=t.nodes.new('ShaderNodeEmission'); at=t.nodes.new('ShaderNodeAttribute'); at.attribute_name='ao'; mu=t.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.8; t.links.new(i.outputs[0],mu.inputs[6]); t.links.new(at.outputs['Fac'],mu.inputs[7]); t.links.new(mu.outputs[2],e.inputs[0]); s=e
        if alfa: tp=t.nodes.new('ShaderNodeBsdfTransparent'); s=t.nodes.new('ShaderNodeMixShader'); g=t.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.4; t.links.new(i.outputs[1],g.inputs[0]); t.links.new(g.outputs[0],s.inputs[0]); t.links.new(tp.outputs[0],s.inputs[1]); t.links.new(e.outputs[0],s.inputs[2])
        t.links.new(s.outputs[0],o.inputs[0]); return m
    ms={x:em(x,PRE+x[2:]+('_cor.png' if x=='M_folha' else '_cor.jpg'),x=='M_folha') for x in {y for q in R.values() for y in set(q['M'])}}
    for n,q in R.items():
        nm=sorted(set(q['M'])); ob=obj(n,q['P'],None,q['UV'],np.arange(len(q['P'])).reshape(-1,3),[ms[x] for x in nm],[nm.index(x) for x in q['M']]); a=ob.data.attributes.new('ao','FLOAT','POINT'); a.data.foreach_set('value',q['C'][:,3].astype(np.float32))
    S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=False; S.cycles.transparent_max_bounces=60; S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=1024; S.view_settings.view_transform='Standard'; W=bpy.data.worlds.new('w'); S.world=W; cm=bpy.data.cameras.new('c'); cm.type='ORTHO'; cm.ortho_scale=L; co=bpy.data.objects.new('c',cm); S.collection.objects.link(co); S.camera=co; S.render.image_settings.color_mode='RGBA'
    for v,(de) in enumerate(((0,-40),(40,0))): co.location=(*de,L/2); co.rotation_euler=(math.pi/2,0,math.pi/2*v); S.render.filepath=f'{SAI}l{v}.png'; bpy.ops.render.render(write_still=True); fo[v*1024:v*1024+1024]=np.asarray(Image.open(f'{SAI}l{v}.png'))
    return fo
def longe(porte):
    """foto das folhas cruzadas de longe, uma por estação"""
    from PIL import Image
    d=A.faz(porte); c=d['c']; L=max(c['H']*1.06,2.35*c['R']); fo=np.zeros((2048,3072,4),np.uint8)
    for k,est in enumerate(CLONGE): R={'m':tri(*d['pele'][:5],np.where(d['pele'][5]==1,'M_caiada','M_casca')),'f':folhagem(d,est)}; t=tufos(d,est); R.update({'t':t} if t else {}); fo[:,k*1024:k*1024+1024]=retrata(R,L)
    from scipy.ndimage import distance_transform_edt as edt; al=fo[...,3]; i=edt(al<90,return_distances=False,return_indices=True); fo[...,:3]=np.where((al<90)[...,None],fo[i[0],i[1],:3],fo[...,:3]); Image.fromarray(fo,'RGBA').save(f'{SAI}{PRE}longe_{porte}_cor.png')
def cruz(porte,k,nk=3,L=None):
    c=A.PORTE[porte]; L=L or max(c['H']*1.06,2.35*c['R']); V,N,U,F=[],[],[],[]; b=0; zc=c['H']*.6
    for v in (0,1):
        for s in (1,):
            e=np.array([1,0,0]) if v==0 else np.array([0,1.,0]); n=4; x,z=np.meshgrid(np.linspace(-.5,.5,n+1),np.linspace(0,1,n+1)); P=x[...,None]*L*e+z[...,None]*L*np.array([0,0,1.]); V.append(P.reshape(-1,3)); q=P-[0,0,zc]; N.append(A.norm(q*[.7,.7,1.]+np.cross(e,[0,0,1.])*L*.55+[0,0,L*.12]).reshape(-1,3)); U.append(np.stack([(k+x+.5)/nk,1-(v+1-z)/2],-1).reshape(-1,2)); i=np.arange(n)[:,None]*(n+1)+np.arange(n)[None]; F.append(np.vstack([np.stack([i,i+1,i+n+2],-1).reshape(-1,3),np.stack([i,i+n+2,i+n+1],-1).reshape(-1,3)])+b); b+=(n+1)**2
    V=np.concatenate(V); K=np.stack([np.clip(V[:,2]/c['H'],0,1)**1.6,0*V[:,0],.3+0*V[:,0],1+0*V[:,0]],-1); F=np.concatenate(F); return tri(V,np.concatenate(N),np.concatenate(U),F,K,np.full(len(F),f'M_longe_{porte}'))
T=lambda i:dict(index=i); pb=lambda n,**k:dict(pbrMetallicRoughness=dict(baseColorTexture=T(f'{PRE}{n}_cor.jpg'),metallicRoughnessTexture=T(f'{PRE}{n}_orm.jpg')),normalTexture=T(f'{PRE}{n}_normal.jpg'),occlusionTexture=T(f'{PRE}{n}_orm.jpg'),**k)
def mats(): return dict(M_casca=pb('casca'),M_caiada=pb('caiada'),M_sib_calcada=pb('calcada'),M_folha=dict(doubleSided=True,alphaMode='MASK',alphaCutoff=.4,pbrMetallicRoughness=dict(baseColorTexture=T(PRE+'folha_cor.png'),metallicRoughnessTexture=T(PRE+'folha_orm.jpg'),metallicFactor=0),normalTexture=T(PRE+'folha_normal.jpg')),**{f'M_longe_{p}':dict(doubleSided=True,alphaMode='MASK',alphaCutoff=.35,pbrMetallicRoughness=dict(baseColorTexture=T(f'{PRE}longe_{p}_cor.png'),metallicFactor=0,roughnessFactor=.75)) for p in A.PORTE})
def juntar(portes):
    J={}
    for p in portes:
        d=A.faz(p); c=d['c']; V,N,U,F,K,M=d['pele']; R={'madeira':tri(V,N,U,F,K,np.where(M==1,'M_caiada','M_casca'))}; lv=A.tubos(*d['arv'],np.random.default_rng(1),c['H'],leve=True); L1={'madeira':tri(*lv[:5],np.where(lv[5]==1,'M_caiada','M_casca'))}; L2={}
        for e in CLONGE:
            R['folhas_'+e]=folhagem(d,e); L1['folhas_'+e]=folhagem(d,e,1.75); t=tufos(d,e)
            if t: R['tufos_'+e]=t; L1['tufos_'+e]=t
        for k,e in enumerate(CLONGE): L2['longe_'+e]=cruz(p,k)
        J[p]={n:AS.gltf(r,{},mats(),f'{DEST}{ESP}-{p}-{n}.gltf') for n,r in (('l0',R),('l1',L1),('l2',L2))}; J[p]['nos']={n:{k:len(q['M']) for k,q in r.items()} for n,r in (('l0',R),('l1',L1),('l2',L2))}; J[p].update(altura=c['H'],copa=round(2*c['R'],1),tronco=2*c['r0'])
    # calçada: placa, terra e raiz, e o que caiu em cada estação
    d=A.faz('adulta'); bpy.ops.wm.read_factory_settings(use_empty=True); o,h,_=calcada.faz(d); O=MB.objetos(o,{m:cor(m,(.1,.1,.1)) for m in {p['mat'] for p in o.p}}); R=np.load(SAI+'sib_calcada.npy',allow_pickle=True).item(); ps=[p for p in o.p if p['no']=='raiz']; f=lambda k:np.concatenate([p[k][p['F']].reshape(-1,p[k].shape[1]) for p in ps]); R['raiz']=dict(P=f('V'),N=f('N'),UV=f('uv'),M=np.concatenate([np.full(len(p['F']),'M_casca') for p in ps]))
    for e in MIX: q=solto(d,O,e,np.random.default_rng(8)); R['chao_'+e]=dict(P=q[0][q[3].ravel()],N=q[1][q[3].ravel()],UV=q[2][q[3].ravel()],M=np.full(len(q[3]),'M_folha'))
    n=AS.gltf(R,{},mats(),DEST+'sibipiruna-calcada.gltf'); J['calcada']=dict(triangulos=n,medida=[3.0,2.6],x=[-1.5,1.5],z=[-1.65,.95],para='sibipiruna-adulta'); [shutil.copy(SAI+x,DEST+x) for x in os.listdir(SAI) if x.startswith(PRE)]
    json.dump(dict(sistema='metros, +Y cima; zero no pé do tronco; rua para +Z, casa para -Z',estacoes='mostre um só dos nós folhas_<estação>, tufos_<estação> e chao_<estação>; no outono use folhas_verao com o tom puxado para o amarelo e chao_outono',vento=dict(onde='UV1.x, UV1.y, UV2.x, UV2.y, sem virar o Y',UV1x='quanto o tronco verga (0 no chão, 1 no topo)',UV1y='fase do galho, 0 a 1',UV2x='quanto a folha treme (0 no pé, 1 na ponta)',UV2y='sombra de dentro da copa'),troca=dict(l1='a partir de 18 m',l2='a partir de 60 m'),portes=J),open(DEST+'sibipiruna.json','w'),ensure_ascii=False,indent=1)
if __name__=='__main__':
    k=sys.argv[1]; assar() if k=='assa' else longe(sys.argv[2]) if k=='longe' else juntar(sys.argv[2:])
