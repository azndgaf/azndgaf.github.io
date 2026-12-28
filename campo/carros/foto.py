import os

import bpy,sys,math,os,numpy as np; from mathutils import Vector
# uso: foto.py arq.npz saida [vistas] [larg] [amostras]
D=np.load(sys.argv[1]); vis=(sys.argv[3] if len(sys.argv)>3 else 'fq,tq,l').split(','); W=int(sys.argv[4]) if len(sys.argv)>4 else 900; AM=int(sys.argv[5]) if len(sys.argv)>5 else 20
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
me=bpy.data.meshes.new('c'); me.from_pydata(D['v'].tolist(),[],D['f'].tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
H=str(D['cor']) if 'cor' in D else '#b01810'; lin=lambda v:(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4); COR=tuple(lin(int(H[i:i+2],16)/255) for i in (1,3,5))
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; s=lambda **k:[b.inputs.__getitem__(a.replace('_',' ')).__setattr__('default_value',v) for a,v in k.items()]
    vid=lambda cor,al,r=.0:(s(Base_Color=(*cor,1),Roughness=.0,Metallic=0.,Alpha=al,Specular_IOR_Level=1.,Coat_Weight=1.,Coat_Roughness=0.))
    T=dict(pintura=dict(Base_Color=(*COR,1),Roughness=.36,Coat_Weight=1.,Coat_Roughness=.015),cromado=dict(Base_Color=(.80,.81,.83,1),Metallic=1.,Roughness=.07),refletor=dict(Base_Color=(.90,.91,.93,1),Metallic=1.,Roughness=.10),farol_fundo=dict(Base_Color=(.16,.165,.175,1),Metallic=.7,Roughness=.28),
     aro=dict(Base_Color=(.62,.63,.65,1),Metallic=.9,Roughness=.24,Coat_Weight=.6),calota=dict(Base_Color=(.55,.56,.58,1),Metallic=.75,Roughness=.30,Coat_Weight=.5),aro_escuro=dict(Base_Color=(.10,.10,.105,1),Metallic=.6,Roughness=.4),disco=dict(Base_Color=(.42,.41,.40,1),Metallic=1.,Roughness=.33),tambor=dict(Base_Color=(.05,.05,.05,1),Metallic=.5,Roughness=.6),pinca=dict(Base_Color=(.14,.14,.145,1),Metallic=.6,Roughness=.5),miolo=dict(Base_Color=(.5,.51,.53,1),Metallic=.9,Roughness=.25),
     pneu=dict(Base_Color=(.018,.018,.019,1),Roughness=.72),banda=dict(Base_Color=(.022,.022,.022,1),Roughness=.85),pneu_lado=dict(Base_Color=(.018,.018,.019,1),Roughness=.68),borracha=dict(Base_Color=(.012,.012,.012,1),Roughness=.55),plastico=dict(Base_Color=(.028,.028,.030,1),Roughness=.58),preto=dict(Base_Color=(.004,.004,.004,1),Roughness=.9),preto_liso=dict(Base_Color=(.008,.008,.009,1),Roughness=.12),serigrafia=dict(Base_Color=(.004,.004,.004,1),Roughness=.35),
     espelho=dict(Base_Color=(.92,.93,.95,1),Metallic=1.,Roughness=.01),bulbo=dict(Base_Color=(.85,.85,.82,1),Roughness=.05),ambar=dict(Base_Color=(.95,.28,.01,1),Roughness=.1),placa=dict(Base_Color=(.82,.83,.84,1),Roughness=.35),lente_grossa=dict(Base_Color=(.75,.80,.88,1),Metallic=.4,Roughness=.02),
     motor_bloco=dict(Base_Color=(.32,.32,.33,1),Metallic=.8,Roughness=.5),motor_tampa=dict(Base_Color=(.22,.225,.23,1),Metallic=.6,Roughness=.45),radiador=dict(Base_Color=(.05,.05,.05,1),Metallic=.7,Roughness=.5),reservatorio=dict(Base_Color=(.70,.69,.62,1),Roughness=.4),bateria_polo=dict(Base_Color=(.5,.02,.02,1),Roughness=.5),escape=dict(Base_Color=(.20,.17,.15,1),Metallic=.8,Roughness=.6),pintura_fosca=dict(Base_Color=(*[v*.55 for v in COR],1),Roughness=.55),aco=dict(Base_Color=(.30,.305,.31,1),Metallic=.85,Roughness=.42),acrilico=dict(Base_Color=(.92,.92,.88,1),Roughness=.25,Emission_Color=(1,.96,.85,1),Emission_Strength=.6),led_vermelho=dict(Base_Color=(1,.02,.01,1),Emission_Color=(1,.02,.01,1),Emission_Strength=30.),led_branco=dict(Base_Color=(1,1,1,1),Emission_Color=(1,1,1,1),Emission_Strength=12.),led_ambar=dict(Base_Color=(1,.4,.02,1),Emission_Color=(1,.35,.02,1),Emission_Strength=20.),cinza=dict(Base_Color=(.33,.33,.335,1),Roughness=.45),vermelho=dict(Base_Color=(.62,.008,.010,1),Roughness=.16,Coat_Weight=1.,Coat_Roughness=.03),painel=dict(Base_Color=(.035,.035,.038,1),Roughness=.62),painel_claro=dict(Base_Color=(.20,.195,.185,1),Roughness=.65),tecido=dict(Base_Color=(.060,.062,.070,1),Roughness=.95,Sheen_Weight=.4),tecido2=dict(Base_Color=(.115,.12,.135,1),Roughness=.95,Sheen_Weight=.4),forro=dict(Base_Color=(.42,.41,.39,1),Roughness=.95),carpete=dict(Base_Color=(.025,.025,.027,1),Roughness=1.),cinto=dict(Base_Color=(.02,.02,.022,1),Roughness=.7),tela=dict(Base_Color=(.01,.012,.016,1),Roughness=.08),mostrador=dict(Base_Color=(.01,.01,.012,1),Roughness=.3),ponteiro=dict(Base_Color=(.9,.12,.03,1),Roughness=.4),marca=dict(Base_Color=(.75,.76,.78,1),Roughness=.5),couro=dict(Base_Color=(.022,.022,.024,1),Roughness=.45))
    if n=='vidro': vid((.012,.020,.018),.42)
    elif n=='lente': vid((.9,.93,.96),.10)
    elif n=='lente_re': vid((.90,.91,.92),.32)
    elif n=='lanterna': vid((.55,.004,.006),.62)
    elif n in T: s(**T[n])
    else: s(Base_Color=(1,0,1,1)); print('SEM MATERIAL',n)
    return m
for n in D['nomes']: me.materials.append(mat(str(n)))
if os.environ.get('ABRE'):        # abre a tampa: gira as peças em volta da dobradiça
    pp=D['p'].astype(str); alvo=np.array([any(q.startswith(k) for k in os.environ.get('PECAS_TAMPA','tampa,vidro_t,emblema_t').split(',')) for q in pp]); vi=np.unique(D['f'][alvo]); vv=D['v'].copy(); ab=np.radians(float(os.environ['ABRE'])); hx,hz=[float(k) for k in os.environ['EIXO'].split(',')]
    dz_=None; dx,dz=vv[vi,0]-hx,vv[vi,2]-hz; vv[vi,0]=hx+dx*np.cos(ab)+dz*np.sin(ab); vv[vi,2]=hz-dx*np.sin(ab)+dz*np.cos(ab); me.vertices.foreach_set('co',vv.ravel()); nn=D['n'].copy(); a0,a2=nn[vi,0].copy(),nn[vi,2].copy(); nn[vi,0]=a0*np.cos(ab)+a2*np.sin(ab); nn[vi,2]=-a0*np.sin(ab)+a2*np.cos(ab); D=dict(D); D['n']=nn
if os.environ.get('ABRE'):        # tampão levanta pelos cordões; luz do porta-malas
    vi=np.unique(D['f'][np.char.startswith(D['p'].astype(str),'tampao')])
    if len(vi):
        vv=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',vv); vv=vv.reshape(-1,3); hx,hz=vv[vi,0].max(),vv[vi,2].max(); ab=np.radians(52); dx,dz=vv[vi,0]-hx,vv[vi,2]-hz; vv[vi,0]=hx+dx*np.cos(ab)+dz*np.sin(ab); vv[vi,2]=hz-dx*np.sin(ab)+dz*np.cos(ab); me.vertices.foreach_set('co',vv.ravel()); nn=D['n']; a0,a2=nn[vi,0].copy(),nn[vi,2].copy(); nn[vi,0]=a0*np.cos(ab)+a2*np.sin(ab); nn[vi,2]=-a0*np.sin(ab)+a2*np.cos(ab)
me.polygons.foreach_set('material_index',D['m'].astype(int).tolist()); me.update(); me.normals_split_custom_set_from_vertices(D['n'].tolist())
o=bpy.data.objects.new('c',me); S.collection.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=80); g=bpy.data.materials.new('ch'); g.use_nodes=True; b=g.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.10,.10,.105,1); b.inputs['Roughness'].default_value=.45; bpy.context.object.data.materials.append(g)
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.10,.11,.125,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
def luz(p,alvo,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e; l.color=c; q=bpy.data.objects.new('a',l); S.collection.objects.link(q); q.location=p; q.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((0,0,4.2),(0,0,0),6.5,1.6,420); luz((1,5,2.2),(0,0,.7),7,.9,260,(1,.97,.93)); luz((1,-5,2.2),(0,0,.7),7,.9,260,(.93,.97,1)); luz((6.5,0,1.8),(0,0,.6),4,.8,150); luz((-6.5,0,1.8),(0,0,.6),4,.8,150)
if os.environ.get('ABRE'): luz((-1.9,.1,1.35),(-1.5,0,.45),.5,.25,9,(1,.93,.82))
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); S.collection.objects.link(cam); S.camera=cam
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=AM; S.cycles.use_denoising=True; R.resolution_x=W; R.resolution_y=int(W*.5625); S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
V=dict(gx=((2.2,1.5,2.0),(-.3,0,1.45),75),fi=((-2.3,1.9,1.35),(-1.25,-.7,1.0),70),cp=((2.6,1.5,1.75),(1.05,.25,.86),55),ci=((-.2,2.6,1.25),(-.55,.75,.93),60),pf=((2.6,2.4,.55),(1.72,.72,.33),70),fa=((3.4,1.3,.85),(1.95,.55,.62),75),pt2=((-3.3,1.6,.95),(-1.7,.45,.70),62),ma=((-3.55,.75,1.75),(-1.35,.0,.72),50),mb=((-4.6,2.3,1.55),(-1.2,0,.95),50),pl=((-3.25,.42,1.02),(-1.6,.0,.70),64),fq=((5.2,3.6,1.25),(.1,0,.62),62),tq=((-5.0,3.7,1.5),(-.1,0,.64),62),l=((0,7.6,.95),(0,0,.68),62),f=((7.5,0,.95),(0,0,.66),85),t=((-7.5,0,1.1),(0,0,.7),85),cima=((.01,0,9),(0,0,0),62),df=((3.6,1.5,1.0),(1.75,.5,.62),62),dt=((-3.6,1.7,1.2),(-1.6,.5,.75),62),dl=((1.4,3.0,1.35),(.45,.6,.8),50),cofre=((2.9,.9,1.75),(1.25,0,.62),40),int=((-.28,.36,1.18),(1.0,.18,.80),20))
for k in vis:
    if k=='cofre' and 'p' in D:
        import bmesh; sel=np.isin(D['p'].astype(str),['capo_e','capo_d']); bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.faces[i] for i in np.where(sel)[0]],context='FACES'); bm.to_mesh(me); bm.free()
    p,a,l=V[k]; cam.location=p; cam.data.lens=l; cam.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.data.clip_start=.02; R.filepath=f'{sys.argv[2]}-{k}.png'; bpy.ops.render.render(write_still=True)
