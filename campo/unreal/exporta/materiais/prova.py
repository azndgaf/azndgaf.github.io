# Prova no Blender, com a mesma conta de RECEITA.md. python3 prova.py seco|molhado SAIDA.jpg
import bpy,sys,os,math
A=os.path.dirname(os.path.abspath(__file__)); MOLH=sys.argv[1]=='molhado'; OUT=os.path.abspath(sys.argv[2]); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
class N:
    def __init__(s,nome): s.m=bpy.data.materials.new(nome); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial'); s.b=s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.o.inputs[0])
    def n(s,k,**p): x=s.t.nodes.new(k); [setattr(x,a,b) for a,b in p.items()]; return x
    def l(s,a,b): s.t.links.new(a,b)
    def p(s,sock,v): s.l(v,sock) if isinstance(v,bpy.types.NodeSocket) else setattr(sock,'default_value',v)
    def M(s,op,*a): x=s.n('ShaderNodeMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def V(s,op,*a): x=s.n('ShaderNodeVectorMath',operation=op); [s.p(x.inputs[i],v) for i,v in enumerate(a)]; return x.outputs[0]
    def esc(s,v,k): x=s.n('ShaderNodeVectorMath',operation='SCALE'); s.p(x.inputs[0],v); s.p(x.inputs['Scale'],k); return x.outputs[0]
    def mix(s,a,b,t): return s.V('ADD',s.esc(a,s.M('SUBTRACT',1.,t)),s.esc(b,t))
    def mf(s,a,b,t): return s.M('ADD',s.M('MULTIPLY',a,s.M('SUBTRACT',1.,t)),s.M('MULTIPLY',b,t))
    def sm(s,a,b,x): r=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.p(r.inputs[0],x); s.p(r.inputs[1],a); s.p(r.inputs[2],b); return r.outputs[0]
    def img(s,f,uv,cor=False): x=s.n('ShaderNodeTexImage'); x.image=bpy.data.images.load(f'{A}/{f}',check_existing=True); x.image.colorspace_settings.name='sRGB' if cor else 'Non-Color'; s.l(uv,x.inputs[0]); return x
    def rot(s,v,g): x=s.n('ShaderNodeVectorRotate',rotation_type='Z_AXIS'); s.p(x.inputs[0],v); x.inputs['Angle'].default_value=math.radians(g); return x.outputs[0]
    def sep(s,v): x=s.n('ShaderNodeSeparateXYZ'); s.l(v,x.inputs[0]); return x.outputs
def chao(nome,met,gira,cel,desl,molha,rmolh,agua,guia,trilha=False):
    k=N(nome); P=k.n('ShaderNodeNewGeometry').outputs['Position']; va=lambda m,c: k.sep(k.img('M_variacao.png',k.esc(P,1/m)).outputs[0])[c]
    # duas amostras, trocadas por mancha: a segunda girada (asfalto) ou deslocada em peças inteiras (piso)
    uA=k.esc(P,1/met); uB=k.V('ADD',k.esc(k.rot(P,gira),1/met),(desl[0]/met,desl[1]/met,0)); PC=P if not cel else k.esc(k.V('ADD',k.V('FLOOR',k.esc(P,1/cel)),(.5,.5,0)),cel); q=k.sep(k.img('M_variacao.png',k.esc(PC,1/9.3)).outputs[0])[1]; t=k.sm(.45,.55,q) if not cel else k.M('GREATER_THAN',q,.5)
    I=lambda s,c=False:(k.img(f'T_{nome}_{s}.jpg',uA,c).outputs[0],k.img(f'T_{nome}_{s}.jpg',uB,c).outputs[0]); c=k.mix(*I('cor',True),t); a,b=I('normal'); dec=lambda x:k.V('SUBTRACT',k.esc(x,2.),(1,1,1)); n=k.mix(dec(a),k.rot(dec(b),-gira),t); o=k.sep(k.mix(*I('orm'),t)); h=k.sep(k.mix(*I('altura'),t))[0]
    tom=k.M('MULTIPLY',k.mf(.70,1.30,va(17.,1)),k.mf(.80,1.20,va(43.,0))); r=k.M('ADD',o[1],k.M('MULTIPLY',.22,k.M('SUBTRACT',va(13.,1),.5)))
    if trilha:      # brita de 1 m: entra perto e some até 9 m. Troca o grão, guarda a mancha
        ct=k.n('ShaderNodeCameraData').outputs['View Distance']; f=k.M('SUBTRACT',1.,k.sm(5.,9.,ct)); 
        dA=P; dB=k.V('ADD',k.rot(P,53),(.37,.61,0)); td=k.sm(.46,.54,k.sep(k.img('M_variacao.png',k.esc(P,1/3.1)).outputs[0])[1]); J=lambda s,c=False:(k.img(f'T_brita_detalhe_{s}.jpg',dA,c).outputs[0],k.img(f'T_brita_detalhe_{s}.jpg',dB,c).outputs[0])
        c=k.mix(c,k.mix(*J('cor',True),td),f); a,b=J('normal'); n=k.mix(n,k.mix(dec(a),k.rot(dec(b),-53),td),f); r=k.mf(r,k.M('ADD',k.sep(k.mix(*J('orm'),td))[1],k.M('MULTIPLY',.22,k.M('SUBTRACT',va(13.,1),.5))),f); h=k.mf(h,k.sep(k.mix(*J('altura'),td))[0],f)
    X=k.sep(P)
    if trilha: d=k.M('ABSOLUTE',k.M('SUBTRACT',k.M('ABSOLUTE',k.M('SUBTRACT',k.M('PINGPONG',X[0],3.5),1.75)),.75)); tr=k.M('SUBTRACT',1.,k.sm(.12,.45,d)); tom=k.M('MULTIPLY',tom,k.mf(1.,.86,tr)); r=k.M('SUBTRACT',r,k.M('MULTIPLY',.10,tr)); pol=k.M('MULTIPLY',k.M('MULTIPLY',tr,k.sm(.50,.72,h)),f); c=k.mix(c,k.V('ADD',k.esc(c,1.12),(.030,.029,.027)),pol); r=k.M('SUBTRACT',r,k.M('MULTIPLY',.16,pol))
    c=k.esc(c,tom)
    if MOLH:
        dg=k.M('ABSOLUTE',k.M('SUBTRACT',X[0],guia)); niv=k.M('ADD',k.M('ADD',.5,k.M('MULTIPLY',.72,k.M('SUBTRACT',k.M('ADD',k.sep(k.img('M_poca.jpg',k.esc(P,1/12.)).outputs[0])[0],k.sep(k.img('M_poca.jpg',k.esc(k.rot(P,37),1/17.3)).outputs[0])[0]),1.))),k.M('ADD',k.M('MULTIPLY',.30,k.M('SUBTRACT',1.,k.sm(0.,.9,dg))),k.M('MULTIPLY',.12,k.M('SUBTRACT',.5,h)))); w=k.sm(1-agua,1-agua+.07,niv); c=k.esc(c,k.mf(molha,molha*.80,w)); r=k.M('MULTIPLY',r,rmolh); r=k.mf(r,.03,w); n=k.mix(n,(0,0,1),k.M('MULTIPLY',w,.97))
    k.l(c,k.b.inputs['Base Color']); k.l(k.M('MAXIMUM',r,.03),k.b.inputs['Roughness']); nm=k.V('NORMALIZE',n); k.l(nm,k.b.inputs['Normal']); return k.m
def decal(nome,mold=None):
    k=N('d_'+nome); uv=k.n('ShaderNodeUVMap').outputs[0]
    if mold: k.b.inputs['Base Color'].default_value=(.012,.010,.008,1); k.b.inputs['Roughness'].default_value=.12 if MOLH else .32; al=k.M('MULTIPLY',k.sep(k.img(mold,uv).outputs[0])[0],.75)
    else: i=k.img(f'T_{nome}_cor.png',uv,True); al=i.outputs[1]; k.l(k.esc(i.outputs[0],.6 if MOLH else 1.),k.b.inputs['Base Color']); o=k.sep(k.img(f'T_{nome}_orm.jpg',uv).outputs[0]); ag=k.M('SUBTRACT',1.,k.sm(.38,.62,k.sep(k.img('T_trinca_piche_altura.jpg',uv).outputs[0])[0])) if MOLH and nome=='trinca_piche' else 0.; k.l(k.mf(k.M('MULTIPLY',o[1],.45 if MOLH else 1.),.03,ag),k.b.inputs['Roughness']); nm=k.n('ShaderNodeNormalMap'); k.l(k.mix(k.img(f'T_{nome}_normal.jpg',uv).outputs[0],(.5,.5,1.),ag),nm.inputs[1]); k.l(nm.outputs[0],k.b.inputs['Normal'])
    k.l(al,k.b.inputs['Alpha']); return k.m
def parede(nome,met,cor,larg):
    k=N('p_'+nome+str(cor[0])); uv=k.n('ShaderNodeUVMap').outputs[0]; u=k.esc(uv,1/met); s=k.sep(uv); g=lambda m,c: k.sep(k.img('M_variacao.png',k.esc(uv,1/m)).outputs[0])[c]
    c=k.V('MULTIPLY',k.img(f'T_{nome}_cor.jpg',u,True).outputs[0],cor); c=k.esc(c,k.mf(.86,1.14,g(11.,1))); o=k.sep(k.img(f'T_{nome}_orm.jpg',u).outputs[0]); liso=nome in('granito','pastilha'); ro=k.img('M_rodape.jpg',k.V('MULTIPLY',uv,(1/4,1,1))); ro.extension='CLIP'; rx=k.n('ShaderNodeCombineXYZ'); k.l(k.M('FRACT',k.M('MULTIPLY',s[0],.25)),rx.inputs[0]); k.l(s[1],rx.inputs[1]); k.l(rx.outputs[0],ro.inputs[0]); e=k.M('MULTIPLY',k.sep(ro.outputs[0])[0],.35 if liso else .60); c=k.V('MULTIPLY',c,k.mix((1,1,1),(.30,.26,.21),e))
    jy=k.M('DIVIDE',k.M('SUBTRACT',s[1],0.),3.); es=k.img('M_escorrido.jpg',uv); es.extension='CLIP'; rx=k.n('ShaderNodeCombineXYZ'); k.l(k.M('FRACT',k.M('DIVIDE',s[0],2.)),rx.inputs[0]); k.l(jy,rx.inputs[1]); k.l(rx.outputs[0],es.inputs[0]); e2=k.M('MULTIPLY',k.sep(es.outputs[0])[0],k.M('MULTIPLY',.30 if liso else .55,k.sm(.35,.65,g(7.,1)))); c=k.V('MULTIPLY',c,k.mix((1,1,1),(.34,.31,.27),e2))
    r=k.M('ADD',o[1],k.M('MULTIPLY',.25,e)); 
    if MOLH: b=k.M('SUBTRACT',1.,k.sm(.2,1.1,s[1])); c=k.esc(c,k.mf(.88,.62,b)); r=k.M('MULTIPLY',r,k.mf(.80,.50,b))
    k.l(c,k.b.inputs['Base Color']); k.l(r,k.b.inputs['Roughness']); nm=k.n('ShaderNodeNormalMap'); k.l(k.img(f'T_{nome}_normal.jpg',u).outputs[0],nm.inputs[1]); k.l(nm.outputs[0],k.b.inputs['Normal']); return k.m
def cor(n,c,e=0,r=.6):
    k=N(n); k.b.inputs['Base Color'].default_value=(*c,1); k.b.inputs['Roughness'].default_value=r
    if e: k.b.inputs['Emission Color'].default_value=(*c,1); k.b.inputs['Emission Strength'].default_value=e
    return k.m
def quad(v,m,uv=((0,0),(1,0),(1,1),(0,1))):
    g=bpy.data.meshes.new('q'); g.from_pydata(v,[],[(0,1,2,3)]); u=g.uv_layers.new(); [setattr(u.data[i],'uv',uv[i]) for i in range(4)]; g.materials.append(m); o=bpy.data.objects.new('q',g); sc.collection.objects.link(o); return o
pl=lambda x0,x1,y0,y1,z,m: quad([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],m)
def caixa(x0,x1,y0,y1,z0,z1,m): bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2)); o=bpy.context.object; o.scale=(x1-x0,y1-y0,z1-z0); o.data.materials.append(m)
# rua: pista de x 0 a 7, guia em 0, calçada de -3,2 a -0,15, parede em -3,2; y para a frente, 40 m
pl(0,9,-4,60,0,chao('asfalto_velho',4.,37,0,(1.48,2.44),.55,.34,.30,0.,True)); z=.15; pl(-3.2,-.15,-4,14,z,chao('calcada_geo',3.2,180,.2,(1.4,1.0),.62,.45,.20,-.3)); pl(-3.2,-.15,14,60,z,chao('cimento_gasto',3.6,180,1.2,(1.2,2.4),.58,.42,.20,-.3)); gu=cor('guia',(.13,.125,.115) if MOLH else (.27,.26,.24),0,.25 if MOLH else .8); caixa(-.15,0,-4,60,-.1,.152,gu)
fx=cor('faixa',(.30,.30,.29) if MOLH else (.55,.54,.51),0,.18 if MOLH else .65)
for i in range(0,9): pl(3.44,3.56,i*7,i*7+3,.0025,fx)
D=lambda n,x,y,m,g,zz,mold=None: (lambda o:(setattr(o,'location',(x,y,zz)),setattr(o,'rotation_euler',(0,0,math.radians(g)))))(quad([(-m/2,-m/2,0),(m/2,-m/2,0),(m/2,m/2,0),(-m/2,m/2,0)],decal(n,mold)))
D('remendo_a',1.5,7.2,2.,3,.0012); D('remendo_b',5.2,12.5,2.,-2,.0012); D('remendo_a',2.0,24,2.,91,.0012); D('trinca_piche',2.4 if 'perto' not in OUT else 1.55,4.6 if 'perto' not in OUT else 3.62,4.,8,.0016); D('trinca_piche',4.6,18,4.,95,.0016); D('oleo',1.75,3.4,1.2,0,.002,'M_oleo.jpg'); D('oleo',5.3,8.0,1.2,70,.002,'M_oleo.jpg')
PA=[('reboco',3.,(.95,.80,.52)),('pastilha',1.2,(.42,.62,.66)),('granito',1.8,(.42,.36,.33)),('concreto',2.4,(.78,.76,.72)),('reboco',3.,(.62,.30,.24)),('pastilha',1.2,(.85,.83,.76))]; y=-4; L=[5.6,5,5,6,8,30]
vit=cor('vitrine',(1.,.62,.30),.45 if MOLH else .0,.05); le=[cor('l1',(1.,.12,.10),1.6 if MOLH else 0),cor('l2',(.10,.55,1.),1.6 if MOLH else 0),cor('l3',(1.,.55,.08),1.6 if MOLH else 0)]; esq=cor('esq',(.03,.03,.032),0,.4); al=cor('vidro',(.02,.025,.03),0,.05)
for i,((n,m,c),l) in enumerate(zip(PA,L)):
    H=6.; quad([(-3.2,y+l,z),(-3.2,y,z),(-3.2,y,z+H),(-3.2,y+l,z+H)][::1] if 0 else [(-3.2,y,z),(-3.2,y+l,z),(-3.2,y+l,z+H),(-3.2,y,z+H)],parede(n,m,c,l),((0,0),(l,0),(l,H),(0,H)))
    if i>0: caixa(-3.22,-3.17,y+l*.52,y+l*.88,z+.5,z+2.6,vit if MOLH else al); caixa(-3.2,-3.08,y+l*.50,y+l*.90,z+2.75,z+3.25,le[i%3])
    y+=l
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; nt=W.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground'); ou=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld'); nt.links.new(bg.outputs[0],ou.inputs[0]); bg.inputs[0].default_value=(.045,.06,.11,1) if MOLH else (.56,.68,.88,1); bg.inputs[1].default_value=.55 if MOLH else .62
if not MOLH: s=bpy.data.lights.new('sol','SUN'); s.energy=11.; s.angle=.009; s.color=(1,.90,.76); o=bpy.data.objects.new('sol',s); o.rotation_euler=(math.radians(52),0,math.radians(58)); sc.collection.objects.link(o)
else:
    for yy in(6,20,34): p=bpy.data.lights.new('po','AREA'); p.energy=520; p.size=.5; p.color=(1,.80,.55); o=bpy.data.objects.new('po',p); o.location=(-.6,yy,7); sc.collection.objects.link(o)
cam=bpy.data.cameras.new('c'); cam.lens=26; o=bpy.data.objects.new('c',cam); sc.collection.objects.link(o); sc.camera=o; o.location=(1.35,-2.2,1.65); o.rotation_euler=(math.radians(80),0,math.radians(1.5))
if 'alto' in OUT: cam.type='ORTHO'; cam.ortho_scale=30.; o.location=(1.9,15,20); o.rotation_euler=(0,0,math.radians(90))
if 'perto' in OUT: o.location=(1.0,2.5,.75); cam.lens=35; o.rotation_euler=(math.radians(38),0,math.radians(20)); cam.clip_start=.02
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=int(os.environ.get('AM','96')); sc.cycles.use_denoising=True; sc.cycles.max_bounces=5; sc.cycles.sample_clamp_indirect=4; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=1.3 if MOLH else -1.0; R=sc.render; R.resolution_x,R.resolution_y=[int(v) for v in os.environ.get('RES','1600x900').split('x')]; R.image_settings.file_format='JPEG'; R.image_settings.quality=92; R.filepath=OUT; bpy.ops.render.render(write_still=True)
