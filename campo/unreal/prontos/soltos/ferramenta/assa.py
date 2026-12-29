# transforma material procedural em textura e exporta. python3 assa.py nome
import sys,bpy,os,json; bpy.ops.wm.read_factory_settings(use_empty=True); exec(open('/tmp/solto/obj.py').read()); k=sys.argv[-1]; S='/tmp/solto/sai/'; os.makedirs(S,exist_ok=True)
o=TODOS[k](); vidro=k in('garrafa_600','garrafa_600_vazia','long_neck'); T={'cadeira':2048,'botijao':1024,'saco_de_lixo':2048,'tijolo':1024,'teclado':2048,'monitor':1024}.get(k,1024)
# origem no centro de massa aproximado (centro da caixa), objeto em pe
import mathutils; bb=[o.matrix_world@mathutils.Vector(c) for c in o.bound_box]; mn=mathutils.Vector([min(b[i] for b in bb) for i in range(3)]); mx=mathutils.Vector([max(b[i] for b in bb) for i in range(3)]); c=(mn+mx)/2; cm={'cadeira':(c.x,c.y,mn.z+.42),'monitor':(c.x,c.y,mn.z+.24)}.get(k,tuple(c)); 
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=2; sc.cycles.use_denoising=False
if not vidro:
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.0015,area_weight=.2); bpy.ops.object.mode_set(mode='OBJECT')
    ims={}
    def alvo(n,cs): 
        im=bpy.data.images.new(k+'_'+n,T,T,alpha=False); im.colorspace_settings.name=cs; ims[n]=im
        for m in o.data.materials: nd=m.node_tree.nodes.new('ShaderNodeTexImage'); nd.image=im; m.node_tree.nodes.active=nd
    def emite(inp):
        volta=[]
        for m in o.data.materials:
            nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); e=nt.nodes.new('ShaderNodeEmission'); i=b.inputs[inp]
            if i.links: nt.links.new(i.links[0].from_socket,e.inputs[0])
            else: v=i.default_value; e.inputs[0].default_value=tuple(v) if hasattr(v,'__len__') else (v,v,v,1)
            volta.append((nt,b,out)); nt.links.new(e.outputs[0],out.inputs[0])
        return volta
    for n,inp,cs in(('cor','Base Color','sRGB'),('rug','Roughness','Non-Color'),('met','Metallic','Non-Color')):
        alvo(n,cs); vt=emite(inp); bpy.ops.object.bake(type='EMIT',margin=6)
        for nt,b,out in vt: nt.links.new(b.outputs[0],out.inputs[0])
    alvo('normal','Non-Color'); sc.cycles.samples=16; bpy.ops.object.bake(type='NORMAL',margin=6); alvo('ao','Non-Color'); sc.cycles.samples=48; sc.world=bpy.data.worlds.new('w'); bpy.ops.object.bake(type='AO',margin=6)
    from PIL import Image
    A={n:(np.array(im.pixels[:],'f4').reshape(T,T,4)[::-1,:,:3]) for n,im in ims.items()}
    # .pixels de imagem sRGB vem na propria codificacao da imagem
    sv=lambda a,n:Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save(S+f'T_{k}_{n}.png'); sv(A['cor'],'cor'); sv(A['normal'],'normal'); sv(np.stack([A['ao'][...,0],A['rug'][...,0],A['met'][...,0]],2),'orm'); print('cor media',A['cor'].mean((0,1)).round(3),'rug',A['rug'].mean().round(2),'met',A['met'].mean().round(2))
    m=bpy.data.materials.new('M_'+k); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    def tx(n,cs): q=nt.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(S+f'T_{k}_{n}.png'); q.image.colorspace_settings.name=cs; return q
    nt.links.new(tx('cor','sRGB').outputs[0],b.inputs['Base Color']); sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tx('orm','Non-Color').outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],b.inputs['Roughness']); nt.links.new(sp.outputs[2],b.inputs['Metallic']); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tx('normal','Non-Color').outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    o.data.materials.clear(); o.data.materials.append(m)
    for p in o.data.polygons: p.material_index=0
o.data.transform(mathutils.Matrix.Translation(-mathutils.Vector(cm))); o.location=(0,0,0)
bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.export_scene.gltf(filepath=S+k+'.glb',export_format='GLB',use_selection=True,export_yup=True,export_image_format='NONE' if not vidro else 'AUTO',export_apply=True); print(k,'pronto',sum(len(p.vertices)-2 for p in o.data.polygons),'altura do pivo ate o chao',round(cm[2]-mn.z,3),flush=True)
