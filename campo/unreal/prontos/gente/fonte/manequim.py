"""Manequim sem rosto + fio + roupa em luz lisa. python3 manequim.py ela|ele saida.png fios.npz|- roupa.glb|- vistas(frente,lado,costas,perto,cotovelo...) largura altura amostras [LUZ=lisa|contra]"""
import bpy,numpy as np,sys,os,math,cv2
from mathutils import Vector
from scipy.spatial import cKDTree
n,saida,fios,glb,vistas,W,H,AM=sys.argv[1:9];W,H,AM=int(W),int(H),int(AM);T='/home/claude/tmp/ret/';sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;V3=lambda P:np.stack([P[...,0],-P[...,2],P[...,1]],-1)/100
b=np.load(T+f'corpo3_{n}.npz');bq=np.load(T+f'base_{n}.npz');X=b['X'].astype(float);e,i=cKDTree(bq['X']).query(X);X=np.where((e<.3)[:,None],X+(bq['Q'][i]-bq['X'][i])*sm(.3,0,e)[:,None],X)
XO=X.copy();KO=cKDTree(XO);fa=np.nonzero((X[:,2]>-7)&(X[:,1]<7)&(X[:,1]>-12.5)&(np.abs(X[:,0])<8))[0];k=cKDTree(X[fa]);A=X[fa].copy();w_=sm(-6.5,-3.5,A[:,2])*sm(6.5,4.5,A[:,1])*sm(-12.3,-10.3,A[:,1])*sm(7.4,6,np.abs(A[:,0]))
for _ in range(2):
    d,j=k.query(X[fa],k=700,workers=-1);q=np.exp(-(d/1.5)**2);A=(A[j]*q[...,None]).sum(1)/q.sum(1)[:,None]
X[fa]=X[fa]*(1-w_)[:,None]+(A+[0,0,.0])*w_[:,None]      # sem olho, nariz nem boca: é manequim
def mat(nm,cor,rug,ss=0.): M=bpy.data.materials.new(nm);M.use_nodes=True;p=M.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*cor,1);p.inputs['Roughness'].default_value=rug;return M
def malha(nm,P,F,M): m=bpy.data.meshes.new(nm);m.from_pydata(V3(P).tolist(),[],F.tolist());m.update();m.shade_smooth();m.materials.append(M);o=bpy.data.objects.new(nm,m);S.collection.objects.link(o);return o
F=b['F'];Sx=np.interp(X[:,1],[-70,-60,-50,-40,-33],[25,20.8,16.5,15.5,99]);tr_=(np.abs(X[:,0])<Sx)&(X[:,1]<(-60 if n=='ela' else -71));F=F[~tr_[F].any(1)]
if n=='ela':      # busto de ateliê, sem detalhe
    a_=np.nonzero((X[:,1]<-26)&(X[:,1]>-62)&(X[:,2]>-10)&(np.abs(X[:,0])<14.5))[0];k=cKDTree(X[a_]);d,j=k.query(X[a_],k=160,workers=-1);q=np.exp(-(d/1.1)**2);Y=(X[a_][j]*q[...,None]).sum(1)/q.sum(1)[:,None];w_=(sm(-26,-31,X[a_,1])*sm(-62,-56,X[a_,1])*sm(-10,-7.5,X[a_,2])*sm(14.5,12,np.abs(X[a_,0])))[:,None];X[a_]=X[a_]*(1-w_)+(Y-[0,0,.1])*w_
malha('manequim',X,F[X[F][:,:,1].min(1)>-95],mat('m',(.33,.27,.235) if 'barba' not in vistas else (.42,.27,.19),.7))
if fios!='-':
    f=np.load(fios)
    for g in [k[:-2] for k in f.files if k.endswith('_P')]:
        P=f[g+'_P'].astype(float);m,kk,_=P.shape
        if g[:5]in('barba','bigod','sobra','cilio'): e_,i_=KO.query(P[:,0],k=6);w1=1/(e_+.02);w1/=w1.sum(1,keepdims=True);P=P+((X[i_]-XO[i_])*w1[...,None]).sum(1)[:,None]
        c=bpy.data.hair_curves.new(g);c.add_curves([kk]*m);c.points.foreach_set('position',V3(P).astype('f4').ravel());t=np.linspace(0,1,kk)**1.5;ra=(f[g+'_r0'][:,None]*(1-t)+f[g+'_r1'][:,None]*t)/100;'radius' in c.attributes or c.attributes.new('radius','FLOAT','POINT');c.attributes['radius'].data.foreach_set('value',ra.astype('f4').ravel());cor=f[g+'_cor'] if g+'_cor' in f.files else np.array([.0125,.0066,.0042])[None]*f[g+'_tom'][:,None];a=c.attributes.new('cor','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[cor,np.ones(m)].astype('f4').ravel());M=bpy.data.materials.new(g);M.use_nodes=True;t=M.node_tree;hb=t.nodes.new('ShaderNodeBsdfHairPrincipled');hb.parametrization='COLOR';hb.inputs['Roughness'].default_value=.22 if g[:4] in('cabe','curt') else .38;hb.inputs['Radial Roughness'].default_value=.4;hb.inputs['IOR'].default_value=1.45;e=t.nodes.new('ShaderNodeAttribute');e.attribute_name='cor';e.attribute_type='GEOMETRY';t.links.new(e.outputs[0],hb.inputs['Color']);t.links.new(hb.outputs[0],t.nodes['Material Output'].inputs[0]);c.materials.append(M);S.collection.objects.link(bpy.data.objects.new(g,c))
if glb!='-':
    for g in glb.split(','): bpy.ops.import_scene.gltf(filepath=g)
def luz(p,al,en,t): l=bpy.data.lights.new('l','AREA');l.energy=en;l.size=t;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
m=bpy.data.meshes.new('f');R=9;m.from_pydata([(R*math.sin(a),R*math.cos(a),z) for z in(-6,6) for a in np.linspace(0,2*math.pi,33)],[],[(i,i+1,i+34,i+33) for i in range(32)]);m.materials.append(mat('cz',(.62,.62,.63),.95));S.collection.objects.link(bpy.data.objects.new('f',m));w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.42,.43,.45,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
VS=dict(coroa=((.45,1.15,.75),(0,.07,.05),85),cima=((.25,-1.2,.75),(0,.03,.06),85),olhos=((.0,-.95,.0),(0,0,.005),110),olho_lado=((-.62,-.70,.02),(-.02,0,.005),110),rosto=((.0,-1.75,-.02),(0,0,-.06),85),tresr=((-1.1,-1.35,.0),(0,0,-.06),85),atras=((.9,1.5,.05),(0,.04,-.06),85),lombo=((.2,1.5,-.40),(0,.12,-.48),85),frente=((0,-2.3,-.12),(0,0,-.17),85),tres=((-1.6,-1.6,-.02),(0,0,-.17),85),costas=((.5,2.25,.0),(0,.05,-.17),85),perto=((.35,-1.1,.05),(.0,0,-.03),85),corpo=((0,-3.6,-.35),(0,0,-.36),85),corpo_costas=((1.0,3.45,-.3),(0,.05,-.36),85),barba=((.0,-.95,-.10),(0,0,-.075),85),barba_lado=((-.75,-.62,-.10),(0,0,-.075),85),cotovelo=((1.35,1.15,-.35),(.26,.10,-.46),85),punho=((.95,-1.0,-.55),(.33,.08,-.62),85),gola=((.12,-1.15,-.12),(0,0,-.22),85),bota=((.1,-1.2,-.4),(.06,0,-.40),85))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;c.sensor_width=24;c.sensor_fit='HORIZONTAL';r=S.render;r.engine='CYCLES';S.cycles.samples=AM;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03;S.cycles_curves.shape='RIBBONS';r.resolution_x=W;r.resolution_y=H;S.view_settings.view_transform='AgX';r.image_settings.file_format='PNG';im=[];L=[]
for v in vistas.split(','):
    p,al,mm=VS[v];co.location=p;co.rotation_euler=(Vector(al)-Vector(p)).to_track_quat('-Z','Y').to_euler();c.lens=mm
    for o in L: bpy.data.objects.remove(o)
    d=(Vector(p)-Vector(al)).normalized();q=Vector((-d.y,d.x,0));e=(Vector(p)-Vector(al)).length;L=[luz(Vector(al)+d*1.7+Vector((0,0,.55))+q*.2,al,46,.8),luz(Vector(al)-d*1.3+Vector((0,0,.9))-q*.7,al,16,.5)] if os.environ.get('LUZ')!='bonita' else [luz(Vector(al)+d*.9+Vector((0,0,.45))-q*1.1,al,34,.9),luz(Vector(al)-d*1.0+Vector((0,0,.55))+q*.9,al,15,.5),luz(Vector(al)+d*1.5+q*1.0,al,5,1.2)]
    r.filepath='/tmp/mq.png';bpy.ops.render.render(write_still=True);im.append(cv2.imread('/tmp/mq.png'))
im=np.hstack(im);cv2.imwrite(saida,im,[1,92] if saida.endswith('jpg') else [])
