import sys,json; from cenario import *
def abre(arq,forma): 
    antes=set(bpy.data.objects)
    with bpy.data.libraries.load(arq) as (a,b): b.objects=list(a.objects)
    n=[o for o in b.objects if o and o.type=='MESH']
    for o in n:
        bpy.context.scene.collection.objects.link(o)
        if o.data.shape_keys:
            for k in o.data.shape_keys.key_blocks[1:]: k.value=float(k.name==forma)
    return n
def gasta(nome,cor_,a=.42,b=.62,metal=0,rug=.5):   # onde dobrou, a tinta parte e aparece o de dentro
    m=bpy.data.materials.get(nome); t=m.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; at=N.new('ShaderNodeAttribute'); at.attribute_name='dob'; z=N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=38; z.inputs['Detail'].default_value=8; s=N.new('ShaderNodeMath'); s.operation='MULTIPLY_ADD'; L.new(z.outputs[0],s.inputs[0]); s.inputs[1].default_value=.9; s.inputs[2].default_value=-.45; q=N.new('ShaderNodeMath'); L.new(at.outputs['Fac'],q.inputs[0]); L.new(s.outputs[0],q.inputs[1]); r=N.new('ShaderNodeMapRange'); L.new(q.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=b
    for ent,v in(('Base Color',(*cor_,1)),('Metallic',metal),('Roughness',rug)):
        e=p.inputs[ent]; c=ent=='Base Color'; x=N.new('ShaderNodeMix'); x.data_type='RGBA' if c else 'FLOAT'; i=(6,7,2) if c else (2,3,0); L.new(r.outputs[0],x.inputs[0]); L.new(e.links[0].from_socket,x.inputs[i[0]]) if e.links else setattr(x.inputs[i[0]],'default_value',e.default_value); x.inputs[i[1]].default_value=v; L.new(x.outputs[i[2]],e)
q=sys.argv[1]; W,H_,am=[int(x) for x in sys.argv[2:5]]; bpy.ops.wm.read_factory_settings(use_empty=True); G.clear(); MATS.clear(); rua(vizinho=False); s=cena(W,H_,am,.35); wd=s.world.node_tree.nodes['Background']; wd.inputs[0].default_value=(.035,.05,.09,1); wd.inputs[1].default_value=.4
def acende():
    for m in bpy.data.materials:
        if m.name.startswith('lanterna'): b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.02,.01,1); b.inputs['Emission Strength'].default_value=5
if q=='banca':
    n=abre('/tmp/q/banca/f.blend','afundada_45'); gasta('chapa_azul',(.33,.31,.28),.42,.60,0,.6); gasta('porta_enrolar',(.42,.42,.41),.5,.8,1,.35)
    M=Matrix.Translation((0,1.2,0)); [setattr(o,'matrix_world',M@o.matrix_world) for o in n]; c=poe_carro(-1.30-2.06-1.05,{'frente_30':1}); 
    for o in c:
        if o.parent is None: o.matrix_world=Matrix.Translation((0,1.0,0))@Matrix.Translation((-4.4,0,0))@Matrix.Rotation(-.10,4,'Z')@Matrix.Translation((4.4,0,0))@o.matrix_world
    luz((-3.3,-3.4,3.6),260,(1,.76,.48),.5,(-1,.8,1)); luz((3.5,-3,2.2),110,(.45,.65,1),1.2,(0,1,1)); luz((.3,.9,1.6),35,(.75,.9,1),.5,(-1,.6,.4)); luz((-2.6,.35,.62),70,(1,.88,.66),.12,(-1.2,.9,.8)); CA=[((-5.3,-4.0,1.55),(-1.3,.75,1.0),30),((-2.5,-1.0,1.35),(-1.1,1.1,1.0),30)]
if q=='placa':
    n=abre('/tmp/q/placa/f.blend','dobrada_30'); Z=np.pi; c=poe_carro(2.0-1.73-3.35,{'poste_25':1}); gasta('galvanizado',(.30,.13,.05),.55,.8,0,.8); 
    n2=abre('/tmp/q/lix/f.blend','amassada_c'); gasta('plastico_verde',(.26,.38,.28),.60,.95,0,.6); ch=json.load(open('/tmp/q/lix/chao.json')); M=Matrix.Translation((1.4,1.55,0))
    for o in n2: b=o.name.split('.')[0]; o.location=V(ch[b])+M.translation if b in ch else M.translation
    luz((-2.6,-3.2,3.4),240,(1,.76,.48),.5,(.6,0,.6)); luz((4.5,-2.5,2.0),120,(.45,.65,1),1.0,(1,.4,.6)); luz((2.8,3.0,2.6),70,(1,.6,.34),.5,(1.2,1.2,.6)); CA=[((-.35,-2.7,1.15),(1.2,.5,.52),30),((1.25,.05,1.12),(1.42,1.7,.66),36),((-.62,-.75,.62),(.12,0,.24),38)]
acende()
for i in(sys.argv[5] if len(sys.argv)>5 else '01'): 
    if int(i)<len(CA): P,A,l=CA[int(i)]; tira(P,A,l,f'/tmp/q/{q}{i}.png')
