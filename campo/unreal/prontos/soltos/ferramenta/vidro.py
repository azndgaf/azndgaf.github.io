import bpy,glob
for k in ['garrafa_600','garrafa_600_vazia','long_neck']:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'/tmp/solto/sai/{k}.glb')
    for m in bpy.data.materials:
        b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
        print(k,m.name,[(i,round(b.inputs[i].default_value,2),b.inputs[i].is_linked) for i in ['Roughness','Metallic','Transmission Weight','IOR']],[round(x,2) for x in b.inputs['Base Color'].default_value])
        if b.inputs['Transmission Weight'].default_value>.3 or 'vidro' in m.name.lower():
            b.inputs['Roughness'].default_value=.05; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.52
    bpy.ops.export_scene.gltf(filepath=f'/tmp/solto/pronto/{k}.glb',export_format='GLB')
