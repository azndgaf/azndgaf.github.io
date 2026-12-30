# farmacia.blend -> prontos/farmacia: troca fachada.* e calcada.*, soma fora_*. O resto da pasta é de Interiores 3 e não é tocado
import bpy,os,json,shutil,glob; AQ=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AQ+'/../../../unreal/prontos/farmacia')+'/'; S='/tmp/pf/fi/'; VE='/tmp/pf/fa_velha/'; bpy.ops.wm.open_mainfile(filepath='/tmp/pf/farmacia.blend')
a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=VE+'fachada.gltf',import_pack_images=False); nv=[o for o in bpy.data.objects if o not in a]; FICA=('letreiro','aceso_letreiro','toldo','fora_coisas','aceso_corredor')
import bmesh
for o in nv:
    if o.name not in FICA: bpy.data.objects.remove(o); continue
    if o.name=='fora_coisas': bm=bmesh.new(); bm.from_mesh(o.data); T=o.matrix_world; bmesh.ops.delete(bm,geom=[v for v in bm.verts if (T@v.co).y>.35],context='VERTS'); bm.to_mesh(o.data); bm.free()   # quadro e pêndulo dos cômodos velhos
for n,k in(('toldo',.36),('fora_coisas',.6)):   # peso: pano liso e fio não pedem tanto ponto
    o=bpy.data.objects[n]; m=o.modifiers.new('d','DECIMATE'); m.ratio=k
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]): bpy.ops.object.modifier_apply(modifier='d')
for f in glob.glob(O+'fora_*')+glob.glob(O+'T_pf_*')+glob.glob(O+'fachada.*')+glob.glob(O+'calcada.*')+glob.glob(O+'foto_rua.*'): os.remove(f)
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if 'ladrilho_fa' in n: i.filepath=O+n.replace('T_pf_ladrilho_fa','T_fa_ladrilho')
    elif n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
    elif n.startswith('T_fa'): i.filepath=O+n
G=dict(fachada=list(FICA)+['fora_azulejo','fora_rejunte','fora_corpo','escada','marquise','sobrado','telhado','calha_e_canos','laje','janelas','comodos','sala_da_lucia','ar_condicionado','sacada','caixa_dagua','caixa_velha','varal','antena','aceso_laje'],calcada=['calcada','calcada_terra','calcada_caco','tampa_ferro','guia','miudezas'],fora_rua=['rua','bueiro'],fora_plantas=['plantas_fora'],fora_panos=['roupa_fora'],fora_vidros=['vidros'],foto_rua=['foto_chao']); fora=[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in sum(G.values(),[])]; assert not fora,fora; R={}
for a,l in G.items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for n in l: o=bpy.data.objects[n]; o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    R[a]=t; j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[])),(a,[i['uri'] for i in j['images'] if not os.path.exists(O+i['uri'])])
print(R,sum(v for k,v in R.items() if k!='foto_rua')); gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; L=json.load(open(S+'lamp_fa.json')); q=lambda n,p,lm,k,cor,r_:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
json.dump(dict(leia='Luzes de fora e o que mudou. Mesma origem do loja.json. As luzes do letreiro e do corredor continuam no loja.json.',triangulos_fora={k:v for k,v in R.items() if k!='foto_rua'},nao_monte=['foto_rua.gltf'],luzes=[q(f'cordao_{i+1}',p,38,2200,(1.,.62,.30),.015) for i,p in enumerate(L)]+[q('sala_da_lucia',(-.95,1.6,5.35),420,2700,(1.,.72,.45),.08),q('quarto_da_lucia',(-4.1,1.3,5.7),260,2700,(1.,.72,.45),.06)],tecidos=dict(roupa_fora=dict(tipo='jaleco',preso_no_varal=[gl((1.78,1.02,6.166)),gl((4.86,1.07,6.146))])),esconderijo=[dict(onde='debaixo da caixa velha que virou horta',pos=gl((2.72,.62,4.16)))]),open(O+'fora.json','w'),indent=1,ensure_ascii=False)

from PIL import Image   # o que é só daqui entra menor
for n,w in(('mao',2048),('jaleco',1280)):
    for k in('cor','normal','orm'):
        p=O+f'T_pf_{n}_{k}.jpg'; i=Image.open(p); i.resize((w,round(i.size[1]*w/i.size[0])),3).save(p,quality=91)
