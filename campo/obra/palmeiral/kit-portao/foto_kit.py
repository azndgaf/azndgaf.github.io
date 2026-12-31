# Rua de prova: os seis portões num muro de lote 5 x 10. python3 foto_kit.py modo LARG ALT AM cam,cam [abre 0..1]
import sys,os,json,math; AK=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AK); import bpy,numpy as np; from mathutils import Vector as V; import portoes as K
modo=sys.argv[1]; W,H,am=map(int,sys.argv[2:5]); quais=sys.argv[5].split(','); ab=float(sys.argv[6]) if len(sys.argv)>6 else 0.; noite=modo in('noite','chuva'); molhado=modo=='chuva'
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; S='/tmp/pf/fi/T_pf_'; AF=AK; TX={}
def mat(t,cor,esc=1.6,r=None):
    m=bpy.data.materials.new('S_'+t); m.use_nodes=True; T=m.node_tree; N,L=T.nodes,T.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); g=N.new('ShaderNodeNewGeometry'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/esc,)*3; L.new(g.outputs['Position'],mp.inputs[0])
    def im(k,cs): i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(S+t+f'_{k}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; i.projection='BOX'; i.projection_blend=.1; L.new(mp.outputs[0],i.inputs[0]); return i.outputs[0]
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(im('cor','sRGB'),x.inputs[6]); x.inputs[7].default_value=(*cor,1); L.new(x.outputs[2],b.inputs['Base Color']); q=N.new('ShaderNodeSeparateColor'); L.new(im('orm','Non-Color'),q.inputs[0]); L.new(q.outputs[1],b.inputs['Roughness']); bu=N.new('ShaderNodeBump'); bu.inputs['Distance'].default_value=.004; bu.inputs['Strength'].default_value=.5; w=N.new('ShaderNodeRGBToBW'); L.new(im('cor','Non-Color'),w.inputs[0]); L.new(w.outputs[0],bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal']); return m
def cx(a,b,m): bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]); o=bpy.context.object; o.scale=[q-p for p,q in zip(a,b)]; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); return o
COR=dict(basculante=(.86,.50,.20),duas_folhas=(.52,.47,.40),correr=(.38,.62,.48),social=(.80,.77,.70),grade_lanca=(.74,.34,.24),aluminio=(.40,.42,.50)); chao=mat('cimento_rua',(.80,.77,.71)); asf=mat('asfalto_rua',(.62,.61,.60)); lj=mat('cimento_rua',(.78,.74,.68)); x=0.; PIL=.55; LZ=[]
for nome,k in K.MED.items():
    m=mat('reboco',COR[nome]); L,Hh=k['L'],k['H']; e=.075; cx((x,-.08,-.05),(x+PIL-e,.14,3.3),m); x0=x+PIL; aberto=nome=='grade_lanca'
    if not aberto: cx((x0-e,-.08,Hh+.072),(x0+L+e,.14,3.3),m); cx((x0-.35,.14,2.95),(x0+L+.10,4.5,3.05),lj); cx((x,-.75,3.3),(x0+L+e,4.5,3.42),lj)
    cx((x0-.5,4.4,0),(x0+L+.4,4.5,3.),m); cx((x0-.42,.14,0),(x0-.36,4.4,3. if not aberto else 1.8),m)
    nome=='aluminio' and cx((x0+L+e+.40,.14,0),(x0+L+e+.46,4.5,3.),m); obs,D=K.monta(nome,**k); g=bpy.data.objects.new(nome,None); s.collection.objects.link(g); g.location=(x0,0,.012); M_={q:K.material(f'{nome}_{q}',**({z:D[z] for z in('idade','camada','metal','limo','lustro')}|dict(cor=D['cor'][0],velha=D['cor'][1]) if q=='ferro' else K.FIXO[q])) for q in('ferro','cromado','plastico')}
    for o in obs: o.parent=g; o.data.materials.append(M_[o['mat']])
    for q in D['mexe']:
        o=next(o for o in obs if o.name.split('.')[0]==q['no'])
        if q['tipo']=='corre': 
            for u in[o]+[o2 for o2 in obs if o2.name.split('.')[0] in q.get('leva',[])]: u.location.x+=ab*q['metros'][1]
        elif nome=='basculante': a=math.radians(-86*ab); o.rotation_euler[0]=-a; o.location.y+=.55*ab; o.location.z+=(Hh-.10-o.location.z)*ab
        elif 'filho_de' not in q: o.rotation_euler[2]=math.radians(q['graus'][1]*ab)
    LZ.append((x0+L/2,1.8,2.75)); x=x0+L+e
cx((x+.02,-.08,-.05),(x+.6,.14,3.3),m)
cx((-1,-2.1,-.2),(x+1.5,6,0),chao); cx((-1,-2.24,-.25),(x+1.5,-2.1,.005),lj); cx((-6,-14,-.3),(x+6,-2.24,-.14),asf)
R=__import__('random').Random(4)
T=open(AK+'/../fileira/foto.py').read(); ini=T.index("nos=lambda m"); fim=T.index("for m in list(bpy.data.materials)"); exec(T[ini:fim]); C=T[T.index("s.render.engine='CYCLES'"):].replace('/tmp/pf/fi/f_','/tmp/pf/fi/k_'); a=C.index("if noite:"); b=C.index("elif modo=='tarde'"); C=C[:a]+"""if noite:
    [luz(p,26,(1,.72,.45) if i%2 else (.94,.97,1.),.05) for i,p in enumerate(LZ)]; luz((4.5,-5.6,6.2),420,(1.,.84,.62),.12); luz((16.5,-5.6,6.2),420,(1.,.84,.62),.12)
"""+C[b:]
if molhado: [molha(m,.9,.10) for m in(chao,asf)]
exec(C)
