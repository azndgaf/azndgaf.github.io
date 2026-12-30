import bpy,os,json,shutil,glob; AQ=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AQ+'/../../../unreal/prontos/rua-porta-bazar')+'/'; S='/tmp/pf/fi/'; os.makedirs(O,exist_ok=True); bpy.ops.wm.open_mainfile(filepath='/tmp/pf/bazar.blend'); [os.remove(f) for f in glob.glob(O+'*.gltf')+glob.glob(O+'*.bin')+glob.glob(O+'T_*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_rc_') and 'bazar' in n: shutil.copy(AQ+'/../../../marca/rua-do-conjunto/texturas/'+n,O); i.filepath=O+n
    elif n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
G=dict(calcada=['calcada','saia_calcada'],predio=['parede_terreo','parede_cima','laje'],porta_aco=['porta_aco_e','porta_aco_d'],ferragem=['guias','cadeados','estrutura_letreiro','ferragens_cima','calha','grelha'],letreiro=['rc_bazar'],janelas=['janelas','quartos'],vidros=['vidros'],telhado=['telhado','antena'],plantas=['plantas'],panos=['tapete_1','tapete_2'],luz=['aceso'],foto=['chao_de_foto']); us=sum(G.values(),[]); G['pecas']=[o.name for o in bpy.data.objects if o.type=='MESH' and o.name not in us]; R={}
for a,l in G.items():
    [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+a+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=False); t=0
    for n in l: o=bpy.data.objects[n]; o.data.calc_loop_triangles(); t+=len(o.data.loop_triangles)
    R[a]=t; j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[])),a
print(R,sum(R.values())); gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; T=json.load(open(S+'tecidos_bz.json'))
for t in T.values(): t['preso']=[gl(p) for p in t['preso']]
q=lambda n,p,lm,k,cor,r_=.03:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
json.dump(dict(leia='Origem no meio da frente, no nivel da porta. Metros, eixos do glTF, frente para +Z. Lugar na rua: lado S, x -40 da planta (Loja de tudo). foto.gltf e so chao de fotografia: nao monte.',largura_m=7.0,porta=dict(malhas=['porta_aco_e','porta_aco_d'],sobe_m=2.55,eixo='+Y',enrola_em=gl((0,.30,2.75)),lamina_m=.076),luzes=[q('refletor_letreiro',(-1.35,-.60,3.70),900,4000,(1.,.90,.78),.04),q('sala_dono',(1.4,.35,5.95),300,2700,(1.,.72,.45),.06)],tecidos=T,esconderijo=[dict(onde='atras do caderno pendurado',pos=gl((-2.93,-.01,1.36)))]),open(O+'encaixe.json','w'),indent=1,ensure_ascii=False)
