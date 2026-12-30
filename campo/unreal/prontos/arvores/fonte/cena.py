"""Fotografa a árvore no Blender. python3 cena.py porte estacao vistas largura saida [EV]"""
import bpy,sys,os,math,numpy as np; from mathutils import Vector; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); import arvore as A
SAI=A.SAI; PRE=os.environ.get('ARV_PRE','T_sib_')
MIX=dict(verao=([('f_verde1',4),('f_verde2',3),('f_verde3',3),('f_nova',.6)],1.),outono=([('f_verde1',3),('f_verde2',3),('f_verde3',3),('f_mista',1.3),('f_amarela',.5)],.9),inverno=([('f_verde1',2),('f_verde2',2),('f_mista',3),('f_amarela',2),('f_seca',1)],.55),primavera=([('f_verde1',2),('f_verde2',4),('f_nova',2.5)],.85))
def mat_folha():
    m=bpy.data.materials.new('folha'); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes['Material Output']; I=lambda f,cs='sRGB':(lambda i:(setattr(i,'image',bpy.data.images.load(SAI+f,check_existing=True)),setattr(i.image.colorspace_settings,'name',cs),i)[-1])(t.nodes.new('ShaderNodeTexImage')); c=I(PRE+'folha_cor.png'); l=I(PRE+'folha_luz.jpg'); r=I(PRE+'folha_orm.jpg','Non-Color'); n=I(PRE+'folha_normal.jpg','Non-Color'); nm=t.nodes.new('ShaderNodeNormalMap'); s=t.nodes.new('ShaderNodeSeparateColor'); L=t.links.new; L(n.outputs[0],nm.inputs[1]); L(r.outputs[0],s.inputs[0]); L(c.outputs[0],b.inputs['Base Color']); L(s.outputs[1],b.inputs['Roughness']); L(nm.outputs[0],b.inputs['Normal']); b.inputs['Specular IOR Level'].default_value=.45
    tr=t.nodes.new('ShaderNodeBsdfTranslucent'); L(l.outputs[0],tr.inputs[0]); ad=t.nodes.new('ShaderNodeMixShader'); ad.inputs[0].default_value=.52; L(b.outputs[0],ad.inputs[1]); L(tr.outputs[0],ad.inputs[2]); tp=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); gt=t.nodes.new('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.4; L(c.outputs[1],gt.inputs[0]); L(gt.outputs[0],mx.inputs[0]); L(tp.outputs[0],mx.inputs[1]); L(ad.outputs[0],mx.inputs[2]); L(mx.outputs[0],o.inputs[0]); return m
def mat_tex(nome,k):
    m=bpy.data.materials.new(nome); m.use_nodes=True; t=m.node_tree; b=t.nodes['Principled BSDF']; L=t.links.new
    def I(f,cs): i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(SAI+f,check_existing=True); i.image.colorspace_settings.name=cs; return i
    c=I(f'{PRE}{k}_cor.jpg','sRGB'); n=I(f'{PRE}{k}_normal.jpg','Non-Color'); r=I(f'{PRE}{k}_orm.jpg','Non-Color'); nm=t.nodes.new('ShaderNodeNormalMap'); s=t.nodes.new('ShaderNodeSeparateColor'); L(n.outputs[0],nm.inputs[1]); L(nm.outputs[0],b.inputs['Normal']); L(r.outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); mu=t.nodes.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=.75; L(c.outputs[0],mu.inputs[6]); L(s.outputs[0],mu.inputs[7]); L(mu.outputs[2],b.inputs['Base Color']); return m
def obj(nome,V,N,U,F,mats,M=None):
    me=bpy.data.meshes.new(nome); F=np.asarray(F,int); me.vertices.add(len(V)); me.vertices.foreach_set('co',np.asarray(V,np.float32).ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(len(F),dtype=np.int32)*3); me.update(calc_edges=True); u=me.uv_layers.new(); u.data.foreach_set('uv',np.asarray(U)[F.ravel()].astype(np.float32).ravel()); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('use_smooth',[True]*len(F))
    if M is not None: me.polygons.foreach_set('material_index',np.asarray(M,np.int32))
    if N is not None: me.normals_split_custom_set_from_vertices(np.asarray(N,np.float32).tolist())
    o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); return o
def ceu(w,h,am,ev=0.,sol=(-.55,.35,-.72),contra=False):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=am; S.cycles.use_denoising=True; S.cycles.max_bounces=8; S.cycles.transparent_max_bounces=40; S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=ev; W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; b=t.nodes['Background']; tc=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'],sp.inputs[0]); t.links.new(sp.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0]); e=r.color_ramp.elements; e[0].color=(.62,.70,.80,1); e[1].color=(.10,.24,.62,1); q=e.new(.18); q.color=(.36,.54,.84,1); b.inputs[1].default_value=1.0
    s=bpy.data.lights.new('sol','SUN'); s.energy=5.5; s.angle=.010; s.color=(1,.90,.76); o=bpy.data.objects.new('sol',s); S.collection.objects.link(o); o.rotation_euler=Vector(sol).to_track_quat('-Z','Y').to_euler(); c=bpy.data.cameras.new('c'); c.clip_start=.03; co=bpy.data.objects.new('cam',c); S.collection.objects.link(co); S.camera=co; return S
def foto(S,de,para,l,arq): c=S.camera; c.data.lens=l; c.location=de; c.rotation_euler=(Vector(para)-Vector(de)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=arq; bpy.ops.render.render(write_still=True)
def planta(porte,est,x=0):
    d=A.faz(porte); c=d['c']; V,N,U,F,K,M=d['pele']; obj('madeira',V+[x,0,0],N,U,F,[mat_tex('casca','casca'),mat_tex('caiada','caiada')],M); mix,den=MIX[est]; O=[o for o in d['O'] if d['g'].random()<den]; f=mat_folha(); q=A.monta_folhas(O,d['g'],c['H'],d['zc'],c['R'],mix); obj('folhas',q[0]+[x,0,0],q[1],q[2],q[3],[f])
    if est=='primavera': q=A.cachos(O,d['pont'],d['g'],c['H'],d['zc'],c['R'],.75); obj('flores',q[0]+[x,0,0],None,q[2],q[3],[f])
    if est=='inverno': q=A.cachos(O,d['pont'],d['g'],c['H'],d['zc'],c['R'],.22,'vagem1'); obj('vagens',q[0]+[x,0,0],None,q[2],q[3],[f])
    return d
VI=dict(longe=((13,-17,1.7),(0,0,5.2),32),perto=((2.6,-3.2,1.65),(0,0,2.3),24),debaixo=((1.6,-1.7,1.6),(-.4,.6,7.),20),casca=((.55,-.75,1.45),(0,0,1.15),35),copa=((3.2,-5.2,3.6),(1.2,-1.8,4.9),40),raiz=((1.35,-1.55,1.0),(0,.05,.10),26),perto_raiz=((.75,-.70,.42),(.25,-.15,.06),30))
def base_rua(d,chao='verao'):
    """calçada partida, terra, raiz e o que caiu"""
    sys.path[:0]=[os.path.join(AQ,'..','..','carros','comum')]; import calcada,monta_base as MB,nos; nos.TREM_LIGADO[:]=[1]; o,h,R=calcada.faz(d); O=MB.objetos(o,{m:mat_tex('casca','casca') if m=='M_casca' else nos.faz(m) for m in {p['mat'] for p in o.p}}); return O,h
def solto(d,O,est,g):
    """folha e flor caídas, deitadas por raio em cima do que existe: placa, terra, raiz"""
    from mathutils.bvhtree import BVHTree; V=[];F=[]
    for ob in O.values(): k=len(V); V+=[tuple(v.co) for v in ob.data.vertices]; F+=[tuple(i+k for i in p.vertices) for p in ob.data.polygons]
    B=BVHTree.FromPolygons(V,F); Q,U,F,N=[],[],[],[]; b=0
    def carta(x,y,s,n,a,z0,m=5):
        nonlocal b; u0,v0,u1,v1=A.CASA[n]; X,Y=np.meshgrid(np.linspace(-.5,.5,m),np.linspace(-.5,.5,m)); px=x+s*(X*math.cos(a)-Y*math.sin(a)); py=y+s*(X*math.sin(a)+Y*math.cos(a)); z=np.full(px.shape,np.nan); 
        for i in np.ndindex(px.shape): r=B.ray_cast(Vector((px[i],py[i],.6)),Vector((0,0,-1.))); z[i]=r[0].z if r[0] and r[0].z<.24 else np.nan
        i=(np.arange(m-1)[:,None]*m+np.arange(m-1)[None]).ravel(); zz=z.ravel(); f=np.vstack([np.stack([i,i+1,i+m+1],-1),np.stack([i,i+m+1,i+m],-1)]); f=f[~np.isnan(zz[f]).any(1)]
        if not len(f): return
        Q.append(np.stack([px,py,np.nan_to_num(z)+z0],-1).reshape(-1,3)); U.append(np.stack([u0+(u1-u0)*(X+.5),v0+(v1-v0)*(Y+.5)],-1).reshape(-1,2)); N.append(np.tile([0,0,1.],(m*m,1))); F.append(f+b); b+=m*m
    n=dict(primavera='tapete_ouro',inverno='tapete_seco',outono='tapete_seco',verao='tapete_seco')[est]; q=dict(primavera=34,inverno=26,outono=12,verao=5)[est]
    for i in range(q): r=1.45*g.random()**.75; a=g.uniform(0,6.28); carta(r*math.cos(a),r*math.sin(a)+.3,g.uniform(.48,.64),n,g.uniform(0,6.28),.0025+.0006*i,12)
    for i in range(dict(primavera=4,inverno=16,outono=10,verao=4)[est]): r=1.4*g.random()**.6; a=g.uniform(0,6.28); carta(r*math.cos(a),r*math.sin(a)+.3,g.uniform(.20,.27),['f_seca','f_seca','f_amarela','f_mista'][g.integers(0,4)],g.uniform(0,6.28),.012+.012*g.random())
    return list(map(np.concatenate,(Q,N,U,F)))
if __name__=='__main__':
    import cv2; porte,est,vs,w,sai=sys.argv[1:6]; bpy.ops.wm.read_factory_settings(use_empty=True); d=planta(porte,est); O,h=base_rua(d); q=solto(d,O,est,np.random.default_rng(8)); obj('chao_solto',*q[:4],[bpy.data.materials['folha']]); g=bpy.data.materials.new('chao'); g.use_nodes=True; g.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.16,.15,.13,1); obj('chao',np.array([[-80,-80,-.06],[80,-80,-.06],[80,80,-.06],[-80,80,-.06]]),None,np.zeros((4,2)),[[0,1,2],[0,2,3]],[g]); w=int(w); S=ceu(w,int(w*.8),int(os.environ.get('AM','32')),float(sys.argv[6]) if len(sys.argv)>6 else .2); fs=[]
    for v in vs.split(','): foto(S,*VI[v],f'{SAI}f_{v}.png'); fs.append(cv2.imread(f'{SAI}f_{v}.png'))
    if len(fs)%2 and len(fs)>1: fs.append(fs[0]*0)
    cv2.imwrite(sai,np.vstack([np.hstack(fs[i:i+2]) for i in range(0,len(fs),2)]) if len(fs)>1 else fs[0],[1,90])
