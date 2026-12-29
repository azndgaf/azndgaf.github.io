# Nada atravessa nada: cruza as malhas exportadas entre si e com a sala do Interiores 2; abre a porta
import bpy,glob,os,json,math; from mathutils import Matrix; from mathutils.bvhtree import BVHTree as B
AF=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AF+'/../../../unreal/prontos/palmeiral-frente')+'/'; bpy.ops.wm.read_factory_settings(use_empty=True); [bpy.ops.import_scene.gltf(filepath=g) for g in glob.glob(O+'*.gltf')]; e=json.load(open(O+'encaixe.json'))['origem']
for f in('casca','moveis','mexem'):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=O+'../palmeiral/'+f+'.gltf')
    for o in set(bpy.data.objects)-a: o.location=(o.location.x+e[0],o.location.y-e[2],o.location.z+e[1]); o.name='sala_'+o.name
bpy.context.view_layer.update(); arv=lambda o,M=None:B.FromPolygons([(M or o.matrix_world)@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons]); T={o.name:arv(o) for o in bpy.data.objects if o.type=='MESH' and 'provis' not in o.name}; k=sorted(T); r=[]
for i,a in enumerate(k):
    for b in k[i+1:]:
        if a[:5]=='sala_'==b[:5]: continue
        n=len(T[a].overlap(T[b])); n and r.append((n,a,b))
print('CRUZAM',sorted(r,reverse=True)); pf=bpy.data.objects['porta_por_fora']; pr=bpy.data.objects['sala_porta_rua']
for g in(20,45,88):
    for o in(pf,pr):
        P=pr.matrix_world.translation; M=Matrix.Translation(P)@Matrix.Rotation(math.radians(g),4,'Z')@Matrix.Translation(-P)@o.matrix_world; t=arv(o,M); print('PORTA',g,o.name,[(q,len(t.overlap(T[q]))) for q in k if q not in(pf.name,pr.name) and t.overlap(T[q])])
print('SALA',[(q,round(o.matrix_world.translation.x,3)) for q,o in((pr.name,pr),)])
