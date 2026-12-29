import sys,json; from estado import *; from compacta import compacta; from ajuda import uv_leve,noise
O=AQ+'/../../unreal/prontos/rua-quebra/poste/'; os.makedirs(O,exist_ok=True)
def prepara(o):   # uv em metros e sujeira por vértice, onde faltar
    me=o.data
    if not me.uv_layers: me.uv_layers.new(name='metros')
    if 'uso' not in me.color_attributes:
        uv_leve(o); c=[]
        for n,q in[(v.normal.z,v.co.copy()) for v in me.vertices]: s=max(.45,min(1,.80+.20*n+.10*noise.noise(q*11))); c+=[s,s*.99,s*.965,1]
        me.color_attributes.new('uso','BYTE_COLOR','POINT').data.foreach_set('color',c)
    me.color_attributes.active_color=me.color_attributes['uso']; me.color_attributes.render_color_index=me.color_attributes.find('uso')
def junta(os_,nome):
    os_=[o for o in os_ if o and o.type=='MESH']; 
    for o in os_:   # mesma camada de cor e uv em todos antes de juntar
        if not o.data.uv_layers: o.data.uv_layers.new(name='metros')
    [q.select_set(False) for q in list(bpy.context.selected_objects)]; [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active=os_[0]; len(os_)>1 and bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=o.data.name=nome; return o
def grava(os_,arq):
    tri=0
    for o in os_: prepara(o); o.data.calc_loop_triangles(); tri+=len(o.data.loop_triangles)
    [q.select_set(False) for q in list(bpy.context.selected_objects)]; [o.select_set(True) for o in os_]; bpy.ops.export_scene.gltf(filepath=O+arq,export_format='GLB',export_yup=True,use_selection=True,export_image_format='AUTO',export_vertex_color='ACTIVE',export_all_vertex_colors=False); compacta(O+arq); print(arq,'triangulos',tri)
ob=lambda n:bpy.data.objects.get(n)
D,_,_=monta('inteiro'); nc={c['nome'] for c in D['cordas']}
P=[]; 
def pec(nome,ns): r=junta([ob(n) for n in ns if ob(n)],nome); P.append(r); return r
pec('toco',['toco','g_toco']); pec('tronco',['tronco','g_tronco']); pec('ponta',['ponta','g_ponta','g_ganchos','g_suporte','g_armacao']); pec('cruzeta_alta',['g_cruzeta_alta']); pec('cruzeta_chaves',['g_cruzeta_chaves']); pec('transformador',['g_trafo']); pec('luminaria',['g_luminaria']); pec('caixa_telefone',['g_caixa']); pec('fiacao_inteira',[o.name for o in bpy.data.objects if '__' in o.name])
P+=[o for o in bpy.data.objects if o.name.startswith('caco_')]; grava(P,'poste-pecas.glb')
info={}
for o in P: v=np.zeros(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); info[o.name]=(v.min(0),v.max(0),v.mean(0))
eix=lambda p:[round(float(p[0]),4),round(float(p[2]),4),round(float(-p[1]),4)]   # Blender -> glTF (Y para cima, frente +Z)
corpo={'tronco':['tronco'],'ponta':['ponta','cruzeta_alta','cruzeta_chaves','caixa_telefone'],'trafo':['transformador'],'luminaria':['luminaria']}
MAS={'toco':95,'tronco':313,'ponta':430,'cruzeta_alta':28,'cruzeta_chaves':22,'transformador':358,'luminaria':14,'caixa_telefone':4}
def pj(M): p=M.translation; q=M.to_quaternion(); return [eix(p),[round(q.x,5),round(q.z,5),round(-q.y,5),round(q.w,5)]]
est={'unidade':'metros, eixos do glTF (Y para cima, rua em +Z), quaternio x y z w; posicao e giro de cada peca em relacao ao pe do poste inteiro','inteiro':{},}
def vol(o):
    me=o.data; me.calc_loop_triangles(); v=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',v); v=v.reshape(-1,3); t=np.zeros(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',t); t=t.reshape(-1,3); return abs(np.einsum('ij,ij->i',v[t[:,0]],np.cross(v[t[:,1]],v[t[:,2]])).sum()/6)
cen={n:eix(i[2]) for n,i in info.items()}; massa={**MAS,**{o.name:round(vol(o)*2400,2) for o in P if o.name.startswith('caco_')}}
for caso in('rachado','livre','carro'):
    D,po,car=monta(caso); e={}
    for b,ns in corpo.items():
        for n in ns: e[n]=pj(po[b])
    for n in po:
        if n.startswith('caco_'): e[n]=pj(po[n])
    est[{'livre':'caido','carro':'caido_no_carro','rachado':'rachado'}[caso]]=e
    fe=[o for o in bpy.data.objects if o.name.startswith('vergalhao')]; 
    for o in fe: o.data.transform(o.matrix_world); o.matrix_world=Matrix()
    fi=[o for o in bpy.data.objects if o.name.startswith(('fios','miudeza__','pipa__'))]; a=junta(fe,'ferros'); b=junta(fi,'fiacao'); grava([a,b],{'livre':'poste-caido-extra.glb','carro':'poste-no-carro-extra.glb','rachado':'poste-rachado-extra.glb'}[caso])
    Q=pickle.load(open(S+f'queda_{caso}.pkl','rb')); dt=2; fim_=len(Q['q']); 
    if caso!='rachado' or 1: json.dump(dict(quadros_por_segundo=30,batida_em=Q['TI'],eventos=[[round(float(t),3),x] for t,x in Q['ev']],pecas={(ns[0] if ns else b):[pj(Matrix.Translation(V(Q['q'][k][1][b][:3]))@Quaternion(Q['q'][k][1][b][3:]).to_matrix().to_4x4()) for k in range(0,fim_,dt)] for b,ns in[(b,corpo.get(b)) for b in Q['nomes']]}),open(O+f"queda-{ {'livre':'caido','carro':'no-carro','rachado':'rachado'}[caso]}.json",'w'),separators=(',',':'))
json.dump(dict(est,massa_kg=massa,centro=cen),open(O+'estados.json','w'),indent=0)
c=[]; 
for i,(y,z) in enumerate(D['MT']): c.append(dict(nome=f'media_{i+1}',peca='cruzeta_alta',ponto=eix((D['XM'],y,z)),raio=.0062,material='aluminio_nu',barriga_35m=round(.36+.02*i,3),arrebenta_kN=6.5,energia=True))
for i,(y,z) in enumerate(D['BT']): c.append(dict(nome=f'baixa_{i+1}',peca='ponta',ponto=eix((0,y-.03,z)),raio=.0075,material='fio_preto' if i<3 else 'aluminio_nu',barriga_35m=round(.46+.035*i,3),arrebenta_kN=3.2,energia=i<3))
m=int(np.argmin(abs(D['XS'])))
for i,(t,(r,mt)) in enumerate(zip(D['tel'],D['telinfo'])): c.append(dict(nome=f'telefone_{i+1:02d}',peca='ponta',ponto=eix(t[m]),raio=round(r,4),material=mt,barriga_35m=round(t[m][2]-min(q[2] for q in t),3),arrebenta_kN=round(1.2*(r/.0065)**2,2),energia=False))
json.dump(dict(leia='cada cabo sai para os dois lados (+X e -X) deste ponto e chega no mesmo ponto do poste vizinho a 35 m; energia = faz clarao azul',saidas=c),open(O+'cabos.json','w'),indent=0,ensure_ascii=False)
