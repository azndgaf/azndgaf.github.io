"""Prova das folhas: seis pedaços de pele de 5 cm, sem rosto, luz lisa de frente, fundo cinza. python3 prova_pele.py folhas.npz saida.jpg"""
import bpy,numpy as np,sys,cv2,math
from mathutils import Vector
f=np.load(sys.argv[1]);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;cl=lambda a:np.clip(a,0,1);lin=lambda c:np.asarray(c,float)**2.2
N=700;HP,CP=f['HP'],f['CP'];ti=lambda a,cm,x,y:a[(np.floor(y/cm*a.shape[0]).astype(int))%a.shape[0],(np.floor(x/cm*a.shape[1]).astype(int))%a.shape[1]]
def carimbo(a,w,h,x,y,cx,cy):
    u=((x-cx)/w+.5)*a.shape[1];v=((y-cy)/h+.5)*a.shape[0];o=cv2.remap(a.astype('f4'),u.astype('f4'),v.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0);return o
rn=np.random.default_rng(1);g,_=np.mgrid[0:N,0:N];y,x=np.mgrid[0:N,0:N]/N*5.;man=cv2.GaussianBlur(rn.normal(size=(N,N)).astype('f4'),(0,0),45);man/=man.std();man2=cv2.GaussianBlur(rn.normal(size=(N,N)).astype('f4'),(0,0),9);man2/=man2.std()
def pele(tom): return lin(np.array(tom)/255.)[None,None]*(1+.05*man+.035*man2)[...,None]*np.stack([1+.02*man2,1-.02*man2,1-.02*man2],-1)
sob=lambda b,rgba:b*(1-rgba[...,3:])+lin(rgba[...,:3])*rgba[...,3:]
A=(178,134,104);B=(201,158,130);C=(196,152,122);p0=ti(HP,4.,x,y);c0=ti(CP,4.,x,y);q=[]
LE=lambda n:(lambda a:np.dstack([a[...,2::-1],a[...,3]])/255.)(cv2.imread(sys.argv[3]+'/'+n,-1));lv=np.load(sys.argv[1].replace('folhas','leve'));sa,so,ci,pi=[LE(n) for n in('sarda_leve_frente.png','sol_nariz_frente.png','cicatriz_pequena_cor.png','pinta.png')]
def pre(a,w,h,cx,cy): b=a.copy();b[...,:3]*=b[...,3:];b=carimbo(b,w,h,x,y,cx,cy);b[...,:3]/=b[...,3:]+1e-6;return b
fr=lambda a,cx,cy:a[int(1000+100*cy)-250:int(1000+100*cy)+250,1024+int(100*cx)-250:1024+int(100*cx)+250];up=lambda a:cv2.resize(a,(N,N),interpolation=cv2.INTER_CUBIC)
fo=lambda a,f:np.dstack([a[...,:3],a[...,3]*f]);sm_=carimbo(lv['SC'],2,1,x,y,2.5,2.5)
for F_ in(0,1):
    f1,f2,f3=((.25,.5,.25),(1,1,1))[F_]
    b=sob(pele(C)*(1-.10*c0[...,None]),fo(up(fr(sa,-1.4,2.6)),f1));b=sob(b,fo(pre(pi,.5,.5,3.7,3.6),(.6,1)[F_]));q.append((b,p0*.3,'sarda'+str(F_)))
    a=pre(ci,2,1,2.5,2.5);q.append((sob(pele(A)*(1-.12*c0[...,None]),fo(a,f2)),p0*.4*(1-a[...,3])+carimbo(lv['H'],2,1,x,y,2.5,2.5)*f2,'cicatriz'+str(F_)))
    q.append((sob(pele(B)*(1-.14*c0[...,None]),fo(up(fr(so,0,2.6)),f3)),p0*.5,'sol'+str(F_)))
def curva(x,y): return -((x-2.5)**2+(y-2.5)**2)*.035
for k,(cor,h,nm) in enumerate(q):
    ox=(k%3-1)*5.6;oy=(.5-k//3)*5.6;V=np.stack([x-2.5+ox,-(2.0+h*1.+curva(x,y)),2.5-y+oy],-1).reshape(-1,3)/100;i=np.arange(N*N).reshape(N,N);F=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4);m=bpy.data.meshes.new(nm);m.vertices.add(len(V));m.vertices.foreach_set('co',V.astype('f4').ravel());m.loops.add(F.size);m.loops.foreach_set('vertex_index',F.astype('i4').ravel());m.polygons.add(len(F));m.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4'));m.update();m.shade_smooth();at=m.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.dstack([cl(cor),np.ones((N,N))]).astype('f4').ravel());o=bpy.data.objects.new(nm,m);S.collection.objects.link(o);M=bpy.data.materials.new(nm);M.use_nodes=True;t=M.node_tree;b=t.nodes['Principled BSDF'];e=t.nodes.new('ShaderNodeAttribute');e.attribute_name='c';t.links.new(e.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.50 if k!=5 else .42;b.inputs['IOR'].default_value=1.42;b.inputs['Subsurface Weight'].default_value=1;b.inputs['Subsurface Radius'].default_value=(1,.36,.2);b.inputs['Subsurface Scale'].default_value=.0018;m.materials.append(M)
    if nm.startswith('cica') or nm.startswith('poro'):
        if nm.startswith('cica'):
            c=[];r=[]
            for _ in range(900):
                a,b2=rn.uniform(0,5),rn.normal(2.5,.38)
                if abs(b2-2.5)>.75 or sm_[int(b2/5*N)%N,min(int(a/5*N),N-1)]>.35: continue
                L=rn.uniform(.5,.95);an=np.radians(rn.normal(16-(b2-2.5)*30,10));t_=np.linspace(0,1,8);X=a+L*np.cos(an)*t_;Y=b2-L*np.sin(an)*t_+.10*t_**2;H=.02+.12*np.sin(t_*1.8);c.append(np.stack([X-2.5+ox,-(2.0+H+curva(X,Y)),2.5-Y+oy],1)/100);r.append(np.linspace(.0042,.0008,8)/100)
            hc=bpy.data.hair_curves.new('s');hc.add_curves([8]*len(c));hc.points.foreach_set('position',np.concatenate(c).astype('f4').ravel());'radius' in hc.attributes or hc.attributes.new('radius','FLOAT','POINT');hc.attributes['radius'].data.foreach_set('value',np.concatenate(r).astype('f4'));M=bpy.data.materials.new('pelo');M.use_nodes=True;M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.022,.012,.008,1);hc.materials.append(M);S.collection.objects.link(bpy.data.objects.new('s',hc))
m=bpy.data.meshes.new('f');m.from_pydata([(-1,.02,-1),(1,.02,-1),(1,.02,1),(-1,.02,1)],[],[(0,1,2,3)]);M=bpy.data.materials.new('cz');M.use_nodes=True;M.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.2,.2,.2,1);m.materials.append(M);S.collection.objects.link(bpy.data.objects.new('f',m))
def luz(p,e,t): l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=t;o=bpy.data.objects.new('l',l);S.collection.objects.link(o);o.location=p;o.rotation_euler=(-Vector(p)).to_track_quat('-Z','Y').to_euler()
luz((.12,-1.4,.55),16,.45);luz((-.5,-1.3,0),2.5,.5);w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.25,.25,.26,1)
c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;c.lens=100;c.sensor_width=24;o.location=(0,-.80,0);o.rotation_euler=(math.pi/2,0,0);r=S.render;r.engine='CYCLES';S.cycles.samples=30;S.cycles.use_denoising=True;r.resolution_x=1650;r.resolution_y=1100;S.view_settings.view_transform='AgX';r.image_settings.file_format='JPEG';r.image_settings.quality=92;r.filepath=sys.argv[2];bpy.ops.render.render(write_still=True)
