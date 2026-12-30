# A mesma rua em varias horas e climas. python3 luz24.py COND LARG AM CAM
import sys,os,json,math; AQ='/home/claude/campo-repo/campo/interiores/blender'; sys.path[:0]=[AQ,'/home/claude/previa/luz24']
import bpy,numpy as np; from mathutils import Vector; import camera as CC; from camera import CAM; from sol import sol
COND,LG,AM,Q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.open_mainfile(filepath='/home/claude/previa/luz24/cena.blend'); S=bpy.context.scene; CAM.update(json.load(open('/home/claude/previa/luz24/cena.blend.json')))
CAM['tudo']=((9.9,-14.9,.95),(-6.5,-9.6,2.35),30,16/9,8)
U='/home/claude/campo-repo/campo/unreal/'
F=next(l for l in json.load(open(U+'exporta/obra/dados/quadra1-lojas.json'))['lojas'] if l['id']=='o2:2'); ry=lambda a:np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); RL=ry(F['giro'])@ry(np.pi); LO=np.array(F['origem'])-[570.,0,20]+ry(F['giro'])@np.array([3.,0,-.36]); pos=lambda p:(lambda q:Vector((q[0],-q[2],q[1])))(LO+RL@np.array([5.85-p[0],p[2],p[1]+8.70]))
K=.052   # W/m2 do Blender por lux: a escala que a loja ja usa (watt = lumen x 0,052)
# nome: (mes,dia,hora, sol lux, cor do sol, ceu lux, cor do zenite, cor do horizonte, nuvem 0-1, molhado 0-1, chuva, neblina 1/m, poste, letreiro, EV compensa)
C={
'amanhecer':(12,29,5.62, 2600,(1,.50,.24), 700,(.15,.30,.90),(.78,.56,.70),.50,.25,0,.0009,1,1,.0),
'manha':(12,29,9.6, 82000,(1,.93,.82), 15000,(.18,.40,1.),(.72,.87,1.),.38,0,0,.0004,0,0,.0),
'meiodia':(12,29,11.2, 98000,(1,.97,.91), 17000,(.16,.38,1.),(.66,.84,1.),.42,0,0,.0003,0,0,.0),
'nublado':(12,29,15., 0,(1,1,1), 11000,(.62,.71,.82),(1,1,1),1.,0,0,.0006,0,.6,.0),
'temporal':(12,29,16.5, 0,(1,1,1), 1300,(.20,.26,.34),(.95,.97,.92),1.,1,1,.0026,1,1,.0),
'depois':(12,29,17.8, 26000,(1,.62,.30), 4600,(.17,.36,.95),(.98,.76,.55),.66,.85,0,.0007,0,1,.0),
'azul':(12,29,19.2, 0,(1,1,1), 34,(.05,.14,.66),(.20,.32,.72),.45,.35,0,.0008,1,1,.0),
'noite':(12,29,22, 0,(1,1,1), .35,(.55,.68,.95),(1.,.78,.58),.8,0,0,.0012,1,1,.0),
'garoa':(6,21,23, 0,(1,1,1), .6,(.70,.80,1.),(1.,.84,.66),1.,.75,.35,.012,1,1,.0),
'inverno':(6,21,8.9, 62000,(1,.80,.56), 9500,(.18,.38,1.),(.88,.88,.88),.30,.10,0,.0009,0,0,.0),
}
mes,dia,h,sl,sc,cl,zen,hor,nuv,mol,chu,neb,pst,let,comp=C[COND]
az,al=sol(mes,dia,h); print(COND,'sol azimute %.0f altura %.0f'%(az,al),flush=True)
# ---- seco ou molhado: as texturas vieram molhadas; seco clareia o que absorve e tira o espelho
for m in bpy.data.materials:
    T=m.node_tree; b=T and next((n for n in T.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if not b: continue
    n=m.name; chao=n.startswith(('R_','M_rua_asfalto','M_rua_calcada','M_hotel_asfalto','M_hotel_calcada')); solto=n.startswith(('M_rua_','M_hotel_')) and not n.split('.')[0].endswith(('_letreiro','_vidro','_pelo'))
    if (chao or solto) and mol<.95:
        r=b.inputs['Roughness']; x=T.nodes.new('ShaderNodeMapRange'); seco=.80 if chao else .62; x.inputs[1].default_value=0; x.inputs[2].default_value=1; x.inputs[3].default_value=seco*(1-mol)**1.0; x.inputs[4].default_value=1
        if r.is_linked: T.links.new(r.links[0].from_socket,x.inputs[0])
        else: x.inputs[0].default_value=r.default_value
        T.links.new(x.outputs[0],r)
        if chao and r.is_linked and mol<.95: pass
        s=b.inputs['Base Color']
        if s.is_linked: g=T.nodes.new('ShaderNodeVectorMath'); g.operation='SCALE'; f=1+(1.05 if chao else .22)*(1-mol); g.inputs[3].default_value=f; T.links.new(s.links[0].from_socket,g.inputs[0]); T.links.new(g.outputs[0],s)
    if chao and not chu:   # sem anel de pingo
        for k in T.nodes:
            if k.type=='TEX_IMAGE' and k.image and 'pingo' in k.image.name:
                for l in list(k.outputs[0].links):
                    v=T.nodes.new('ShaderNodeRGB'); v.outputs[0].default_value=(.5,.5,1,1); T.links.new(v.outputs[0],l.to_socket)
    if any(k in n for k in('letreiro','luminoso','_acesa','_luz','aceso')) : pass
    e=b.inputs['Emission Strength']
    if n.split('.')[0].endswith('_letreiro') or n.startswith(('M_letreiro','M_luminoso')): e.default_value*= (let*(7. if cl>300 else 1.6 if cl>5 else 1.)) if let else .0001
    if n.endswith('_acesa') and cl>300: e.default_value*=.8
for o in list(S.objects):
    n=o.name
    if n.startswith(('chuva','respingo','gota')) and not chu: bpy.data.objects.remove(o); continue
    if chu and chu<1 and n.startswith('respingo') and hash(n)%3: bpy.data.objects.remove(o); continue
    if o.type=='LIGHT':
        if n.startswith('poste') and not pst: o.data.energy=0
        if n.startswith(('letreiro','hotel_letreiro','neon','hotel')) and not let: o.data.energy*=.05 if n!='hotel_vidro' else 1
        if n.startswith('farol') and cl>3000: o.data.energy*=.0
        if n.startswith('vitrine') and h<7: o.data.energy*=.15
    if n.startswith('Sphere') and o.type=='MESH' and o.data.materials and 'led_' in o.data.materials[0].name and not pst: o.data.materials[0]=bpy.data.materials.new('apagado')
CC.camera(S,Q,pos); c=S.camera; c.data.dof.focus_distance=(pos(CAM[Q][1])-pos(CAM[Q][0])).length; c.data.dof.aperture_fstop=11
CC.ajusta(S,f'/home/claude/previa/luz24/{COND}-{Q}.png',LG,AM)
# ---- sol de verdade
dv=lambda a,e:Vector((math.cos(math.radians(a-315))*math.cos(math.radians(e)),math.cos(math.radians(a-225))*math.cos(math.radians(e)),math.sin(math.radians(e))))
if sl:
    d=bpy.data.lights.new('sol','SUN'); d.energy=sl*K; d.color=sc; d.angle=math.radians(.53 if nuv<.5 else 1.4); o=bpy.data.objects.new('sol',d); S.collection.objects.link(o); o.rotation_euler=dv(az,max(al,1.5)).to_track_quat('Z','Y').to_euler()
# ---- ceu: degrade zenite-horizonte, halo do sol, nuvem com volume. Medido depois para dar o lux certo
W=S.world; W.use_nodes=True; T=W.node_tree; T.nodes.clear(); N=T.nodes.new; L=T.links.new
def m2(op,a,b=0.,c=None):
    n=N('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((a,b)+((c,) if c is not None else ())): (L(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',v))
    return n.outputs[0]
def mix(f,a,b):
    n=N('ShaderNodeMix'); n.data_type='RGBA'; L(f,n.inputs[0]) if hasattr(f,'node') else setattr(n.inputs[0],'default_value',f)
    for i,v in((6,a),(7,b)): (L(v,n.inputs[i]) if hasattr(v,'node') else setattr(n.inputs[i],'default_value',(*v,1)))
    return n.outputs[2]
def esc(c,f):
    n=N('ShaderNodeVectorMath'); n.operation='SCALE'; (L(c,n.inputs[0]) if hasattr(c,'node') else setattr(n.inputs[0],'default_value',c)); (L(f,n.inputs[3]) if hasattr(f,'node') else setattr(n.inputs[3],'default_value',f)); return n.outputs[0]
g=N('ShaderNodeNewGeometry'); neg=N('ShaderNodeVectorMath'); neg.operation='SCALE'; neg.inputs[3].default_value=-1; L(g.outputs['Incoming'],neg.inputs[0]); D_=neg.outputs[0]
sp=N('ShaderNodeSeparateXYZ'); L(D_,sp.inputs[0]); z=m2('MAXIMUM',sp.outputs[2],0.); t=m2('POWER',z,{'azul':.34,'amanhecer':.36,'temporal':.30,'nublado':.6}.get(COND,.42))
ceu=mix(t,hor,zen); brilho=m2('ADD',1.,m2('MULTIPLY',m2('POWER',m2('SUBTRACT',1.,z),4.),1.1 if nuv<.9 else -.15)); ceu=esc(ceu,brilho)
dt=N('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(D_,dt.inputs[0]); dt.inputs[1].default_value=dv(az,al); cs=m2('MAXIMUM',dt.outputs['Value'],0.)
if sl or COND in('azul',):
    q=mix(m2('MULTIPLY',m2('MULTIPLY',m2('POWER',cs,4.),m2('POWER',m2('SUBTRACT',1.,z),7. if COND=='azul' else 1.)),.95 if al<12 else .25),(0,0,0),tuple(sc) if sl else (1,.42,.25)); a=N('ShaderNodeVectorMath'); a.operation='ADD'; L(ceu,a.inputs[0]); L(esc(q,(3.2 if COND=='azul' else 2.2) if al<20 else .8),a.inputs[1]); ceu=a.outputs[0]
if nuv:
    pr=N('ShaderNodeCombineXYZ'); zz=m2('ADD',z,.10); L(m2('DIVIDE',sp.outputs[0],zz),pr.inputs[0]); L(m2('DIVIDE',sp.outputs[1],zz),pr.inputs[1]); pr.inputs[2].default_value={'manha':3.,'meiodia':7.,'depois':11.,'azul':5.,'amanhecer':2.}.get(COND,1.)
    def ruido(e,dt_,ds=0.,off=(0,0,0)):
        r=N('ShaderNodeTexNoise'); r.inputs['Scale'].default_value=e; r.inputs['Detail'].default_value=dt_; r.inputs['Roughness'].default_value=.58; r.inputs['Distortion'].default_value=ds; k=N('ShaderNodeVectorMath'); k.operation='ADD'; L(pr.outputs[0],k.inputs[0]); k.inputs[1].default_value=off; L(k.outputs[0],r.inputs['Vector']); return r.outputs[0]
    n1=ruido(.55,9.,.35); s_=dv(az,max(al,5)); n2=ruido(.55,9.,.35,(s_.x*.22,s_.y*.22,0))
    lim=.62-.26*nuv; mr=N('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; L(n1,mr.inputs[0]); mr.inputs[1].default_value=lim; mr.inputs[2].default_value=lim+.20
    rel=m2('ADD',.5,m2('MULTIPLY',m2('SUBTRACT',n1,n2),4.5)); lado=N('ShaderNodeClamp'); L(rel,lado.inputs[0])
    if nuv<.9:
        base=tuple(.55*a_+.45*b_ for a_,b_ in zip(hor,zen)); claro=tuple(x*(3.4 if sl>3e4 else 2.4 if sl else 1.1) for x in (sc if sl else (1,.44,.40))); nv=mix(lado.outputs[0],tuple(x*(.75 if sl else .55) for x in base),claro if sl else tuple(x*1.0 for x in hor)); ceu=mix(m2('MULTIPLY',mr.outputs[0],.92),ceu,nv)
    else:
        n3=ruido(.8,8.,.6,(4,2,0)); v=m2('ADD',.60 if COND=='temporal' else .74,m2('MULTIPLY',m2('SUBTRACT',n3,.5),2.6 if COND=='temporal' else 1.7)); ceu=esc(ceu,v)
fo=mix(m2('LESS_THAN',sp.outputs[2],0.),ceu,(.06,.06,.06)); bg=N('ShaderNodeBackground'); L(fo,bg.inputs[0]); out=N('ShaderNodeOutputWorld'); L(bg.outputs[0],out.inputs[0]); bg.inputs[1].default_value=1.
# mede o lux do ceu: renderiza numa bola? nao: numa chapa branca, cena vazia
def mede():
    s2=bpy.data.scenes.new('m'); s2.world=W; s2.render.engine='CYCLES'; s2.cycles.samples=256; s2.render.resolution_x=s2.render.resolution_y=8; me=bpy.data.meshes.new('p'); me.from_pydata([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[],[(0,1,2,3)]); mt=bpy.data.materials.new('b'); mt.use_nodes=True; tt=mt.node_tree; tt.nodes.clear(); df=tt.nodes.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(1,1,1,1); oo=tt.nodes.new('ShaderNodeOutputMaterial'); tt.links.new(df.outputs[0],oo.inputs[0]); me.materials.append(mt); o=bpy.data.objects.new('p',me); s2.collection.objects.link(o); cc=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cc); co.location=(0,0,2); s2.collection.objects.link(co); s2.camera=co; s2.render.image_settings.file_format='OPEN_EXR'; s2.render.filepath='/tmp/m_'+COND+'.exr'; bpy.ops.render.render(write_still=True,scene='m'); im=bpy.data.images.load('/tmp/m_'+COND+'.exr'); a=np.array(im.pixels[:]).reshape(-1,4)[:,:3].mean(0); bpy.data.scenes.remove(s2); return float(a@[.2126,.7152,.0722])*math.pi
E0=mede(); bg.inputs[1].default_value=cl*K/E0; print('ceu',E0,flush=True)
# ---- ar
if neb: 
    S.view_layers[0].use_pass_mist=True; W.mist_settings.start=3; W.mist_settings.depth=400; W.mist_settings.falloff='LINEAR'
# ---- exposicao: EV pela luz da rua (lux que chega na sombra e no sol), como fotometro
rua=max(cl*.30+(sl*math.sin(math.radians(max(al,0)))*(.45 if al>40 else .12)),12 if pst else 5)
ev=2.0-math.log2(rua/14.)+comp
S.view_settings.exposure=ev; S.view_settings.look='AgX - Medium High Contrast'; print('lux da rua',round(rua),'exposicao',round(ev,2),flush=True)
S.cycles.max_bounces=6; S.cycles.adaptive_threshold=.012; S.cycles.debug_use_compact_bvh=True; S.cycles.denoising_prefilter='FAST'; S.cycles.sample_clamp_indirect=0 if cl>300 else 3
S.render.use_simplify=True; S.cycles.texture_limit_render='2048'; S.render.use_persistent_data=False
S.view_layers[0].use_pass_z=True; S.render.image_settings.media_type='MULTI_LAYER_IMAGE'; S.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; S.render.image_settings.color_depth='16'; S.render.filepath=f'/home/claude/previa/luz24/{COND}-{Q}.exr'; json.dump(dict(ev=ev,neb=neb,sl=sl,cl=cl,al=al,az=az,rua=rua),open(f'/home/claude/previa/luz24/{COND}-{Q}.json','w'))
bpy.ops.render.render(write_still=True); print('FEITO',COND,flush=True)
