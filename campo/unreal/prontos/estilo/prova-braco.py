import bpy,math,random,sys
from mathutils import Vector
OUT,RES,SPP=sys.argv[-3],int(sys.argv[-2]),int(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; CO=sc.collection; D=bpy.data
def raio(u): return .40+.135*math.exp(-((u+.72)/.62)**2)-.075*max(0,u-.15)+.012*math.sin(u*3.1)
def pele(modo):
    m=D.materials.new(modo); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; N=lambda t,**k:[n:=nt.nodes.new('ShaderNode'+t),[setattr(n,a,v) for a,v in k.items()]][0]; L=nt.links.new
    co=N('TexCoord').outputs['Object']
    def no(e,det=6,esc=(1,1,1)): mp=N('Mapping'); mp.inputs['Scale'].default_value=esc; L(co,mp.inputs[0]); n=N('TexNoise'); n.inputs['Scale'].default_value=e; n.inputs['Detail'].default_value=det; L(mp.outputs[0],n.inputs[0]); return n.outputs[0]
    def mr(v,a,c,x=0,y=1): n=N('MapRange'); L(v,n.inputs[0]); [setattr(n.inputs[i+1],'default_value',q) for i,q in enumerate((a,c,x,y))]; return n.outputs[0]
    def mx(f,a,c,op='MIX'):
        n=N('Mix',data_type='RGBA',blend_type=op); L(f,n.inputs[0]) if not isinstance(f,float) else setattr(n.inputs[0],'default_value',f)
        for i,v in((6,a),(7,c)): (setattr(n.inputs[i],'default_value',(*v,1)) if isinstance(v,tuple) else L(v,n.inputs[i]))
        return n.outputs[2]
    c=mx(mr(no(3.2,8),.35,.68),(.47,.255,.165),(.60,.36,.25)); c=mx(mr(no(14,4),.54,.74,0,.42),c,(.52,.20,.13)); c=mx(mr(no(1.3,3),.50,.72,0,.22),c,(.40,.30,.24)); c=mx(mr(no(52,2),.70,.76,0,.55),c,(.26,.12,.07))
    # poro e linha fina da pele
    v=N('TexVoronoi',feature='DISTANCE_TO_EDGE'); mp=N('Mapping'); mp.inputs['Scale'].default_value=(.72,1,1); L(co,mp.inputs[0]); dd=N('VectorMath',operation='ADD'); L(mp.outputs[0],dd.inputs[0]); nn=N('TexNoise'); nn.inputs['Scale'].default_value=30; L(co,nn.inputs[0]); sc_=N('VectorMath',operation='SCALE'); L(nn.outputs[1],sc_.inputs[0]); sc_.inputs['Scale'].default_value=.018; L(sc_.outputs[0],dd.inputs[1]); L(dd.outputs[0],v.inputs['Vector']); v.inputs['Scale'].default_value=62
    h=mr(v.outputs['Distance'],0,.16); bp=N('Bump'); bp.inputs['Strength'].default_value=.34; bp.inputs['Distance'].default_value=.0045; L(h,bp.inputs['Height']); bp2=N('Bump'); bp2.inputs['Strength'].default_value=.30; bp2.inputs['Distance'].default_value=.02; L(no(7,5),bp2.inputs['Height']); L(bp.outputs[0],bp2.inputs['Normal'])
    ru=mr(no(9,6),.3,.7,.40,.54)
    im=N('TexImage',extension='CLIP',interpolation='Cubic'); im.image=D.images.load('/tmp/tat/'+('adesivo.png' if modo=='adesivo' else 'tinta.png')); im.image.colorspace_settings.name='Non-Color'; L(N('UVMap').outputs[0],im.inputs[0]); k=im.outputs[0]
    if modo=='adesivo':
        L(mx(k,c,(.004,.004,.004)),b.inputs['Base Color']); r=N('Mix'); L(k,r.inputs[0]); L(ru,r.inputs[2]); r.inputs[3].default_value=.22; L(r.outputs[0],b.inputs['Roughness'])
        g=N('Mix',data_type='VECTOR'); L(k,g.inputs[0]); L(bp2.outputs[0],g.inputs[4]); L(N('NewGeometry').outputs['Normal'],g.inputs[5]); L(g.outputs[1],b.inputs['Normal'])
        s=N('Mix'); L(k,s.inputs[0]); s.inputs[2].default_value=1; s.inputs[3].default_value=0; L(s.outputs[0],b.inputs['Subsurface Weight'])
    else:   # a tinta mora embaixo da pele: so muda a cor de dentro. Poro, brilho e pelo continuam por cima
        f=N('Math',operation='MULTIPLY'); L(k,f.inputs[0]); f.inputs[1].default_value=.93; t=mx(f.outputs[0],c,(.030,.044,.050)); L(t,b.inputs['Base Color']); L(ru,b.inputs['Roughness']); L(bp2.outputs[0],b.inputs['Normal']); b.inputs['Subsurface Weight'].default_value=1
    b.inputs['Subsurface Radius'].default_value=(1,.36,.18); b.inputs['Subsurface Scale'].default_value=.013; b.inputs['Specular IOR Level'].default_value=.42; return m
PE=D.materials.new('pelo'); PE.use_nodes=True; PE.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.045,.022,.012,1); PE.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.35
def braco(z0,modo,seed):
    nu,nv=420,260; vs=[];fs=[]; pos=lambda u,a:(u,-raio(u)*1.0*math.cos(a)*.93,raio(u)*math.sin(a)*(1.0+.05*math.cos(a*2)))
    for i in range(nu+1):
        u=-1.7+3.4*i/nu
        for j in range(nv): vs.append(pos(u,2*math.pi*j/nv))
    for i in range(nu):
        for j in range(nv): fs.append((i*nv+j,(i+1)*nv+j,(i+1)*nv+(j+1)%nv,i*nv+(j+1)%nv))
    me=D.meshes.new(modo); me.from_pydata(vs,[],fs); uv=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:
            w=me.vertices[me.loops[li].vertex_index].co; a=math.atan2(w.z,-w.y); uv.data[li].uv=((w.x+1.03)/2.06,(a*raio(w.x)-.04)/.824+.5)
    o=D.objects.new(modo,me); CO.objects.link(o); o.location.z=z0; me.materials.append(pele(modo))
    r=random.Random(seed); cu=D.curves.new('pelos','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.00068; cu.bevel_resolution=1; cu.materials.append(PE)
    for _ in range(1500):
        u=r.uniform(-1.5,1.6); a=r.gauss(.75,.75)
        if abs(a)>1.7: continue
        L=r.uniform(.05,.135); s=cu.splines.new('POLY'); s.points.add(5); da=r.gauss(.5,.35); lv=r.uniform(.10,.30)
        for k in range(6):
            t=k/5; q=Vector(pos(u+L*t,a+da*L*t/.42)); n=Vector((0,q.y,q.z)).normalized(); q+=n*(L*lv*math.sin(t*2.0)-.001); s.points[k].co=(*q,1); s.points[k].radius=1-.75*t
    h=D.objects.new('pelos',cu); CO.objects.link(h); h.location.z=z0
braco(.62,'adesivo',3); braco(-.60,'pele',3)
def area(p,a,w,h,e,c):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=w; l.size_y=h; l.energy=e; l.color=c; o=D.objects.new('a',l); o.location=p; o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler(); CO.objects.link(o)
area((-2.6,-3.4,3.0),(0,0,.1),1.0,1.6,150,(1,.90,.79)); area((3.2,-1.4,1.2),(0,0,0),.6,2.6,46,(.72,.84,1)); area((0,2.6,2.4),(0,0,0),3,.6,40,(1,.8,.62)); area((0,-5,-1.5),(0,0,0),3,2,22,(1,.95,.9))
W=D.worlds.new('w'); sc.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.012,.013,.016,1)
c=D.cameras.new('c'); o=D.objects.new('c',c); CO.objects.link(o); sc.camera=o; o.location=(.05,-5.75,.68); o.rotation_euler=(Vector((0,0,.02))-o.location).to_track_quat('-Z','Y').to_euler(); c.lens=85; c.dof.use_dof=True; c.dof.focus_distance=5.4; c.dof.aperture_fstop=1.4
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.resolution_x=RES; sc.render.resolution_y=int(RES*.9); sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
