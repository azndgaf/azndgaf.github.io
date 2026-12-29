import sys; from luz import *
bpy.ops.wm.open_mainfile(filepath='/tmp/q/lix/l.blend'); w=float(sys.argv[1]) if len(sys.argv)>1 else 1
for o in list(bpy.data.objects):
    if o.name.startswith('lixo') and w>.5: bpy.data.objects.remove(o); continue
    if o.type=='MESH' and o.data.shape_keys: o.data.shape_keys.key_blocks['amassada_c'].value=w
cena(800,800,12,.3); bpy.ops.mesh.primitive_plane_add(size=20); luz((-2.4,-2.0,2.6),160,(1,.8,.6),.5,(0,0,.7)); luz((2.2,-1.6,1.2),60,(.5,.72,1),.8,(0,0,.6)); luz((1,2,2.4),90,(1,.7,.45),.4,(0,0,.7))
tira((-.9,-1.5,1.35),(0,.1,.62),38,'/tmp/q/v0.png'); tira((1.5,-.5,1.3),(0,.1,.66),38,'/tmp/q/v1.png'); tira((.2,1.7,1.3),(0,.1,.66),38,'/tmp/q/v2.png')
