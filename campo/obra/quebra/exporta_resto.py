# Exporta lixeira, placa e banca com as formas, UV, sujeira e máscara de dobra; guarda o .blend para as fotos
import sys,os,json,random; AQ=os.path.dirname(os.path.abspath(__file__)); PT=AQ+'/../perto/'; sys.path[:0]=[AQ,PT]; import bpy,math,numpy as np; from mathutils import Vector as V,noise; from compacta import compacta; from ajuda import uv_leve,sua
O=AQ+'/../../unreal/prontos/rua-quebra/'; eix=lambda p:[round(float(p[0]),4),round(float(p[2]),4),round(float(-p[1]),4)]
BF=open(PT+'banca.py').read(); exec(BF[BF.index('def torta(x)'):].split('\n')[0]); TR=BF[BF.index("de=[None]*len(me.vertices)"):BF.index("for m in(AZ,POR")]; TO=BF[BF.index("TI=2.04; Z0=.150"):BF.index("PP=[(")]; exec(TO)
def co(o): v=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); return v.reshape(-1,3)
def cor(o,banca=False):
    me=o.data; me.uv_layers or me.uv_layers.new(name='metros'); uv_leve(o); c=[]
    for v in me.vertices: h=max(0,min(1,(.5-v.co.z)/.5)); s=1-(.06+.36*h)*(.5+.5*noise.noise(v.co*9)); c+=[s,s*.985,s*.96,1]
    ca=me.color_attributes.new('uso','BYTE_COLOR','POINT'); ca.data.foreach_set('color',c)
    if banca: nm=[m.name for m in me.materials]; exec(TR,dict(globals(),me=me,nm=nm,ca=ca))
    me.color_attributes.active_color=ca; me.color_attributes.render_color_index=me.color_attributes.find('uso')
def liga_cor(nomes):   # a cor do vértice também na foto
    for n in nomes:
        m=bpy.data.materials.get(n)
        if not m: continue
        nt=m.node_tree; P=nt.nodes['Principled BSDF']; e=P.inputs['Base Color'].links[0].from_socket; at=nt.nodes.new('ShaderNodeVertexColor'); at.layer_name='uso'; mm=nt.nodes.new('ShaderNodeMix'); mm.data_type='RGBA'; mm.blend_type='MULTIPLY'; mm.inputs[0].default_value=1; nt.links.new(e,mm.inputs[6]); nt.links.new(at.outputs[0],mm.inputs[7]); nt.links.new(mm.outputs[2],P.inputs['Base Color'])
def grava(arq,arte=None):
    os.makedirs(os.path.dirname(O+arq),exist_ok=True); tri=0
    for o in bpy.data.objects: o.select_set(o.type=='MESH'); 
    for o in bpy.data.objects:
        if o.type=='MESH': o.data.calc_loop_triangles(); tri+=len(o.data.loop_triangles)
    bpy.ops.export_scene.gltf(filepath=O+arq,export_format='GLB',export_yup=True,use_selection=True,export_morph=True,export_morph_normal=False,export_try_sparse_sk=False,export_image_format='JPEG',export_jpeg_quality=88,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_attributes=False); compacta(O+arq,arte); print(arq,'triangulos',tri)
q=sys.argv[1] if len(sys.argv)>1 else 'lpb'
if 'l' in q:
    bpy.ops.wm.open_mainfile(filepath='/tmp/q/lix/l.blend'); [cor(o) for o in bpy.data.objects if o.type=='MESH']; R=random.Random(6); ch={}; ocu=[]
    for o in sorted((o for o in bpy.data.objects if o.name.startswith('lixo_')),key=lambda o:o.name):   # cada papel com pivô no centro; lugar no chão depois da batida
        v=co(o); c=(v.min(0)+v.max(0))/2; o.data.transform(__import__('mathutils').Matrix.Translation(-V(c))); o.location=c; v=v-c; r=float(np.hypot(v[:,0],v[:,1]).max())
        if c[2]<.12: ch[o.name]=[c[0],c[1],c[2]]; ocu.append((c[:2],r)); continue
        for _ in range(999):
            a=R.uniform(-2.7,-.45); d=.24+abs(R.gauss(0,.34)); p=np.array([math.cos(a)*d*1.2,math.sin(a)*d])
            if all(np.linalg.norm(p-z)>r+w+.004 for z,w in ocu): break
        ocu.append((p,r)); ch[o.name]=[p[0],p[1],-v[:,2].min()+.001]
    grava('lixeira/lixeira-quebra.glb'); json.dump(dict(leia='onde cada papel do lixo termina no chao depois da batida, metros, eixos do glTF; o pivo e o centro da peca',chao={k:eix(p) for k,p in ch.items()}),open(O+'lixeira/lixo-no-chao.json','w'),indent=0); json.dump({k:[float(x) for x in p] for k,p in ch.items()},open('/tmp/q/lix/chao.json','w')); bpy.ops.wm.save_as_mainfile(filepath='/tmp/q/lix/f.blend')
if 'p' in q:
    bpy.ops.wm.open_mainfile(filepath='/tmp/q/placa/p.blend'); [cor(o) for o in bpy.data.objects if o.type=='MESH']; grava('placa/placa-quebra.glb'); bpy.ops.wm.save_as_mainfile(filepath='/tmp/q/placa/f.blend')
if 'b' in q:
    bpy.ops.wm.open_mainfile(filepath='/tmp/q/banca/b.blend')
    for o in bpy.data.objects:
        if o.type=='MESH': cor(o,o.name in('casca','porta_e','porta_d','vitrine'))
    grava('banca/banca-quebra.glb'); liga_cor(('chapa_azul','porta_enrolar','papel_jornal','faixa_amarela','letra_branca','galvanizado')); bpy.ops.wm.save_as_mainfile(filepath='/tmp/q/banca/f.blend')
