# cena.blend -> glTF com as texturas ao lado. Só copia o que a lista diz.
import bpy,sys,os,json,shutil,glob; AQ=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AQ+'/../../unreal/prontos/palmeiral-fora')+'/'; TX='/tmp/pf/tex/'
bpy.ops.wm.open_mainfile(filepath='/tmp/pf/cena.blend'); os.makedirs(O,exist_ok=True)
[shutil.copy(f,O) for f in glob.glob(TX+'*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): i.filepath=O+n
ARQ={'casas':['casa_','telhado','laje','calhas','muretas','cobertura_a','refletor_patio','luminaria_muro','correio_b','escada','sobra_obra','banco_b','varal','fios','encaixe_sala_b'],'patio':['patio','canaleta','piso_a','pintura_chao','areia','pilha_blocos'],'plantas':['plantas'],'vidros':['vidro_casa','vidro_fibra','agua_'],'mexe':['mexe_'],'soltos':['solto_','moto'],'dentro':['miolo_a','miolo_c','cortinas'],'dentro_b_provisorio':['miolo_b','aceso_tv_b','aceso_sala_b'],'luzes':['aceso_lampada_b','aceso_globo_a','aceso_muro','aceso_refletor','aceso_sala_a','aceso_sala_c'],'fundo':['fundo_blocos','vidro_fundo','aceso_fundo']}
usados=set(); PESO={}
for a,pre in ARQ.items():
    [o.select_set(False) for o in bpy.data.objects]; os_=[o for o in bpy.data.objects if o.type in('MESH','EMPTY') and any(o.name.startswith(p) for p in pre) and o.name not in usados]; [o.select_set(True) for o in os_]; usados|={o.name for o in os_}
    bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for o in os_:
        if o.type!='MESH': continue
        o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    PESO[a]=(t,round(os.path.getsize(O+a+'.bin')/1e6,1)); j=json.load(open(O+a+'.gltf')); im=[i.get('uri') for i in j.get('images',[])]; assert all(u and '/' not in u and os.path.exists(O+u) for u in im),im
print(PESO,'faltou',[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in usados])

D=json.load(open(AQ+'/medidas.json')); m=D['B']; L,P,F=D['lote'],D['parede'],D['sala_fundo']
json.dump(dict(leia='Encaixe da sala dele. Metros, eixos do glTF. Ponha a origem da sala (canto interno esquerdo de quem olha de fora, no piso acabado, na face de dentro da fachada) no no encaixe_sala_b. +X para a direita de quem olha de fora, -Z para o fundo da casa.',no='encaixe_sala_b',arquivo='casas.gltf',origem=[round(L+P/2,3),D['piso_interno'],-P],livre=dict(largura=round(L-P,3),altura=D['pe_direito'],fundo=F),esconder_quando_a_sala_chegar=['dentro_b_provisorio.gltf','luzes.json: sala_b e tv_b'],janela=dict(x=round(m['janela'][0]-P/2,3),largura=m['janela'][1],peitoril=m['janela'][2],altura=m['janela'][3]),porta=dict(x=round(m['porta'][0]-P/2,3),largura=m['porta'][1],altura=m['porta'][2],folha='mexe_porta_b e mexe_vidro_porta_b, juntas',dobradica='direita de quem olha de fora',abre='para dentro'),nao_vem_daqui='parede de dentro, piso, forro e cortina: hoje sao provisorios, a sala traz os dela',medidas='PROVISORIAS: o recado do Interiores 2 ainda nao tem numero. Se mudar, troque medidas.json e rode monta.py e exporta.py'),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
