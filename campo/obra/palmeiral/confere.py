# Nada atravessa nada: cruza as malhas exportadas das peças soltas e de rua com tudo, e abre as portas até 95 graus
import bpy,glob,os,sys,math,numpy as np; from mathutils import Matrix; from mathutils.bvhtree import BVHTree as B
O=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../unreal/prontos/palmeiral-fora')+'/'; bpy.ops.wm.read_factory_settings(use_empty=True)
for g in glob.glob(O+'*.gltf'):
    if 'fundo' not in g: bpy.ops.import_scene.gltf(filepath=g)
bpy.context.view_layer.update(); T={}
def arv(o,M=None): M=M or o.matrix_world; v=[M@x.co for x in o.data.vertices]; return B.FromPolygons(v,[tuple(p.vertices) for p in o.data.polygons]),v
for o in bpy.data.objects:
    if o.type=='MESH' and not o.name.startswith('agua'): T[o.name]=arv(o)
ks=sorted(T); mov=[k for k in ks if k.startswith(('solto','moto','banco','escada','pilha','areia','correio','sobra','muretas','varal','miolo','cortinas'))]; r=[]
for a in mov:
    for b in ks:
        if a>=b and b in mov or a==b: continue
        n=len(T[a][0].overlap(T[b][0])); n and r.append((n,a,b))
print('CRUZAM',sorted(r,reverse=True)[:30])
for c,s in(('a',-1),('b',1),('c',-1)):
    o=bpy.data.objects['mexe_porta_'+c]; q=[]
    for g in(20,45,70,95):
        for sg in(s,-s): t,_=arv(o,o.matrix_world@Matrix.Rotation(sg*math.radians(g),4,'Z')); h=[(k,len(t.overlap(T[k][0]))) for k in ks if k not in(o.name,)]; q.append((sg*g,[x for x in h if x[1]>0]))
    print('PORTA',c,q)
