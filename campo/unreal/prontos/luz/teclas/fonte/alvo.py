# alvo das tres teclas: python3 alvo.py TECLA LARG AM [cartao]
import sys,os,math; F='/home/claude/campo/campo/unreal/prontos/luz/ceu/fonte/'; sys.path.insert(0,F)
T={'1':('garoa','noite',0,"(12,29,22.0,0,(1,1,1),.6,(1,1,1),(1,1,1),1.,1.,1,.0030,1,1,.0)",.5),
   '2':('depois','fogo',90,"(12,29,17.8,26000,(1,.62,.30),7000,(1,1,1),(1,1,1),.66,.85,0,.0011,0,1,.0)",1.2),
   '3':('manha','algodao',0,"(12,29,9.6,82000,(1,.93,.82),24000,(1,1,1),(1,1,1),.38,0,0,.0010,0,0,.0)",.8)}
k,lg,am=sys.argv[1:4]; cart=sys.argv[4] if len(sys.argv)>4 else ''; c,t,g,tup,ang=T[k]; os.environ.update(TIPO=t,GIRO=str(g)); sys.argv=['x',c,lg,am,'tudo']; import prova24 as P; P.VISTO={}
TOM={'1':(1,1,1),'2':(.90,1.,1.13),'3':(.88,1.,1.17)}[k]; import numpy as np; pan_=P.panorama; P.panorama=lambda *a,**q: pan_(*a,**q)*np.array(TOM,np.float32)
src0=open(F+'../../luz24.py').read()
def antes(bpy,pos):
    S=bpy.context.scene; import __main__; from mathutils import Vector
    if not cart: return
    if cart=='foto':
        import json; m=bpy.data.materials.new('cartao18'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.18,.18,.18,1); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
        for n,(l,r_) in json.load(open_(f'/home/claude/previa/luz24/T{k}-lugar.json')).items():
            me=bpy.data.meshes.new(n); s=.28; me.from_pydata([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[],[(0,1,2,3)]); me.materials.append(m); o=bpy.data.objects.new('cartao_'+n,me); o.location=l; o.rotation_euler=r_; S.collection.objects.link(o)
        return
    import sys as _s; _s.path.insert(0,'/home/claude/previa/luz24'); from sol import sol; h=float(tup[1:].split(',')[2]); az,al=sol(12,29,h); r=math.radians; d=Vector((math.cos(r(az-315))*math.cos(r(al)),math.cos(r(az-225))*math.cos(r(al)),math.sin(r(al)))); dg=bpy.context.evaluated_depsgraph_get()
    m=bpy.data.materials.new('cartao18'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.18,.18,.18,1); b.inputs['Roughness'].default_value=1; b.inputs['Specular IOR Level'].default_value=0
    cam=pos((9.9,-14.9,.95)); C={'sol':[],'sombra':[]}
    for x in [v*.5 for v in range(-44,13)]:
        for y in [-9.-v*.5 for v in range(0,26)]:
            p=pos((x,y,2.5)); h_=S.ray_cast(dg,p,Vector((0,0,-1)))
            if not h_[0] or h_[1].z>p.z-.6: continue
            q=h_[1]+Vector((0,0,.03)); v0=q+Vector((0,0,.12)); v=[S.ray_cast(dg,v0+Vector((dx,dy,0)),d)[0] for dx in(-.7,0,.7) for dy in(-.7,0,.7)]
            to=cam-q; di=to.length; fw=(pos((-6.5,-9.6,2.35))-cam).normalized(); ri=fw.cross(Vector((0,0,1))).normalized(); up=ri.cross(fw); w=-to; z_=w.dot(fw)
            if z_<4 or not(.06<.5+w.dot(ri)/z_*30/36<.94 and .06<.5+w.dot(up)/z_*30/36*16/9<.94): continue
            if S.ray_cast(dg,q+Vector((0,0,.05)),to.normalized(),distance=di-.2)[0]: continue
            if all(v): C['sombra'].append((di,q,h_[2]))
            elif not any(v): C['sol'].append((di,q,h_[2]))
    if sys.argv[-1]!='cartao' and 0: pass
    PT={}
    if k=='1':
        q_=sorted(C['sombra'],key=lambda i:i[0]); C={}
        for alvo in(6,9,12,16,21): c_=[i for i in q_ if abs(i[0]-alvo)<.7]; C.update({f'fila{alvo}':[c_[len(c_)//2]]} if c_ else {})
    for n,l in C.items():
        l=[i for i in l if i[0]>4.5]; print('CARTAO',n,len(l),'lugares')
        if not l: continue
        l.sort(key=lambda i:i[0]); i=l[min(3,len(l)-1)]; PT[n]=[list(i[1]),list(i[2].to_track_quat('Z','Y').to_euler())]; print('  a',round(i[0],1),'m'); continue; me=0; me.from_pydata([(-s,-s,0),(s,-s,0),(s,s,0),(-s,s,0)],[],[(0,1,2,3)]); me.materials.append(m); o=bpy.data.objects.new('cartao_'+n,me); o.location=i[1]; o.rotation_euler=i[2].to_track_quat('Z','Y').to_euler(); S.collection.objects.link(o); PT[n]=i[1].copy(); print('  a',round(i[0],1),'m')
    import json; json.dump(PT,open_(f'/home/claude/previa/luz24/T{k}-lugar.json','w')); os._exit(0)
open_=open
import builtins
def abre(p,*a,**q):
    f=open_(p,*a,**q)
    if str(p).endswith('luz24.py'):
        s=f.read(); s=s.replace('=C[COND]\n','='+tup+'\n',1).replace("math.radians(.53 if nuv<.5 else 1.4)",f"math.radians({ang})"); import io; return io.StringIO(s)
    return f
builtins.open=abre
P.roda(antes=antes,sufixo=f'-T{k}'+('c' if cart else ''))
if cart:
    import bpy,json; from mathutils import Vector; from bpy_extras.object_utils import world_to_camera_view as wc; S=bpy.context.scene; json.dump({n:list(wc(S,S.camera,Vector(p[0])))[:2] for n,p in json.load(open_(f'/home/claude/previa/luz24/T{k}-lugar.json')).items()},open_(f'/home/claude/previa/luz24/T{k}-pontos.json','w'))
