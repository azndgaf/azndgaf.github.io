# Peças de rua vistas a 40 cm: funções comuns. Metros, Z para cima, frente = -Y. UV em metros (projeção de caixa), para textura de detalhe repetir na escala certa.
import bpy,bmesh,math,random
from mathutils import Vector as V, Matrix, noise
pi=math.pi; G=[]; MATS={}
def comeca(): bpy.ops.wm.read_factory_settings(use_empty=True); random.seed(7); MATS.clear(); G.clear()
def mat(n,cor,r=.5,m=0,sujo=.25,suja=(.05,.04,.03),gota=1,coat=0,casca=0,esc=1,luz=None,trans=0):
    if n in MATS: return MATS[n]
    a=bpy.data.materials.new(n); a.use_nodes=True; t=a.node_tree; N=t.nodes; L=t.links; p=N['Principled BSDF']; MATS[n]=a
    def no(k,**q):
        x=N.new(k)
        for i,v in q.items(): x.inputs[i].default_value=v
        return x
    c=N.new('ShaderNodeTexCoord').outputs['Object']; big=no('ShaderNodeTexNoise',Scale=3.1*esc,Detail=9,Roughness=.62); L.new(c,big.inputs['Vector']); fi=no('ShaderNodeTexNoise',Scale=55*esc,Detail=5); L.new(c,fi.inputs['Vector'])
    # escorrido: ruído esticado na vertical
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(26,26,1.3); L.new(c,mp.inputs[0]); esco=no('ShaderNodeTexNoise',Scale=1,Detail=4); L.new(mp.outputs[0],esco.inputs['Vector'])
    def faixa(s,a0,a1,b0,b1): q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=a0; q.inputs[2].default_value=a1; q.inputs[3].default_value=b0; q.inputs[4].default_value=b1; L.new(s,q.inputs[0]); return q.outputs[0]
    def conta(op,x,y): q=N.new('ShaderNodeMath'); q.operation=op; L.new(x,q.inputs[0]); (L.new(y,q.inputs[1]) if not isinstance(y,(int,float)) else setattr(q.inputs[1],'default_value',y)); return q.outputs[0]
    su=conta('MULTIPLY',conta('ADD',conta('MULTIPLY',faixa(big.outputs[0],.42,.72,0,1),.6),conta('MULTIPLY',faixa(esco.outputs[0],.50,.74,0,1),.7)),sujo); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(su,mx.inputs[0]); mx.inputs[6].default_value=(*cor,1); mx.inputs[7].default_value=(*suja,1); L.new(mx.outputs[2],p.inputs['Base Color'])
    L.new(conta('ADD',faixa(fi.outputs[0],.3,.7,max(.03,r-.09),min(1,r+.10)),conta('MULTIPLY',su,.35)),p.inputs['Roughness']); p.inputs['Metallic'].default_value=m; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.12
    if trans: p.inputs['Transmission Weight'].default_value=trans
    if luz: p.inputs['Emission Color'].default_value=(*luz[0],1); p.inputs['Emission Strength'].default_value=luz[1]
    b1=N.new('ShaderNodeBump'); b1.inputs['Strength'].default_value=.18+casca; b1.inputs['Distance'].default_value=.0012; L.new(fi.outputs[0],b1.inputs['Height']); ult=b1
    if gota:
        for e,d,lim in((95,.0022,.36),(240,.0010,.30)):   # gota grande e gota miúda
            vo=no('ShaderNodeTexVoronoi',Scale=e,Randomness=1); L.new(c,vo.inputs['Vector']); h=N.new('ShaderNodeMapRange'); h.interpolation_type='SMOOTHERSTEP'; h.inputs[1].default_value=lim; h.inputs[2].default_value=0; h.inputs[3].default_value=0; h.inputs[4].default_value=1; L.new(vo.outputs['Distance'],h.inputs[0]); tem=N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],tem.inputs[0]); hh=conta('MULTIPLY',h.outputs[0],conta('MULTIPLY',faixa(tem.outputs[0],.45,.55,0,1),tem.outputs[1])); b=N.new('ShaderNodeBump'); b.inputs['Strength'].default_value=.9*gota; b.inputs['Distance'].default_value=d; L.new(hh,b.inputs['Height']); L.new(ult.outputs[0],b.inputs['Normal']); ult=b
    L.new(ult.outputs[0],p.inputs['Normal']); (coat and L.new(ult.outputs[0],p.inputs['Coat Normal'])); return a
def obj(n,vs,fs,m,liso=True):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in vs],[],fs); me.update(); o=bpy.data.objects.new(n,me); me.materials.append(m); bpy.context.scene.collection.objects.link(o); G.append(o)
    if liso:
        for q in me.polygons: q.use_smooth=True
    return o
def tubo(pts,r,m,n=14,fecha=False,nome='tubo'):
    pts=[V(p) for p in pts]; R=r if hasattr(r,'__len__') else [r]*len(pts); vs=[];fs=[]; K=len(pts); up=None
    for i,p in enumerate(pts):
        a=pts[(i-1)%K] if fecha or i else p; b=pts[(i+1)%K] if fecha or i<K-1 else p; t=(b-a).normalized(); up=up or t.orthogonal().normalized(); up=(up-t*up.dot(t)).normalized(); w=t.cross(up)
        for k in range(n): q=2*pi*k/n; vs.append(p+(up*math.cos(q)+w*math.sin(q))*R[i])
    for i in range(K if fecha else K-1):
        for k in range(n): fs.append((i*n+k,i*n+(k+1)%n,((i+1)%K)*n+(k+1)%n,((i+1)%K)*n+k))
    if not fecha: fs+=[tuple(range(n))[::-1],tuple(range((K-1)*n,K*n))]
    return obj(nome,vs,fs,m)
def curva(p,n=10):
    p=[V(q) for q in p]; q=[p[0]*2-p[1]]+p+[p[-1]*2-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        for k in range(n): t=k/n; a,b,c,d=q[i-1:i+3]; o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[p[-1]]
def torno(perfil,c,eixo,m,n=48,nome='torno'):   # perfil: (ao longo do eixo, raio)
    e=V(eixo).normalized(); u=e.orthogonal().normalized(); w=e.cross(u); vs=[];fs=[]; k=len(perfil)
    for i in range(n):
        a=2*pi*i/n
        for h,r in perfil: vs.append(V(c)+e*h+(u*math.cos(a)+w*math.sin(a))*r)
    for i in range(n):
        for j in range(k-1): fs.append((i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+j+1,i*k+j+1))
    return obj(nome,vs,fs,m)
def caixa(c,d,m,ch=.003,rot=None,seg=3,nome='caixa'):
    x,y,z=[q/2 for q in d]; M=rot or Matrix.Identity(3); o=obj(nome,[V(c)+M@V((a*x,b*y,e*z)) for a in(-1,1) for b in(-1,1) for e in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False); b=o.modifiers.new('b','BEVEL'); b.width=min(ch,min(d)*.45); b.segments=seg; b.harden_normals=False
    for q in o.data.polygons: q.use_smooth=True
    w=o.modifiers.new('w','WEIGHTED_NORMAL'); return o
def parafuso(c,eixo,r,m,sex=True):
    e=V(eixo).normalized(); torno([(0,r*1.55),(.0016,r*1.55),(.002,r*1.45),(.002,0)],c,e,m,24); u=e.orthogonal().normalized(); w=e.cross(u); a0=random.random(); b=[V(c)+e*h+(u*math.cos(a0+pi/3*i)+w*math.sin(a0+pi/3*i))*rr for h,rr in((.002,r),(.002+r*.6,r),(.002+r*.72,r*.82)) for i in range(6)]; obj('paraf',b,[(j*6+i,j*6+(i+1)%6,(j+1)*6+(i+1)%6,(j+1)*6+i) for j in range(2) for i in range(6)]+[tuple(range(12,18))],m,False)
def amassa(o,c,raio,fundo):
    for v in o.data.vertices:
        d=(v.co-V(c)).length
        if d<raio: v.co+=(V((0,0,v.co.z))-v.co).normalized()*fundo*(1-(d/raio)**2)**2
def fim(nome,arq):   # junta, UV em metros, sujeira por vértice, exporta
    bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
    for o in G:
        if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in G: o.select_set(True)
    bpy.context.view_layer.objects.active=G[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=o.data.name=nome; G[:]=[o]; me=o.data
    uv=me.uv_layers.new(name='metros') if not me.uv_layers else me.uv_layers[0]
    for q in me.polygons:
        n=q.normal; a=max(range(3),key=lambda i:abs(n[i])); i,j=[(1,2),(0,2),(0,1)][a]
        for l in q.loop_indices: c=me.vertices[me.loops[l].vertex_index].co; uv.data[l].uv=(c[i],c[j])
    ca=me.color_attributes.new('uso','BYTE_COLOR','POINT')
    for v in me.vertices: h=max(0,min(1,(.5-v.co.z)/.5)); s=1-(.06+.36*h)*(.5+.5*noise.noise(v.co*9)); ca.data[v.index].color=(s,s*.985,s*.96,1)
    me.calc_loop_triangles(); print(nome,'triangulos',len(me.loop_triangles)); bpy.ops.export_scene.gltf(filepath=arq,export_format='GLB',export_yup=True,use_selection=True); return o
def foto(cams,sai,am=56,w=1100,h=1100,noite=True):
    s=bpy.context.scene; g=obj('chao',[(-6,-6,0),(6,-6,0),(6,6,0),(-6,6,0)],[(0,1,2,3)],mat('chao_foto',(.07,.068,.066),.22,0,.3,gota=.25,casca=.8,esc=3)); obj('muro',[(-6,1.7,0),(6,1.7,0),(6,1.7,5),(-6,1.7,5)],[(0,1,2,3)],mat('muro_foto',(.17,.10,.075),.7,0,.6,gota=0,casca=.6))
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.10,.13,.20,1); b.inputs[1].default_value=.55
    def luz(p,e,c,t,al):
        d=bpy.data.lights.new('l','AREA'); d.energy=e; d.color=c; d.size=t; q=bpy.data.objects.new('l',d); q.location=p; q.rotation_euler=(V(al)-V(p)).to_track_quat('-Z','Y').to_euler(); s.collection.objects.link(q)
    luz((-2.6,-2.0,3.6),230,(1,.74,.46),.5,(0,0,1.3)); luz((2.4,-2.6,1.5),75,(.45,.72,1),1.1,(0,0,1.4)); luz((.6,1.3,3.4),90,(1,.55,.30),.5,(0,0,1.7))
    c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c; s.render.engine='CYCLES'; s.cycles.samples=am; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; s.view_settings.exposure=.3; s.render.resolution_x=w; s.render.resolution_y=h
    for i,(P,A,l,f) in enumerate(cams):
        c.location=P; c.rotation_euler=(V(A)-V(P)).to_track_quat('-Z','Y').to_euler(); c.data.lens=l; c.data.dof.use_dof=f>0; c.data.dof.focus_distance=(V(A)-V(P)).length; c.data.dof.aperture_fstop=max(f,1); s.render.filepath=f'{sai}{i}.png'; bpy.ops.render.render(write_still=True)
