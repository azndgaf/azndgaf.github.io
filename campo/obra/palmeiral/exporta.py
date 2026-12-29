# cena.blend -> glTF com as texturas ao lado. Só copia o que a lista diz.
import bpy,sys,os,json,shutil,glob; AQ=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AQ+'/../../unreal/prontos/palmeiral-fora')+'/'; TX='/tmp/pf/tex/'
bpy.ops.wm.open_mainfile(filepath='/tmp/pf/cena.blend'); os.makedirs(O,exist_ok=True)
[shutil.copy(f,O) for f in glob.glob(TX+'*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): i.filepath=O+n
ARQ={'casas':['casa_','telhado','laje','calhas','muretas','cobertura_a','refletor_patio','luminaria_muro','correio_b','escada','sobra_obra','banco_b','varal','fios','encaixe_sala_b'],'patio':['patio','canaleta','piso_a','pintura_chao','areia','pilha_blocos'],'plantas':['plantas'],'vidros':['vidro_casa','vidro_fibra','agua_'],'mexe':['mexe_'],'soltos':['solto_','moto'],'dentro':['miolo_a','miolo_c','cortinas'],'luzes':['aceso_lampada_b','aceso_globo_a','aceso_muro','aceso_refletor','aceso_sala_a','aceso_sala_c'],'fundo':['fundo_blocos','vidro_fundo','aceso_fundo']}
usados=set(); PESO={}
for a,pre in ARQ.items():
    [o.select_set(False) for o in bpy.data.objects]; os_=[o for o in bpy.data.objects if o.type in('MESH','EMPTY') and any(o.name.startswith(p) for p in pre) and o.name not in usados]; [o.select_set(True) for o in os_]; usados|={o.name for o in os_}
    bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for o in os_:
        if o.type!='MESH': continue
        o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    PESO[a]=(t,round(os.path.getsize(O+a+'.bin')/1e6,1)); j=json.load(open(O+a+'.gltf')); im=[i.get('uri') for i in j.get('images',[])]; assert all(u and '/' not in u and os.path.exists(O+u) for u in im),im
print(PESO,'faltou',[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in usados])

D=json.load(open(AQ+'/medidas.json')); m=D['B']; P=D['parede']; xb=D['lotes']['A']; f=O+'dentro_b_provisorio'; [os.path.exists(f+e) and os.remove(f+e) for e in('.gltf','.bin')]
json.dump(dict(leia='A sala da casa 7 e a do Interiores 2, sem mudar nada. Some esta origem ao lugar de tudo o que esta em prontos/palmeiral (gltf, soltos, luzes, portas, colisao). Metros, eixos do glTF, sem giro.',no='encaixe_sala_b',origem=[round(xb+P/2,3),D['piso_interno'],-P],unreal_cm=[round((xb+P/2)*100,1),-P*100,D['piso_interno']*100],pasta='campo/unreal/prontos/palmeiral',vem_de_la='porta da rua, batente, janela, vidro, cortina, parede de dentro e luzes. Aqui a casa 7 so tem fachada com os dois vaos, grade, telhado e o que esta na rua',nao_ligar=['poste_da_rua: era provisoria, quem ilumina a frente agora e luzes.json'],lote=D['lotes']['B'],porta=dict(x=round(m['porta'][0]-P/2,3),largura=m['porta'][1],altura=m['porta'][2]),janela=dict(x=round(m['janela'][0]-P/2,3),largura=m['janela'][1],peitoril=m['janela'][2],altura=m['janela'][3]),provisorio='largura do quarto (2,53 m), que da a largura da casa'),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
