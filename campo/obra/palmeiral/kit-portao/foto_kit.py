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
import miudos as D_; E=.22; Yf=-.08
ACV=dict(basculante=dict(cor='#a8803f',velha='#8fa098',idade=.13,limo=.9,camada=.05),duas_folhas=dict(cor='#8d8577',velha='#8d8577',idade=0.,limo=1.,base='baiano',cru=True),correr=dict(cor='#5f8f78',velha='#b9b29c',idade=.17,limo=1.,camada=.10),social=dict(cor='#8d8577',velha='#8d8577',idade=0.,limo=1.,base='concreto',cru=True),grade_lanca=dict(cor='#a35a48',velha='#b3a88e',idade=.15,limo=.9,camada=.08),aluminio=dict(cor='#8b8c93',velha='#8b8c93',idade=.03,limo=.45,camada=0.))
def bota(p,m=None): o=D_.faz(p); o.data.materials.append(m or MX[p.mat]); return o
NU=K.material('X_num',cor='#1e1e20',velha='#1e1e20',idade=.05,metal=0.,limo=.2,lustro=.35)
MX={q:K.material('X_'+q,**D_.FIXO[q]) for q in('cromado','plastico','vidro','cimento')}; MX['ferro']=K.material('X_ferro',cor='#6f7674',velha='#6f7674',idade=.13,camada=0.,metal=1.,limo=.4,lustro=.42); ac=bpy.data.materials.new('aceso'); ac.use_nodes=True; pb=ac.node_tree.nodes['Principled BSDF']; pb.inputs['Base Color'].default_value=(.8,.78,.7,1); pb.inputs['Emission Color'].default_value=(1,.74,.45,1); pb.inputs['Emission Strength'].default_value=9 if noite else 0; MX['aceso']=ac; LU=[]; import cores as CR; QD=int(os.environ.get('QUADRA','0')); PIN=dict(branco='#b9b7ae',cinza='#8f9194',bege='#a8997c',creme='#b3a67f',ocre='#a8803f',verde='#6b8f7a',rosa='#a5685a',azul='#6f8797',reboco='#8d8577'); IDM=dict(novo=.0,cuidado=.02,usado=.07,largado=.15)
for i_,q_ in enumerate(CR.RECEITA[QD*6:QD*6+6]):
    nome=q_['desenho']; k=K.MED[nome]; mu=q_['muro']; m=mat('reboco',(.6,.58,.54)); AC={nome:dict(cor='#8d8577',velha='#8d8577',idade=0.,limo=1.,base='baiano' if mu=='baiano' else 'concreto',cru=True) if mu in('baiano','bloco') else dict(cor=PIN[mu],velha='#a39a86',idade=IDM[q_['estado']],limo=.35+.6*(q_['estado'] in('usado','largado')),camada=.02)}; L,Hh=k['L'],k['H']; e=.075; mw=D_.mat_muro('muro_'+nome,**AC[nome]); x0=x+PIL; aberto=nome=='grade_lanca'; bota(D_.muro('pilar',x,x0-e,0,3.3 if not aberto else 2.15,.03,E,bocas=((x+.2,1.6),)),mw); aberto and bota(D_.pingadeira('ping',x,x0-e,2.15,.03,E)); c_=x+.235
    nu_=str((13,28,41,56,74,95)[i_]+QD*100); mn=NU if mu in('branco','creme','bege','cinza') else MX['cromado']; bota(D_.numero(nu_,c_-(.05 if len(nu_)==1 else .12 if len(nu_)==2 else .17),.93 if i_%3==1 else 1.86,Yf,.115,((0,3,-6),(4,-2,0),(0,0,0))[i_%3]),mn)
    if i_%3==1: [bota(q) for q in D_.relogio(c_,1.38,Yf)]
    else: bota(D_.carta(c_,1.36,Yf)); bota(D_.interfone(c_+.10,1.10,Yf))
    if i_==2: bota(D_.lixeira(x+.1,-.62,.002))
    if q_['estado'] in('usado','largado') and mu not in('baiano','bloco'): bota(D_.remendo('remendo',c_+.02,.52,.34,.30,Yf,i_+QD))
    if i_%2==0: p=(x0+L/2,Hh+.52); [bota(q) for q in D_.luminaria(p[0],p[1],Yf)]; LU.append((p[0],Yf-.16,p[1]))
    if not aberto: bota(D_.muro('verga',x0-e,x0+L+e,Hh+.072,3.3,.03,E,pe=False,bocas=((x0+L*.3,3.2),(x0+L*.82,3.2))),mw); cx((x0-.35,.14,2.95),(x0+L+.10,4.5,3.05),lj); cx((x,-.75,3.3),(x0+L+e,4.5,3.42),lj)
    cx((x0-.5,4.4,0),(x0+L+.4,4.5,3.),m); cx((x0-.42,.14,0),(x0-.36,4.4,3. if not aberto else 1.8),m)
    i_==5 and cx((x0+L+e+.40,.14,0),(x0+L+e+.46,4.5,3.),m); obs,D=K.monta(nome,i_+QD*6+1,**k); g=bpy.data.objects.new(nome,None); s.collection.objects.link(g); g.location=(x0,0,.012); M_={q:K.material(f'{nome}_{q}',**({z:q_[z] for z in('idade','camada','metal','limo','lustro','cor','velha')} if q=='ferro' else K.FIXO[q])) for q in('ferro','cromado','plastico')}
    for o in obs: o.parent=g; o.data.materials.append(M_[o['mat']])
    for q in D['mexe']:
        o=next(o for o in obs if o.name.split('.')[0]==q['no'])
        if q['tipo']=='corre': 
            for u in[o]+[o2 for o2 in obs if o2.name.split('.')[0] in q.get('leva',[])]: u.location.x+=ab*q['metros'][1]
        elif nome=='basculante': a=math.radians(-86*ab); o.rotation_euler[0]=-a; o.location.y+=.55*ab; o.location.z+=(Hh-.10-o.location.z)*ab
        elif 'filho_de' not in q: o.rotation_euler[2]=math.radians(q['graus'][1]*ab)
    LZ.append((x0+L/2,1.8,2.75)); x=x0+L+e
bota(D_.muro('fim',x,x+.55,0,3.3,.03,E),mw)
cx((-1,-2.1,-.2),(x+1.5,6,0),chao); cx((-1,-2.24,-.25),(x+1.5,-2.1,.005),lj); cx((-6,-14,-.3),(x+6,-2.24,-.14),asf)
R=__import__('random').Random(4)
T=open(AK+'/../fileira/foto.py').read(); ini=T.index("nos=lambda m"); fim=T.index("for m in list(bpy.data.materials)"); exec(T[ini:fim]); C=T[T.index("s.render.engine='CYCLES'"):].replace('/tmp/pf/fi/f_',f'/tmp/pf/fi/k{QD}_'); a=C.index("if noite:"); b=C.index("elif modo=='tarde'"); C=C[:a]+"""if noite:
    [luz(p,26,(1,.72,.45) if i%2 else (.94,.97,1.),.05) for i,p in enumerate(LZ)]; [luz(p,9,(1,.70,.42),.05) for p in LU]; luz((4.5,-5.6,6.2),330,(1.,.84,.62),.12); luz((16.5,-5.6,6.2),330,(1.,.84,.62),.12)
"""+C[b:]
if molhado: [molha(m,.9,.10) for m in(chao,asf)]
exec(C)
