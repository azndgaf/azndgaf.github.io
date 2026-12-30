# foto de prova: a gôndola cheia, só com os arquivos entregues. Grava também a posição de cada unidade
import bpy,sys,json,math,os,random
import numpy as np
from mathutils import Vector,Quaternion
A=sys.argv[sys.argv.index('--')+1:];cena,saida,larg,am=A[0],A[1],int(A[2]),int(A[3]);AQ='/home/claude/repo/campo/marca/enxoval/farmacia/'
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection
bpy.ops.import_scene.gltf(filepath=AQ+'solto_farmacia.gltf');OB={o.name:o for o in bpy.context.scene.objects if o.type=='MESH'}
for o in OB.values(): o.hide_render=True;o.parent=None
E=json.load(open(AQ+'enxoval.json'));M={m['id']:m for m in E['malhas']}
def mat(n,c,r=.5,me=0,em=0,ru=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=me
    if em: b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    if ru:
        t=m.node_tree;z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=ru;z.inputs['Detail'].default_value=8;g=t.nodes.new('ShaderNodeMapRange');g.inputs[1].default_value=.35;g.inputs[2].default_value=.7;g.inputs[3].default_value=max(.05,r-.12);g.inputs[4].default_value=min(1,r+.18);t.links.new(z.outputs[0],g.inputs[0]);t.links.new(g.outputs[0],b.inputs['Roughness'])
    return m
def bx(n,c,t,m,r=.0015):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c);o=bpy.context.object;o.name=n;o.scale=t;bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m)
    if r: b=o.modifiers.new('b','BEVEL');b.width=r;b.segments=2
    return o
br=mat('chapa',(.78,.80,.79),.42,0,0,9);tr=mat('trilho',(.60,.66,.67),.32);es=mat('fundo',(.70,.74,.74),.55,0,0,6);vi=mat('luz',(1,.97,.90),.5,0,7)
soltos=[];rnd=random.Random(12)
# no Blender: x para a direita, z para cima, frente para -y. No arquivo: Y para cima, frente +Z
def solta(id,x,y,z,gz=0,tomba=None,guarda=True):
    o=OB['fa_'+id];q=o.copy();q.hide_render=False;C.objects.link(q);q.rotation_mode='QUATERNION';b=Quaternion((1,0,0),math.pi/2) if o.rotation_mode!='x' else Quaternion();base=OB['fa_'+id].rotation_quaternion.copy() if OB['fa_'+id].rotation_mode=='QUATERNION' else Quaternion()
    r=Quaternion((0,0,1),math.radians(gz))
    if tomba: r=r@Quaternion(tomba[0],math.radians(tomba[1]))
    q.rotation_quaternion=r@base;q.location=(x,y,z);q.scale=(1,1,1)
    if guarda: soltos.append(dict(malha='fa_'+id,pos=[round(x,4),round(z,4),round(-y,4)],giro_y_graus=round(gz,2),deitada=bool(tomba)))
    return q
med=lambda id:M[id]['medida_m']
LG,PF=1.0,.40
def gondola(x0,test,fil):
    """fil: prateleiras de baixo para cima: (z, [(id, frentes, empilha)])"""
    H=2.02;bx('costas',(x0,PF/2+.01,H/2),(LG,.018,H),es);bx('base',(x0,0,.055),(LG,PF,.11),br)
    for s in(-1,1): bx('montante',(x0+s*(LG/2-.012),PF/2-.01,H/2),(.024,.04,H),br)
    solta('casa-testeira-'+test,x0,-PF/2+.02,H-.075);bx('caixa_testeira',(x0,.01,H-.075),(LG,PF-.06,.15),br);bx('tubo',(x0,-PF/2+.05,H-.158),(LG-.1,.03,.010),vi,0)
    for z,it in fil:
        bx('prateleira',(x0,0,z-.011),(LG-.05,PF-.02,.022),br);bx('trilho',(x0,-PF/2+.006,z-.016),(LG-.05,.006,.042),tr)
        tot=sum(med(i)[0]*n+.007*n for i,n,_ in it);sob=(LG-.07-tot)/(len(it)+1)
        if sob<0: print('aperta',test,z,round(sob,3));
        x=x0-(LG-.07)/2+sob
        for id,n,emp in it:
            w,h,d=med(id);xi=x
            solta('casa-etiqueta-'+id,x+(w*n+.007*n)/2,-PF/2-.0008,z-.016,rnd.uniform(-.6,.6))
            for k in range(n):
                fund=max(1,int((PF-.05)//(d+.004)));tira=rnd.choice([0,0,0,0,1,1,2]) if fund>2 else 0
                for j in range(tira,fund):
                    y=-PF/2+.022+d/2+j*(d+.004)+rnd.uniform(0,.003);g=rnd.gauss(0,1.6) if M[id]['forma'] in('caixa','sache') else rnd.gauss(0,7);pilha=emp-(1 if emp>1 and rnd.random()<.22 and j==tira else 0)
                    for e in range(pilha): solta(id,xi+w/2+rnd.uniform(-.0012,.0012),y+(rnd.uniform(0,.004)),z+h/2+e*(h+.0004)+.0003,g+rnd.gauss(0,.9)*(e>0))
                xi+=w+.007
            x=xi+sob
gondola(0,'dor',[(.13,[('setenta',4,1),('mare-mansa',4,1),('nuvem',3,1)]),(.44,[('costas-quentes',2,1),('mudanca',5,1),('caiu-de-novo',5,1)]),(.72,[('tira-zica',3,3),('tira-zica-noite',2,3),('feijoada',2,3)]),(.98,[('tira-zica',3,3),('tira-zica-efervescente',5,1),('cabeca-fria',2,3),('cisco',2,1)]),(1.24,[('gato-na-sala',2,3),('friagem',3,3),('elevador',2,3)]),(1.50,[('transito-livre',2,3),('fica-ai',2,3),('karaoke',2,3),('peito-aberto',4,1)])])
gondola(1.0,'boca',[(.13,[('suor-limao',4,1),('suor-tangerina',4,1),('suor-uva',4,1)]),(.44,[('bom-dia',4,1),('neve-em-abril',4,1),('setenta',3,1)]),(.72,[('banguela',2,4),('carne-no-dente',4,1),('cachimbo',3,1)]),(.98,[('levanta',4,1),('carneirinho',4,1),('sol-de-caixinha',7,1)]),(1.24,[('raiz',4,1),('careca',4,1),('ressaca-moral',3,1)]),(1.50,[('borbulha',4,1),('so-uma-gota',5,1),('e-agora',3,1),('febrinha',4,1)])])
gondola(-1.0,'casa',[(.13,[('nuvem',4,1),('suor-uva',3,1),('mare-mansa',4,1)]),(.44,[('raiz',5,1),('costas-quentes',2,1),('neve-em-abril',4,1)]),(.72,[('nao-enfia',4,2),('gruda',5,2)]),(.98,[('sapato-novo',5,1),('cisco',5,1),('prego',5,1)]),(1.24,[('careca',5,1),('mudanca',5,1),('peito-aberto',3,1)]),(1.50,[('febrinha',5,1),('cisco',5,2),('tira-zica-sache',5,1)])])
if cena!='perto2': solta('casa-cartaz-tira-zica',-.02,-.235,.30) if 0 else None
# loja em volta
ch=mat('piso',(.62,.63,.61),.22,0,0,3);bpy.ops.mesh.primitive_plane_add(size=9,location=(0,-2,0));bpy.context.object.data.materials.append(ch);bpy.ops.mesh.primitive_plane_add(size=9,location=(0,.24,2),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mat('parede',(.72,.80,.79),.6))
if cena!='juntos': json.dump(soltos,open('/tmp/x/soltos.json','w'))
def luz(loc,alvo,en,sx,sy,cor):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=en;l.color=cor;o=bpy.data.objects.new('l',l);o.location=loc;C.objects.link(o);o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
luz((0,-1.25,2.75),(0,0,.9),62,2.6,.18,(1,.95,.87));luz((.6,-2.8,2.75),(0,0,.8),42,2.6,.18,(.93,.97,1));luz((-3,-1.6,1.4),(0,0,1),16,1.2,1.8,(1,.72,.45))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.62,.66,1);w.node_tree.nodes['Background'].inputs[1].default_value=.16
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);C.objects.link(co);S.camera=co
def camera(l,a,f,fs,prop):
    co.location=l;co.rotation_euler=(Vector(a)-Vector(l)).to_track_quat('-Z','Y').to_euler();cam.lens=f;cam.clip_start=.01;cam.dof.use_dof=True;cam.dof.focus_distance=(Vector(a)-Vector(l)).length;cam.dof.aperture_fstop=fs;S.render.resolution_x=larg;S.render.resolution_y=int(larg*prop)
if cena=='cheia': camera((.62,-2.25,1.52),(.02,0,1.02),30,8,.75)
if cena=='perto': camera((.22,-.70,1.22),(-.02,-.17,1.00),40,8,.75)
if cena=='perto2': camera((1.02,-.80,1.20),(1.02,-.17,.98),38,7,.75)
S.render.engine='CYCLES';S.cycles.samples=am;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=12;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.12;S.render.filepath=saida;bpy.ops.render.render(write_still=True);print('soltos',len(soltos))
