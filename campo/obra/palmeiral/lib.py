# Peças do Palmeiral: malha em numpy, um material por matéria (cor por vértice), UV em metros. X ao longo das casas, -Y para o pátio, Z para cima.
import bpy,math,numpy as np,json,os,random
from mathutils import Vector as V,Matrix,noise
H0=os.path.expanduser("~");AQ=os.path.dirname(os.path.abspath(__file__)); TX=os.environ.get('PF_TEX','/tmp/pf/tex'); pi=math.pi; R=random.Random(8); D=json.load(open(AQ+'/medidas.json'))
LET='/home/claude/azndgaf.github.io/campo/marca/letras/'
def lin(h):
    if not isinstance(h,str): return np.array(h,float)
    h=h.lstrip('#'); c=np.array([int(h[i:i+2],16)/255 for i in(0,2,4)]); return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
# matéria: textura, metros por ladrilho, multiplicador da cor por vértice
ESC=dict(fachada_a=1,fachada_b=1,fachada_c=1,reboco=2.,barro=1.,cimento=2.,vermelhao=2.,tijolo=.2,madeira=1.,ferro=.6,zinco=1.,pano=.25,lona=.5,folha=1,azulejo=.6,casca=1.,renda=.5)
ESP=dict(vidro=dict(c=(.86,.93,.90),r=.03,t=1),vidro_canelado=dict(c=(.80,.88,.86),r=.22,t=1),fibra=dict(c=(.48,.62,.30),r=.35,t=.55),agua=dict(c=(.55,.58,.55),r=.012,t=1,ior=1.33),cromo=dict(c=(.62,.62,.63),r=.12,m=1),aceso_b=dict(c=(1,.93,.82),e=60),aceso_a=dict(c=(1,.70,.40),e=30),aceso_p=dict(c=(.90,.95,1),e=120),tela=dict(c=(.30,.46,.95),e=.55))
def dn(p,s=1.,o=0): return noise.noise(V((p[0]*s+o,p[1]*s,p[2]*s)))
class Peca:
    def __init__(s,nome,pivo=(0,0,0)): s.nome=nome; s.piv=np.array(pivo,float); s.b=[]; TODAS.append(s)
    def add(s,v,f,m,cor='#ffffff',uv=None,liso=True,suja=1.):
        v=np.asarray(v,float); c=lin(cor); c=np.broadcast_to(c,(len(v),3)) if c.ndim==1 else c; s.b.append((v,[tuple(int(i) for i in q) for q in f],m,c,uv,liso,suja)); return v
TODAS=[]
def bx(p,c,sz,m,cor='#ffffff',bev=.003,rot=None,uv=None,suja=1.):
    x,y,z=[q/2 for q in sz]; b=min(bev,x*.8,y*.8,z*.8); vs=[];ix={}
    for a in(-1,1):
        for e in(-1,1):
            for g in(-1,1):
                for k,(i,j,l) in enumerate(((0,b,b),(b,0,b),(b,b,0))): ix[a,e,g,k]=len(vs); vs.append((a*(x-i),e*(y-j),g*(z-l)))
    f=[]; q=lambda *t:[ix[u] for u in t]
    for s in(-1,1):
        t=[(s,-1,-1,0),(s,1,-1,0),(s,1,1,0),(s,-1,1,0)]; f.append(q(*(t if s>0 else t[::-1]))); t=[(-1,s,-1,1),(1,s,-1,1),(1,s,1,1),(-1,s,1,1)]; f.append(q(*(t[::-1] if s>0 else t))); t=[(-1,-1,s,2),(1,-1,s,2),(1,1,s,2),(-1,1,s,2)]; f.append(q(*(t if s>0 else t[::-1])))
    for a in(-1,1):
        for e in(-1,1):
            t=[(a,e,-1,0),(a,e,1,0),(a,e,1,1),(a,e,-1,1)]; f.append(q(*(t if a*e<0 else t[::-1]))[::-1] if 1 else 0); t=[(a,-1,e,0),(a,1,e,0),(a,1,e,2),(a,-1,e,2)]; f.append(q(*(t if a*e>0 else t[::-1]))[::-1]); t=[(-1,a,e,1),(1,a,e,1),(1,a,e,2),(-1,a,e,2)]; f.append(q(*(t if a*e<0 else t[::-1]))[::-1])
            for g in(-1,1): t=[(a,e,g,0),(a,e,g,1),(a,e,g,2)]; f.append(q(*(t if a*e*g>0 else t[::-1])))
    v=np.array(vs); 
    # normal para fora, sem depender da ordem
    F=[]
    for t in f: n=np.cross(v[t[1]]-v[t[0]],v[t[2]]-v[t[0]]); F.append(tuple(t) if n@v[list(t)].mean(0)>0 else tuple(t[::-1]))
    if rot is not None: v=v@np.array(rot)[:3,:3].T
    return p.add(v+np.array(c),F,m,cor,uv,True,suja)
def Rz(a): return np.array(Matrix.Rotation(a,3,'Z'))
def Rx(a): return np.array(Matrix.Rotation(a,3,'X'))
def Ry(a): return np.array(Matrix.Rotation(a,3,'Y'))
def curva(P,k=6):
    P=[np.array(q,float) for q in P]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(k): t=i/k; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
def tb(p,P,r,m,cor='#ffffff',n=8,fecha=False,suja=1.):
    P=np.array([np.array(q,float) for q in P]); N=len(P); rr=np.broadcast_to(np.asarray(r,float),(N,)); T=np.gradient(P,axis=0) if not fecha else np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; u=np.cross(T[0],(.31,.53,.79)); u/=np.linalg.norm(u); vs=[]
    for i in range(N):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); w=np.cross(T[i],u); vs+=[P[i]+(u*math.cos(2*pi*k/n)+w*math.sin(2*pi*k/n))*rr[i] for k in range(n)]
    f=[(i*n+k,i*n+(k+1)%n,((i+1)%N)*n+(k+1)%n,((i+1)%N)*n+k) for i in range(N if fecha else N-1) for k in range(n)]
    if not fecha: f+=[tuple(range(n))[::-1],tuple(range((N-1)*n,N*n))]
    return p.add(vs,f,m,cor,None,True,suja)
def tor(p,perfil,c,eixo,m,cor='#ffffff',n=32,suja=1.):   # perfil [(altura,raio)]
    e=V(eixo).normalized(); u=e.orthogonal().normalized(); w=e.cross(u); vs=[]; 
    for h,r in perfil: vs+=[np.array(V(c)+e*h+(u*math.cos(2*pi*k/n)+w*math.sin(2*pi*k/n))*r) for k in range(n)]
    f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(perfil)-1) for k in range(n)]; return p.add(vs,f,m,cor,None,True,suja)
def gr(p,fn,nu,nv,m,cor='#ffffff',uv=None,fechaU=False,suja=1.,dois=False):   # fn(u,v) -> ponto; u,v 0..1
    vs=[fn(i/nu,j/nv) for i in range(nu+(0 if fechaU else 1)) for j in range(nv+1)]; M=nu if fechaU else nu+1; g=lambda i,j:(i%M)*(nv+1)+j; f=[(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(nu) for j in range(nv)]; u=None
    if uv: u=[[uv(i/nu,j/nv),uv((i+1)/nu,j/nv),uv((i+1)/nu,(j+1)/nv),uv(i/nu,(j+1)/nv)] for i in range(nu) for j in range(nv)]
    p.add(vs,f,m,cor,u,True,suja); return vs,f
def corta(vs,fs,f):   # guarda só onde f>=0, cortando o triângulo
    F=[f(*q) for q in vs]; nv=list(vs); nf=[]; me={}
    def md(i,j):
        k=(min(i,j),max(i,j))
        if k not in me: t=F[i]/(F[i]-F[j]); me[k]=len(nv); nv.append(tuple(a+(b-a)*t for a,b in zip(vs[i],vs[j])))
        return me[k]
    for q in fs:
        o=[]
        for i,j in zip(q,q[1:]+q[:1]):
            if F[i]>=0: o.append(i)
            if(F[i]>=0)!=(F[j]>=0): o.append(md(i,j))
        if len(o)>2: nf.append(tuple(o))
    return nv,nf
def letra(p,tx,c,tam,P,m,cor,fonte='hammersmith-one-400-normal',gasto=None,s=1,passo=.02,larg=9):   # P(u,w) põe na parede
    bpy.ops.object.text_add(); o=bpy.context.object; o.data.font=bpy.data.fonts.load(LET+fonte+'.ttf',check_existing=True); o.data.body=tx; o.data.size=tam; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.resolution_u=5; bpy.context.view_layer.update(); k=min(1,larg/max(o.dimensions.x,1e-6)); bpy.ops.object.convert(target='MESH'); o=bpy.context.object; import bmesh; bm=bmesh.new(); bm.from_mesh(o.data)
    if gasto is not None:
        for ex in(0,1):
            a=[v.co[ex] for v in bm.verts]; z=min(a)
            while z<max(a): n=(1,0,0) if ex==0 else (0,1,0); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=tuple(z*q for q in n),plane_no=n); z+=passo
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.verts.index_update(); v=[(q.co.x*k+c[0],q.co.y*k+c[1]) for q in bm.verts]; f=[tuple(x.index for x in t.verts) for t in bm.faces]; bm.free(); bpy.data.objects.remove(o)
    if gasto is not None: v,f=corta(v,f,lambda u,w:gasto+.8*noise.noise(V((u*18,w*18,s)))+.4*noise.noise(V((u*60,w*60,s))))
    f and p.add([P(u,w) for u,w in v],f,m,cor)
def material(n):
    if 'M_pf_'+n in bpy.data.materials: return bpy.data.materials['M_pf_'+n]
    a=bpy.data.materials.new('M_pf_'+n); a.use_nodes=True; t=a.node_tree; N,L=t.nodes,t.links; p=N['Principled BSDF']; a.use_backface_culling=False
    if n in ESP:
        q=ESP[n]; p.inputs['Base Color'].default_value=(*q['c'],1); p.inputs['Roughness'].default_value=q.get('r',.5); p.inputs['Metallic'].default_value=q.get('m',0); p.inputs['Transmission Weight'].default_value=q.get('t',0); p.inputs['IOR'].default_value=q.get('ior',1.45)
        if 'e' in q: p.inputs['Emission Color'].default_value=(*q['c'],1); p.inputs['Emission Strength'].default_value=q['e']
        return a
    if n in('renda','poca'):
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(TX+f'/T_pf_{n}_cor.png',check_existing=True); L.new(i.outputs[0],p.inputs['Base Color']); L.new(i.outputs[1],p.inputs['Alpha']); p.inputs['Roughness'].default_value=.9 if n=='renda' else .025; i.extension='REPEAT' if n=='renda' else 'EXTEND'; return a
    I={}
    for k in('cor','normal','orm'): x=N.new('ShaderNodeTexImage'); x.image=bpy.data.images.load(f'{TX}/T_pf_{n}_{k}.jpg',check_existing=True); x.image.colorspace_settings.name='sRGB' if k=='cor' else 'Non-Color'; I[k]=x.outputs[0]
    vc=N.new('ShaderNodeVertexColor'); vc.layer_name='uso'; m=N.new('ShaderNodeMix'); m.data_type='RGBA'; m.blend_type='MULTIPLY'; m.inputs[0].default_value=1; L.new(I['cor'],m.inputs[6]); L.new(vc.outputs[0],m.inputs[7]); L.new(m.outputs[2],p.inputs['Base Color']); nm=N.new('ShaderNodeNormalMap'); L.new(I['normal'],nm.inputs['Color']); L.new(nm.outputs[0],p.inputs['Normal']); s=N.new('ShaderNodeSeparateColor'); L.new(I['orm'],s.inputs[0]); L.new(s.outputs[1],p.inputs['Roughness']); L.new(s.outputs[2],p.inputs['Metallic']); return a
def sujeira(v,nz,s):   # poeira em cima, barro no pé, mancha larga
    if s==0: return np.ones((len(v),3))
    o=np.empty((len(v),3)); 
    for i,(q,n) in enumerate(zip(v,nz)): a=1-.20*s*max(0,.35-q[2])/.35*(.6+.4*dn(q,7))-.10*s*(.5+.5*dn(q,2.3,5))-.07*s*max(0,-n); o[i]=(a,a*(1-.012*s),a*(1-.035*s))
    return np.clip(o,0,1)
def fecha(p):   # Peca -> objeto do Blender
    vs=[];fs=[];mi=[];cs=[];us=[];li=[];b=0; ms=[]
    for v,f,m,c,uv,l,su in p.b:
        if m not in ms: ms.append(m)
        nf=np.zeros((len(v),3)); FN=[]
        for q in f: a=np.cross(v[q[1]]-v[q[0]],v[q[2]]-v[q[0]]) if len(q)<5 else np.cross(v[q[1]]-v[q[0]],v[q[len(q)//2]]-v[q[0]]); FN.append(a); nf[list(q)]+=a
        nf/=np.linalg.norm(nf,axis=1)[:,None]+1e-12; cs.append(np.clip(c*sujeira(v,nf[:,2],su),0,1)); e=ESC.get(m,1.)
        if uv is None:
            for q,a in zip(f,FN): k=int(np.argmax(np.abs(a))); i,j=((1,2),(0,2),(0,1))[k]; us+=[(v[t][i]/e,v[t][j]/e) for t in q]
        else:
            for q in uv: us+=[tuple(t) for t in q]
        fs+=[tuple(i+b for i in q) for q in f]; mi+=[ms.index(m)]*len(f); li+=[l]*len(f); vs.append(v-p.piv); b+=len(v)
    me=bpy.data.meshes.new(p.nome); me.from_pydata(np.concatenate(vs).tolist(),[],fs); [me.materials.append(material(m)) for m in ms]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',li); me.uv_layers.new(name='metros').data.foreach_set('uv',np.array(us,'f4').ravel()); c=np.concatenate(cs); ca=me.color_attributes.new('uso','BYTE_COLOR','POINT'); ca.data.foreach_set('color',np.c_[c,np.ones(len(c))].ravel()); me.color_attributes.active_color=ca; me.validate(); me.update(); o=bpy.data.objects.new(p.nome,me); o.location=p.piv; bpy.context.scene.collection.objects.link(o); me.set_sharp_from_angle(angle=math.radians(48)); w=o.modifiers.new('n','WEIGHTED_NORMAL'); w.keep_sharp=True; w.weight=60; return o
