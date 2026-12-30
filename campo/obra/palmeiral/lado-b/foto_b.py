# Fotos do lado B só com arquivo entregue, na rua da base. python3 foto_b.py modo LARG ALT AM cam   (cam terminada em 20 = textura inteira, sem vizinho)
import sys,os,json,math,glob; AB=os.path.dirname(os.path.abspath(__file__)); import bpy,numpy as np; from mathutils import Vector as V,Matrix
P_=os.path.abspath(AB+'/../../../unreal/prontos')+'/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); noite=modo in('noite','chuva'); molhado=modo=='chuva'; perto=quais[0].endswith('20')
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; O=P_+'palmeiral-lado-b-1/'; EN=[json.load(open(f)) for f in glob.glob(O+'casa_*.json')]
for g in sorted(glob.glob(O+'*.gltf')): 'colisao' in g or bpy.ops.import_scene.gltf(filepath=g,import_pack_images=False)
if not perto:
    M=(Matrix.Translation((117.446,184.648,10.5))@Matrix.Rotation(math.radians(194),4,'Z')).inverted()
    for f in('predios','chao','rua'):
        a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=P_+'base/conjunto-rua-4/'+f+'.gltf',import_pack_images=False); bpy.context.view_layer.update()
        for o in set(bpy.data.objects)-a:
            if o.name.split('.')[0] in('sobrado_077',): bpy.data.objects.remove(o); continue
            if not o.parent: o.matrix_world=M@o.matrix_world
else: bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.02))
bpy.context.view_layer.update(); os.environ['SEMFRENTE']='1'; T=open(AB+'/../fileira/foto.py').read(); exec(T[T.index('def enxuga'):T.index('nos=lambda m')].replace('else 1536','else 2048')); CAMS=AB+'/cam.json'
C=T[T.index('nos=lambda m'):].replace("AF+'/cam.json'",'CAMS').replace('/tmp/pf/fi/f_','/tmp/pf/fi/r_').replace("elif molhado and nos(m)","elif molhado and nos(m) and n.startswith(('M_pf','M_conj_asf','M_conj_cim'))"); C=C.replace("if n=='M_pf_capa'","if n=='M_pf_pano': mistura(m,.45,(1.2,1.1,.9))\n    if n=='M_pf_capa'"); exec(C)
