"""Os materiais dos carros da Unreal, em nós do Blender, para assar. Os mesmos para todo carro: plástico, couro, tecido, borracha, metal."""
import bpy,os
def simples(n,cor,rug=.5,met=0.,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*cor,1); b.inputs['Roughness'].default_value=rug; b.inputs['Metallic'].default_value=met; [b.inputs[a.replace('_',' ')].__setattr__('default_value',v) for a,v in k.items()]; return m
def imagem(n,arq,rug=.4,luz=None,forca=1.,alfa=False,cid='/tmp/cid/'):
    m=simples(n,(0,0,0),rug); t=m.node_tree; b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(cid+arq,check_existing=True)
    t.links.new(i.outputs[0],b.inputs['Base Color']); 
    if alfa: t.links.new(i.outputs[1],b.inputs['Alpha'])
    if luz: j=t.nodes.new('ShaderNodeTexImage'); j.image=bpy.data.images.load(cid+luz,check_existing=True); t.links.new(j.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=forca
    return m
def especiais():
    return dict(M_preto=simples('M_preto',(.004,.004,.004),.9),M_simbolo=imagem('M_simbolo','T_cid_simbolo_cor.png',.45,'T_cid_simbolo_cor.png',.10,True),M_mostrador=imagem('M_mostrador','T_cid_mostrador_cor.jpg',.42,'T_cid_mostrador_luz.jpg',.35),M_tela=imagem('M_tela','T_cid_tela_luz.jpg',.12,'T_cid_tela_luz.jpg',1.3),M_vidro_painel=simples('M_vidro_painel',(1,1,1),.04,Alpha=.07),M_aceso_ponteiro=simples('M_aceso_ponteiro',(.85,.06,.02),.35,Emission_Color=(.9,.06,.02,1),Emission_Strength=.6))
def todos(nomes,barro=False):
    E=especiais(); g=simples('barro',(.42,.42,.42),.5); r={}
    for n in nomes:
        if n in E: r[n]=E[n]
        elif barro: r[n]=g
        else: import nos; r[n]=nos.faz(n)
    return r
