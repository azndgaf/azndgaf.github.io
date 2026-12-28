# Alvo da prova: a NOSSA cena traçada no Cycles, com o sol e o céu que o jogo calculou. uso: python3 alvo.py pasta camera amostras [largura]
import bpy,sys,json,math,numpy as np
from mathutils import Matrix
O,cam,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]);W=int(sys.argv[4]) if len(sys.argv)>4 else 960;H=W*9//16
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;e=json.load(open(f'{O}/{cam}-est.json'))
def img(n,a,cs='Non-Color'):
    h,w=a.shape[:2];i=bpy.data.images.new(n,w,h,alpha=True,float_buffer=True);i.colorspace_settings.name=cs;i.pixels.foreach_set(a.astype(np.float32).ravel());i.pack();return i
cor=np.fromfile(f'{O}/{cam}-cor.f32',np.float32).reshape(540,960,4).copy();vid=np.clip(1-cor[...,3],0,1);cor[...,:3]=np.clip(cor[...,:3],.004,.86);cor[...,3]=1;I=img('cor',cor);m=np.repeat(vid[...,None],4,2);m[...,3]=1;IV=img('vidro',m)
def mat(q):
    M=bpy.data.materials.new(q['nome']);M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;N.clear();out=N.new('ShaderNodeOutputMaterial');P=N.new('ShaderNodeBsdfPrincipled');P.inputs['Roughness'].default_value=max(.05,q.get('rug') or .8);P.inputs['Metallic'].default_value=q.get('metal') or 0;P.inputs['Specular IOR Level'].default_value=.3
    c=[min(.86,max(.004,v)) for v in q['cor']]+[1];T=N.new('ShaderNodeTexCoord');X=N.new('ShaderNodeTexImage');X.image=I;X.interpolation='Closest';X.extension='EXTEND';L.new(T.outputs['Window'],X.inputs['Vector']);LP=N.new('ShaderNodeLightPath');mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=c;L.new(LP.outputs['Is Camera Ray'],mx.inputs[0]);L.new(X.outputs['Color'],mx.inputs[7]);L.new(mx.outputs[2],P.inputs['Base Color']);sh=P.outputs[0]
    if q['nome']=='fachada':
        G=N.new('ShaderNodeBsdfGlossy');G.inputs['Roughness'].default_value=.03;V=N.new('ShaderNodeTexImage');V.image=IV;V.extension='EXTEND';L.new(T.outputs['Window'],V.inputs['Vector']);F=N.new('ShaderNodeFresnel');F.inputs[0].default_value=1.52;mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';L.new(V.outputs['Color'],mu.inputs[0]);L.new(F.outputs[0],mu.inputs[1]);A=N.new('ShaderNodeMixShader');L.new(mu.outputs[0],A.inputs[0]);L.new(sh,A.inputs[1]);L.new(G.outputs[0],A.inputs[2]);sh=A.outputs[0]
    if q['uv']:
        f=bpy.data.images.get('folha.png') or bpy.data.images.load(f'{O}/folha.png');Z=N.new('ShaderNodeTexImage');Z.image=f;L.new(T.outputs['UV'],Z.inputs['Vector']);D=N.new('ShaderNodeBsdfDiffuse');L.new(mx.outputs[2],D.inputs[0]);R=N.new('ShaderNodeBsdfTranslucent');L.new(mx.outputs[2],R.inputs[0]);B=N.new('ShaderNodeMixShader');B.inputs[0].default_value=.3;L.new(D.outputs[0],B.inputs[1]);L.new(R.outputs[0],B.inputs[2]);tr=N.new('ShaderNodeBsdfTransparent');gt=N.new('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=.4;L.new(Z.outputs['Alpha'],gt.inputs[0]);A=N.new('ShaderNodeMixShader');L.new(gt.outputs[0],A.inputs[0]);L.new(tr.outputs[0],A.inputs[1]);L.new(B.outputs[0],A.inputs[2]);sh=A.outputs[0]
    L.new(sh,out.inputs[0]);return M
def malha(q,V,U=None):
    V=np.stack([V[:,0],-V[:,2],V[:,1]],1);n=len(V);me=bpy.data.meshes.new(q['nome']);me.vertices.add(n);me.vertices.foreach_set('co',V.ravel());me.loops.add(n);me.loops.foreach_set('vertex_index',np.arange(n,dtype=np.int32));me.polygons.add(n//3);me.polygons.foreach_set('loop_start',np.arange(0,n,3,dtype=np.int32))
    if U is not None: me.uv_layers.new(name='UVMap').data.foreach_set('uv',U.ravel())
    me.update();o=bpy.data.objects.new(q['nome'],me);me.materials.append(mat(q));S.collection.objects.link(o)
for i,q in enumerate(json.load(open(f'{O}/malhas.json'))):
    V=np.fromfile(f'{O}/m{i}.bin',np.float32).reshape(-1,3);malha(q,V,np.fromfile(f'{O}/u{i}.bin',np.float32).reshape(-1,2) if q['uv'] else None)
a=1500;h=-.35 if any(q['nome']=='obra' for q in json.load(open(f'{O}/malhas.json'))) else -.002;malha({'nome':'asfalto','cor':[.1,.1,.1],'uv':False},np.array([[-a,h,-a],[-a,h,a],[a,h,a],[-a,h,-a],[a,h,a],[a,h,-a]],np.float32))
# céu: o panorama do próprio jogo, sem o disco do sol; o sol entra como luz de meio grau
p=np.fromfile(f'{O}/{cam}-pano.f32',np.float32).reshape(128,256,4).copy();p[...,:3]=np.minimum(p[...,:3],6);p[...,3]=1;p=np.roll(p,128,1);w=bpy.data.worlds.new('ceu');S.world=w;w.use_nodes=True;N=w.node_tree.nodes;X=N.new('ShaderNodeTexEnvironment');X.image=img('ceu',p);w.node_tree.links.new(X.outputs[0],N['Background'].inputs[0])
sd=e['sol'];b=(sd[0],-sd[2],sd[1])
from mathutils import Vector
if sd[1]>0:
    l=bpy.data.lights.new('sol','SUN');c=e['cor'];k=max(c);l.color=[v/k for v in c];l.energy=k*math.pi;l.angle=math.radians(.53);o=bpy.data.objects.new('sol',l);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(b).to_track_quat('Z','Y');S.collection.objects.link(o)
M=np.array(e['matriz']).reshape(4,4).T;C=np.array([[1,0,0,0],[0,0,-1,0],[0,1,0,0],[0,0,0,1.]])@M;cd=bpy.data.cameras.new('c');cd.sensor_fit='VERTICAL';cd.angle=math.radians(e['fov']);cd.clip_start=.1;cd.clip_end=4000;co=bpy.data.objects.new('c',cd);co.matrix_world=Matrix(C.tolist());S.collection.objects.link(co);S.camera=co
S.render.engine='CYCLES';cy=S.cycles;cy.device='CPU';cy.samples=spp;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=8;cy.diffuse_bounces=6;cy.glossy_bounces=3;cy.transparent_max_bounces=24;cy.caustics_reflective=False;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.sample_clamp_indirect=8;S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100;S.view_settings.view_transform='Raw';S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.filepath=f'{O}/{cam}-alvo.exr';S.render.threads_mode='AUTO';bpy.ops.render.render(write_still=True)
