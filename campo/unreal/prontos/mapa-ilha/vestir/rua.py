import bpy,sys,json,math,pickle,random,numpy as np,glob,os,time
from mathutils import Matrix,Vector
from scipy.ndimage import map_coordinates,gaussian_filter
from veste import vestir
bairro,tipo,alt_cam,saida=sys.argv[1],sys.argv[2].split(','),float(sys.argv[3]),sys.argv[4]; W_,H_,SP=[int(v) for v in (sys.argv[5] if len(sys.argv)>5 else '640,360,12').split(',')]; esc=int(sys.argv[6]) if len(sys.argv)>6 else 0; RAIO=float(sys.argv[7]) if len(sys.argv)>7 else 150
V='/home/claude/ilha/v3/'; K='/home/claude/campo-repo/campo/unreal/prontos/'
b=json.load(open(V+'base.json')); T=np.load(V+'terra.npz'); terra=T['terra']; lab=T['lab']; baix=T['baix']; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; H,W=terra.shape; g=8.; zt=np.fromfile(V+'z.f32',np.float32).reshape(int(H*p/g),int(W*p/g)); az=lambda x,y:map_coordinates(zt,[(y1-np.asarray(y))/g-.5,(np.asarray(x)-x0)/g-.5],order=1,mode='nearest')
MA=pickle.load(open(V+'malha.pkl','rb')); LGA=dict(LOCAL=4.2,COLETORA=5.4,DIVISA=8.,CONTORNO=8.,ARTERIAL=8.2,MARGINAL=10.5,VTR=10.5,RODOVIA=10.5,SERRA=5.)
LO=np.array(json.load(open(V+'predios.json'))['lotes'])
# rua: a mais reta e cheia do tipo pedido
cand=[]
for c,t,l in MA['ar']:
    if t or c not in tipo or len(l)<3: continue
    L=np.hypot(*np.diff(l,axis=0).T).sum(); m=l[len(l)//2]
    if L<42 or (bairro!='baixada' and ids[int(lab[int((y1-m[1])/p),int((m[0]-x0)/p)])]!=bairro): continue
    if bool(baix[int((y1-m[1])/p),int((m[0]-x0)/p)])!=(bairro=='baixada'): continue
    ret=np.hypot(*(l[-1]-l[0]))/L; per=(np.hypot(LO[:,0]-m[0],LO[:,1]-m[1])<75); cand.append((min(L,110)*ret*per.sum()*(1+len(set(LO[per,8]))*.12),l))
cand.sort(key=lambda c:-c[0]); l=cand[esc][1]; L=np.hypot(*np.diff(l,axis=0).T); d=np.r_[0,np.cumsum(L)]; at=lambda s:np.array([np.interp(s,d,l[:,0]),np.interp(s,d,l[:,1])])
C0=at(4); C1=at(min(d[-1],75)); dr=(C1-C0)/np.hypot(*(C1-C0)); la=np.array([-dr[1],dr[0]])
O0=C0.copy(); print('rua',len(cand),C0,C1)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
# matérias
def cor(h): h=h.lstrip('#'); return [((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4)]
FIX=dict(aluminio=('b9bcbd',.35,.8),aluminio_velho=('8d938f',.55,.3),cimento=('8f8c84',.9,0),concreto=('8a8780',.9,0),ferro=('2a2d2f',.5,.5),cortina=('cfc8ba',.9,0),preto=('0b0c0d',.9,0),persiana=('c9c6bd',.6,0),ar=('d5d4cd',.5,0),telha=('9a5338',.85,0),madeira=('5b3a26',.6,0),madeira2=('8a7a66',.7,0),folha=('2f4a22',.7,0),barro=('9a5a3a',.8,0),moldura=('d8cfb8',.85,0),pintura2=('d8cfb8',.85,0),pintura3=('d8d4c8',.8,0),granito=('4b4744',.35,0),granito2=('6d6a66',.5,0),pedra=('8a7a62',.9,0),pedra_lisa=('8a7a62',.6,0),letreiro=('d9d6cc',.5,0),lona=('8a3b30',.8,0),piscina=('2f7f93',.1,0),terra=('33271d',.95,0),ardosia=('3b3f44',.7,0),ceramica=('9a7a62',.5,0),galvanizado=('9aa0a2',.4,.7),agua=('2a5a8a',.5,0),cano=('b5b2a8',.6,0),baiano=('8f5a45',.9,0),bloco=('8f8d88',.95,0),pastilha=('9fb0aa',.4,0),fibro=('9a9a94',.9,0),rufo=('8f9496',.5,.5),luz=('fff0d0',.5,0))
MT={}
def mat(nome):
    n=nome.replace('MI_kit_','').split('.')[0]
    if n in MT: return MT[n]
    m=bpy.data.materials.new('k_'+n); m.use_nodes=True; N=m.node_tree.nodes; K_=m.node_tree.links; B=N['Principled BSDF']; MT[n]=m
    if n.startswith('vidro'):
        B.inputs['Base Color'].default_value=(*cor({'vidro_opaco':'22343d','vidro_fume':'1c2a30'}.get(n,'26343a')),1); B.inputs['Roughness'].default_value=.05; B.inputs['Metallic'].default_value=.25
        if n in('vidro_claro','vidro'): B.inputs['Alpha'].default_value=.45
        return m
    ch=next((k for k in sorted(FIX,key=len,reverse=True) if n.startswith(k)),None); tinta=n.startswith('pintura') and n not in('pintura2','pintura3') or n in('parede','concreto_ap','faixa')
    h,ro,me=FIX.get(ch,('b0aca0',.85,0)); B.inputs['Metallic'].default_value=me
    if tinta: c=N.new('ShaderNodeObjectInfo').outputs['Color']; ro=.88
    else: q=N.new('ShaderNodeRGB'); q.outputs[0].default_value=(*cor(h),1); c=q.outputs[0]
    ge=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.3,1.3,.28); K_.new(ge.outputs['Position'],mp.inputs[0])
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=1.; n1.inputs['Detail'].default_value=8; K_.new(mp.outputs[0],n1.inputs['Vector']); at_=N.new('ShaderNodeVertexColor'); at_.layer_name='Col'; sp=N.new('ShaderNodeSeparateColor'); K_.new(at_.outputs[0],sp.inputs[0])
    su=N.new('ShaderNodeMath'); su.operation='MULTIPLY_ADD'; K_.new(sp.outputs[1],su.inputs[0]); su.inputs[1].default_value=.55; r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.42; r.inputs[2].default_value=.78; r.inputs[4].default_value=.42; K_.new(n1.outputs[0],r.inputs[0]); K_.new(r.outputs[0],su.inputs[2])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.clamp_factor=True; K_.new(su.outputs[0],mx.inputs[0]); K_.new(c,mx.inputs[6]); dk=N.new('ShaderNodeMix'); dk.data_type='RGBA'; dk.blend_type='MULTIPLY'; dk.inputs[0].default_value=1; K_.new(c,dk.inputs[6]); dk.inputs[7].default_value=(.42,.37,.31,1); K_.new(dk.outputs[2],mx.inputs[7]); K_.new(mx.outputs[2],B.inputs['Base Color']); B.inputs['Roughness'].default_value=ro
    if n in('baiano','bloco'):
        co=N.new('ShaderNodeTexCoord'); cb=N.new('ShaderNodeCombineXYZ'); se=N.new('ShaderNodeSeparateXYZ'); K_.new(co.outputs['Object'],se.inputs[0]); ad=N.new('ShaderNodeMath'); K_.new(se.outputs[0],ad.inputs[0]); K_.new(se.outputs[1],ad.inputs[1]); K_.new(ad.outputs[0],cb.inputs[0]); K_.new(se.outputs[2],cb.inputs[1])
        bk=N.new('ShaderNodeTexBrick'); bk.inputs['Scale'].default_value=1; bk.inputs['Brick Width'].default_value=.3; bk.inputs['Row Height'].default_value=.2; bk.inputs['Mortar Size'].default_value=.012; bk.inputs['Color1'].default_value=(*cor(h),1); bk.inputs['Color2'].default_value=(*[v*.72 for v in cor(h)],1); bk.inputs['Mortar'].default_value=(.33,.31,.28,1); K_.new(cb.outputs[0],bk.inputs[0]); K_.new(bk.outputs[0],mx.inputs[6]); K_.new(bk.outputs[0],dk.inputs[6])
    if n=='luz': B.inputs['Emission Color'].default_value=(1,.85,.6,1); B.inputs['Emission Strength'].default_value=.6
    return m
ARQ={os.path.basename(f)[:-5]:f for k in('kit-fachada','kit-fachada-2','kit-fachada-3','kit-portaria') for f in glob.glob(K+k+'/*.gltf')}; ME={}
def malha(n):
    if n in ME: return ME[n]
    antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=ARQ[n]); novos=[o for o in bpy.data.objects if o not in antes]; bpy.context.view_layer.update(); ob=[o for o in novos if o.type=='MESH' and not o.name.startswith('UCX')]
    import bmesh; bm=bmesh.new(); mats=[]
    for o in ob:
        me=o.data; me.transform(o.matrix_world); k=[]
        for m in me.materials: q=mat(m.name); (q in mats) or mats.append(q); k.append(mats.index(q))
        i=np.empty(len(me.polygons),np.int32); me.polygons.foreach_get('material_index',i); me.polygons.foreach_set('material_index',np.array(k or [0],np.int32)[i]); bm.from_mesh(me)
    nm=bpy.data.meshes.new(n); [nm.materials.append(m) for m in mats]; bm.to_mesh(nm); bm.free()
    for o in novos: bpy.data.objects.remove(o,do_unlink=True)
    ME[n]=nm; return nm
MEIO=(C0+dr*RAIO*.42); dd=np.hypot(LO[:,0]-MEIO[0],LO[:,1]-MEIO[1]); sel=LO[(dd<RAIO)&(((LO[:,:2]-C0)@dr)>-28)]; fx={}; tri=0; t0=time.time(); np_=0; RM=['#cbc6b9','#a7a196','#8a8a84','#b7a58a']
for Lt in sel:
    P,c=vestir(Lt); fr=((Lt[0]-C0[0])*dr[0]+(Lt[1]-C0[1])*dr[1]); la_=abs((Lt[:2]-C0)@la)
    for pc,x,y,z,gi,sx,sz,pa in P:
        q=math.hypot(x-C0[0],y-C0[1]); n=pc+'_longe' if q>95 and pc+'_longe' in ARQ else pc; m=malha(n); o=bpy.data.objects.new(pc,m); a=gi+math.pi/2; o.matrix_world=Matrix.Translation((x-O0[0],y-O0[1],z))@Matrix.Rotation(a,4,'Z')@Matrix.Diagonal((sx,sz if pc=='laje_topo' else 1,1 if pc=='laje_topo' else sz,1)); S.collection.objects.link(o); np_+=1
        cc=cor(c if pa=='parede' else RM[int(Lt[9])%4]); j=.94+.12*random.Random(int(Lt[9])).random(); o.color=(*[v*j for v in cc],1); tri+=len(m.polygons)
print('prédios',len(sel),'peças',np_,'faces',tri,round(time.time()-t0,1),'s')
# chão com rua, guia e calçada
R=RAIO*1.3; ps=.3; n=int(2*R/ps); xs=MEIO[0]-R+np.arange(n)*ps; ys=MEIO[1]-R+np.arange(n)*ps; X,Y=np.meshgrid(xs,ys); Z=az(X,Y); D=np.full(X.shape,99.)
for c,t,q in MA['ar']:
    if t or (abs(q-MEIO).max(1).min()>R+30): continue
    for a,b_ in zip(q[:-1],q[1:]):
        v=b_-a; ll=v@v+1e-9; i0,i1=np.searchsorted(xs,[min(a[0],b_[0])-16,max(a[0],b_[0])+16]); j0,j1=np.searchsorted(ys,[min(a[1],b_[1])-16,max(a[1],b_[1])+16])
        if i1<=i0 or j1<=j0: continue
        XX,YY=X[j0:j1,i0:i1],Y[j0:j1,i0:i1]; s=np.clip(((XX-a[0])*v[0]+(YY-a[1])*v[1])/ll,0,1); D[j0:j1,i0:i1]=np.minimum(D[j0:j1,i0:i1],np.hypot(XX-a[0]-s*v[0],YY-a[1]-s*v[1])-LGA.get(c,5))
me=bpy.data.meshes.new('chao'); Zc=Z-.15*np.clip(.5-D/.3,0,1)-.03*np.clip((D-2.8)/.3,0,1); vs=np.c_[X.ravel()-O0[0],Y.ravel()-O0[1],Zc.ravel()]; I=np.arange(n*n).reshape(n,n); F_=np.c_[I[:-1,:-1].ravel(),I[:-1,1:].ravel(),I[1:,1:].ravel(),I[1:,:-1].ravel()]; me.from_pydata(vs.tolist(),[],F_.tolist()); ca=me.color_attributes.new('D','FLOAT_COLOR','POINT'); cc=np.zeros((n*n,4),np.float32); cc[:,0]=np.clip(D.ravel()/20+.5,0,1); cc[:,3]=1; ca.data.foreach_set('color',cc.ravel()); o=bpy.data.objects.new('chao',me); S.collection.objects.link(o)
m=bpy.data.materials.new('chao'); m.use_nodes=True; N=m.node_tree.nodes; K_=m.node_tree.links; B=N['Principled BSDF']; v=N.new('ShaderNodeVertexColor'); v.layer_name='D'; se=N.new('ShaderNodeSeparateColor'); K_.new(v.outputs[0],se.inputs[0]); ra=N.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements; e[0].position=.0; e[0].color=(.055,.055,.057,1); e[1].position=.49; e[1].color=(.05,.05,.052,1); ra.color_ramp.interpolation='CONSTANT'
for po,co in((.4995,(.36,.35,.33,1)),(.507,(.27,.262,.245,1)),(.64,(.16,.125,.09,1))): k=e.new(po); k.color=co
K_.new(se.outputs[0],ra.inputs[0]); ge=N.new('ShaderNodeNewGeometry'); no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.45; no.inputs['Detail'].default_value=12; K_.new(ge.outputs['Position'],no.inputs['Vector']); mr=N.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=.62; mr.inputs[4].default_value=1.25; K_.new(no.outputs[0],mr.inputs[0]); mu=N.new('ShaderNodeVectorMath'); mu.operation='SCALE'; K_.new(ra.outputs[0],mu.inputs[0]); K_.new(mr.outputs[0],mu.inputs['Scale']); gr=N.new('ShaderNodeTexNoise'); gr.inputs['Scale'].default_value=38; gr.inputs['Detail'].default_value=4; K_.new(ge.outputs['Position'],gr.inputs['Vector']); g2=N.new('ShaderNodeMapRange'); g2.inputs[1].default_value=.3; g2.inputs[2].default_value=.7; g2.inputs[3].default_value=.6; g2.inputs[4].default_value=1.45; K_.new(gr.outputs[0],g2.inputs[0]); m2=N.new('ShaderNodeVectorMath'); m2.operation='SCALE'; K_.new(mu.outputs[0],m2.inputs[0]); K_.new(g2.outputs[0],m2.inputs['Scale']); K_.new(m2.outputs[0],B.inputs['Base Color']); bu=N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.25; bu.inputs['Distance'].default_value=.02; K_.new(gr.outputs[0],bu.inputs['Height']); K_.new(bu.outputs[0],B.inputs['Normal']); B.inputs['Roughness'].default_value=.85; me.materials.append(m)
# luz e câmera
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; sk=w.node_tree.nodes.new('ShaderNodeTexSky'); 
try: sk.sky_type='MULTIPLE_SCATTERING'
except Exception: pass
aca=math.atan2(dr[1],dr[0]); sol=aca+math.pi-.62; sk.sun_elevation=math.radians(38); sk.sun_rotation=math.pi/2-sol; sk.sun_disc=False; hs=w.node_tree.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.42; w.node_tree.links.new(sk.outputs[0],hs.inputs['Color']); w.node_tree.links.new(hs.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=.22
su=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN')); su.data.energy=3.6; su.data.angle=.009; su.data.color=(1,.93,.82); e_=math.radians(38); su.rotation_euler=Vector((math.cos(sol)*math.cos(e_),math.sin(sol)*math.cos(e_),math.sin(e_))).to_track_quat('Z','Y').to_euler(); S.collection.objects.link(su)
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); cam.data.lens=24; cp=C0+la*1.6; zc=float(az(cp[:1],cp[1:])[0]); al=C0+dr*48; cam.location=(cp[0]-O0[0],cp[1]-O0[1],zc+alt_cam); za=float(az(al[:1],al[1:])[0])+(3.4 if alt_cam<4 else 1.); cam.rotation_euler=(Vector((al[0]-O0[0],al[1]-O0[1],za))-cam.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(cam); S.camera=cam
S.render.engine='CYCLES'; S.cycles.samples=SP; S.cycles.use_denoising=True; S.cycles.max_bounces=4; S.cycles.transparent_max_bounces=6; S.render.resolution_x=W_; S.render.resolution_y=H_; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=88; S.render.filepath=saida
t0=time.time(); bpy.ops.render.render(write_still=True); print('foto',round(time.time()-t0),'s')
