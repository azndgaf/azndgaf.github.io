import bpy; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath='/tmp/amassa/tor-quintal-batido.glb')
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.shape_keys:
        for k in o.data.shape_keys.key_blocks: k.value=1. if k.name=='lado_e' else 0.
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
for y in(-.4,0,.3):
    for z in(.45,.55,.62):
        p=Vector((3,y,z)); L=[]
        for _ in range(4):
            h,l,n,i,o,m=bpy.context.scene.ray_cast(dg,p,Vector((-1,0,0)))
            if not h: break
            L.append(f'{o.name}:{o.data.materials[o.evaluated_get(dg).data.polygons[i].material_index].name}@{l.x:.3f}'); p=l-Vector((.0005,0,0))
        print(y,z,L)
