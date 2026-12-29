# Rua molhada depois do apagão, para as fotos
from estado import *; from luz import *; import random
TX=AQ+'/../../unreal/exporta/materiais/'
def tex(n,arq,esc,mol=0,tom=1,forca=1.,met=0):   # textura em metros, com poça
    a=bpy.data.materials.new(n); a.use_nodes=True; t=a.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/esc,)*3; L.new(tc.outputs['Object'],mp.inputs[0])
    def im(k,cs):
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(TX+f'{arq}_{k}.jpg',check_existing=True); i.image.colorspace_settings.name=cs; i.projection='BOX'; i.projection_blend=.2; L.new(mp.outputs[0],i.inputs[0]); return i.outputs[0]
    c=im('cor','sRGB'); h=N.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=tom; L.new(c,h.inputs['Color']); s=N.new('ShaderNodeSeparateColor'); L.new(im('orm','Non-Color'),s.inputs[0]); nm=N.new('ShaderNodeBump'); nm.inputs['Distance'].default_value=.006; nm.inputs['Strength'].default_value=forca; L.new(im('altura','Non-Color'),nm.inputs['Height'])
    if mol:
        z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=.55; z.inputs['Detail'].default_value=5; L.new(tc.outputs['Object'],z.inputs['Vector']); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=.50; r.inputs[2].default_value=.60; L.new(z.outputs[0],r.inputs[0]); m=N.new('ShaderNodeMix'); L.new(r.outputs[0],m.inputs[0]); q=N.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=.42; L.new(s.outputs[1],q.inputs[0]); L.new(q.outputs[0],m.inputs[2]); m.inputs[3].default_value=.03; L.new(m.outputs[0],p.inputs['Roughness']); i=N.new('ShaderNodeMath'); i.operation='SUBTRACT'; i.inputs[0].default_value=forca; L.new(r.outputs[0],i.inputs[1]); L.new(i.outputs[0],nm.inputs['Strength'])
    else: L.new(s.outputs[1],p.inputs['Roughness'])
    p.inputs['Metallic'].default_value=met; L.new(h.outputs[0],p.inputs['Base Color']); L.new(nm.outputs[0],p.inputs['Normal']); return a
def plano(x0,x1,y0,y1,z,m): return base.obj('chao',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],m)
def rua(guia=-1.75,fachada=3.4,vizinho=True):
    asf=tex('asfalto','T_asfalto_velho',4,1,.75); cal=tex('calcada','T_cimento_gasto',3.6,1,.55); gr=tex('granito','T_granito',1.8,0,.6); reb=tex('reboco','T_reboco',3,0,.45); ra=random.Random(4)
    plano(-60,60,-40,guia,0,asf); plano(-60,60,guia+.15,fachada,0,cal); [base.caixa((x*1.0,guia+.075,-.02),(.994,.15,.06),gr,.006) for x in range(-30,30)]
    x=-34
    while x<30:   # fachadas apagadas
        w=ra.uniform(4.5,7.5); h=ra.uniform(4.2,11); cor=[(.42,.36,.27),(.30,.33,.34),(.38,.25,.20),(.33,.35,.27)][ra.randrange(4)]; q=reb.copy(); q.node_tree.nodes['Principled BSDF']; hs=[n for n in q.node_tree.nodes if n.type=='HUE_SAT'][0]; hs.inputs['Value'].default_value=.36+.25*ra.random(); nt=q.node_tree; pb=nt.nodes['Principled BSDF']; tm=nt.nodes.new('ShaderNodeMix'); tm.data_type='RGBA'; tm.blend_type='MULTIPLY'; tm.inputs[0].default_value=.85; nt.links.new(hs.outputs[0],tm.inputs[6]); tm.inputs[7].default_value=(*[min(1,c*2.1) for c in cor],1); es=nt.nodes.new('ShaderNodeTexNoise'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(5,5,.35); tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],es.inputs[0]); es.inputs['Detail'].default_value=6; er=nt.nodes.new('ShaderNodeMapRange'); nt.links.new(es.outputs[0],er.inputs[0]); er.inputs[1].default_value=.42; er.inputs[2].default_value=.68; er.inputs[3].default_value=1; er.inputs[4].default_value=.62; vm=nt.nodes.new('ShaderNodeVectorMath'); vm.operation='SCALE'; nt.links.new(tm.outputs[2],vm.inputs[0]); nt.links.new(er.outputs[0],vm.inputs['Scale']); nt.links.new(vm.outputs[0],pb.inputs['Base Color']); base.caixa((x+w/2,fachada+3,h/2),(w-.04,6,h),q,.02)
        por=mat('porta%d'%int(x+50),(.16+.1*ra.random(),.17,.17),.42,.4,.9,(.05,.03,.02),0,0,.3); vs=[];fs=[]; x0,x1=x+.7,x+w-.7; n=int(2.7/.0125)
        for i in range(n+1): z=.05+2.7*i/n; t=(z/.075)%1; y=fachada-.02-.013*math.sin(math.pi*min(1,t/.8)); vs+=[(x0,y,z),(x1,y,z)]
        base.obj('porta',vs,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],por); base.caixa(((x0+x1)/2,fachada-.10,2.95),(x1-x0+.3,.22,.36),mat('testeira%d'%ra.randrange(3),(.08,.07,.06),.5,0,.8,gota=0),.01)
        for k in range(int((h-3.6)/2.9)):
            for j in range(2): base.caixa((x+w*(.28+.44*j),fachada-.01,4.6+2.9*k),(1.3,.06,1.35),mat('janela',(.012,.014,.018),.08,0,.2,gota=0),.004); base.caixa((x+w*(.28+.44*j),fachada-.06,3.88+2.9*k),(1.5,.16,.07),mat('peitoril',(.22,.21,.19),.7,0,.9,gota=0),.01); [base.caixa((x+w*(.28+.44*j)+a_,fachada-.05,4.6+2.9*k),(.05,.05,1.35),mat('caixilho',(.30,.30,.29),.45,.3,.7,gota=0),.006) for a_ in(-.64,0,.64)]
        x+=w
    ra=random.Random(9); x=-40
    while x<40: w=ra.uniform(7,13); h=ra.uniform(8,26); base.caixa((x,-19,h/2),(w-.1,8,h),mat('fundo',(.05,.048,.05),.8,0,.2,gota=0),.02); x+=w
    if vizinho:
        for a in('poste.glb','poste-alto.glb'):
            antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=AQ+'/../../unreal/exporta/rua/'+a)
            for o in set(bpy.data.objects)-antes: o.location=(-35,0,0)
def faiscas(c,n=90,seed=1,chao=.004,vel=5.5,cor=(1,.62,.25),forca=60,dir_=(0,0,.5)):
    R=np.random.default_rng(seed); m=mat('faisca%d'%seed,cor,.5,0,0,gota=0,luz=(cor,forca))
    for _ in range(n):
        p=np.array(c,float); v=(R.normal(0,1,3)+np.array(dir_)); v*=vel*R.uniform(.25,1)/np.linalg.norm(v); v[2]=abs(v[2])*.9; t=R.uniform(0,.55); P=[]; dt=.004
        for k in range(int(t/dt)+9):
            v[2]-=9.8*dt; p=p+v*dt
            if p[2]<chao: p[2]=chao; v[2]*=-.45; v[:2]*=.7
            if k>=int(t/dt): P.append(p.copy())
        base.tubo(P,[.0022*(.25+.75*i/len(P)) for i in range(len(P))],m,5)
