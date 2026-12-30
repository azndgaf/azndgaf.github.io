# casa31.blend -> prontos/palmeiral-lado-b-1: glTF com `superficie` e `tipo` em cada nó, colisao.gltf de caixas UCX, casa.json com a ficha
import bpy,os,json,shutil,glob,math; AB=os.path.dirname(os.path.abspath(__file__)); O=os.path.abspath(AB+'/../../../unreal/prontos/palmeiral-lado-b-1')+'/'; S='/tmp/pf/fi/'; os.makedirs(O,exist_ok=True); bpy.ops.wm.open_mainfile(filepath='/tmp/pf/casa31.blend'); J=json.load(open(S+'casa31.json')); 
for n,k in((('aviso_31',.35),('tabua_31',.5))):   # letra e papel não pedem tanto ponto
    o=bpy.data.objects[n]; m=o.modifiers.new('d','DECIMATE'); m.ratio=k
    with bpy.context.temp_override(object=o,active_object=o,selected_objects=[o]): bpy.ops.object.modifier_apply(modifier='d')
    o.data.calc_loop_triangles(); J['tri'][n]=len(o.data.loop_triangles)
[os.remove(f) for f in glob.glob(O+'*_31.*')]
for i in bpy.data.images:
    n=os.path.basename(i.filepath)
    if n.startswith('T_pf'): shutil.copy(S+n,O); i.filepath=O+n
sem=('vidros_31','vidro_porta_31'); G=dict(vidros_31=list(sem),plantas_31=['plantas_31','mato_31'],panos_31=['toalha_31_1','toalha_31_2'],luz_31=['aceso_31']); us=sum(G.values(),[]); G['fixo_31']=[f['no'] for f in J['pecas'] if f['tipo']!='mexe' and f['no'] not in us]; G['mexe_31']=[f['no'] for f in J['pecas'] if f['tipo']=='mexe' and f['no'] not in us]; R={}
def sai(nome,l): [o.select_set(o.name in l) for o in bpy.data.objects]; bpy.ops.export_scene.gltf(filepath=O+nome+'.gltf',export_format='GLTF_SEPARATE',use_selection=True,export_yup=True,export_apply=True,export_keep_originals=True,export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_animations=False,export_extras=True)
for a,l in G.items():
    sai(a,l); R[a]=sum(J['tri'].get(n,0) for n in l); j=json.load(open(O+a+'.gltf')); assert all('/' not in i['uri'] and os.path.exists(O+i['uri']) for i in j.get('images',[])); assert all('superficie' in n.get('extras',{}) for n in j['nodes'] if 'mesh' in n),a
gl=lambda q:[round(float(v),3) for v in(q[0],q[2],-q[1])]; cs=[]
for u in J['colisao']:
    a,b,c=[q/2 for q in u['s']]; me=bpy.data.meshes.new('UCX_31_'+u['nome']); me.from_pydata([(x*a,y*b,z*c) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); o=bpy.data.objects.new('UCX_31_'+u['nome'],me); bpy.context.scene.collection.objects.link(o); o.location=u['c']; o.rotation_euler[2]=u['rz']; o['superficie']=u['superficie']; o['tipo']=u['tipo']; cs.append(o.name)
    for k in('peca','massa_kg','grade'): 
        if k in u: o[k]=u[k]
sai('colisao',cs); L=lambda n,p,lm,k,cor,r_:dict(nome=n,pos=gl(p),lumens=lm,kelvin=k,cor=cor,raio_m=r_)
P=[]
for f in J['pecas']: P.append(dict(f,arquivo=next(a for a,l in G.items() if f['no'] in l),triangulos=J['tri'].get(f['no'],0),pivo=gl(J['piv'][f['no']]))); P[-1].pop('preso',None); 'preso' in f and P[-1].update(preso=[gl(q) for q in f['preso']])
json.dump(dict(casa='31',dono='seu Amaro, conserta ventilador',classe='B: não entra; o quintal da frente é aberto',leia='Origem local: canto esquerdo da frente, no chão; X direita de quem olha da rua, Y cima, Z para a rua. Metros.',onde=dict(espaco='planta (base/conjunto-rua-4)',pos=[117.446,10.5,-184.648],giro=194.0,no_lugar_de='sobrado_077 (e da cópia de sobrado_079 que a fatia1 punha ali)',some_colisao=['UCX_sobrado_077'],vizinho='a divisa direita desta casa substitui a divisa de sobrado_076'),triangulos=R,total=sum(R.values()),luz_de_dia=[dict(L('rebatido_do_quintal',(1.80,-1.35,.70),620,5200,(1.,.93,.84),.45),quando='dia',especular=0,leia='só se o Lumen não trouxer o rebatido do piso: comece em zero e suba')],luzes=[L('bulbo_da_porta',(1.95,-.40,2.44),420,2700,(1.,.72,.45),.03),L('tubo_da_bancada',(2.95,-.50,2.54),760,5000,(.94,.97,1.),.08),L('sala_31',(.78,.62,1.7),420,2700,(1.,.72,.45),.06),L('quarto_31',(2.5,.70,4.5),700,2700,(1.,.70,.42),.06),L('tv_31_cima',(.85,.70,3.7),240,9000,(.52,.72,1.),.12)],pecas=P,colisao=[dict(no='UCX_31_'+u['nome'],**{k:u[k] for k in('superficie','tipo','peca','massa_kg','grade') if k in u}) for u in J['colisao']]),open(O+'casa_31.json','w'),indent=1,ensure_ascii=False); print(R,sum(R.values()),len(cs))
