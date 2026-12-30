"""Leva a Obra para o Blender. python3 monta.py barro|cor  -> fotos de conferência"""
import os,sys; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[AQ,os.path.join(AQ,'..','..','comum'),AQ.split('/campo/')[0]+'/campo/interiores/blender']
import bpy,numpy as np,math,time
from mathutils import Vector,Matrix
from forma import *
CARRO=AQ.split('/campo/')[0]+'/campo/unreal/exporta/carros/cidadao-l0.glb'
def limpa(): bpy.ops.wm.read_factory_settings(use_empty=True)
def objetos(o,mats):
    """um objeto por nó; vértice repetido vira um só onde a normal combina"""
    R={}
    for no,ps in o.junta().items():
        V=np.vstack([p['V'] for p in ps]); uv=np.vstack([p['uv'] for p in ps]); k=np.cumsum([0]+[len(p['V']) for p in ps[:-1]]); F=np.vstack([p['F']+a for p,a in zip(ps,k)]); nm=sorted({p['mat'] for p in ps}); mi=np.concatenate([np.full(len(p['F']),nm.index(p['mat'])) for p in ps])
        me=bpy.data.meshes.new(no); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(F)*3); me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(len(F),dtype=np.int32)*3); me.polygons.foreach_set('material_index',mi.astype(np.int32)); me.update(calc_edges=True); u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',uv[F.ravel()].astype(np.float32).ravel()); [me.materials.append(mats[m]) for m in nm]
        me.polygons.foreach_set('use_smooth',[True]*len(F)); N=np.zeros((len(V),3)); 
        for p,a in zip(ps,k):
            g=np.cross(p['V'][p['F'][:,1]]-p['V'][p['F'][:,0]],p['V'][p['F'][:,2]]-p['V'][p['F'][:,0]]); n=np.zeros((len(p['V']),3)); [np.add.at(n,p['F'][:,i],g) for i in range(3)]; n=norm(n)
            if p['N'] is not None: q=norm(p['N']); b=(np.linalg.norm(p['N'],axis=1)>.5)&((q*n).sum(1)>.80); n[b]=q[b]
            N[a:a+len(n)]=n
        me.validate(clean_customdata=False); 
        if len(me.vertices)==len(V): me.normals_split_custom_set_from_vertices(N.astype(np.float32).tolist())
        ob=bpy.data.objects.new(no,me); bpy.context.scene.collection.objects.link(ob); R[no]=ob
    return R
def toques(): return [(0,-.70,.80,.035),(.0745,-.70,.80,.03),(-.0745,-.70,.80,.03),(.103,-.69,.89,.02),(-.385,-.70,.79,.055),(.198,-.69,.83,.03),(.62,-.70,.80,.05),(0,-.69,.85,.03),(X0+.10,-.545,.93,.03),(X0-.10,-.545,.93,.03)]
def uso():
    import volante; g=volante.Q0; r=volante.RM; pt=lambda ang,a,h=0:(*g(r*math.cos(math.radians(ang)),r*math.sin(math.radians(ang)),h),a); return [pt(147,.085),pt(33,.075),pt(182,.075),pt(118,.05),pt(214,.05)],[pt(150,.050,.010),pt(178,.022,.008),pt(35,.024,.012)]
FORA=('painel','volante','centro','quadro')
def carro(tira=FORA):
    bpy.ops.import_scene.gltf(filepath=CARRO); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='MESH' and (o.name in tira)]
    for m in bpy.data.materials:
        if 'vidro' in m.name.lower() and m.use_nodes:
            for b in [x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED']: [m.node_tree.links.remove(l) for k in ('Alpha','Transmission Weight') for l in list(b.inputs[k].links)]; b.inputs['Alpha'].default_value=.05; b.inputs['Transmission Weight'].default_value=0
def cena(w=1100,h=720,am=32,luz=1.):
    S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=am; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.render.resolution_x=w; S.render.resolution_y=h; S.view_settings.view_transform='AgX'; S.view_settings.exposure=float(os.environ.get('EV','1.0')); W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; n=W.node_tree.nodes['Background']; n.inputs[0].default_value=(.62,.74,1,1); n.inputs[1].default_value=1.1*luz
    s=bpy.data.lights.new('sol','SUN'); s.energy=4.5*luz; s.angle=.02; s.color=(1,.86,.70); o=bpy.data.objects.new('sol',s); S.collection.objects.link(o); o.rotation_euler=Vector((-.55,1.0,-.95)).to_track_quat('-Z','Y').to_euler(); c=bpy.data.cameras.new('c'); c.clip_start=.02; co=bpy.data.objects.new('cam',c); S.collection.objects.link(co); S.camera=co; return S
VISTAS=dict(olho=((X0,-.02,1.150),(.300,-.72,.930),21),meio=((-.02,-.05,1.13),(0,-.74,.86),22),geral=((-.05,.35,1.25),(.02,-.72,.86),21),relogios=((X0,-.33,1.10),(X0,-.75,.975),42),torre=((.03,-.32,.99),(0,-.70,.86),32),difusor=((.45,-.40,1.0),(.62,-.72,.87),50),volante=((.52,-.22,1.10),(.40,-.55,.94),35),luvas=((-.25,-.15,1.02),(-.38,-.74,.76),30),comando=((X0+.02,-.25,1.05),(X0+.02,-.54,.925),45),nicho=((.0,-.25,.86),(0,-.72,.70),38)) if 0 else {}
def foto(S,nome,de,para,lente,saida):
    c=S.camera; c.data.lens=lente; c.location=de; c.rotation_euler=(Vector(para)-Vector(de)).to_track_quat('-Z','Y').to_euler(); S.render.filepath=saida; bpy.ops.render.render(write_still=True)
from painel import X0
VISTAS=dict(olho=((X0,-.02,1.150),(.300,-.72,.930),21),meio=((-.02,-.05,1.13),(0,-.74,.86),22),geral=((-.05,.35,1.25),(.02,-.72,.86),21),relogios=((X0,-.33,1.10),(X0,-.75,.975),42),torre=((.03,-.32,.99),(0,-.70,.86),32),difusor=((.45,-.40,1.0),(.62,-.72,.87),50),volante=((.52,-.22,1.10),(.40,-.55,.94),35),luvas=((-.25,-.15,1.02),(-.38,-.74,.76),30),comando=((X0+.02,-.25,1.05),(X0+.02,-.54,.925),45),nicho=((.0,-.25,.86),(0,-.72,.70),38))
def junta_fotos(arqs,saida,col=2):
    import cv2; a=[cv2.imread(f) for f in arqs]; a+=[a[0]*0]*((-len(a))%col); cv2.imwrite(saida,np.vstack([np.hstack(a[i:i+col]) for i in range(0,len(a),col)]),[1,90])
if __name__=='__main__':
    modo=sys.argv[1]; vs=sys.argv[2].split(','); w=int(sys.argv[3]) if len(sys.argv)>3 else 900; import painel,volante; t=time.time(); o=painel.faz(); volante.faz(o); c={}
    for p in o.p: c[p['no']]=c.get(p['no'],0)+len(p['F'])
    print({k:v for k,v in c.items()},sum(c.values()),round(time.time()-t,1),'s'); limpa(); carro()
    import materiais; 
    import nos; nos.TOQUE[:]=toques(); nos.GASTO[:],nos.RASGO[:]=uso()
    M=materiais.todos({p['mat'] for p in o.p},barro=modo=='barro'); objetos(o,M); S=cena(w,int(w*.66),int(os.environ.get('AM','24'))); fs=[]
    for v in vs: foto(S,v,*VISTAS[v],f'/tmp/cid/f_{v}.png'); fs.append(f'/tmp/cid/f_{v}.png')
    junta_fotos(fs,f'/tmp/cid/{modo}.jpg')
