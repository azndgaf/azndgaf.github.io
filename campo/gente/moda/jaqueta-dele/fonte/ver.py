# foto rapida de barro: python3 ver.py saida corpo peca1:cor peca2 ...
import bpy,numpy as np,math,sys,pickle
from mathutils import Vector
sys.path.insert(0,'.')
def malha(n,x,f,suave=True):
    me=bpy.data.meshes.new(n);me.from_pydata(np.asarray(x).tolist(),[],np.asarray(f).tolist());me.polygons.foreach_set('use_smooth',[suave]*len(me.polygons));o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);return o
def mat(n,c,r=.8):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
def solda(d):
    n=len(d['x']);r=np.arange(n)
    def a(i):
        while r[i]!=i:i=r[i]
        return i
    d=dict(d);
    for i,j in d['cs']:
        p,q=a(i),a(j)
        if p!=q:r[max(p,q)]=min(p,q)
    r=np.array([a(i) for i in range(n)]);u,inv=np.unique(r,return_inverse=True);k=np.bincount(inv)
    X=np.c_[[np.bincount(inv,d['x'][:,i])/k for i in range(3)]].T;f=inv[d['f']];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];return X,f
CORES=[(.35,.36,.38),(.06,.05,.045),(.05,.08,.16),(.5,.45,.38),(.2,.1,.06)]
if __name__=='__main__':
    out,corpo=sys.argv[1:3];pe=[a for a in sys.argv[3:] if '=' not in a];op=dict(a.split('=') for a in sys.argv[3:] if '=' in a)
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
    d=np.load(f'./corpo_{corpo}.npz');H=d['v'][:,2].max();obs=[]
    zc=.90*H
    v,f=d['v'],d['f'];m=(v[f][:,:,2].max(1)<.865*H);b=malha('corpo',v,f[m]);b.data.materials.append(mat('pele',(.45,.27,.18),.55));obs.append(b)
    if 'bota' in op:b.hide_render=False;bm=v[f][:,:,2].min(1)>.12;b.data.clear_geometry();b.data.from_pydata(v.tolist(),[],f[m&bm].tolist());b.data.materials.append(bpy.data.materials['pele'])
    for i,p in enumerate(pe):
        q=pickle.load(open(f'./{p}.pkl','rb'));x,ff=(q['X'],q['F']) if 'X' in q else solda(q);ff=ff[(ff[:,0]!=ff[:,1])&(ff[:,1]!=ff[:,2])&(ff[:,0]!=ff[:,2])];o=malha(p,x,ff);o.data.materials.append(mat(p,CORES[i%5]));obs.append(o)
        s=o.modifiers.new('s','SOLIDIFY');s.thickness=.0015;s.offset=0
    if 'bota' in op:
        import bota
        for V,f,m in [t for t in pickle.load(open(f'./bota_{corpo}.pkl','rb'))['T'] if t[2]!='laco']:
            for sg in(1,-1):o=malha('bota',V*[sg,1,1],f);o.data.materials.append(mat('b',(.05,.03,.02) if m!='sola' else (.02,.02,.02),.5));obs.append(o)
    z0,z1=[float(a) for a in op.get('z','0,1.6').split(',')];alt=z1-z0;L=alt*.72*(1.15 if alt>1 else 1.35)
    vis=op.get('v','0,90,180').split(',');W=L*len(vis)
    for k,a in enumerate(vis):
        for o in obs:
            n=o.copy() if k else o
            if k:sc.collection.objects.link(n)
            n.location=(k*L,0,0);n.rotation_euler=(0,0,math.radians(-float(a)))
    sc.world=bpy.data.worlds.new('w');sc.world.use_nodes=True;sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1);sc.world.node_tree.nodes['Background'].inputs[1].default_value=.35
    l=bpy.data.lights.new('l','SUN');l.energy=3;l.angle=.25;lo=bpy.data.objects.new('l',l);lo.rotation_euler=(math.radians(50),0,math.radians(-50));sc.collection.objects.link(lo)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,alt);co=bpy.data.objects.new('c',c);co.location=((len(vis)-1)*L/2,-6,(z0+z1)/2);co.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(co);sc.camera=co
    px=int(op.get('px','900'));sc.render.engine='CYCLES';sc.cycles.samples=int(op.get('s','16'));sc.cycles.use_denoising=True;sc.render.resolution_y=px;sc.render.resolution_x=int(px*W/alt)
    sc.render.film_transparent=False;sc.render.filepath=out;bpy.ops.render.render(write_still=True)
