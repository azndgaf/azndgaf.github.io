# Caca peca de dentro que fura a lata. Para cada forma, compara raios de fora com o carro inteiro.
# python3 campo/carros/batido/atravessa.py carro.glb
import bpy,sys,numpy as np; from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
DENTRO=('tecido','carpete','forro','couro','painel','motor_bloco','motor_tampa','radiador','reservatorio','plastico','preto')
FORA=('pintura','lente','lanterna','vidro','cromado','aco','placa')
O=[o for o in bpy.data.objects if o.type=='MESH' and o.data.shape_keys]
nomes=sorted({k.name for o in O for k in o.data.shape_keys.key_blocks[1:]})
raios=[]
for y in np.arange(-2.2,2.0,.03):
    for z in np.arange(.22,1.5,.03):
        for s in(1,-1): raios.append((Vector((3*s,y,z)),Vector((-s,0,0)),'lado'))
for x in np.arange(-.85,.86,.03):
    for z in np.arange(.22,1.5,.03):
        for s in(1,-1): raios.append((Vector((x,4*s,z)),Vector((0,-s,0)),'ponta'))
    for y in np.arange(-2.2,2.0,.03): raios.append((Vector((x,y,4)),Vector((0,0,-1)),'cima'))
def tiro():
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); sc=bpy.context.scene; r=[]
    for p,d,_ in raios:
        h,l,n,i,o,m=sc.ray_cast(dg,p,d)
        if not h: r.append(None); continue
        e=o.evaluated_get(dg).data; mt=e.materials[e.polygons[i].material_index].name; fura=False
        if mt in DENTRO:  # segue o raio: se logo atras tem lata, a peca de dentro furou; se nao tem, e so fresta
            h2,l2,n2,i2,o2,_=sc.ray_cast(dg,l+d*.001,d,distance=.14)
            if h2 and o2.name!=o.name: e2=o2.evaluated_get(dg).data; fura=e2.materials[e2.polygons[i2].material_index].name in FORA
        r.append((o.name,mt,tuple(l),fura))
    return r
base=tiro(); tot=0
for f in nomes:
    for o in O:
        for k in o.data.shape_keys.key_blocks[1:]: k.value=1. if k.name==f else 0.
    cont={}; ex={}
    for b,a in zip(base,tiro()):
        if a and b and a[3] and not b[3] and b[1] in FORA and a[0]!=b[0]: cont[(a[0],a[1],b[0])]=cont.get((a[0],a[1],b[0]),0)+1; ex[(a[0],a[1],b[0])]=[round(v,2) for v in a[2]]
    g={k:v for k,v in cont.items() if v>=2}; tot+=sum(g.values()); print('==',f,'pontos furando:',sum(g.values()))
    for k,v in sorted(g.items(),key=lambda t:-t[1])[:7]: print('    ',v,k,ex[k])
print('TOTAL',tot)
# lata dentro do pneu
for f in nomes:
    n=0
    for o in O:
        k=o.data.shape_keys.key_blocks.get(f)
        if not k or o.name.startswith('roda'): continue
        a=np.empty(len(k.data)*3); k.data.foreach_get('co',a); b=np.empty(len(k.data)*3); o.data.vertices.foreach_get('co',b); M=np.array(o.matrix_world); a=a.reshape(-1,3)@M[:3,:3].T+M[:3,3]; b=b.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        for cy in(-1.232,1.232):
            g=lambda v:(np.abs(v[:,0])>.65)&(np.abs(v[:,0])<.80)&(np.hypot(v[:,1]-cy,v[:,2]-.288)<.286); n+=int((g(a)&~g(b)).sum())
    print('no pneu',f,n)
