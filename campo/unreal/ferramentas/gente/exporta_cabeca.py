"""Cabeça neutra para o Mesh to MetaHuman: python3 exporta_cabeca.py ela|ele
Usa o que escultura/rosto.py e assa.py já fizeram (/home/claude/tmp/<nome>.npz e _leve.npz). Sai em exporta/gente/, em metros, Y para cima, origem no meio dos olhos."""
import bpy,bmesh,numpy as np,cv2,sys,os,json
from scipy.spatial import cKDTree
n=sys.argv[1];ELA=n=='ela';A=os.path.dirname(os.path.abspath(__file__));SAI=A+'/../../exporta/gente/';PG=A+'/../../../personagem/protagonistas/';d=np.load(f'/home/claude/tmp/{n}_leve.npz');g=np.load(f'/home/claude/tmp/{n}.npz')
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;vira=lambda v:np.stack([v[:,0],-v[:,2],v[:,1]],1)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.power(np.maximum(c,1e-9),1/2.4)-.055);lin=lambda s:np.where(s<=.04045,s/12.92,((s+.055)/1.055)**2.4)
# texturas: a cor já com o acerto que o jogo faz por fora
c=cv2.imread(PG+f'{n}_cabeca_cor.webp').astype('f4')/255;c=lin(c);l=(c@np.array([.0722,.7152,.2126],'f4'))[...,None];c=np.maximum(l+(c-l)*1.16,0)*np.array([1.06,1.075,1.13],'f4');cv2.imwrite(SAI+f'{n}_pele_cor.jpg',(np.clip(srgb(c),0,1)*255+.5).astype('u1'),[1,94]);del c,l
t=cv2.imread(PG+f'{n}_cabeca_det.webp').astype('f4')/255;asp=t[...,0];nx=-(t[...,2]*2-1);ny=-(t[...,1]*2-1);k=1/np.sqrt(nx*nx+ny*ny+1);cv2.imwrite(SAI+f'{n}_pele_normal.jpg',(np.stack([k,ny*k,nx*k],-1)*127.5+128).clip(0,255).astype('u1'),[1,95])
r=(asp*255).clip(0,255).astype('u1');cv2.imwrite(SAI+f'{n}_pele_orm.jpg',cv2.resize(np.stack([r*0,r,r*0+255],-1),(2048,2048),interpolation=cv2.INTER_AREA),[1,92])
# olho: íris e esclera desenhadas de frente, o raio da folha cresce com a raiz do ângulo para sobrar resolução na íris
W=2048;ps=dict(ela=([.018,.0088,.0048],[.050,.022,.0095]),ele=([.020,.0105,.0060],[.060,.029,.013]))[n];rn=np.random.default_rng(5);yy,xx=np.mgrid[0:W,0:W].astype('f4');u=(xx+.5)/W-.5;v=.5-(yy+.5)/W;ra=np.hypot(u,v)*2;an=np.pi*np.minimum(ra,1)**(1/.6);a=np.arctan2(v,u);ri=np.where(an<1.57,np.sin(an),2)/.525
def ru(ka,kr): q=rn.random((kr,ka)).astype('f4');q=np.concatenate([q,q[:,:1]],1);return cv2.remap(cv2.resize(q,None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC),((a/np.pi+1)/2*ka*8).astype('f4'),(np.clip(ri/1.1,0,1)*(kr*8-1)).astype('f4'),cv2.INTER_LINEAR)
f1,f2,f3=ru(95,4),ru(210,6),ru(38,5);r1=np.clip((ri-.36)/.64,0,1);fib=f1*.55+f2*.45;col=np.exp(-((r1-.24-(f3-.5)*.2)/.16)**2);i1,i2=[np.array(q) for q in ps];w=np.clip(col*.8+(fib-.5)*1.5+.25,0,1)[...,None];ir=(i1+(i2-i1)*w)*((.55+.95*fib)*(1-.84*sm(.70,1.,ri)))[...,None]*1.15;ir+=(.0018-ir)*sm(.39,.33,ri)[...,None]
lado=sm(.5,1.,np.abs(np.sin(np.minimum(an,1.57))*np.cos(a)));q=cv2.resize(rn.random((48,48)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC);q2=cv2.resize(rn.random((130,130)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC);ve=np.clip(1-np.abs(2*(q*.75+q2*.25)-1),0,1)**22
e=np.array([.36,.31,.285])*(.96+.08*q)[...,None];e+=(np.array([.36,.19,.155])-e)*(lado*.55)[...,None];e+=(np.array([.45,.12,.09])-e)*(ve*(.10+.55*lado)).clip(0,.5)[...,None];w=sm(1.07,.94,ri+(q2-.5)*.04)[...,None];e+=(ir-e)*w;cv2.imwrite(SAI+f'{n}_olho_cor.jpg',(np.clip(srgb(e[...,::-1]),0,1)*255+.5).astype('u1'),[1,94])
def mat(nome,cor=None,nrm=None,orm=None,base=(.35,.35,.35,1),rug=.6):
    m=bpy.data.materials.new(nome);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rug;b.inputs['Base Color'].default_value=base
    def im(p,dado): x=N.nodes.new('ShaderNodeTexImage');x.image=bpy.data.images.load(SAI+p);x.image.colorspace_settings.name='Non-Color' if dado else 'sRGB';return x
    if cor: N.links.new(im(cor,0).outputs[0],b.inputs['Base Color'])
    if nrm: q=N.nodes.new('ShaderNodeNormalMap');N.links.new(im(nrm,1).outputs[0],q.inputs['Color']);N.links.new(q.outputs[0],b.inputs['Normal'])
    if orm: q=N.nodes.new('ShaderNodeSeparateColor');N.links.new(im(orm,1).outputs[0],q.inputs[0]);N.links.new(q.outputs[1],b.inputs['Roughness']);N.links.new(q.outputs[2],b.inputs['Metallic'])
    return m
# cabeça: corta o busto num plano inclinado, acima da clavícula, e fecha embaixo
V,T,U=d['V'].astype(float),d['T'],d['U'];me=bpy.data.meshes.new(n+'_cabeca');me.from_pydata((vira(V)/100).tolist(),[],T.tolist());uv=me.uv_layers.new(name='UVMap');q=U.reshape(-1,2).copy();q[:,1]=1-q[:,1];uv.data.foreach_set('uv',q.astype('f4').ravel());me.materials.append(mat(n+'_pele',f'{n}_pele_cor.jpg',f'{n}_pele_normal.jpg',f'{n}_pele_orm.jpg'));me.materials.append(mat(n+'_tampa'))
bm=bmesh.new();bm.from_mesh(me);p0=np.array([0,-.004,-.168 if ELA else -.172]);no=np.array([0,-.22,-1.]);no/=np.linalg.norm(no);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=p0,plane_no=no,clear_outer=True)
bo=[e_ for e_ in bm.edges if e_.is_boundary];# leque de cada laço até o centro dele
tp=[];resta=set(bo)
while resta:
    pil=[resta.pop()];la=[pil[0]]
    while pil:
        for v_ in pil.pop().verts:
            for q_ in v_.link_edges:
                if q_ in resta: resta.discard(q_);pil.append(q_);la.append(q_)
    vs={v_ for q_ in la for v_ in q_.verts};ce=bm.verts.new(sum((v_.co for v_ in vs),type(la[0].verts[0].co)((0,0,0)))/len(vs))
    for q_ in la:
        l_=q_.link_loops[0];tp.append(bm.faces.new((l_.link_loop_next.vert,l_.vert,ce)))
    print('laço',len(la))
for x in tp: x.material_index=1
bmesh.ops.triangulate(bm,faces=[x for x in bm.faces if len(x.verts)>3]);ab=sum(e_.is_boundary for e_ in bm.edges);nm=sum(not e_.is_manifold for e_ in bm.edges);so=sum(not v_.link_faces for v_ in bm.verts);bm.normal_update();bm.to_mesh(me);bm.free()
P=np.array([v_.co for v_ in me.vertices]);_,i=cKDTree(vira(V)/100).query(P);NV=vira(d['N'].astype(float))[i];nl=np.repeat(0.,len(me.loops)*3).reshape(-1,3)
for f_ in me.polygons:
    f_.use_smooth=True
    for l_ in f_.loop_indices: nl[l_]=no if f_.material_index else NV[me.loops[l_].vertex_index]
me.normals_split_custom_set(nl.tolist());ob=bpy.data.objects.new(n+'_cabeca',me);S.collection.objects.link(ob)
mo=mat(n+'_olho',f'{n}_olho_cor.jpg',rug=.12);R=(1.2451741857 if ELA else 1.2100988906);cent=[]
for s,k in(('E','eL'),('D','eR')):
    ce=g[k].mean(0);cent.append((ce/100).round(5).tolist());na,nb=72,64;th=np.pi*np.linspace(0,1,nb+1)**1.35;ph=np.linspace(0,2*np.pi,na,endpoint=False);TH,PH=np.meshgrid(th[1:-1],ph,indexing='ij');dirs=np.stack([np.sin(TH)*np.cos(PH),np.sin(TH)*np.sin(PH),np.cos(TH)],-1).reshape(-1,3);dirs=np.concatenate([[[0,0,1]],dirs,[[0,0,-1]]]);ang=np.arccos(np.clip(dirs[:,2],-1,1));PP=ce+dirs*(R+.06*sm(.60,.12,ang))[:,None];F=[]
    ix=lambda i_,j_:1+i_*na+j_%na;F+=[(0,ix(0,j),ix(0,j+1)) for j in range(na)];F+=[(ix(i_,j),ix(i_+1,j),ix(i_+1,j+1),ix(i_,j+1)) for i_ in range(nb-2) for j in range(na)];F+=[(len(PP)-1,ix(nb-2,j+1),ix(nb-2,j)) for j in range(na)]
    m=bpy.data.meshes.new(f'{n}_olho_{s}');m.from_pydata((vira(PP)/100).tolist(),[],F);ul=m.uv_layers.new(name='UVMap');rr=.5*(ang/np.pi)**.6;ps_=np.arctan2(dirs[:,1],dirs[:,0]);uu=np.stack([.5+rr*np.cos(ps_),.5+rr*np.sin(ps_)],1);ul.data.foreach_set('uv',uu[[l_.vertex_index for l_ in m.loops]].astype('f4').ravel());m.shade_smooth();m.materials.append(mo);S.collection.objects.link(bpy.data.objects.new(m.name,m))
bpy.ops.export_scene.gltf(filepath=SAI+n+'_cabeca.gltf',export_format='GLTF_SEPARATE',export_yup=True,export_tangents=False,export_image_format='AUTO',export_keep_originals=True,export_animations=False)
print(n,'tri',len(me.polygons),'tampa',len(tp),'borda',ab,'nao manifold',nm,'ponto solto',so,'olhos',cent)
