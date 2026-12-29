import sys; from luz import *
arq,forma=sys.argv[1:3]; bpy.ops.wm.open_mainfile(filepath=arq)
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.data.shape_keys: 
        for k in o.data.shape_keys.key_blocks[1:]: k.value=float(k.name==forma)
cena(800,800,10,.3); bpy.ops.mesh.primitive_plane_add(size=30); luz((-4,-4,4),500,(1,.8,.6),.7,(0,0,1)); luz((3,-3,2),200,(.5,.72,1),.8,(0,0,1)); luz((1,4,4),250,(1,.7,.45),.6,(0,0,1))
for i,c in enumerate(eval(sys.argv[3])): tira(*c,f'/tmp/q/v{i}.png')
