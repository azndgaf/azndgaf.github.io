# estudo de frente para as fotos. A frente que vai para o jogo é da Cidade e dos Interiores; aqui valem cor, barra, vão e lugar da peça
_,cena,saida,LG,AT,AM=A[:6];noite='noite' in A;LG,AT,AM=int(LG),int(AT),int(AM);rnd=random.Random(9)
for os_ in G.values():
    for o in os_: o.hide_render=True
def suja(n,h,h2_,esc=2.2,r=.8,azu=None,rel=.25,pe_=.75):
    if n in MT: return MT[n]
    q=liso(n,h,r);t=q.node_tree;b=t.nodes['Principled BSDF'];N=t.nodes.new;L=t.links.new;co=N('ShaderNodeTexCoord');g=N('ShaderNodeNewGeometry')
    z=N('ShaderNodeTexNoise');z.inputs['Scale'].default_value=esc;z.inputs['Detail'].default_value=9;L(g.outputs['Position'],z.inputs['Vector']);mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,.35);L(g.outputs['Position'],mp.inputs[0]);z2=N('ShaderNodeTexNoise');z2.inputs['Detail'].default_value=5;L(mp.outputs[0],z2.inputs['Vector'])
    sx=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sx.inputs[0]);pe=N('ShaderNodeMapRange');[setattr(pe.inputs[i],'default_value',v) for i,v in((1,0),(2,.8),(3,pe_),(4,0))];L(sx.outputs[2],pe.inputs[0])
    m1=N('ShaderNodeMapRange');[setattr(m1.inputs[i],'default_value',v) for i,v in((1,.48),(2,.72),(3,0),(4,.36))];L(z.outputs[0],m1.inputs[0]);m2=N('ShaderNodeMapRange');[setattr(m2.inputs[i],'default_value',v) for i,v in((1,.54),(2,.75),(3,0),(4,.45))];L(z2.outputs[0],m2.inputs[0])
    s=N('ShaderNodeMath');s.operation='MAXIMUM';L(m1.outputs[0],s.inputs[0]);L(m2.outputs[0],s.inputs[1]);s2=N('ShaderNodeMath');s2.operation='MULTIPLY_ADD';L(pe.outputs[0],s2.inputs[0]);L(z.outputs[0],s2.inputs[1]);L(s.outputs[0],s2.inputs[2])
    mi=N('ShaderNodeMix');mi.data_type='RGBA';mi.inputs[6].default_value=(*lin(h),1);mi.inputs[7].default_value=(*lin(h2_),1);L(s2.outputs[0],mi.inputs[0]);cor=mi.outputs[2];alt=z.outputs[0]
    z3=N('ShaderNodeTexNoise');z3.inputs['Scale'].default_value=130;z3.inputs['Detail'].default_value=3;L(g.outputs['Position'],z3.inputs['Vector']);alt=z3.outputs[0]
    if azu:
        w_,h_,cj=azu;br=N('ShaderNodeTexBrick');br.offset=.5 if w_>.3 else 0;br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=w_;br.inputs['Row Height'].default_value=h_;br.inputs['Mortar Size'].default_value=.006 if w_>.3 else .0025;br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.86,.87,.88,1);br.inputs['Mortar'].default_value=(*lin(cj),1);cx=N('ShaderNodeCombineXYZ');L(sx.outputs[0],cx.inputs[0]);yz=N('ShaderNodeMath');L(sx.outputs[1],yz.inputs[0]);L(sx.outputs[2],yz.inputs[1]);L(yz.outputs[0],cx.inputs[1]);L(cx.outputs[0],br.inputs['Vector']);mu=N('ShaderNodeMix');mu.data_type='RGBA';mu.blend_type='MULTIPLY';mu.inputs[0].default_value=1;L(cor,mu.inputs[6]);L(br.outputs[0],mu.inputs[7]);cor=mu.outputs[2];ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';L(br.outputs[1],ad.inputs[0]);ad.inputs[1].default_value=-3;L(z3.outputs[0],ad.inputs[2]);alt=ad.outputs[0]
    L(cor,b.inputs['Base Color']);bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=rel;bu.inputs['Distance'].default_value=.004;L(alt,bu.inputs['Height']);L(bu.outputs[0],b.inputs['Normal']);return q
X0=0
def B(x,y,z,w,d,h,m,bev=.004): return bx('_',X0+x,y,z,w,d,h,m,bev)
def por(p,x,z,y=0,giro=0):
    for o in G[p]:
        k=o.copy();C.objects.link(k);k.hide_render=False;k.matrix_world=Matrix.Translation((X0+x,y,z))@Matrix.Rotation(giro,4,'Z')@o.matrix_world
vid=liso('vidro','#0c1416',.03);vid.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.10
def frente(pa,ba,hb,vaos,w=7.2,h=4.0,dentro='#8d8778',quente=.6,prat=True):
    xs=sorted({-w/2,w/2,*[q for v in vaos for q in v[:2]]});zs=sorted({0,hb,h,*[q for v in vaos for q in v[2:4]]})
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(zs,zs[1:]):
            if any(v[0]<(a+b)/2<v[1] and v[2]<(c+d)/2<v[3] for v in vaos): continue
            B((a+b)/2,.1 if d>hb else .092,(c+d)/2,b-a,.2,d-c,pa if d>hb else ba,0)
    B(0,.12,h+.05,w+.12,.42,.10,suja('pingadeira','#8d8a83','#4c4a46'));q=liso('dentro'+dentro,dentro,.8);li=liso('teto_luz%g'%quente,'#FFE3BE' if quente>.5 else '#EAF2FF',.4,0,5)
    B(0,3.2,1.6,w-.3,.05,3.2,q,0);B(0,1.7,3.2,w-.3,3,.05,q,0);[B(s*(w/2-.17),1.7,1.6,.05,3,3.2,q,0) for s in(-1,1)];B(0,1.6,.01,w-.3,3.2,.02,suja('piso_dentro','#a39c8d','#6e685d',r=.4,pe_=.1,azu=(.4,.4,'#55504a')),0)
    for x in(-w*.25,w*.25): B(x,1.6,3.16,1.2,.12,.03,li,0)
    if prat:
        for z in(.5,.95,1.4,1.85,2.3):
            B(0,3.0,z,w-.8,.3,.025,liso('prateleira','#cfc8b8',.5),0);x=-w/2+.5
            while x<w/2-.55:
                a=rnd.uniform(.08,.26);B(x+a/2,2.98,z+.02+(e:=rnd.uniform(.12,.34))/2,a*.92,.2,e,liso('pr%d'%(k:=rnd.randrange(9)),['#a8402f','#d8a23a','#3f6b7a','#e8e0cc','#5d7a4a','#7a4a5d','#c96f3b','#2f3b52','#b9b2a2'][k],.5),0);x+=a+rnd.choice((0,0,.02,.12))
    for v in vaos:
        a,b,c,d,k,*r=v;m=(a+b)/2;f=liso('esquadria','#3a3d40',.45,.6)
        if k in('porta','meia','fechada'):
            ac=suja('aco'+r[0],r[0],'#4a3c30',3,.5);B(m,.02,d+.0,b-a+.16,.34,.30,ac);[B(q,.03,(c+d)/2,.07,.12,d-c,f) for q in(a-.0,b+.0)];ate={'porta':d-.22,'meia':d-(d-c)*.42,'fechada':c+.02}[k];n=int((d-ate)/.075)
            for i in range(n): B(m,.05,d-.04-i*.075,b-a-.05,.03+.018*(i%2),.074,ac,.006)
        if k in('vidro','portavidro'):
            B(m,.10,(c+d)/2,b-a,.008,d-c,vid,0);[B(q,.10,(c+d)/2,.05,.08,d-c,f) for q in(a+.025,b-.025)];[B(m,.10,q,b-a,.08,.05,f) for q in(c+.025,d-.025)]
            if k=='portavidro': B(b-.13,.04,1.05,.025,.05,.6,AL())
        if k=='grade':
            for i in range(int((b-a)/.11)+1): B(a+i*.11,.06,(c+d)/2,.016,.016,d-c,PR(),0)
            for q in(c+.12,1.1,d-.05): B(m,.06,q,b-a,.03,.035,PR(),0)
    # o que toda frente daqui tem: medidor, cano, fio
    s=-1 if not any(v[0]<-w/2+.75 for v in vaos) else 1;B(s*(w/2-.3),-.03,1.45,.30,.10,.42,suja('medidor','#a9aaa3','#6b5b48',5,.5));B(s*(w/2-.3),-.018,2.85,.035,.035,2.4,liso('eletroduto','#8c8c86',.6));B(s*(w/2-.08),-.03,2,.075,.07,4,suja('calha','#c9c5ba','#7d7466',4))
def pilha(x,n,arte_=False):
    for i in range(n):
        for o in G['pneu'][:4]:
            k=o.copy();C.objects.link(k);k.hide_render=False;k.matrix_world=Matrix.Translation((X0+x+rnd.uniform(-.02,.02),-.55+rnd.uniform(-.02,.02),.004+i*.226))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Translation((0,.224,0)) if False else Matrix.Translation((X0+x+rnd.uniform(-.02,.02),-.55,i*.226))@Matrix.Rotation(-math.pi/2,4,'X')@o.matrix_world
def f_farmacia():
    frente(suja('fa','#EDF1EA','#9aa39a',r=.35,azu=(.15,.15,'#9aa5a3')),suja('fab','#0B4F6C','#12303d',r=.3,azu=(.15,.15,'#9fb4ba')),1.05,[(-1.9,1.1,0,2.65,'porta','#8fa3a6'),(1.5,3.1,1.05,2.65,'vidro')],dentro='#dfe8e6',quente=.2);por('farmacia',-.2,3.36);B(-.2,-.25,.07,3.4,.5,.14,suja('deg','#8f8b83','#5a5650'))
def f_padaria():
    frente(suja('pa','#F0DFB6','#a08a5c'),suja('pab','#8A1F14','#3d120d',r=.35,azu=(.2,.1,'#cdb99a')),1.1,[(-2.9,2.3,0,2.6,'porta','#b9b4a8')],dentro='#e2cfa4',quente=.9);por('padaria',-.1,3.36)
    B(.7,.75,.6,2.9,.6,1.2,liso('balcao','#d9d2c2',.3));B(.7,.62,1.33,2.8,.42,.42,vid,0)
    for i in range(16): B(-.55+i*.17,.66+rnd.uniform(-.05,.05),1.27,.13,.2,.08,liso('pao','#C98A3C',.6),.03)
def f_barbearia():
    frente(suja('ba','#17324A','#0c1c2a',r=.6),suja('bab','#0F2233','#070f18'),.55,[(-2.9,-1.9,0,2.5,'portavidro'),(-1.4,2.9,.55,2.75,'vidro')],dentro='#54483c',quente=.9,prat=False);por('barbearia',.75,1.68,.094);por('barbearia-placa',-2.35+0,3.15,-.62,math.pi/2) if False else por('barbearia-placa',-1.55,3.32,-.66,-math.pi/2)
    for x in(-.2,1.6): B(x,3.14,1.6,1.1,.03,1.3,liso('espelho','#cfd6da',.04,1));B(x,2.2,.75,.6,.6,.14,liso('couro','#6b231c',.4),.03);B(x,2.5,1.15,.56,.14,.75,liso('couro','#6b231c',.4),.03);B(x,2.2,.35,.12,.12,.7,AL())
def f_salao():
    frente(suja('sa','#E7CFC6','#9c8078'),suja('sab','#B98478','#6d4a42'),.8,[(-3.1,-.5,.0,2.55,'portavidro'),(.35,3.1,0,2.55,'vidro')],dentro='#e6d8d0',quente=.3,prat=False);[(B(-2.6+i*.75,2.6,.62,.55,.55,.12,liso('estofo','#7a3040',.4),.04),B(-2.6+i*.75,2.84,1.02,.55,.1,.7,liso('estofo','#7a3040',.4),.04),B(-2.6+i*.75,3.1,1.7,.55,.03,.9,liso('espelho','#cfd6da',.04,1))) for i in range(3)];B(1.75,1.9,.55,2.3,.6,1.1,liso('balcao_acai','#4A1259',.3));B(1.75,1.9,1.12,2.4,.7,.05,liso('tampo','#e9e4da',.2));B(1.75,-.012,2.0,3.5,.03,3.98,suja('sar','#4A1259','#260930',r=.5),0) if False else None
    por('salao',-1.8,3.2);por('acai',1.75,3.2)if True else 0;por('acai-vidro',1.72,1.25,.094)
def f_mercadinho():
    frente(suja('me','#E9E2CF','#948a74'),suja('meb','#1B3F8B','#0f2147'),.9,[(-3.1,-.6,0,2.5,'porta','#9aa1a8'),(.2,2.9,0,2.5,'porta','#9aa1a8')],dentro='#e4e0d2',quente=.2);por('mercadinho',0,3.3);por('mercadinho-caixa',-.2,2.2,-.68,-math.pi/2)
    for i,(c1,c2) in enumerate((('#d9722b','#e8902f'),('#4d7a35','#8bb04a'),('#b8322a','#cf4b3a'),('#d9b83a','#e8d05a'))):
        x=.55+i*.62;B(x,-.35,.45,.56,.45,.22,liso('caixote','#a5794a',.8),.01)
        for k in range(26): bpy.ops.mesh.primitive_uv_sphere_add(radius=.045,segments=12,ring_count=8,location=(X0+x+rnd.uniform(-.22,.22),-.35+rnd.uniform(-.17,.17),.57+rnd.uniform(0,.05)));bpy.context.object.data.materials.append(liso('fr'+c1,c1,.5) if k%3 else liso('fr'+c2,c2,.5))
        B(x,-.35,.17,.5,.4,.34,liso('caixote2','#7c5a36',.8),.01)
def f_tabacaria():
    frente(suja('ta','#24262B','#101114',r=.7),suja('tab','#1A1B1F','#0b0b0d'),.6,[(-2.9,-1.7,0,2.55,'portavidro'),(-1.2,2.9,.6,2.55,'vidro')],dentro='#3a3346',quente=.9);por('tabacaria',0,3.25);por('tabacaria-aviso',-2.3,1.62,.094)
def f_tatuagem():
    frente(suja('tt','#A9A39A','#5e574e',r=.92,azu=(.40,.20,'#87817a'),rel=.6),suja('ttb','#8f887e','#4b453d',r=.92,azu=(.40,.20,'#6f6962'),rel=.6),.3,[(-.9,.7,0,2.45,'grade'),(1.5,2.8,1.1,2.2,'grade')],dentro='#4b4a42',quente=.9,prat=False);por('tatuagem',-.1,2.98)
    for x in(-1.5,-2.0,-2.55): B(x,-.2,.14,.34,.3,.28,liso('lata%g'%x,{-1.5:'#b8492f',-2.0:'#d9cfa8',-2.55:'#3d6b55'}[x],.5),.02);[B(x+rnd.uniform(-.14,.14),-.2+rnd.uniform(-.1,.1),.45,.03,.012,rnd.uniform(.3,.6),liso('folha','#3f6b34',.6),0) for _ in range(16)]
def f_bazar():
    frente(suja('bz','#F0DDB8','#a38a5f'),suja('bzb','#F26B21','#8a3a10'),.9,[(-3.0,2.9,0,2.6,'porta','#b8a68a')],dentro='#efe6cf',quente=.2);por('bazar',0,3.3);R_=['#d8322a','#1b5fae','#f2b632','#2f8a4a','#e86fa0','#f4f1e6']
    for i in range(13): # bacias e baldes pendurados
        x=-2.7+i*.45;r=rnd.uniform(.13,.21);z=2.28-r-rnd.uniform(0,.12);cor=liso('bc%d'%(i%6),R_[i%6],.35);bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r*.72,depth=.13,location=(X0+x,-.12,z),rotation=(math.pi/2*-1,0,0),vertices=40,end_fill_type='NOTHING');o=bpy.context.object;q_=o.modifiers.new('s','SOLIDIFY');q_.thickness=.006;bpy.ops.mesh.primitive_cylinder_add(radius=r*.72,depth=.006,location=(X0+x,-.055,z),rotation=(math.pi/2,0,0),vertices=40);bpy.context.object.data.materials.append(cor);o.data.materials.append(cor);cano('_',(X0+x,-.12,z+r*.8),(X0+x,.0,2.42),.003,PR())
    for i in range(6): B(-2.5+i*.36,-.42,.25,.32,.32,.5,liso('bc%d'%((i*5+2)%6),R_[(i*5+2)%6],.4),.03)
def f_bar():
    frente(suja('br','#2F5D4A','#16301f',r=.75),suja('brb','#5A120E','#2a0806',r=.4),1.15,[(.5,2.9,0,2.45,'porta','#7f8a80')],h=4.1,dentro='#7d8b6a',quente=.9);por('bar',-.55,3.29,-.001);por('bar-porta',-.25,1.9-.05,-.001) if False else None
    por('bar-porta',-2.9,1.88,-.001) if False else por('bar-porta',-.12,1.86,-.001);B(1.7,1.6,.78,1.5,1.0,.12,liso('pano','#1c6b45',.9),.02);[B(1.7+a,1.6+b,.36,.1,.1,.72,liso('pe','#4a2a18',.5)) for a in(-.6,.6) for b in(-.35,.35)]
    for x,z in((-2.7,.16),(-2.7,.48),(-2.2,.16)): B(x,-.3,z,.46,.34,.30,liso('eng','#C89B1E',.5),.015)
    for x in(-1.4,): B(x,-.6,.42,.8,.8,.03,liso('mesa','#c6402e',.4),.01);B(x,-.6,.2,.06,.06,.42,PR());B(x+.75,-.6,.42,.38,.38,.03,liso('mesa','#c6402e',.4),.01);B(x+.92,-.6,.66,.03,.38,.45,liso('mesa','#c6402e',.4),.01);[B(x+.75+a,-.6+b,.2,.025,.025,.42,PR()) for a in(-.16,.16) for b in(-.16,.16)]
def f_borracharia():
    frente(suja('bo','#A39C90','#5a534a',r=.92,azu=(.40,.20,'#847d74'),rel=.6),suja('bob','#1E4B7A','#0c2036'),1.2,[(-1.2,2.9,0,2.75,'porta','#6f767a')],h=4.1,dentro='#5d5850',quente=.2,prat=False);por('borracharia',.5,3.42);pilha(-1.75,4);pilha(-2.65,2)
    k0=len(C.objects);por('pneu',-1.75,1.44+.0,-.42)
    for i in range(3): por('pneu',-.4+i*1.0,2.0-(i%2)*.1,3.12)
    B(1.9,2.6,.6,.9,.5,1.2,liso('compressor','#b5372b',.45),.05)
def f_estacao():
    c=suja('es','#8D9091','#54575a',r=.85);[B(s*3.3,0,2.0,.5,.7,4.0,c,.02) for s in(-1,1)];B(0,.1,4.45,7.8,1.1,1.5,c,.02);por('estacao',0,4.42,-.46);B(0,3,3.9,7.8,6,.12,c,0);B(0,3,-.02,7.8,6.2,.06,suja('pisoe','#a5a7a6','#6d6f70',r=.5,pe_=.05,azu=(.45,.45,'#6b6d6e')),0);B(0,6,2,7.8,.1,4,suja('esf','#6f7678','#3d4143',azu=(.6,.3,'#4c5052')),0);[B(x,2.6,3.8,1.2,.12,.03,liso('lz','#F2F6FF',.4,0,7),0) for x in(-2,0,2)];por('estacao-saida',0,2.55,2.2)
    for i in range(5): B(-2.4+i*1.2,3.4,.5,.24,1.2,1.0,liso('catraca','#5b6266',.35,.7),.03);[cano('_',(X0-2.28+i*1.2,3.4,.85),(X0-1.75+i*1.2,3.4,.85-.0),.018,AL()) if i<4 else None]
F={k[2:]:v for k,v in list(globals().items()) if k.startswith('f_')}
NO=['farmacia','padaria','barbearia','salao','mercadinho','tabacaria','tatuagem','bazar','bar','borracharia']
cs=cena.split(':');ids=cs[0].split('+');vista=cs[1] if len(cs)>1 else 'tres'
for i,id in enumerate(ids): X0=i*7.35;F[id]()
W_=(len(ids)-1)*7.35;X0=W_/2
ch=B(0,-1.1,-.06,W_+60,2.4,.12,suja('calcada','#8f8b84','#55524d',1.5,.9,pe_=.1,azu=(.5,.5,'#5b5853')),0);B(0,-2.36,-.10,W_+60,.14,.16,suja('guia','#b5b1a8','#6f6b64'));B(0,-9,-.2,W_+60,13.2,.1,suja('asfalto','#3f4042','#2a2a2c',2,.92,pe_=.1),0)
w_=bpy.data.worlds.new('w');S.world=w_;w_.use_nodes=True;bg=w_.node_tree.nodes['Background']
def luz(tp,l,a,e,s,c):
    q=bpy.data.lights.new('l',tp);q.energy=e;q.color=c
    if tp=='AREA': q.size=s
    else: q.angle=s
    o=bpy.data.objects.new('l',q);o.location=l;o.rotation_euler=(Vector(a)-Vector(l)).to_track_quat('-Z','Y').to_euler();C.objects.link(o)
if noite:
    bg.inputs[0].default_value=(.10,.14,.26,1);bg.inputs[1].default_value=.22
    for x in range(-1,int(W_//14)+2): luz('AREA',(x*14+3,-3.4,6.5),(x*14+3,-1.5,0),260,.5,(1,.62,.30))
else:
    bg.inputs[0].default_value=(.52,.66,.90,1);bg.inputs[1].default_value=.75;luz('SUN',(-6,-7,8),(0,0,0),3.4,.012,(1,.90,.76))
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);C.objects.link(o);S.camera=o
V={'tres':((W_/2-1.0,-9.2,1.62),(W_/2,0,2.12),40),'est':((-3.2,-12.5,1.7),(.2,0,3.0),36),'rua':((W_/2-9,-21,1.7),(W_/2+.3,0,2.9),26)}
if vista[0]=='p': # perto: p,x,z,distancia,lente
    _,x,z,d,l=vista.split(',');V['p']=((float(x)-.25*float(d),-float(d),float(z)-.10*float(d)),(float(x),0,float(z)),float(l));vista='p'
P_,L_,f=V[vista];o.location=P_;o.rotation_euler=(Vector(L_)-Vector(P_)).to_track_quat('-Z','Y').to_euler();c.lens=f
S.render.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.render.resolution_x=LG;S.render.resolution_y=AT;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=1.1 if noite else .1
S.render.filepath=saida;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=90;bpy.ops.render.render(write_still=True)
