# foto de perto, Cycles. uso: foto.py saida ele|ela jogo|alta cam op=...
import bpy,sys,pickle,math,numpy as np,os
sys.path.insert(0,'.');from mathutils import Vector
from PIL import Image
W='./';TR='../../../../../campo/letreiros/tecido/tex/'
def detalhe(t):
    f=W+f'tex/det_{t}.png'
    if not os.path.exists(f):
        a=np.asarray(Image.open(TR+t+'_det.webp').convert('RGB')).astype(float)/255;xy=a[...,:2]*2-1;z=np.sqrt(np.clip(1-(xy**2).sum(2),0,1));Image.fromarray(((np.dstack([xy,z])*.5+.5)*255).astype(np.uint8)).save(f)
        b=np.asarray(Image.open(TR+t+'_cor.webp').convert('RGB'));Image.fromarray(b[...,0]).save(W+f'tex/detcor_{t}.png')
    return f
def malha(n,x,f,uv=None,m=None,nor=None):
    f=np.asarray(f);me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(x,float).tolist(),[],f.tolist());me.polygons.foreach_set('use_smooth',[True]*len(f))
    if uv is not None:
        for nome,u in(('atlas',uv),('metros',m)):
            if u is None:continue
            l=me.uv_layers.new(name=nome);l.data.foreach_set('uv',np.asarray(u)[f.ravel()].ravel().astype('f'))
    if nor is not None:me.normals_split_custom_set_from_vertices(np.asarray(nor,float).tolist())
    o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
def img(f,cor=False):
    i=bpy.data.images.load(f,check_existing=True);i.colorspace_settings.name='sRGB' if cor else 'Non-Color';return i
def mat_peca(n,tipo,trama=None,tile=.02,kd=.35,sheen=.0,kc=.35,molha=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links;b=N['Principled BSDF']
    def tx(f,cor=False,uv='atlas',s=1):
        i=N.new('ShaderNodeTexImage');i.image=img(f,cor);u=N.new('ShaderNodeUVMap');u.uv_map=uv;q=u.outputs[0]
        if s!=1:
            v=N.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=s;L.new(q,v.inputs[0]);q=v.outputs[0]
        L.new(q,i.inputs[0]);return i.outputs[0]
    c=tx(W+f'tex/{n}_cor.jpg',True);nn=tx(W+f'tex/{n}_normal{"_alta" if tipo=="alta" and "bota" not in n else ""}.jpg');orm=tx(W+f'tex/{n}_orm.jpg');sp=N.new('ShaderNodeSeparateColor');L.new(orm,sp.inputs[0])
    if trama:
        d=tx(detalhe(trama),uv='metros',s=1/tile);mx=N.new('ShaderNodeMixRGB');mx.blend_type='LINEAR_LIGHT';mx.inputs[0].default_value=kd;L.new(nn,mx.inputs[1]);L.new(d,mx.inputs[2]);nn=mx.outputs[0]
        dc=tx(W+f'tex/detcor_{trama}.png',uv='metros',s=1/tile);mc=N.new('ShaderNodeMixRGB');mc.blend_type='OVERLAY';mc.inputs[0].default_value=kc;L.new(c,mc.inputs[1]);L.new(dc,mc.inputs[2]);c=mc.outputs[0]
    ao=N.new('ShaderNodeMixRGB');ao.blend_type='MULTIPLY';ao.inputs[0].default_value=.6;L.new(c,ao.inputs[1]);L.new(sp.outputs[0],ao.inputs[2]);c=ao.outputs[0]
    L.new(c,b.inputs['Base Color']);L.new(sp.outputs[1],b.inputs['Roughness']);L.new(sp.outputs[2],b.inputs['Metallic']);nm=N.new('ShaderNodeNormalMap');nm.uv_map='atlas';L.new(nn,nm.inputs['Color']);L.new(nm.outputs[0],b.inputs['Normal'])
    b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4;return m
def liso(n,c,r=.6,metal=0,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
TRAMA=dict(ele_calca=('jeans',.02,.30,.12,.55),ela_calca=('jeans',.02,.30,.10,.5),ele_jaqueta=('couro',.08,.22,0,.1),ela_jaqueta=('jeans',.02,.30,.12,.6),ele_camiseta=('malha',.02,.32,.25,.4),ela_regata=('malha',.02,.22,.25,.25))
def veste(q,tipo,pecas=None):
    obs=[]
    for n in pecas or [x for x in TRAMA if x.startswith(q)]:
        d=pickle.load(open(W+n+'_m.pkl','rb'))[tipo];t=TRAMA[n];o=malha(n,d['x'],d['f'],d['uv'],d['m'],d['n']);o.data.materials.append(mat_peca(n,tipo,*[t[0],t[1],t[2]],sheen=t[3],kc=t[4]));obs.append(o)
    return obs
def corpo(q):
    d=np.load(W+f'corpo_{q}.npz');v,f=d['v'],d['f'];H=v[:,2].max();m=(v[f][:,:,2].min(1)<.868*H)&(v[f][:,:,2].min(1)>.15*H)
    v=v.copy();v[:,2]=np.minimum(v[:,2],.872*H);o=malha('corpo',v,f[m]);o.data.materials.append(liso('pele',(.50,.27,.175) if q=='ela' else (.42,.235,.15),.48,Subsurface_Weight=.12,Subsurface_Radius=(.012,.004,.002)));return o
def extras(q,tipo):
    f=W+f'extras2_{q}.pkl';return pickle.load(open(f,'rb'))[tipo] if os.path.exists(f) else []
CAM=dict(corpo=((-.0,-.91,.86),(0,.09,.86),1.86),tres=((-.72,-.91,.95),(0,.09,.86),1.86),costas=((.55,1.09,.95),(0,.09,.86),1.86),lado=((-1,-.03,.9),(0,.09,.86),1.86))
def cena(q,saida,cam,px,alt=None,luz='estudio',am=48,lente=85):
    sc=bpy.context.scene;po,al,h=cam;po,al=Vector(po),Vector(al);D=lente/36*h*(px[1]/max(px) if 0 else 1);dv=(po-al).normalized();c=bpy.data.cameras.new('c');c.lens=lente;c.sensor_fit='VERTICAL';c.sensor_height=36;co=bpy.data.objects.new('c',c);co.location=al+dv*D;co.rotation_euler=(al-co.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(co);sc.camera=co
    w=sc.world=bpy.data.worlds.new('w');w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.62,.70,.80,1);bg.inputs[1].default_value=.30
    lat=dv.cross(Vector((0,0,1))).normalized()
    def L(p,e,s,cor=(1,1,1),alvo=None):
        l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=s;l.color=cor;o=bpy.data.objects.new('l',l);o.location=p;o.rotation_euler=((alvo or Vector((al.x,al.y,al.z)))-o.location).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
    ce=Vector((0,.09,1.0))
    L(ce+dv*1.6-lat*1.9+Vector((0,0,1.3)),75,.9,(1,.94,.86),ce);L(ce-dv*1.7+lat*1.5+Vector((0,0,1.0)),95,.5,(.80,.89,1),ce);L(ce+dv*1.5+lat*2.4+Vector((0,0,.2)),14,1.4,(.9,.95,1),ce)
    g=malha('fundo',[(-6,-6,FL),(6,-6,FL),(6,6,FL),(-6,6,FL)],[(0,1,2,3)]);g.data.materials.append(liso('fundo',(.16,.165,.17),.75))
    sc.render.engine='CYCLES';sc.cycles.samples=am;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.render.resolution_x,sc.render.resolution_y=px;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.55;sc.render.filepath=saida;sc.render.image_settings.file_format='JPEG' if saida.endswith('jpg') else 'PNG';sc.render.image_settings.quality=92;sc.render.use_persistent_data=True;bpy.ops.render.render(write_still=True)
def monta(q,tipo):
    bpy.ops.wm.read_factory_settings(use_empty=True);corpo(q);veste(q,tipo);
    import bota
    ex=extras(q,tipo)
    if ex:
        import acess;acess.poe(ex,q)
    else:
        M=dict(couro=liso('bc',(.06,.035,.022) if q=='ele' else (.02,.02,.02),.42),forro=liso('bf',(.2,.15,.1)),vira=liso('bv',(.10,.06,.03),.6),sola=liso('bs',(.02,.02,.02),.75),cadarco=liso('bl',(.03,.02,.015),.8),metal=liso('bm',(.5,.42,.3),.35,1))
        for V,f,m in pickle.load(open(W+f'bota_{q}.pkl','rb'))['T']:
            if m!='laco':
                for g in(1,-1):malha('bota',V*[g,1,1],f).data.materials.append(M[m])
FL=0
import sys as _s;_s.modules.setdefault('foto',_s.modules[__name__])
if __name__=='__main__':
    sai,q,tipo,cam=sys.argv[1:5];op=dict(a.split('=') for a in sys.argv[5:]);FL=-.031 if q=='ele' else -.041
    if cam in CAM:C=CAM[cam]
    else:v=[float(x) for x in cam.split(',')];C=(tuple(np.array(v[:3])+np.array(v[3:6])),tuple(v[:3]),v[6]) # alvo, direcao, altura do quadro
    px=[int(x) for x in op.get('px','900x1400').split('x')];monta(q,tipo);cena(q,sai,C,px,am=int(op.get('am',40)),lente=float(op.get('lente',85)))
