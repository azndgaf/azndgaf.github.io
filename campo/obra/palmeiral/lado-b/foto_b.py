# Fotos do lado B só com arquivo entregue, na rua da base. python3 foto_b.py modo LARG ALT AM cam   (cam terminada em 20 = textura inteira, sem vizinho)
import sys,os,json,math,glob; AB=os.path.dirname(os.path.abspath(__file__)); import bpy,numpy as np; from mathutils import Vector as V,Matrix
P_=os.path.abspath(AB+'/../../../unreal/prontos')+'/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); noite=modo in('noite','chuva'); molhado=modo=='chuva'; perto=quais[0].endswith('20')
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; O=P_+'palmeiral-lado-b-1/'; DX={'29':-3.70,'31':0.}; EN=[]
for f in sorted(glob.glob(O+'casa_*.json')): j=json.load(open(f)); d=DX[j['casa']]; EN.append(dict(luzes=[dict(l,pos=[l['pos'][0]+d,*l['pos'][1:]]) for l in j['luzes']],dia=[dict(l,pos=[l['pos'][0]+d,*l['pos'][1:]]) for l in j.get('luz_de_dia',[])]))
so=quais[0].split('_')[0] if perto and '_' in quais[0] else None
for g in sorted(glob.glob(O+'*.gltf')):
    if 'colisao' in g or(so and '_'+so not in os.path.basename(g)): continue
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g,import_pack_images=False); d=DX[os.path.basename(g)[:-5].split('_')[1]]
    for o in set(bpy.data.objects)-a:
        if not o.parent: o.location.x+=d
if not perto:
    M=(Matrix.Translation((117.446,184.648,10.5))@Matrix.Rotation(math.radians(194),4,'Z')).inverted()
    for f in('predios','chao','rua'):
        a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=P_+'base/conjunto-rua-4/'+f+'.gltf',import_pack_images=False); bpy.context.view_layer.update()
        for o in set(bpy.data.objects)-a:
            if o.name.split('.')[0] in('sobrado_077','sobrado_078'): bpy.data.objects.remove(o); continue
            if not o.parent: o.matrix_world=M@o.matrix_world
else: bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,-.02))
bpy.context.view_layer.update(); os.environ['SEMFRENTE']='1'; T=open(AB+'/../fileira/foto.py').read(); exec(T[T.index('def enxuga'):T.index('nos=lambda m')].replace('else 1536','else 2048')); CAMS=AB+'/cam.json'
C=T[T.index('nos=lambda m'):].replace("AF+'/cam.json'",'CAMS').replace('/tmp/pf/fi/f_','/tmp/pf/fi/r_').replace("elif molhado and nos(m)","elif molhado and nos(m) and n.startswith(('M_pf','M_conj_asf','M_conj_cim'))"); C=C.replace("if n=='M_pf_capa'","if n=='M_pf_pano': mistura(m,.45,(1.2,1.1,.9))\n    if n=='M_pf_capa'");  C=C.replace("CAM=json","noite or [luz((l['pos'][0],-l['pos'][2],l['pos'][1]),l['lumens']*.075,l['cor'],l['raio_m']) for e in EN for l in e['dia']]\nCAM=json",1); C=C.replace("if n=='M_pf_aceso_b'","if n=='M_pf_aceso_p' and not noite: nos(m).inputs['Emission Strength'].default_value=0.\n    if n=='M_pf_aceso_b'"); exec(C)
