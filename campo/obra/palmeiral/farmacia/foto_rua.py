# A rua: três casas da fileira, a Farmácia inteira (a loja é de Interiores 3), o Bazar. Só arquivo entregue. python3 foto_rua.py modo LARG ALT AMOSTRAS cam   (cam terminada em 20 = só o que está perto)
import sys,os,json,math,glob; AF=os.path.dirname(os.path.abspath(__file__)); import bpy,bmesh,numpy as np; from mathutils import Vector as V,Quaternion as QT
P_=os.path.abspath(AF+'/../../../unreal/prontos')+'/'; modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); noite=modo in('noite','chuva'); molhado=modo=='chuva'; perto=quais[0].endswith('20')
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; O=P_+'farmacia/'; J=json.load(open(O+'loja.json')); FJ=json.load(open(O+'fora.json')); EN=[]
def poe(pasta,pega=None,dx=(0,0,0),sai=()):
    r=[]
    for g in sorted(glob.glob(P_+pasta+'/*.gltf')):
        if pega and not pega(os.path.basename(g)[:-5]): continue
        a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=g,import_pack_images=False)
        for o in set(bpy.data.objects)-a:
            if o.name.split('.')[0] in sai: bpy.data.objects.remove(o); continue
            if not o.parent: o.location=o.location+V(dx)
            r.append(o)
    bpy.context.view_layer.update(); return r
def apara(o,cond): bm=bmesh.new(); bm.from_mesh(o.data); T=o.matrix_world; bmesh.ops.delete(bm,geom=[f for f in bm.faces if cond(T@f.calc_center_median())],context='FACES'); bm.to_mesh(o.data); bm.free()
lum=lambda e,dx:dict(luzes=[dict(l,pos=[l['pos'][0]+dx[0],l['pos'][1]+dx[2],l['pos'][2]-dx[1]]) for l in e['luzes']])
if perto: poe('farmacia',lambda n:n.startswith(('fachada','calcada','fora_','foto')))
else:
    FECHA=('porta_de_aco_1','porta_de_aco_3','grade_2'); poe('farmacia',lambda n:not n.startswith('solto_'),sai=() if modo=='plantao' else FECHA); M={}
    for f in sorted({q['arquivo'] for q in J['soltos']}):
        a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=O+f,import_pack_images=False)
        for o in set(bpy.data.objects)-a: M[o.name.split('.')[0]]=o.data; bpy.data.objects.remove(o)
    for q in J['soltos']:
        me=M.get(q['malha'])
        for u in(q['unidades'] if me else []): o=bpy.data.objects.new(q['malha'],me); s.collection.objects.link(o); p=u['pos']; w=u['quat']; o.location=(p[0],-p[2],p[1]); o.rotation_mode='QUATERNION'; o.rotation_quaternion=QT((w[3],w[0],-w[2],w[1])); o.scale=(u.get('esc',1),)*3
    db=(8.50,.10,-.09); [apara(o,lambda c:c.x<5.17 or c.y<-2.42) for o in poe('rua-porta-bazar',lambda n:n!='foto',db) if o.name.startswith('calcada')]; EN.append(lum(json.load(open(P_+'rua-porta-bazar/encaixe.json')),db)); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('saia_calcada')]
    dc=(-20.925,2.70,-.09); [apara(o,lambda c:c.y<.09) for o in poe('palmeiral-fileira',None,dc,('chao_14','vizinhanca')) if o.name.startswith('chao_1')]; EN.append(lum(json.load(open(P_+'palmeiral-fileira/encaixe.json')),dc))
K={2200:(1,.50,.20),2700:(1,.62,.33),3000:(1,.70,.43),4000:(1,.90,.74),5000:(.94,.97,1.),6500:(.80,.90,1.)}; EN.append(FJ); EN.append(dict(luzes=[dict(pos=l['pos'],lumens=l['lumens'],cor=K[min(K,key=lambda k:abs(k-l['kelvin']))],raio_m=.05) for l in J['luzes'] if isinstance(l,dict) and 'lumens' in l]))
os.environ['SEMFRENTE']='1'; T=open(AF+'/../fileira/foto.py').read(); AF0=AF; exec(T[T.index('def enxuga'):T.index('nos=lambda m')].replace('else 1536','else 1280')); CAMS=AF0+'/cam.json'; C=T[T.index('nos=lambda m'):].replace("AF+'/cam.json'",'CAMS').replace('/tmp/pf/fi/f_','/tmp/pf/fi/r_').replace("n in('M_pf_camiseta'","n in('M_pf_jaleco','M_pf_camiseta'").replace("'M_pf_cromo'))","'M_pf_cromo','M_pf_esmalte'))").replace("m,1. if n.startswith('M_pf_chao') else .8,.10 if n.startswith('M_pf_chao') else .26","m,1. if n.startswith(('M_pf_chao','M_pf_cimento_rua','M_pf_asfalto','M_pf_mao')) else .8,.12 if n.startswith(('M_pf_chao','M_pf_cimento_rua','M_pf_asfalto','M_pf_mao')) else .26")
C=C.replace("elif molhado and nos(m)","elif molhado and nos(m) and n.startswith('M_pf')"); exec(C)
