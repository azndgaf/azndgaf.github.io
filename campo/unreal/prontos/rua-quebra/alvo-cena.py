import bpy,math,sys
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:]; modo=A[0]; out=A[1]; spp=int(A[2]); EXP=float(A[3])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R='/home/claude/campo-repo/campo/unreal/exporta/materiais/'
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def plano(n,x0,x1,y0,y1,z,m):
    me=bpy.data.meshes.new(n); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); return o
def parede(n,x,y0,y1,z0,z1,m):
    me=bpy.data.meshes.new(n); me.from_pydata([(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)],[],[(0,1,2,3)]); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m); return o
def emi(n,c,f):
    m,nt,b=mat(n); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=f; return m
def chao(tex,esc,cx,rx,nf,poca):
    m,nt,b=mat(tex); N=nt.nodes.new; L=nt.links.new
    g=N('ShaderNodeNewGeometry'); 
    def t(f,e,cs='Non-Color',rot=0):
        mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/e,)*3; mp.inputs['Rotation'].default_value=(0,0,rot); L(g.outputs['Position'],mp.inputs[0]); i=N('ShaderNodeTexImage'); i.image=bpy.data.images.load((('/tmp/gota/pq.png') if 'pq' in f else R+f),check_existing=True); i.image.colorspace_settings.name=cs; L(mp.outputs[0],i.inputs[0]); return i.outputs[0]
    def mm(op,a,c,d=None):
        n=N('ShaderNodeMath'); n.operation=op
        for k,v in enumerate((a,c)+((d,) if d is not None else ())):
            if isinstance(v,(int,float)): n.inputs[k].default_value=v
            else: L(v,n.inputs[k])
        return n.outputs[0]
    def mr(v,a,c,d=0,e=1):
        n=N('ShaderNodeMapRange'); n.interpolation_type='SMOOTHSTEP'; L(v,n.inputs[0]); n.inputs[1].default_value=a; n.inputs[2].default_value=c; n.inputs[3].default_value=d; n.inputs[4].default_value=e; return n.outputs[0]
    cor=t(f'T_{tex}_cor.jpg',esc,'sRGB'); orm=N('ShaderNodeSeparateColor'); L(t(f'T_{tex}_orm.jpg',esc),orm.inputs[0]); h=t(f'T_{tex}_altura.jpg',esc)
    p=mm('ADD',mm('MULTIPLY',mm('ADD',t('M_poca.jpg',12),mm('SUBTRACT',t('M_poca.jpg',17.3,rot=.65),1)),.72),.5); fundo=mm('ADD',p,mm('MULTIPLY',mm('SUBTRACT',.5,h),.12)); a=mr(fundo,1-poca-(.10 if modo.startswith('grao') else 0),1-poca+(.22 if modo.startswith('grao') else .07)) if poca>0 else None
    v=N('ShaderNodeVectorMath'); v.operation='SCALE'; L(cor,v.inputs[0]); v.inputs[3].default_value=cx
    L(v.outputs[0],b.inputs['Base Color']); r=mm('MULTIPLY',orm.outputs[1],rx)
    n=N('ShaderNodeNormalMap'); n.inputs[0].default_value=nf; L(t(f'T_{tex}_normal.jpg',esc),n.inputs[1])
    if tex=='asfalto_velho':
        n2=N('ShaderNodeNormalMap'); n2.inputs[0].default_value=nf; L(t('T_brita_detalhe_normal.jpg',.6),n2.inputs[1]); ad=N('ShaderNodeVectorMath'); ad.operation='ADD'; L(n.outputs[0],ad.inputs[0]); L(n2.outputs[0],ad.inputs[1]); no=N('ShaderNodeVectorMath'); no.operation='NORMALIZE'; L(ad.outputs[0],no.inputs[0]); nn=no.outputs[0]
    else: nn=n.outputs[0]
    if a is not None:
        x=N('ShaderNodeMix'); L(a,x.inputs[0]); L(r,x.inputs[2]); x.inputs[3].default_value=.04; r=x.outputs[0]
        y=N('ShaderNodeMix'); y.data_type='VECTOR'; L(mm('MULTIPLY',a,.96),y.inputs[0]); L(nn,y.inputs[4]); 
        if modo.startswith('grao'):
            pg=N('ShaderNodeNormalMap'); pg.inputs[0].default_value=1; L(t('../../../../../../../tmp/gota/pq.png',1),pg.inputs[1]); L(pg.outputs[0],y.inputs[5])
        else: L(g.outputs['Normal'],y.inputs[5]); nn=y.outputs[1]
    L(r,b.inputs['Roughness']); L(nn,b.inputs['Normal']); return m
P={'grao':(.5,.15,2.6,.12),'grao2':(.45,.12,4.0,.12),'seco':(1,1,1,0),'hoje':(.55,.95,.5,.30),'receita':(.55,.34,1,.30),'forte':(.5,.40,1.6,.34)}[modo]
plano('rua',-4.5,4.5,-6,140,0,chao('asfalto_velho',3,*P)); 
for s in (-1,1): plano('calc',s*4.5,s*8,-6,140,.15,chao('cimento_gasto',3,P[0],P[1]*1.15,P[2],P[3]*.6))
pm,_,pb=mat('par'); pb.inputs['Base Color'].default_value=(.10,.085,.075,1); pb.inputs['Roughness'].default_value=.7
_n=_.nodes; _l=_.links
def cxp(f,e,cs):
    g=_n.new('ShaderNodeNewGeometry'); mp=_n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/e,)*3; _l.new(g.outputs['Position'],mp.inputs[0]); t=_n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(R+f); t.image.colorspace_settings.name=cs; t.projection='BOX'; _l.new(mp.outputs[0],t.inputs[0]); return t.outputs[0]
mu=_n.new('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mu.inputs[7].default_value=(.42,.36,.31,1); _l.new(cxp('T_reboco_cor.jpg',3,'sRGB'),mu.inputs[6]); _l.new(mu.outputs[2],pb.inputs['Base Color'])
bw=_n.new('ShaderNodeBump'); bw.inputs['Strength'].default_value=.8; bw.inputs['Distance'].default_value=.02; _l.new(cxp('T_reboco_altura.jpg',3,'Non-Color'),bw.inputs['Height']); _l.new(bw.outputs[0],pb.inputs['Normal'])
for s in (-1,1): parede('p',s*8,-6,140,0,16,pm)
fx,_,fb=mat('fx'); fb.inputs['Base Color'].default_value=(.55,.54,.5,1); fb.inputs['Roughness'].default_value=.45
for k in range(12): plano('f',-.06,.06,2+k*8,6+k*8,.004,fx)
def K(t): 
    return {4000:(1,.80,.61),2700:(1,.62,.32),6500:(1,.98,1),}[t]
def spot(p,alvo,e,c,ang,r,bl=.6):
    l=bpy.data.lights.new('s','SPOT'); l.energy=e; l.color=c; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=r; o=bpy.data.objects.new('s',l); o.location=p; o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
def rect(p,alvo,w,h,e,c):
    l=bpy.data.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(alvo)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
for k in range(5):
    s=1 if k%2 else -1; y=10+k*25; spot((s*4.2,y,8.5),(s*2.0,y,0),1500,K(4000) if k!=2 else K(2700),150,.12)
for (s,y,w,h,z,c,e) in [(-1,9,4,2.4,1.5,(1,.82,.6),230),(-1,24,5,2.6,1.6,(.8,.92,1),330),(1,17,3,.8,3.4,(1,.08,.06),120),(1,33,4,2.4,1.5,(1,.7,.42),260),(-1,40,3,1,3.6,(.2,.4,1),150),(1,52,5,2.5,1.6,(.9,.95,1),320)]:
    rect((s*7.95,y,z),(0,y,z-.2),w,h,e,c)
spot((3.9,30,3.2),(1,8,0),160,(.05,1,.45),120,.1); spot((-2.6,46,.68),(-2.3,20,0),900,K(6500),38,.05); spot((-1.4,46,.68),(-1.6,20,0),900,K(6500),38,.05)
for x in (1.5,2.7): 
    l=bpy.data.lights.new('r','POINT'); l.energy=14; l.color=(1,.03,.02); l.shadow_soft_size=.08; o=bpy.data.objects.new('r',l); o.location=(x,20,.8); sc.collection.objects.link(o)
W=bpy.data.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.030,.030,.029,1); W.node_tree.nodes['Background'].inputs[1].default_value=1

Gt='/tmp/gota/'
bpy.ops.import_scene.gltf(filepath='/home/claude/campo-repo/campo/unreal/prontos/destruicao/tor-quintal-destruicao.glb')
E0=bpy.data.objects.new('CAR',None); sc.collection.objects.link(E0)
for o in list(bpy.data.objects):
    if o.parent is None and o.type in('MESH','EMPTY') and o!=E0 and o.name.split('.')[0] not in ('rua','calc','p','f'): o.parent=E0
E0.location=(4.62,19.75,.12); E0.rotation_euler=(0,0,math.radians(3))
for o in bpy.data.objects:
    if o.type=='MESH' and o.data.shape_keys:
        for k in o.data.shape_keys.key_blocks: k.value=1 if k.name=='poste_65' else 0
def molha(m,lado,nome,rg,forca):
    nt=m.node_tree; b=[n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'][0]; N=nt.nodes.new; L=nt.links.new
    co=N('ShaderNodeNewGeometry'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/lado,)*3; L(co.outputs['Position'],mp.inputs[0])
    t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(Gt+f'{nome}_alt.png',check_existing=True); t.image.colorspace_settings.name='Non-Color'; t.projection='BOX'; t.projection_blend=.15; L(mp.outputs[0],t.inputs[0])
    bu=N('ShaderNodeBump'); bu.inputs['Strength'].default_value=forca; bu.inputs['Distance'].default_value=.0032; L(t.outputs[0],bu.inputs['Height']); L(bu.outputs[0],b.inputs['Normal'])
    if 'Coat Normal' in b.inputs: L(bu.outputs[0],b.inputs['Coat Normal'])
    if not b.inputs['Roughness'].is_linked: b.inputs['Roughness'].default_value=rg
for m in bpy.data.materials:
    if m.name=='pintura': molha(m,.40,'lata',.10,1); [n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0].inputs['Coat Weight'].default_value=1
    if m.name=='vidro': molha(m,.60,'vidro',.02,1)
    if m.name in('bulbo','refletor','lente'):
        b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
        if m.name=='bulbo': b.inputs['Emission Color'].default_value=(1,.86,.62,1); b.inputs['Emission Strength'].default_value=300
from mathutils import Matrix
Mx=Matrix.Translation(E0.location)@E0.rotation_euler.to_matrix().to_4x4()
for sx in(-.62,.62):
    a=Mx@Vector((sx,-2.12,.68)); d=Mx@Vector((sx*1.1,-14,0)); spot(a,Mx@Vector((sx*3.5,-9,0)),(420 if sx<0 else 120),(1,.86,.64),40,.05)
# vitrines, luminosos e postes que se veem
def cx(s_,y,z,w,h,c_,f): parede('v',s_*7.93,y-w/2,y+w/2,z-h/2,z+h/2,emi('e',c_,f))
for (s_,y,w,h,z,c_,e) in [(-1,9,4,2.4,1.5,(1,.72,.45),2.2),(-1,24,5,2.6,1.6,(.7,.86,1),2.6),(1,17,3,.8,3.4,(1,.05,.04),1.6),(1,33,4,2.4,1.5,(1,.6,.3),2.6),(-1,40,3,1,3.6,(.1,.3,1),6),(-1,16,2.2,.7,3.5,(1,.35,.05),5),(1,52,5,2.5,1.6,(.85,.92,1),3)]: cx(s_,y,z,w,h,c_,e)
r_=__import__('random').Random(4)
for s_ in(-1,1):
    for k in range(60):
        y=r_.uniform(0,110); z=r_.choice([5.6,8.6,11.6,14.4]); cx(s_,y,z,1.1,1.3,r_.choice([(1,.62,.3),(1,.75,.5),(.7,.85,1)]),r_.uniform(.15,1.3))
def bola(p,c_,f,r):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=p,segments=16,ring_count=8); bpy.context.object.data.materials.append(emi('b',c_,f))
for k in range(5):
    q=1 if k%2 else -1; bola((q*4.2,10+k*25,8.62),(1,.82,.62),40,.13)
for x_ in(-2.6,-1.4): bola((x_,46.1,.68),(1,.97,.9),160,.08)
bola((3.9,30.1,3.2),(.05,1,.45),25,.1)
for k in range(9): bola((r_.uniform(-3.5,3.5),r_.uniform(75,130),r_.choice([.7,.7,4])),r_.choice([(1,.95,.85),(1,.05,.03),(1,.6,.2)]),60,.09)

import json,numpy as np
B='/home/claude/campo-repo/campo/unreal/prontos/rua-quebra/poste/'; Q=json.load(open(B+'queda-no-carro.json')); Cb=json.load(open(B+'cabos.json'))['saidas']; TT=1.0; kq=int(TT*30)
from mathutils import Quaternion
antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=B+'poste-pecas.glb'); nv=[o for o in bpy.data.objects if o not in antes and o.type=='MESH']
PE=Matrix.Translation((4.95,18,.15))@Matrix.Rotation(-math.pi/2,4,'Z'); G2B=Matrix.Rotation(math.pi/2,4,'X')
def pose(n):
    n={'cruzeta_alta':'ponta','cruzeta_chaves':'ponta','caixa_telefone':'ponta'}.get(n,n)
    if n not in Q['pecas']: return Matrix.Identity(4)
    p,r=Q['pecas'][n][kq]; return Matrix.Translation(p)@Quaternion((r[3],r[0],r[1],r[2])).to_matrix().to_4x4()
for o in nv:
    b=o.name.split('.')[0]; base=o.matrix_world.copy()
    if b=='fiacao_inteira': viz=1
    else: viz=0; o.matrix_world=PE@G2B@pose(b)@G2B.inverted()@base
    if not b.startswith('caco'):
        d=o.copy() if not viz else o; d.matrix_world=Matrix.Translation((0,35,0))@PE@base
        if not viz: sc.collection.objects.link(d)
rn=np.random.default_rng(3)
def fio(P,r,m):
    c=bpy.data.curves.new('fio','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=2; sp=c.splines.new('POLY'); sp.points.add(len(P)-1)
    for k,p in enumerate(P): sp.points[k].co=(*p,1)
    o=bpy.data.objects.new('fio',c); sc.collection.objects.link(o); c.materials.append(m)
fp,_,b_=mat('fpreto'); b_.inputs['Base Color'].default_value=(.015,.015,.016,1); b_.inputs['Roughness'].default_value=.25
fa,_,b_=mat('falu'); b_.inputs['Base Color'].default_value=(.6,.6,.6,1); b_.inputs['Metallic'].default_value=1; b_.inputs['Roughness'].default_value=.3
rot={'media_1','media_2','baixa_4','baixa_1','baixa_3','telefone_01','telefone_02','telefone_03'}; quente=[]
def arco(a,b,f,n=60): return [tuple(a.lerp(b,t)-Vector((0,0,4*f*t*(1-t)))) for t in np.linspace(0,1,n)]
for c_ in Cb:
    pa=pose(c_['peca'])@Vector(c_['ponto']); at=(PE@G2B)@pa; m=fa if 'alum' in c_['material'] else fp; r=max(c_['raio'],.009)
    orig=(PE@G2B)@Vector(c_['ponto']); f0=c_['barriga_35m']; L=35+8*f0*f0/(3*35)
    n2=orig+Vector((0,35,0)); d=(n2-at).length; fio(arco(at,n2,math.sqrt(max(.02,(L-d)*3*d/8))*.62),r,m)
    n1=orig+Vector((0,-35,0))
    if c_['nome'] in rot:
        e=Vector((orig.x-rn.uniform(.5,3.2),18-rn.uniform(1.0,5),orig.z-rn.uniform(1.6,5.2))); P=arco(n1,e,rn.uniform(.6,1.4),50); u=e
        for k in range(12): u=u+Vector((rn.uniform(-.12,.12),.12+.02*k,-.10+.035*k)); P.append(tuple(u))
        fio(P,r,m)
        if c_['energia']: quente.append((Vector(P[-1]),at))
    else: fio(arco(at,n1,.12),r,m)
def luz(p,e,c__,r):
    l=bpy.data.lights.new('arco','POINT'); l.energy=e; l.color=c__; l.shadow_soft_size=r; o=bpy.data.objects.new('arco',l); o.location=p; sc.collection.objects.link(o); bola(p,c__,220,r)
topo=(PE@G2B)@(pose('cruzeta_alta')@Vector((.165,8.8,.42)))
def raio(a,b,f):
    P=[a.lerp(b,t)+Vector(rn.normal(0,.05,3))*(math.sin(math.pi*t)*1.6) for t in np.linspace(0,1,22)]; fio([tuple(p) for p in P],.012,emi('raio',(.62,.85,1),f))
ALVO=topo+Vector((-.55,-.75,-.25)); luz(topo,26000,(.42,.78,1),.10); raio(topo,ALVO,1500); raio(topo,ALVO+Vector((.1,.1,-.2)),900); luz(ALVO,5000,(.6,.75,1),.06)
if quente: luz(quente[0][0],2500,(.45,.7,1),.05)
# faisca com queda de verdade
V_=[];F_=[]
for n in range(520):
    o_=topo if n%3 else ALVO; v=Vector(rn.normal(0,1,3))*rn.uniform(.6,3.4)+Vector((-.6,-.4,.6)); t=rn.uniform(.02,.95); p=o_+v*t+Vector((0,0,-4.9*t*t*.85)); w=v+Vector((0,0,-9.8*t*.85)); z=p+w*.022
    if p.z<.05: continue
    k=len(V_); r=.0045*(1.25-t); V_+= [tuple(p+Vector((r,0,0))),tuple(p+Vector((-r,0,r))),tuple(p+Vector((0,r,-r))),tuple(z)]; F_+=[(k,k+1,k+3),(k+1,k+2,k+3),(k+2,k,k+3),(k,k+2,k+1)]
me=bpy.data.meshes.new('faisca'); me.from_pydata(V_,[],F_); o=bpy.data.objects.new('faisca',me); sc.collection.objects.link(o); me.materials.append(emi('faisca',(1,.30,.045),26))
# bruma
bpy.ops.mesh.primitive_cube_add(size=1,location=(0,70,8)); o=bpy.context.object; o.scale=(15.8,152,16.2); vm=bpy.data.materials.new('bruma'); vm.use_nodes=True; nt=vm.node_tree; nt.nodes.clear(); sv=nt.nodes.new('ShaderNodeVolumeScatter'); sv.inputs['Density'].default_value=.008; sv.inputs['Anisotropy'].default_value=.55; ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(sv.outputs[0],ou.inputs['Volume']); o.data.materials.append(vm)
sc.cycles.volume_max_steps=64; sc.cycles.volume_bounces=0
c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); sc.collection.objects.link(o); sc.camera=o; CV={'geral':((-1.9,10.4,1.05),(3.3,19.6,3.35),25),'capo':((.15,-1.0,1.25),(1.2,1.4,.80),62)}[A[4]]; o.location=CV[0]; o.rotation_euler=(Vector(CV[1])-Vector(CV[0])).to_track_quat('-Z','Y').to_euler(); c.lens=CV[2]
sc.render.engine='CYCLES'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.cycles.denoising_prefilter='ACCURATE'; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.cycles.max_bounces=4; sc.cycles.sample_clamp_indirect=6; sc.render.resolution_x=int(A[5]); sc.render.resolution_y=int(A[5])*9//16; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=EXP; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
from PIL import Image; import numpy as np
a=np.asarray(Image.open(out).convert('RGB')).astype(float); h=a.shape[0]
for n,x in (('ceu',a[:h//4]),('chao',a[int(h*.6):])): L=x@[.21,.72,.07]; print('MED',modo,n,'RB %.2f'%(x[...,0].mean()/x[...,2].mean()),[int(q) for q in np.percentile(L,[10,50,90,99])],flush=True)
