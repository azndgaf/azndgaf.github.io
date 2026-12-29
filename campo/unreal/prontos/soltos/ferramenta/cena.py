import sys; sys.argv=sys.argv; import bpy,math; bpy.ops.wm.read_factory_settings(use_empty=True)
exec(open('/tmp/solto/obj.py').read())
A=sys.argv[sys.argv.index('--')+1:]; o={}
pos=dict(botijao=((.62,.42,0),.6),cadeira=((-.62,.50,0),-.45),saco_de_lixo=((.10,.72,0),.3),monitor=((-.02,.18,0),.28),teclado=((.02,-.22,0),.18),tijolo=((.50,-.10,.031),.5),garrafa_600=((.33,.02,0),0),long_neck=((.255,-.05,0),1),garrafa_600_vazia=((-.36,-.20,.0365),0))
for k in TODOS:
    x=TODOS[k](); p,r=pos[k]; x.location=p; x.rotation_euler=(0,0,r); o[k]=x; print(k,sum(len(q.vertices)-2 for q in x.data.polygons),[round(d,3) for d in x.dimensions])
o['garrafa_600_vazia'].rotation_euler=(math.pi/2,0,.9)
sc=bpy.context.scene; W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; g=W.node_tree.nodes['Background']; g.inputs[0].default_value=(.55,.63,.75,1); g.inputs[1].default_value=.22
def area(l,r,s,e,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA'); d.size=s; d.energy=e; d.color=c; q=bpy.data.objects.new('a',d); q.location=l; q.rotation_euler=(Vector(r)-Vector(l)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q)
area((-1.8,-1.5,2.4),(0,.2,.2),.9,75,(1,.93,.84)); area((2.2,1.6,1.6),(0,.2,.3),.8,60,(.75,.86,1)); area((.3,2.6,1.0),(0,.2,.3),1.2,28)
c,nt,b,N,L=M('piso',(.22,.215,.205),.7); a=ruido(nt,3,11,.75); L(mistura(nt,faixa(nt,a,.38,.66),(.13,.125,.12),(.27,.262,.25)),b.inputs['Base Color']); L(faixa(nt,ruido(nt,1.6,6),.44,.56,.14,.72),b.inputs['Roughness']); relevo(nt,b,ruido(nt,70,8,.7),.0016); bpy.ops.mesh.primitive_plane_add(size=9); bpy.context.object.data.materials.append(c)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
V={'geral':((-.25,-2.05,1.02),(.02,.22,.27),40),'perto':((.10,-.95,.42),(.18,.10,.12),50),'cad':((-1.35,-.95,.80),(-.60,.50,.42),45),'bot':((1.15,-.55,.75),(.55,.45,.27),50)}[A[0]]
co.location=V[0]; co.rotation_euler=(Vector(V[1])-Vector(V[0])).to_track_quat('-Z','Y').to_euler(); cam.lens=V[2]
sc.render.engine='CYCLES'; sc.cycles.samples=int(A[2]) if len(A)>2 else 40; sc.cycles.use_denoising=True; sc.render.resolution_x=1280; sc.render.resolution_y=800; sc.view_settings.view_transform='AgX'; sc.render.filepath=A[1]; bpy.ops.render.render(write_still=True)
