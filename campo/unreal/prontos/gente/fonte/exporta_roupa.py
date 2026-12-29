# executado no fim de cena.py quando EXPORTA=pasta: roupa em GLB (metros, Y alto, origem no meio dos olhos, igual às cabeças) e máscara da pele
import json,struct
PX=EV('EXPORTA','');dg_=bpy.context.evaluated_depsgraph_get();LADO=dict(casaco=9.9 if not ELA else 10.,camiseta=10.,ribana=10.,botao=1.)
buf=bytearray();gj=dict(asset=dict(version='2.0',generator='gente/exporta_roupa.py'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],textures=[],images=[],samplers=[dict(wrapS=10497,wrapT=10497,magFilter=9729,minFilter=9987)])
def vista(b,alvo=None):
    while len(buf)%4: buf.append(0)
    gj['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b),**({'target':alvo} if alvo else {})));buf.extend(b);return len(gj['bufferViews'])-1
def ace(a,tp,alvo):
    d=dict(bufferView=vista(a.tobytes(),alvo),componentType=5125 if a.dtype==np.uint32 else 5126,count=len(a) if a.ndim>1 else a.size,type=tp)
    if tp=='VEC3': d['min'],d['max']=a.min(0).tolist(),a.max(0).tolist()
    gj['accessors'].append(d);return len(gj['accessors'])-1
def mat_(nome,tec,cor,rug,met=0.):
    m=dict(name=f'{n}_{nome}',doubleSided=True,pbrMetallicRoughness=dict(baseColorFactor=[*cor,1],roughnessFactor=rug,metallicFactor=met))
    if tec:
        ix=[]
        for s_ in('cor','normal','orm'): gj['images'].append(dict(uri=f"{tec if s_=='cor' else tec.split('_')[0]}_{s_}.jpg"));gj['textures'].append(dict(sampler=0,source=len(gj['images'])-1));ix.append(len(gj['textures'])-1)
        m['pbrMetallicRoughness'].update(baseColorTexture=dict(index=ix[0]),metallicRoughnessTexture=dict(index=ix[2]));m['normalTexture']=dict(index=ix[1])
    gj['materials'].append(m);return len(gj['materials'])-1
def poe_(nome,P,Nn,UV,U2,I,m):
    pr=dict(attributes=dict(POSITION=ace((P/100).astype('f4'),'VEC3',34962),NORMAL=ace(Nn.astype('f4'),'VEC3',34962)),indices=ace(I.astype('u4').ravel(),'SCALAR',34963),material=m)
    if UV is not None: pr['attributes']['TEXCOORD_0']=ace(UV.astype('f4'),'VEC2',34962)
    if U2 is not None: pr['attributes']['TEXCOORD_1']=ace(U2.astype('f4'),'VEC2',34962)
    gj['meshes'].append(dict(name=f'{n}_{nome}',primitives=[pr]));gj['nodes'].append(dict(name=f'{n}_{nome}',mesh=len(gj['meshes'])-1));gj['scenes'][0]['nodes'].append(len(gj['nodes'])-1);print(nome,len(P),'vértices',len(I),'triângulos')
TEC=dict(casaco='jeans' if ELA else 'cotele',camiseta='malha_ela' if ELA else 'malha_ele',ribana='malha_ela' if ELA else 'malha_ele')
MTS={k_:mat_(k_,TEC[k_],(1,1,1),1.) for k_ in('casaco','camiseta')};MTS['ribana']=MTS['camiseta'];MTS['botao']=mat_('botao',None,(.42,.20,.10) if ELA else (.045,.03,.02),.35,1. if ELA else 0.)
for o in list(bpy.data.objects):
    k_=o.name.split('.')[0]
    if k_ not in MTS or o.type!='MESH': continue
    for md in o.modifiers:
        if md.type=='SOLIDIFY': md.use_rim=True;md.use_rim_only=True
    if k_ in('camiseta','casaco'): md=o.modifiers.new('d','DECIMATE');md.ratio=.10 if k_=='camiseta' else .18
    dg_.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();e.calc_loop_triangles();nv=len(e.vertices);nl_=len(e.loops)
    P=np.empty(nv*3,'f4');e.vertices.foreach_get('co',P);P=P.reshape(-1,3);NN=np.empty(nv*3,'f4');e.vertices.foreach_get('normal',NN);NN=NN.reshape(-1,3);conv=lambda a:np.stack([a[:,0],a[:,2],-a[:,1]],1);P=conv(P)*100;NN=conv(NN)
    I=np.empty(len(e.loop_triangles)*3,'i4');e.loop_triangles.foreach_get('vertices',I);IL=np.empty(len(I),'i4');e.loop_triangles.foreach_get('loops',IL);UV=U2=None
    if e.uv_layers: a=np.empty(nl_*2,'f4');e.uv_layers[0].data.foreach_get('uv',a);UV=np.zeros((nv,2),'f4');UV[I]=a.reshape(-1,2)[IL];UV=UV/LADO[k_];UV[:,1]*=-1
    if 'zona' in e.attributes and e.attributes['zona'].domain=='POINT': a=np.empty(nv*4,'f4');e.attributes['zona'].data.foreach_get('color',a);U2=a.reshape(-1,4)[:,:2]
    poe_(o.name.replace('.','_'),P,NN,UV,U2,I.reshape(-1,3),MTS[k_]);o.to_mesh_clear()
for nm_,cor_,ra in(('ponto_casaco',(.46,.235,.055) if ELA else (.12,.092,.045),.032 if ELA else .024),('ponto_camiseta',(.50,.47,.42) if ELA else (.045,.085,.095),.016)):
    c=bpy.data.hair_curves[nm_];a=np.empty(len(c.points)*3,'f4');c.points.foreach_get('position',a);a=a.reshape(-1,5,3)*100;P=np.stack([a[...,0],a[...,2],-a[...,1]],-1)[:,::2];tn=nor(P[:,2]-P[:,0]);u1=nor(np.cross(tn,[.31,.2,.93]));u2=np.cross(tn,u1);an=np.arange(3)*2*np.pi/3;d_=u1[:,None]*np.cos(an)[None,:,None]+u2[:,None]*np.sin(an)[None,:,None];q=P[:,:,None]+d_[:,None]*ra*np.array([.7,1,.7])[None,:,None,None];b_=np.arange(len(P))[:,None,None]*9;t_=[]
    for r in range(2):
        for s_ in range(3): v0,v1=r*3+s_,r*3+(s_+1)%3;t_+=[(v0,v1,v1+3),(v0,v1+3,v0+3)]
    poe_(nm_,q.reshape(-1,3),np.broadcast_to(d_[:,None],q.shape).reshape(-1,3),None,None,(np.array(t_)[None]+b_).reshape(-1,3),mat_(nm_,None,cor_,.6))
while len(buf)%4: buf.append(0)
gj['buffers']=[dict(byteLength=len(buf))];js=json.dumps(gj,separators=(',',':')).encode();js+=b' '*(-len(js)%4);open(f'{PX}/{n}_roupa.glb','wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(buf))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(buf),0x004E4942)+buf);print('glb',(28+len(js)+len(buf))/1e6)
# máscara da pele no UV das cabeças de exporta/gente: R óleo, G luz que atravessa, B couro sob o cabelo
L_=np.load(f'/home/claude/tmp/{n}_leve.npz');_,i=cKDTree(Q).query(L_['V'][L_['T']]);fin=np.exp(-((ax-7.9)/1.1)**2-((y+2.4)/3.2)**2-((z+8.5)/2.6)**2);tr=np.clip(np.maximum(fin,np.maximum(.8*g(0,-3.6,1.7,1.0)*(z>-1),.55*g(3.3,.2,1.6,.8))),0,1);M_=np.stack([cou_*1.,tr,zo],1);im=np.zeros((2048,2048,3),'f4')
U_=(L_['U']*2048);C_=M_[i]
for u_,c_ in zip(U_.round().astype('i4'),C_.mean(1)): cv2.fillConvexPoly(im,u_,[float(v) for v in c_]);cv2.polylines(im,[u_],True,[float(v) for v in c_],2)
cv2.imwrite(f'{PX}/{n}_pele_mascaras.png',(cv2.GaussianBlur(im,(0,0),2.5)*255).astype('u1'));os._exit(0)
