# casa29.blend -> prontos/palmeiral-lado-b-1: glTF com `superficie` e `tipo` em cada nó, colisao.gltf de caixas UCX, casa.json com a ficha
import bpy,os,json,shutil,glob,math; AB=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AB+'/../../../unreal/prontos/palmeiral-lado-b-1')+'/'; S='/tmp/pf/fi/'; os.makedirs(O,exist_ok=True); bpy.ops.wm.open_mainfile(filepath='/tmp/pf/casa29.blend'); J=json.load(open(S+'casa29.json')); 
for n,k in((('aviso_29',.6),('marmita_29',.45),('escala_29',.6))):   # letra e papel não pedem tanto ponto
    o=bpy.data.objects[n]; m=o.modifiers.new('d','DECIMATE'); m.ratio=k
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]): bpy.ops.object.modifier_apply(modifier='d')
    o.data.calc_loop_triangles(); J['tri'][n]=len(o.data.loop_triangles)
[os.remove(f) for f in glob.glob(O+'*_29.*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
sem=('vidros_29',); G=dict(vidros_29=list(sem),plantas_29=['plantas_29','mato_29'],panos_29=['blusa_29','calca_29','tapete_29','policarbonato_29'],luz_29=['aceso_29']); us=sum(G.values(),[]); G['fixo_29']=[f['no'] for f in J['pecas'] if f['tipo']!='mexe' and f['no'] not in us]; G['mexe_29']=[f['no'] for f in J['pecas'] if f['tipo']=='mexe' and f['no'] not in us]; R={}
def sai(nome,l): [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+nome+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=True)
for a,l in G.items():
    sai(a,l); R[a]=sum(J['tri'].get(n,0) for n in l); j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[])); assert all('superficie' in n.get('extras',{}) for n in j['nodes'] if 'mesh' in n),a
gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; cs=[]
for u in J['colisao']:
    a,b,c=[q/2 for q in u['s']]; me=bpy.data.meshes.new('UCX_29_'+u['nome']); me.from_pydata([(x*a,y*b,z*c) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=bpy.data.objects.new('UCX_29_'+u['nome'],me); bpy.context.scene.collection.objects.link(o); o.location=u['c']; o.rotation_euler[2]=u['rz']; o['superficie']=u['superficie']; o['tipo']=u['tipo']; cs.append(o.name)
    for k in('peca','massa_kg','grade'): 
        if k in u: o[k]=u[k]
sai('colisao_29',cs); L=lambda n,p,lm,k,cor,r_:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
P=[]
for f in J['pecas']: P.append(dict(f,arquivo=next(a for a,l in G.items() if f['no'] in l),triangulos=J['tri'].get(f['no'],0),pivo=gl(J['piv'][f['no']]))); P[-1].pop('preso',None); 'preso' in f and P[-1].update(preso=[gl(q) for q in f['preso']])
json.dump(dict(casa='29',dono='Marlene, técnica de enfermagem no plantão da noite',classe='B: não entra, e o portão fica no cadeado',rotina='o contrário da rua: dorme das 8h às 16h, sai às 18h, volta às 7h30. De dia a persiana fica fechada, o ar zumbe e a vizinhança fala baixo; de noite só há a luz do banheiro e o sensor',leia='Origem local: canto esquerdo da frente, no chão; X direita de quem olha da rua, Y cima, Z para a rua. Metros.',onde=dict(espaco='planta (base/conjunto-rua-4)',pos=[121.036,10.5,-185.543],giro=194.0,no_lugar_de='sobrado_078',some_colisao=['todas as UCX_sobrado_078*'],vizinho='a divisa da direita é a da casa 31'),luz_de_dia=[],triangulos=R,total=sum(R.values()),luzes=[dict(L('sensor_da_porta',(2.14,-.16,2.38),900,5000,(.94,.97,1.),.04),acende='alguém a 5 m, por 40 s'),L('banheiro_29',(2.8,.38,4.72),420,2900,(1.,.78,.52),.05)],pecas=P,colisao=[dict(no='UCX_29_'+u['nome'],**{k:u[k] for k in('superficie','tipo','peca','massa_kg','grade') if k in u}) for u in J['colisao']]),open(O+'casa_29.json','w'),indent=1,ensure_ascii=False); print(R,sum(R.values()),len(cs))
