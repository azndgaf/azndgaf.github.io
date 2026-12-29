# frente.blend -> glTF + texturas em prontos/palmeiral-frente
import bpy,os,json,shutil,glob; AF=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AF+'/../../../unreal/prontos/palmeiral-frente')+'/'; os.makedirs(O,exist_ok=True); S='/tmp/pf/ft/'; bpy.ops.wm.open_mainfile(filepath='/tmp/pf/frente.blend'); [os.remove(f) for f in glob.glob(O+'*.gltf')+glob.glob(O+'*.bin')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
shutil.copy(S+'M_pf_f_agua.png',O)
ARQ=dict(parede=['parede_casa','parede_cima','laje','muro','mureta_portao','encaixe_sala'],vizinhos=['vizinha_esquerda','vizinho_direita','vidro_vizinhos'],janela_cima=['janela_cima','vidro_janela_cima'],provisorio=['quarto_cima_provisorio','tampa_provisoria'],porta=['porta_por_fora'],chao=['chao'],pecas=['ferragem','fios','fio_da_rua','lampada_porta','calha','telhado','antena','correio','numero','varal','portao','hidrometro'],roupa=['roupa'],plantas=['plantas','folhas_caidas'],soltos=['banquinho','vassoura','capacho','chinelo','tijolo','mangueira','caneca'],luz=['aceso_porta'],vizinhanca=['vizinhanca']); R={}; us=set()
for a,l in ARQ.items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; us|=set(l); bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for n in l:
        o=bpy.data.objects[n]
        if o.type=='MESH': o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    R[a]=t; j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[]))
print(R,sum(R.values()),'faltou',[o.name for o in bpy.data.objects if o.name not in us])
json.dump(dict(leia='A sala da casa 14 e a do Interiores 2, sem mudar nada. Some esta origem ao lugar de tudo o que esta em prontos/palmeiral (gltf, soltos, luzes, portas, colisao). Metros, eixos do glTF, sem giro.',no='encaixe_sala',arquivo='parede.gltf',origem=[.075,.10,-.15],unreal_cm=[7.5,-15.,10.],pasta='campo/unreal/prontos/palmeiral',porta_por_fora='porta.gltf gira junto com porta_rua, mesmo pivo (.406, .10, -.115): a folha dele e lisa do lado da rua',vem_de_la='porta da rua, batente, janela, vidro, cortina, parede de dentro e luzes',nao_ligar=['poste_da_rua: era provisoria'],luz=dict(nome='lampada_da_porta',pos=[.775,2.345,.13],lumens=810,kelvin=3000,raio_m=.03,acende='aceso_porta')),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
