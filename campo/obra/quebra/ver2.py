import sys; from luz import *
bpy.ops.wm.open_mainfile(filepath='/tmp/q/pecas.blend'); cena(900,900,20,.2); luz((-2.4,-2.0,2.6),160,(1,.76,.5),.4,(0,0,.7)); luz((2.2,-1.6,1.2),45,(.5,.72,1),.8,(0,0,.6)); luz((-1,2,2),60,(1,.6,.35),.4,(0,0,.7))
tira((-.75,-1.0,.95),(0,0,.62),45,'/tmp/q/v0.png')
for o in bpy.data.objects:
    if o.name.startswith('caco_a'): c=sum((V(v.co) for v in o.data.vertices),V())/len(o.data.vertices); d=V((c.x,c.y,0)).normalized(); o.location=d*.22+V((0,0,(c.z-.6)*.6))
    if o.name in('tronco','g_tronco') : o.location=(0,0,.30)
tira((-1.05,-1.1,1.15),(-.03,0,.68),40,'/tmp/q/v1.png'); tira((-.42,-.34,.95),(0,0,.52),40,'/tmp/q/v2.png')
