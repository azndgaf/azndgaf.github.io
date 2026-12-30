# fileira.blend -> glTF em prontos/palmeiral-fileira
import bpy,os,json,shutil,glob; AF=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AF+'/../../../unreal/prontos/palmeiral-fileira')+'/'; S='/tmp/pf/fi/'; os.makedirs(O,exist_ok=True); bpy.ops.wm.open_mainfile(filepath='/tmp/pf/fileira.blend'); [os.remove(f) for f in glob.glob(O+'*.gltf')+glob.glob(O+'*.bin')+glob.glob(O+'T_*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
G=dict(chao=['chao_15','chao_16','chao_17','chao_14'],casas=['casa_15','casa_15_cima','madeirite','casa_16','casa_16_cima','casa_17','casa_17_cima','varanda_17','muro_15_16','muro_16_17'],esquadrias=['janelas','porta_15','porta_16','porta_17','porta_varanda_17','quartos'],vidros=['vidros'],telhados=['telhado_15','telhado_16','telhado_17','calhas'],grades=['grade_16','portao_17','patio_15'],plantas=['plantas'],fios=['fios','fio_da_rua','pipa'],luz=['aceso'],panos=[o.name for o in bpy.data.objects if o.name.startswith('toalha_') or o.name=='rede_17'],vizinhanca=['vizinhanca']); us=sum(G.values(),[]); G['pecas']=[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in us]; R={}
for a,l in G.items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for n in l:
        o=bpy.data.objects.get(n)
        if o and o.type=='MESH': o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    R[a]=t; j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[]))
print(R,sum(R.values())); gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; T=json.load(open(S+'tecidos.json'))
for t in T.values(): t['preso']=[gl(p) for p in t['preso']]
q=lambda n,p,lm,k,cor,r_=.03:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
json.dump(dict(leia='Mesma origem de prontos/palmeiral-frente (sobrado 14). Metros, eixos do glTF. Lotes 78, 79 e 80 de palmeiral/planta/conjunto.json.',lotes={'15':3.625,'16':7.325,'17':11.025},some_da_frente=['vizinho_direita','vizinhanca','chao'],troca=dict(chao_14='o chao da frente do 14, seco e cortado no limite do lote'),
 luzes=[q('lampada_15',(4.475,-.125,2.24),700,4000,(1.,.94,.84)),q('salao_16',(8.205,1.0,1.92),900,3500,(1.,.90,.78),.05),q('janela_16_cima',(8.8,.55,4.99),260,2900,(1.,.80,.58),.05),q('tartaruga_17',(12.475,-.10,2.36),620,5000,(.94,.97,1.),.045),q('janela_17',(13.3,.6,1.9),200,6500,(.72,.84,1.),.08)],tecidos=T,
 esconderijo=[dict(casa=15,onde='debaixo do saco de cimento de baixo, no estrado',pos=gl((6.365,-.36,.12))),dict(casa=16,onde='atras da plaquinha do salao',pos=gl((9.945,-2.61,1.62))),dict(casa=17,onde='dentro da churrasqueira, embaixo da grelha',pos=gl((12.005,-.42,3.36)))]),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
