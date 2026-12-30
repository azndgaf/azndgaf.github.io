# fileira2.blend -> glTF em prontos/palmeiral-fileira-2
import bpy,os,json,shutil,glob; AF=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AF+'/../../../unreal/prontos/palmeiral-fileira-2')+'/'; S='/tmp/pf/fi/'; os.makedirs(O,exist_ok=True); bpy.ops.wm.open_mainfile(filepath='/tmp/pf/fileira2.blend'); [os.remove(f) for f in glob.glob(O+'*.gltf')+glob.glob(O+'*.bin')+glob.glob(O+'T_*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
G=dict(chao=['chao_13','chao_18','chao_canto','saia_chao'],casas=['casa_13','casa_13_cima','empena_13','casa_18','casa_18_cima','muro_17_18','cobogo_13'],esquadrias=['janelas_2','porta_13','porta_18','quartos_2'],vidros=['vidros_2'],fibra=['telha_fibra'],telhados=['telhado_13','telhado_14','telhado_18','calhas_2'],plantas=['plantas_2'],horta=['horta','placa_horta','regador'],feira=['bananas','ganchos_18','caixotes','cartelas','barraca_18','balanca','chapeu','carrinho_feira','cobertura_18','pantografico_18'],fios=['fios_2','fio_da_rua_2'],luz=['aceso_2'],panos=[o.name for o in bpy.data.objects if o.name.startswith('avental_')],vizinhanca=['vizinhanca_2']); us=sum(G.values(),[]); G['pecas']=[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in us]; R={}
for a,l in G.items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for n in l:
        o=bpy.data.objects.get(n)
        if o and o.type=='MESH': o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    R[a]=t; j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[]))
print(R,sum(R.values())); gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; T=json.load(open(S+'tecidos2.json'))
for t in T.values(): t['preso']=[gl(p) for p in t['preso']]
q=lambda n,p,lm,k,cor,r_=.03:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
json.dump(dict(leia='Mesma origem de prontos/palmeiral-frente (sobrado 14). Metros, eixos do glTF. Lotes 76 (casa 13) e 81 (casa 18) de palmeiral/planta/conjunto.json, e o canto ate a guia da Rua do Meio.',lotes={'13':-3.775,'18':14.725},some={'palmeiral-frente':['vizinha_esquerda','vidro_vizinhos','telhado'],'palmeiral-fileira':['vizinhanca']},troca=dict(telhado_14='o telhado da 14 sem o pedaco da vizinha velha'),
 luzes=[q('lampada_13',(-3.025,-.19,2.30),620,2700,(1.,.72,.45)),q('oratorio_13',(-2.375,-.10,1.495),14,1900,(1.,.52,.20),.006),q('sala_13',(-1.0,.75,1.95),240,2700,(1.,.72,.45),.06),q('lampada_18',(16.585,-1.32,2.14),900,4000,(1.,.92,.80)),q('tv_18_cima',(16.7,.70,4.05),170,9000,(.52,.72,1.),.12)],tecidos=T,
 esconderijo=[dict(casa=13,onde='na gaveta do oratorio, atras da santa',pos=gl((-2.415,-.03,1.52))),dict(casa='13, horta',onde='debaixo do pneu vermelho do tomate',pos=gl((-4.38,3.35,.03))),dict(casa=18,onde='no fundo do caixote de baixo',pos=gl((15.145,-.36,.03)))]),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
