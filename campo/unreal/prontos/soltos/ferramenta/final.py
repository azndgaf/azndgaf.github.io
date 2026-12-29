import bpy,sys,os
S='/tmp/solto/sai/'; D='/tmp/solto/pronto/'; os.makedirs(D,exist_ok=True)
for k in ['cadeira','saco_de_lixo','botijao','monitor','teclado','tijolo']:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S+k+'.glb')
    o=[o for o in bpy.data.objects if o.type=='MESH']; print(k,len(o),[len(x.data.uv_layers) for x in o],[len(x.data.polygons) for x in o])
    m=bpy.data.materials.new('M_'+k); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes.new; L=nt.links.new
    def t(s,c):
        n=N('ShaderNodeTexImage'); n.image=bpy.data.images.load(f'{S}T_{k}_{s}.png'); n.image.colorspace_settings.name=c; return n
    c=t('cor','sRGB'); L(c.outputs[0],b.inputs['Base Color'])
    r=t('orm','Non-Color'); q=N('ShaderNodeSeparateColor'); L(r.outputs[0],q.inputs[0]); L(q.outputs[1],b.inputs['Roughness']); L(q.outputs[2],b.inputs['Metallic'])
    n=t('normal','Non-Color'); v=N('ShaderNodeNormalMap'); L(n.outputs[0],v.inputs[1]); L(v.outputs[0],b.inputs['Normal'])
    for x in o: x.data.materials.clear(); x.data.materials.append(m)
    bpy.ops.export_scene.gltf(filepath=D+k+'.glb',export_format='GLB',export_tangents=False)
