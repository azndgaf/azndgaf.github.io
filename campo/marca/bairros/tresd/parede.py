# Grajau em 3D: um pedaco de empena arrancado, reboco grosso, bloco aparecendo, tinta de tinta.png, luz de poste. python3 parede.py SAIDA LARGURA AMOSTRAS
import bpy,sys,math,random,numpy as np
from PIL import Image,ImageFilter
SA,LG,AM=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); A='/home/claude/campo-repo/campo/unreal/exporta/materiais/'; W,H=4.4,1.9
g=np.random.default_rng(8); n=lambda a:np.asarray(Image.fromarray(g.random((int(1900/a)+2,int(4400/a)+2)).astype('f4')).resize((2200,950),Image.BICUBIC))
f=(n(700)*1.2+n(300)*.7+n(120)*.35+n(45)*.18+n(18)*.09); f/=2.52; yy,xx=np.mgrid[0:950,0:2200]; bx=np.minimum(xx,2199-xx)/2200*4.4; by=np.minimum(yy,949-yy)/950*1.9
canto=lambda cx,cy,q:np.exp(-(((xx/2200*4.4-cx)/q)**2+((yy/950*1.9-cy)/(q*.8))**2))
q=f+canto(.0,1.9,.80)*.52+canto(4.4,.0,.70)*.52+canto(2.75,2.0,.40)*.40-canto(2.2,.95,1.3)*.10; caiu=np.clip((q-.70)*22,0,1); Image.fromarray((caiu*255).astype('u1')).save('caiu.png')
borda=np.minimum(bx,by)+(f-.5)*.16; Image.fromarray((np.clip((borda-.012)*60,0,1)*255).astype('u1')).save('borda.png')
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
bpy.ops.mesh.primitive_grid_add(x_subdivisions=1100,y_subdivisions=475,size=1); o=bpy.context.object; o.scale=(W,H,1); bpy.ops.object.transform_apply(scale=True)
m=bpy.data.materials.new('p'); m.use_nodes=True; N=m.node_tree.nodes; K=m.node_tree.links.new; N.clear(); no=lambda t,**k:[(x:=N.new('ShaderNode'+t)),[setattr(x,a,b) for a,b in k.items()]][0]
uv=no('TexCoord'); 
def img(p,rep=None,cor=False):
    t=no('TexImage'); t.image=bpy.data.images.load(p); t.interpolation='Cubic'
    if not cor: t.image.colorspace_settings.name='Non-Color'
    if rep: mp=no('Mapping'); mp.inputs['Scale'].default_value=(rep*W/1.5,rep*H/1.5,1); K(uv.outputs['UV'],mp.inputs[0]); K(mp.outputs[0],t.inputs[0])
    else: t.extension='EXTEND'; K(uv.outputs['UV'],t.inputs[0])
    return t.outputs[0]
def mx(f,a,b,mod='MIX'):
    x=no('MixRGB',blend_type=mod); [K(v,x.inputs[i]) if hasattr(v,'node') else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((f,a,b))]; return x.outputs[0]
def mt(op,a,b=0,c=0):
    x=no('Math',operation=op); [K(v,x.inputs[i]) if hasattr(v,'node') else setattr(x.inputs[i],'default_value',v) for i,v in enumerate((a,b,c)[:len(x.inputs)])]; return x.outputs[0]
def rmp(v,*s):
    x=no('ValToRGB'); e=x.color_ramp.elements; e[0].position,e[0].color=s[0]; e[1].position,e[1].color=s[-1]
    for p,c in s[1:-1]: k=e.new(p); k.color=c
    K(v,x.inputs[0]); return x.outputs[0]
rc,ra,ro=img(A+'T_reboco_cor.jpg',1,True),img(A+'T_reboco_altura.jpg',1),img(A+'T_reboco_orm.jpg',1); ti=img('/home/claude/tresd/tinta.png'); ca=img('/home/claude/tresd/caiu.png'); bo=img('/home/claude/tresd/borda.png')
nz=no('TexNoise'); nz.inputs['Scale'].default_value=2.1; nz.inputs['Detail'].default_value=9; K(uv.outputs['Object'],nz.inputs[0]); es=no('Mapping'); es.inputs['Scale'].default_value=(7,.55,1); K(uv.outputs['Object'],es.inputs[0]); ne=no('TexNoise'); ne.inputs['Scale'].default_value=1.6; ne.inputs['Detail'].default_value=8; K(es.outputs[0],ne.inputs[0])
# bloco baiano: 19 x 39, junta de massa
br=no('TexBrick'); mb=no('Mapping'); K(uv.outputs['Object'],mb.inputs[0]); K(mb.outputs[0],br.inputs[0]); [setattr(br.inputs[k],'default_value',v) for k,v in {'Color1':(.36,.115,.050,1),'Color2':(.27,.080,.036,1),'Mortar':(.23,.21,.185,1),'Scale':1.0,'Mortar Size':.011,'Mortar Smooth':.35,'Brick Width':.34,'Row Height':.19}.items()]
rs=no('Mapping'); rs.inputs['Scale'].default_value=(1,26,1); K(uv.outputs['Object'],rs.inputs[0]); wv=no('TexNoise'); wv.inputs['Scale'].default_value=2; K(rs.outputs[0],wv.inputs[0])
reb=mx(.85,rc,rmp(nz.outputs[0],(.30,(.42,.40,.36,1)),(.52,(.86,.84,.78,1)),(.72,(1.0,.98,.92,1))),'MULTIPLY'); reb=mx(.5,reb,rmp(ne.outputs[0],(.40,(.36,.33,.29,1)),(.56,(1,1,1,1))),'MULTIPLY')
blo=mx(.6,br.outputs[0],rmp(nz.outputs[0],(.3,(.45,.42,.4,1)),(.7,(1,1,1,1))),'MULTIPLY'); base=mx(ca,reb,blo); tin=mt('MULTIPLY',ti,mt('SUBTRACT',1,mt('MULTIPLY',ca,.0))); cor=mx(tin,base,(.0065,.0062,.0068,1))
b=no('BsdfPrincipled'); K(cor,b.inputs['Base Color']); K(mx(tin,(.93,.93,.93,1),(.40,.40,.40,1)),b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.42
al=mt('ADD',mt('MULTIPLY',ra,.016),mt('MULTIPLY',nz.outputs[0],.007)); al=mt('MULTIPLY',al,mt('SUBTRACT',1,mt('MULTIPLY',tin,.22))); al=mt('ADD',al,mt('MULTIPLY',tin,.0022)); jun=mt('MULTIPLY',mt('SUBTRACT',1,br.outputs[1]),.012); est=mt('MULTIPLY',wv.outputs[0],.0016); baixo=mt('ADD',mt('ADD',jun,est),-.030)
hx=mt('ADD',mt('MULTIPLY',al,mt('SUBTRACT',1,ca)),mt('MULTIPLY',baixo,ca)); hx=mt('SUBTRACT',hx,mt('MULTIPLY',mt('SUBTRACT',1,bo),.10))
d=no('Displacement'); d.inputs['Midlevel'].default_value=0; d.inputs['Scale'].default_value=1; K(hx,d.inputs['Height']); ot=no('OutputMaterial'); tr=no('BsdfTransparent'); ms=no('MixShader'); K(mt('GREATER_THAN',bo,.04),ms.inputs[0]); K(tr.outputs[0],ms.inputs[1]); K(b.outputs[0],ms.inputs[2]); K(ms.outputs[0],ot.inputs[0]); K(d.outputs[0],ot.inputs[2]); m.displacement_method='BOTH'; o.data.materials.append(m)
def luz(t,p,al,e,c,s=.3):
    l=bpy.data.lights.new('l',t); l.energy=e; l.color=c; q=bpy.data.objects.new('l',l); S.collection.objects.link(q); q.location=p; from mathutils import Vector; q.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    if t=='AREA': l.size=s
    if t=='SPOT': l.shadow_soft_size=s; l.spot_size=math.radians(74); l.spot_blend=.9
    return q
luz('SPOT',(1.75,2.25,1.25),(-.35,-.20,0),250,(1.0,.60,.25),.05); luz('AREA',(-3.4,1.2,3.2),(0,0,0),42,(.42,.58,1.0),2.2)
c=bpy.data.cameras.new('c'); k=bpy.data.objects.new('c',c); S.collection.objects.link(k); S.camera=k; c.lens=67; k.location=(-.42,-.62,9.35); from mathutils import Vector; k.rotation_euler=(math.atan(.62/9.35),-math.atan(.42/9.35),0)
S.render.engine='CYCLES'; y=S.cycles; y.samples=AM; y.use_denoising=True; y.max_bounces=3; S.render.film_transparent=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.95; S.render.resolution_x=LG; S.render.resolution_y=int(LG*.46); S.render.filepath=SA; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'; bpy.ops.render.render(write_still=True)
