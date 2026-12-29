import sys,bpy,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
pos=dict(botijao=((.62,.42),.253,.6),cadeira=((-.62,.50),.42,-.45),saco_de_lixo=((.10,.72),.232,.3),monitor=((-.02,.18),.24,.28),teclado=((.02,-.22),.013,.18),tijolo=((.50,-.10),.03,.5),garrafa_600=((.33,.02),.146,0),long_neck=((.255,-.05),.116,1),garrafa_600_vazia=((-.36,-.20),.0365,.9))
for k,(p,h,r) in pos.items():
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'/tmp/solto/pronto/{k}.glb'); n=[o for o in bpy.data.objects if o not in a]
    e=bpy.data.objects.new(k,None); bpy.context.scene.collection.objects.link(e)
    for o in n:
        if o.parent is None: o.parent=e
    e.location=(p[0],p[1],h); e.rotation_euler=(math.pi/2 if k=='garrafa_600_vazia' else 0,0,r)
src=open('/tmp/solto/cena.py').read().split('\n')
exec("exec(open('/tmp/solto/obj.py').read())")
A=sys.argv[sys.argv.index('--')+1:]
i=[j for j,l in enumerate(src) if l.startswith('sc=bpy')][0]
exec('\n'.join(src[i:]))
