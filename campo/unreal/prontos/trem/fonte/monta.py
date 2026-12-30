"""python3 monta.py barro|cor vistas largura saida [noite]"""
import os,sys; AQ=os.path.dirname(os.path.abspath(__file__)); RZ=AQ.split('/campo/')[0]; sys.path[:0]=[os.path.join(AQ,'..','..','carros','comum'),RZ+'/campo/unreal/prontos/carros/cidadao/fonte']
import bpy,numpy as np,math
from mathutils import Vector
import monta_base as MB, materiais as MT, nos
SAI='/tmp/trem/'
def especiais():
    im=lambda n,a,r=.4,l=None,f=1.,al=False:MT.imagem(n,a,r,l,f,al,cid=SAI); D=dict(M_arte=im('M_arte','T_trem_arte_cor.jpg',.45),M_adesivo=im('M_adesivo','T_trem_adesivo_cor.png',.42,al=True),M_letreiro=im('M_letreiro','T_trem_letreiro_luz.jpg',.25,'T_trem_letreiro_luz.jpg',3.),M_preto=MT.simples('M_preto',(.004,)*3,.9),M_aceso_luz=MT.simples('M_aceso_luz',(.8,.8,.8),.4,Emission_Color=(.86,.95,1,1),Emission_Strength=LUZ),M_aceso_porta=MT.simples('M_aceso_porta',(.5,.03,.02),.2,Emission_Color=(1,.05,.02,1),Emission_Strength=.15),M_pet=MT.simples('M_pet',(.75,.88,.95),.06,Alpha=.16))
    m=im('M_vidro_trem','T_trem_vidro_cor.png',.08,al=True); D['M_vidro_trem']=m; return D
LUZ=9.
def todos(ms,barro=False):
    nos.TREM_LIGADO[:]=[1]; E=especiais(); g=MT.simples('barro',(.45,)*3,.5); return {m:E[m] if m in E else g if barro else nos.faz(m) for m in ms}
VI=dict(fundo=((6.9,.12,1.60),(1.0,-.05,1.02),22),fundo2=((1.05,-.25,1.58),(6.5,.15,1.0),21),banco=((4.6,-.55,1.42),(4.35,1.2,.75),24),tres=((6.6,-.75,1.55),(4.1,1.15,.80),32),perto_banco=((4.28,.70,.72),(4.12,1.10,.46),35),porta=((2.55,-.95,1.52),(2.55,1.4,1.10),22),mapa=((2.55,.72,1.72),(2.60,1.28,2.03),30),janela=((4.45,.80,1.40),(4.30,1.42,1.36),32),alca=((4.55,.30,1.68),(4.40,.70,1.84),35),piso=((3.75,.15,.42),(3.35,.55,0.),30),fora=((14.5,9.5,.3),(3.2,1.0,.35),30),fora_perto=((3.9,3.1,1.0),(3.05,1.5,.85),28),truque=((9.8,4.6,-.55),(7.0,1.0,-.55),35),ponta=((14.2,4.4,.6),(9.6,.3,.55),30),dentro_ponta=((6.2,.15,1.58),(10.2,0,1.0),21),comprido=((-9.6,.1,1.55),(4,-.02,1.02),24),emerg=((3.02,.93,1.40),(3.32,1.36,1.24),35))
def cena(w,h,noite=False,am=32,vela=0.):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=am; S.cycles.use_denoising=True; S.cycles.max_bounces=7; S.cycles.transparent_max_bounces=16; S.cycles.sample_clamp_indirect=6; S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(os.environ.get('EV','0'))+(.75 if noite else -.1); W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; t=W.node_tree; b=t.nodes['Background']; tc=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB'); t.links.new(tc.outputs['Generated'],sp.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-.35; mr.inputs[2].default_value=.65; t.links.new(sp.outputs[2],mr.inputs[0]); t.links.new(mr.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0]); e=r.color_ramp.elements; L=[(.0,(.010,.012,.010)),(.33,(.020,.020,.020)),(.355,(.10,.055,.028)),(.45,(.018,.018,.030)),(1,(.004,.006,.014))] if noite else [(.0,(.10,.12,.08)),(.33,(.13,.16,.09)),(.352,(.80,.84,.88)),(.55,(.42,.60,.86)),(1,(.16,.32,.70))]
    [e.new(.5) for _ in range(3)]; [(setattr(x,'position',p),setattr(x,'color',(*c,1))) for x,(p,c) in zip(e,L)]; b.inputs[1].default_value=.8 if noite else 2.6
    if not noite: s=bpy.data.lights.new('sol','SUN'); s.energy=11; s.angle=.012; s.color=(1,.90,.78); o=bpy.data.objects.new('sol',s); S.collection.objects.link(o); o.rotation_euler=Vector((-.45,-.9,-.62)).to_track_quat('-Z','Y').to_euler()
    c=bpy.data.cameras.new('c'); c.clip_start=.02; co=bpy.data.objects.new('cam',c); S.collection.objects.link(co); S.camera=co; return S
if __name__=='__main__':
    import carro; modo,vs,w,saida=sys.argv[1:5]; noite='noite' in sys.argv; w=int(w); o=carro.faz(); print(sum(len(p['F']) for p in o.p)); MB.limpa(); MB.objetos(o,todos({p['mat'] for p in o.p},modo=='barro')); S=cena(w,int(w*.6),noite,int(os.environ.get('AM','24'))); fs=[]
    for v in vs.split(','): MB.foto(S,v,*VI[v],f'{SAI}f_{v}.png'); fs.append(f'{SAI}f_{v}.png')
    MB.junta_fotos(fs,saida,2 if len(fs)>1 else 1)
