# FILME DA ABERTURA, 14,4 s a 25,4 s, 24 quadros por segundo. Asen Studios.
import bpy,sys,os,math,json,time,argparse,numpy as np
from mathutils import Vector,Quaternion,Matrix
ap=argparse.ArgumentParser(); ap.add_argument('--parte',type=int,default=0); ap.add_argument('--de',type=int,default=1); ap.add_argument('--q',default=''); ap.add_argument('--larg',type=int,default=1920); ap.add_argument('--am',type=int,default=96); ap.add_argument('--teste',action='store_true'); a=ap.parse_args()
FPS=24; T0=14.4; N=264; CAI=16.45; tq=lambda f:T0+(f-1)/FPS
CB,CR,CD=17.05,18.20,23.10                       # cortes: aberto -> câmera lenta -> chão
fB,fR,fD=int((CB-T0)*FPS)+1,int((CR-T0)*FPS)+1,int((CD-T0)*FPS)+1
cl=lambda x,p=0,q=1:min(q,max(p,x)); su=lambda p,q,x:(lambda k:k*k*(3-2*k))(cl((x-p)/(q-p))); mx=lambda p,q,k:p+(q-p)*k
rng=np.random.default_rng(5)
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('pessoa.blend')); S=bpy.context.scene; CO=S.collection; S.render.fps=FPS
# ---------- tempo real de cada tomada ----------
def real(f):                             # tempo da física em cada quadro: queda lenta, três freadas do tempo para ler, chegada na guia em tempo normal
    t=tq(f)
    if f<fB: return t
    if f<fR: return CAI+mx(U0-.070,U0+.135,(t-CB)/(CR-CB))
    if f<fD: return CAI+suave(t,KT,KU)
    return CAI+U1-1.42+(t-CD)
# ---------- latinha: pose da física, 240 amostras por segundo ----------
P=json.load(open('lata240.json')); Q=np.array(P['q'])
UC=.6101
def suave(x,X,Y):                        # interpolação monótona, sem tranco
    n=len(X); D=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)]; M=[D[0]]+[2*D[i-1]*D[i]/(D[i-1]+D[i]) for i in range(1,n-1)]+[D[-1]]; x=cl(x,X[0],X[-1]); i=max(j for j in range(n-1) if X[j]<=x); h=X[i+1]-X[i]; k=(x-X[i])/h; return Y[i]*(1+2*k)*(1-k)**2+M[i]*h*k*(1-k)**2+Y[i+1]*k*k*(3-2*k)+M[i+1]*h*k*k*(k-1)
def fisica(u):
    i=cl(u*240,0,len(Q)-1.001); k=int(i); g=i-k; A,B=Q[k],Q[min(k+1,len(Q)-1)]; p=A[:3]*(1-g)+B[:3]*g; qa=Quaternion((A[6],A[3],-A[5],A[4])); qb=Quaternion((B[6],B[3],-B[5],B[4])); return Vector((p[0],-p[2],p[1])),qa.slerp(qb,g)
RO=json.load(open('rola.json')); QR=np.array(RO['q']); YG=RO['yg']; U0=RO['bat'][0][0]
def rolo(u):                             # pose da simulação nova (Bullet), já com z para cima
    i=cl(u*240,0,len(QR)-1.001); k=int(i); g=i-k; A,B=QR[k],QR[min(k+1,len(QR)-1)]; return Vector(A[:3]*(1-g)+B[:3]*g),Quaternion((A[6],*A[3:6])).slerp(Quaternion((B[6],*B[3:6])),g)
MODO=['A']
def pose(u): return fisica(u) if MODO[0]=='A' else rolo(u)
PR=QR[:,:3]; U1=np.where(np.linalg.norm(PR-PR[-1],axis=1)>.0015)[0][-1]/240
# qual face do rótulo está virada para quem olha
EL_C,EL_D=math.radians(17),math.radians(47)
def volta(u,el):
    _,q=rolo(u); d=q.inverted()@Vector((0,-math.cos(el),math.sin(el))); return math.atan2(d.x,-d.y)/2/math.pi
OFF=(UC+1.0-volta(9,EL_D))%1
us=np.arange(U0+.02,U1,1/960); FA_=np.unwrap(np.array([volta(u,EL_C) for u in us])*2*np.pi)/2/np.pi; FA_=(FA_+OFF-UC)*4; sg=np.sign(FA_[-1]-FA_[0]); FA_=np.maximum.accumulate(FA_*sg)     # em faces, sempre crescendo
def quando(face,depois):                 # primeira vez, depois de um instante, em que a face pedida olha para a câmera
    f0=np.interp(depois,us,FA_); alvo=(face*sg)%4; n=math.ceil((f0-alvo)/4); return alvo+4*n
emu=lambda x:float(np.interp(x,FA_,us))
h=.40; f1=quando(1,U0+.24); f2=quando(2,emu(f1)+.27); f3=quando(3,emu(f2)+.27); KT=[18.20,18.42,19.72,20.00,21.28,21.56,23.12]; KU=[emu(f1-1.5),emu(f1-h),emu(f1+h),emu(f2-h),emu(f2+h),emu(f3-h*.92),emu(f3+h*.92)]
print('faces',sg,f1,f2,f3,'tempos',[round(x,3) for x in KU],'para em',U1,'guia',YG)
MODO[0]='B'; pf,qf=pose(9); eixo=qf@Vector((0,0,1)); nf=Vector((-eixo.y,eixo.x,0)).normalized(); nf=nf if nf.y<0 else -nf; IMP=[b[0] for b in RO['bat'] if b[1]>.10]; pim,_=pose(IMP[0]); print('batidas',IMP,'fim',pf[:],'impacto',pim[:])
def mat(nome,**k):
    m=bpy.data.materials.new(nome); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for n,v in k.items(): b.inputs[n.replace('_',' ')].default_value=v
    return m,b
def malha(nome,V,Fc,m,liso=True):
    me=bpy.data.meshes.new(nome); me.from_pydata(V if isinstance(V,list) else V.tolist(),[],Fc if isinstance(Fc,list) else Fc.tolist()); me.materials.append(m); o=bpy.data.objects.new(nome,me); CO.objects.link(o)
    if liso: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def torno(nome,perfil,m,seg=96):
    V=[(r*math.sin(t),-r*math.cos(t),z) for r,z in perfil for t in [2*math.pi*i/seg for i in range(seg)]]; F=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(len(perfil)-1) for i in range(seg)]; return malha(nome,V,F,m)
lata=bpy.data.objects.new('lata',None); CO.objects.link(lata); lata.rotation_mode='QUATERNION'
aco,_=mat('aco',Base_Color=(.70,.71,.72,1),Metallic=1,Roughness=.22); br,_=mat('bico',Base_Color=(.86,.85,.82,1),Roughness=.38)
rot,rb=mat('rotulo',Roughness=.34,Coat_Weight=.7,Coat_Roughness=.12); im=rot.node_tree.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.abspath('rotulo.jpg')); rot.node_tree.links.new(im.outputs[0],rb.inputs['Base Color'])
for arq,ent in(('rotulo-metal.png','Metallic'),('rotulo-aspero.png','Roughness')):
    n_=rot.node_tree.nodes.new('ShaderNodeTexImage'); n_.image=bpy.data.images.load(os.path.abspath(arq)); n_.image.colorspace_settings.name='Non-Color'; rot.node_tree.links.new(n_.outputs[0],rb.inputs[ent])
rb.inputs['Coat Weight'].default_value=.55
seg=160; H=.148; V=[(.0325*math.sin(2*math.pi*i/seg),-.0325*math.cos(2*math.pi*i/seg),z) for z in(-.092,.056) for i in range(seg+1)]; F=[(i,i+1,seg+2+i,seg+1+i) for i in range(seg)]; c=malha('corpo_lata',V,F,rot); uv=c.data.uv_layers.new()
for l in c.data.loops: v=l.vertex_index; uv.data[l.index].uv=((v%(seg+1))/seg+OFF,0. if v<seg+1 else 1.)
pcs=[c,torno('topo',[(.0325,.056),(.0338,.057),(.0342,.059),(.0338,.061),(.0318,.063),(.0292,.067),(.026,.0715),(.022,.0755),(.018,.0785),(.0165,.080),(.0170,.082),(.0150,.0835),(.0,.0835)],aco),torno('fundo',[(0,-.089),(.022,-.0885),(.028,-.0925),(.0325,-.0945),(.0342,-.0935),(.0340,-.0915),(.0325,-.0915)],aco),torno('bico',[(0,.0965),(.0050,.0964),(.0066,.0957),(.0072,.0945),(.0074,.0835),(.0150,.0832)],br)]
for o in pcs: o.parent=lata; s=o.modifiers.new('b','BEVEL') if o.name=='x' else None
# ---------- água ----------
agua,ab=mat('agua',Base_Color=(1,1,1,1),Roughness=0.0,IOR=1.33,Transmission_Weight=1.0); chuva,cb=mat('chuva',Base_Color=(1,1,1,1),Roughness=.02,IOR=1.33,Transmission_Weight=1.0)
def sombra_clara(m):                     # a água não faz sombra preta no que está embaixo dela
    nt=m.node_tree; o=nt.nodes['Material Output']; p=nt.nodes['Principled BSDF']; lp=nt.nodes.new('ShaderNodeLightPath'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mi=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(lp.outputs['Is Shadow Ray'],mi.inputs[0]); nt.links.new(p.outputs[0],mi.inputs[1]); nt.links.new(tr.outputs[0],mi.inputs[2]); nt.links.new(mi.outputs[0],o.inputs[0])
sombra_clara(agua)
nt=chuva.node_tree; tl=nt.nodes.new('ShaderNodeBsdfTranslucent'); gl=nt.nodes.new('ShaderNodeBsdfDiffuse'); ad_=nt.nodes.new('ShaderNodeAddShader'); mi=nt.nodes.new('ShaderNodeMixShader'); mi.inputs[0].default_value=.55; nt.links.new(tl.outputs[0],ad_.inputs[0]); nt.links.new(gl.outputs[0],ad_.inputs[1]); nt.links.new(nt.nodes['Principled BSDF'].outputs[0],mi.inputs[1]); nt.links.new(ad_.outputs[0],mi.inputs[2]); nt.links.new(mi.outputs[0],nt.nodes['Material Output'].inputs[0])
def ico(n=1):
    import bmesh; b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=n,radius=1); v=np.array([x.co[:] for x in b.verts]); f=np.array([[y.index for y in x.verts] for x in b.faces]); b.free(); return v,f
I1,I2=ico(1),ico(2)
def junta(C,E,geo,M=None):              # C centros, E escala (n,3), M rotação opcional (n,3,3)
    v,f=geo; X=v[None]*E[:,None,:]; X=np.einsum('nij,nkj->nki',M,X) if M is not None else X; X=X+C[:,None,:]; return X.reshape(-1,3),(f[None]+np.arange(len(C))[:,None,None]*len(v)).reshape(-1,3)
# gotas paradas na lata: contas de água, muitas pequenas e poucas grandes
n=1900; th=rng.uniform(0,2*np.pi,n); z=rng.uniform(-.090,.054,n); r=np.clip(np.exp(rng.normal(-7.35,.62,n)),.0002,.0034); ok=[]
for i in np.argsort(-r):
    p=np.array([.0325*th[i],z[i]]); 
    if all(np.hypot(((p[0]-q0+.1021)%.2042)-.1021,p[1]-q1)>(r[i]+q2)*1.12 for q0,q1,q2 in ok): ok.append((p[0],p[1],r[i]))
ok=np.array(ok); dc=np.abs((ok[:,0]/.0325/2/np.pi-(UC+.75-OFF)+.5)%1-.5)<.10; ok=ok[~(dc&(ok[:,2]>.00075)|(dc&(np.arange(len(ok))%3>0)))]; t_=ok[:,0]/.0325; nn=np.stack([np.sin(t_),-np.cos(t_),0*t_],1); tg=np.stack([np.cos(t_),np.sin(t_),0*t_],1); Mz=np.stack([tg,np.tile([0,0,1.],(len(ok),1)),nn],2); G=malha('gotas',*junta(nn*.0325+np.stack([0*t_,0*t_,ok[:,1]],1),np.stack([ok[:,2],ok[:,2]*rng.uniform(1,1.35,len(ok)),ok[:,2]*.62],1),I2,Mz),agua); G.parent=lata
# chuva: colunas caindo a 8 m/s com um pouco de vento; no aberto cobre a cena, no fechado cerca a lata
VC=Vector((-.9,.15,-8.0))
def coluna(nome,cx,cy,lx,ly,z0,z1,dens,r0,r1,geo):
    k=int(lx*ly*(z1-z0)*dens); C=np.stack([cx+rng.uniform(-lx/2,lx/2,k),cy+rng.uniform(-ly/2,ly/2,k),rng.uniform(z0,z1,k)],1); R=rng.uniform(r0,r1,k); o=malha(nome,*junta(C,np.stack([R,R,R*1.12],1),geo),chuva); return o
ch1=coluna('chuva1',1.5,-3.2,15,6.6,-.2,26,46,.0019,.0036,I1 if False else (np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1.]]),np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]]))); ch1.data.polygons.foreach_set('use_smooth',[True]*len(ch1.data.polygons))
ch2=coluna('chuva2',2.6,-.95,2.6,2.6,-.2,6.4,520,.0009,.0024,I2)
ch3=coluna('chuva3',pf.x+.05,-2.2,3.4,5.4,-.1,40,85,.0011,.0022,I1)
# ---------- quem corre ----------
def tecido(nome,cor,rug,img=None,k=1):
    m,b=mat(nome,Base_Color=cor,Roughness=rug); b.inputs['Sheen Weight'].default_value=.25; b.inputs['Sheen Roughness'].default_value=.4; nt=m.node_tree
    if img:
        i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(img)); h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Value'].default_value=k; h.inputs['Saturation'].default_value=.6; nt.links.new(i.outputs[0],h.inputs['Color']); nt.links.new(h.outputs[0],b.inputs['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.55; bp.inputs['Distance'].default_value=.012; nt.links.new(i.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
gente=[]
for nome,img,k in(('corpo','body.png',.26),('cab','head.png',.55)):
    o=bpy.data.objects[nome]; o.data.materials.clear(); o.data.materials.append(tecido('m_'+nome,(.03,.03,.034,1),.72,img,k)); m=o.modifiers.new('cache','MESH_CACHE'); m.cache_format='PC2'; m.filepath=os.path.abspath(nome+'.pc2'); m.play_mode='CUSTOM'; m.time_mode='FRAME'; m.interpolation='LINEAR'; s=o.modifiers.new('s','SUBSURF'); s.levels=1; s.render_levels=2; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); gente.append((o,m))
# mochila que balança junto: presa às costas por três pontos do pano
moc=bpy.data.objects.new('mochila',None); CO.objects.link(moc); mm=tecido('m_moc',(.022,.022,.024,1),.8); import bmesh; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(.30,.17,.43),verts=bm.verts); bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=5,use_grid_fill=True); 
for v in bm.verts:
    q=v.co; k=1-.35*abs(q.z/.215)**5; q.x*=1-.22*abs(q.y/.085)**3*.6; q.y*=k; q.x*=1-.18*max(0,q.z/.215)**3; q.y+= .012*math.sin(q.x*40+q.z*22)+.010*math.sin(q.z*37)
me=bpy.data.meshes.new('moc'); bm.to_mesh(me); bm.free(); me.materials.append(mm); mo=bpy.data.objects.new('moc',me); CO.objects.link(mo); mo.parent=moc; s=mo.modifiers.new('s','SUBSURF'); s.levels=1; s.render_levels=2; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); gente.append((mo,None))
raw=np.fromfile('corpo.pc2',np.uint8)[32:].view(np.float32); nv=len(bpy.data.objects['corpo'].data.vertices); PCc=raw.reshape(-1,nv,3)
def costas(i):
    i=cl(i,0,len(PCc)-1.001); k=int(i); X=PCc[k]*(1-(i-k))+PCc[k+1]*(i-k); return X
# ponto das costas: escolhido no quadro parado (ele está de costas para nós)
X0_=PCc[4]; lo,hi=X0_.min(0),X0_.max(0); alvo=np.array([(lo[0]+hi[0])/2,0,lo[2]+(hi[2]-lo[2])*.72]); d=np.hypot(X0_[:,0]-alvo[0],X0_[:,2]-alvo[2])+(X0_[:,1]>np.median(X0_[:,1]))*9; idc=np.argsort(d)[:60]; d2=np.hypot(X0_[:,0]-alvo[0],X0_[:,2]-(alvo[2]-.26))+(X0_[:,1]>np.median(X0_[:,1]))*9; idb=np.argsort(d2)[:60]; d3=np.hypot(X0_[:,0]-alvo[0]-.13,X0_[:,2]-alvo[2])+(X0_[:,1]>np.median(X0_[:,1]))*9; idl=np.argsort(d3)[:60]
def mochila(i):
    X=costas(i); c_,b_,l_=X[idc].mean(0),X[idb].mean(0),X[idl].mean(0); up=Vector(c_-b_).normalized(); lx=Vector(l_-c_); lx=(lx-up*lx.dot(up)).normalized(); ny=up.cross(lx); Mx=Matrix((lx,ny,up)).transposed(); fora=ny if True else -ny; return Matrix.Translation(Vector((c_+b_)/2)-ny*.085)@Mx.to_4x4()
# ---------- letras e clarão ----------
le,lb=mat('letras',Base_Color=(0,0,0,1),Roughness=1); nt=le.node_tree; i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath('letras.png')); em=nt.nodes.new('ShaderNodeEmission'); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mi=nt.nodes.new('ShaderNodeMixShader'); pa=nt.nodes.new('ShaderNodeMath'); pa.operation='POWER'; pa.inputs[1].default_value=2.6; nt.links.new(i.outputs['Alpha'],pa.inputs[0]); nt.links.new(pa.outputs[0],mi.inputs[0]); nt.links.new(tr.outputs[0],mi.inputs[1]); nt.links.new(em.outputs[0],mi.inputs[2]); nt.links.new(mi.outputs[0],nt.nodes['Material Output'].inputs[0])
LT=malha('letras',[(-3.4,0,.6),(3.4,0,.6),(3.4,0,3.0),(-3.4,0,3.0)],[(0,1,2,3)],le,False); u=LT.data.uv_layers.new()
for k,p in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[k].uv=p
ga,gb=mat('clarao'); nt=ga.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); gr=nt.nodes.new('ShaderNodeTexGradient'); gr.gradient_type='SPHERICAL'; pw=nt.nodes.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.0; eg=nt.nodes.new('ShaderNodeEmission'); ml=nt.nodes.new('ShaderNodeMath'); ml.operation='MULTIPLY'; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],gr.inputs[0]); nt.links.new(gr.outputs[1],pw.inputs[0]); nt.links.new(pw.outputs[0],ml.inputs[0]); nt.links.new(ml.outputs[0],eg.inputs[1]); nt.links.new(eg.outputs[0],nt.nodes['Material Output'].inputs[0]); mp.inputs['Scale'].default_value=(.125,1,.17)
CLR=malha('clarao',[(-25,1.6,-9),(25,1.6,-9),(25,1.6,12),(-25,1.6,12)],[(0,1,2,3)],ga,False)
# ---------- chão: lâmina de água preta sobre asfalto, com ondas calculadas ----------
def tex(m,arq,esc,cs='Non-Color'):
    nt=m.node_tree; g_=nt.nodes.new('ShaderNodeNewGeometry'); mp_=nt.nodes.new('ShaderNodeMapping'); mp_.inputs['Scale'].default_value=(esc,esc,esc); i_=nt.nodes.new('ShaderNodeTexImage'); i_.image=bpy.data.images.load(os.path.abspath(arq),check_existing=True); i_.image.colorspace_settings.name=cs; nt.links.new(g_.outputs['Position'],mp_.inputs[0]); nt.links.new(mp_.outputs[0],i_.inputs[0]); return i_.outputs[0]
agu,gb_=mat('chao',Base_Color=(.012,.012,.013,1),Roughness=.045,IOR=1.33); nt=agu.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); mp2=nt.nodes.new('ShaderNodeMapping'); L_=3.4; ci=Vector((pf.x,pf.y+1.12,0)); mp2.inputs['Location'].default_value=(.5-ci.x/L_,.5-ci.y/L_,0); mp2.inputs['Scale'].default_value=(1/L_,1/L_,1); on=nt.nodes.new('ShaderNodeTexImage'); on.extension='EXTEND'; on.interpolation='Cubic'; ge=nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(ge.outputs['Position'],mp2.inputs[0]); nt.links.new(mp2.outputs[0],on.inputs[0]); b1=nt.nodes.new('ShaderNodeBump'); b1.inputs['Distance'].default_value=.0060; b1.inputs['Strength'].default_value=1; nt.links.new(on.outputs[0],b1.inputs['Height'])
asf=tex(agu,'tex/cor.jpg',.62); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=230; no.inputs['Detail'].default_value=5; nt.links.new(ge.outputs['Position'],no.inputs[0]); n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=5.5; n2.inputs['Detail'].default_value=3; nt.links.new(ge.outputs['Position'],n2.inputs[0]); rp=nt.nodes.new('ShaderNodeMapRange'); rp.inputs[1].default_value=.52; rp.inputs[2].default_value=.70; nt.links.new(n2.outputs[0],rp.inputs[0]); b2=nt.nodes.new('ShaderNodeBump'); b2.inputs['Distance'].default_value=.0060; nt.links.new(rp.outputs[0],b2.inputs['Strength']); nt.links.new(asf,b2.inputs['Height']); nt.links.new(b1.outputs[0],b2.inputs['Normal']); nt.links.new(b2.outputs[0],gb_.inputs['Normal']); rr=nt.nodes.new('ShaderNodeMapRange'); rr.inputs[3].default_value=.035; rr.inputs[4].default_value=.30; nt.links.new(rp.outputs[0],rr.inputs[0]); nt.links.new(rr.outputs[0],gb_.inputs['Roughness'])
CH=malha('chao',[(-14,-12,0),(14,-12,0),(14,6,0),(-14,6,0)],[(0,1,2,3)],agu,False)
def concreto(nome,cor):
    m,b=mat(nome,Roughness=.30,Base_Color=(*cor,1)); nt=m.node_tree; c_=tex(m,'tex/piso-cor.jpg',.9,'sRGB'); hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=.38; hs.inputs['Saturation'].default_value=.6; nt.links.new(c_,hs.inputs['Color']); nt.links.new(hs.outputs[0],b.inputs['Base Color']); r_=tex(m,'tex/piso-arm.jpg',.9); q_=nt.nodes.new('ShaderNodeMath'); q_.operation='MULTIPLY'; q_.inputs[1].default_value=.42; nt.links.new(r_,q_.inputs[0]); nt.links.new(q_.outputs[0],b.inputs['Roughness']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.004; nt.links.new(c_,bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal']); return m
import bmesh
def bloco(nome,x0,x1,y0,y1,z0,z1,m,bis):
    b=bmesh.new(); bmesh.ops.create_cube(b,size=1); [setattr(v,'co',Vector((x0+(v.co.x+.5)*(x1-x0),y0+(v.co.y+.5)*(y1-y0),z0+(v.co.z+.5)*(z1-z0)))) for v in b.verts]; me=bpy.data.meshes.new(nome); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new(nome,me); CO.objects.link(o); bv=o.modifiers.new('b','BEVEL'); bv.width=bis; bv.segments=4; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); return o
GUIA=concreto('guia',(.3,.3,.3)); CALC=concreto('calcada',(.3,.3,.3)); RUA=[]
for k in range(-6,7): RUA.append(bloco('guia%d'%k,pf.x+.21+k*.80+.004,pf.x+.21+(k+1)*.80-.004,YG-.15,YG,-.1,.040,GUIA,.009))
RUA.append(bloco('calcada',pf.x-9,pf.x+9,YG-4,YG-.156,-.1,.034,CALC,.004))
# luzes da rua ao longe, fora de foco
g3=np.random.default_rng(41)
for k in range(74):
    y=g3.uniform(7,34); x=pf.x+g3.uniform(-.62,.62)*y; tipo=g3.random(); z=g3.uniform(.35,1.1) if tipo<.35 else g3.uniform(2.2,9)*y/20+1; cor=(1,.70,.38) if tipo>.62 else (1,.93,.82) if tipo>.42 else (1,.03,.02) if tipo<.2 else (1,.9,.75) if tipo<.35 else (.1,.9,.45); m,_=mat('luz%d'%k,Base_Color=(0,0,0,1)); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*cor,1); b.inputs['Emission Strength'].default_value=float(g3.uniform(5,22)); r=.05+.0035*y; v_,f_=ico(2); RUA.append(malha('luz%d'%k,v_*r+np.array([x,y,z]),f_,m))
GV,GA=[malha(n_,ico(2)[0]*.085+np.array([pf.x+dx_,7.2,1.55]),ico(2)[1],mat(n_)[0]) for n_,dx_ in(('giroV',-1.05),('giroA',-.62))]; RUA+=[GV,GA]
for o_,cor in((GV,(1,.02,.012)),(GA,(.02,.12,1))): b=o_.data.materials[0].node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=(*cor,1)
NG=1450; ONDA={'t':None}
gotch=rng.uniform(0,1,(7600,3)); gotch[:,2]=np.sort(gotch[:,2])*4.6+.20     # quando e onde cada pingo cai no chão
def ondas(ur):
    if ONDA['t'] is None or ONDA['t']>ur: ONDA.update(t=.20,h=np.zeros((NG,NG),np.float32),v=np.zeros((NG,NG),np.float32),k=0,b=0)
    h,v=ONDA['h'],ONDA['v']; dx=L_/NG; dt=1/300; yy,xx=np.mgrid[-9:10,-9:10]; ker=np.exp(-(xx**2+yy**2)/7.)-.42*np.exp(-(xx**2+yy**2)/18.); ker=ker.astype(np.float32)
    while ONDA['t']<ur:
        ONDA['t']+=dt; t=ONDA['t']; lap=np.roll(h,1,0)+np.roll(h,-1,0)+np.roll(h,1,1)+np.roll(h,-1,1)-4*h; v+=(.36**2/dx**2*dt)*lap; v*=.9925; h+=v*dt
        while ONDA['k']<len(gotch) and gotch[ONDA['k'],2]<t:
            g=gotch[ONDA['k']]; ONDA['k']+=1; X,Y=int(12+g[0]*(NG-25)),int(12+g[1]*(NG-25)); h[Y-9:Y+10,X-9:X+10]-=ker*.34
        if t>U0:                          # as duas bordas da lata abrem a água por onde passam
            p,q_=pose(t); a_=q_@Vector((0,0,1)); vv=(pose(t+.004)[0]-p).length/.004
            if p.z<.05 and vv>.04:
                for s_ in(-.0925,.059):
                    c_=p+a_*s_; X,Y=int((c_.x-ci.x)/L_*NG+NG/2),int((c_.y-ci.y)/L_*NG+NG/2)
                    if 9<X<NG-10 and 9<Y<NG-10: h[Y-9:Y+10,X-9:X+10]-=ker*.10*min(1,vv)
        for b in IMP[ONDA['b']:]:
            if b<t:
                p,_=pose(b); X=int((p.x-ci.x)/L_*NG+NG/2); Y=int((p.y-ci.y)/L_*NG+NG/2); y2,x2=np.mgrid[-40:41,-40:41]; k2=np.exp(-(x2**2+y2**2)/260.); h[max(0,Y-40):Y+41,max(0,X-40):X+41]-=(k2*(1.1 if ONDA['b']==0 else .5)).astype(np.float32)[:h[max(0,Y-40):Y+41,max(0,X-40):X+41].shape[0],:h[max(0,Y-40):Y+41,max(0,X-40):X+41].shape[1]]; ONDA['b']+=1
    return h
IMG=bpy.data.images.new('onda',NG,NG,float_buffer=True,alpha=False); IMG.colorspace_settings.name='Non-Color'; on.image=IMG
# ---------- respingos ----------
SP=[]   # (t0, origem, velocidades, raios)
def leque(t0,p,nq,vr,vu,r0,r1,nrm=(0,0,1),seedd=0):
    g=np.random.default_rng(seedd); n_=Vector(nrm).normalized(); a1=n_.orthogonal().normalized(); a2=n_.cross(a1); an=g.uniform(0,2*np.pi,nq); R=g.uniform(*vr,nq); U=g.uniform(*vu,nq); W=np.outer(np.cos(an)*R,a1)+np.outer(np.sin(an)*R,a2)+np.outer(U,n_); O=np.array(p[:])+(np.outer(np.cos(an),a1)+np.outer(np.sin(an),a2))*(.004 if nq<40 else .030); SP.append((t0,O,W,np.exp(g.uniform(np.log(r0),np.log(r1),nq))))
for k,b in enumerate(IMP):
    p,_=pose(b); leque(b,(p.x,p.y,.002),[620,220,120,60][min(k,3)],[(.25,1.35),(.2,.9),(.15,.6),(.1,.5)][min(k,3)],[(.5,2.5),(.4,1.6),(.3,1.1),(.2,.9)][min(k,3)],.00025,[.0021,.0016,.0012,.001][min(k,3)],seedd=100+k)
def perto(g):
    x,y=ci.x+(g[0]-.5)*L_,ci.y+(g[1]-.5)*L_; p=pose(g[2])[0]; return abs(x-p.x)<.42 and -.5<y-p.y<.9
near=[g for g in gotch if perto(g)]
uu=U0+.10
while uu<U1:                             # borrifo fino das bordas enquanto rola
    p,q_=pose(uu); vv=(pose(uu+.004)[0]-p)/.004; a_=q_@Vector((0,0,1)); k_=int(uu*1000)
    if p.z<.045 and vv.length>.12:
        for s_ in(-.0925,.059): c_=p+a_*s_; leque(uu,(c_.x,c_.y,.002),max(1,int(4*vv.length)),(.03,.22*vv.length+.03),(.12*vv.length,.75*vv.length),.00018,.0009,tuple((Vector((0,0,1))-vv*.35).normalized()),k_+int(s_*1000))
    uu+=.011
for k,g in enumerate(near): leque(g[2],(ci.x+(g[0]-.5)*L_,ci.y+(g[1]-.5)*L_,.001),7,(.05,.28),(.35,1.0),.0002,.0007,seedd=300+k)
g_=np.random.default_rng(77); EV=np.arange(.42,4.6,.036); EV=EV+g_.uniform(-.014,.014,len(EV))
PIN=[]
for k,e in enumerate(EV):                # pingos que batem na própria lata
    p,q0=pose(e); a_=q0@Vector((0,0,1)); up=Vector((0,0,1)); nr=(up-a_*up.dot(a_)); nr=nr.normalized() if nr.length>.1 else up; ph=g_.uniform(-.75,.75); nr=(Quaternion(a_,ph)@nr); po=p+a_*g_.uniform(-.075,.05)+nr*.0330; leque(e,po,26,(.12,.62),(.25,1.15),.00018,.0007,nr,500+k); PIN.append((e,po))
RES=[None]
def com_luz(*k):
    o=malha(*k); SEMCHAO.objects.link(o); return o
def respingos(ur):
    if RES[0]: bpy.data.objects.remove(RES[0]); RES[0]=None
    dt=.5/FPS*max(1e-4,(real(S.frame_current+.5)-real(S.frame_current-.5))*FPS); C,E,D=[],[],[]
    for t0,O,W,R in SP:
        s=ur-t0
        if s<=0 or s>.62: continue
        X=O+W*s; X[:,2]-=4.905*s*s; vv=W.copy(); vv[:,2]-=9.81*s; m_=X[:,2]>.0006
        if not m_.any(): continue
        C.append(X[m_]); E.append(R[m_]); D.append(vv[m_])
    for e,po in PIN:                     # a gota antes de bater
        s=e-ur
        if 0<s<.05: C.append(np.array([po-VC*s])); E.append(np.array([.0019])); D.append(np.array([VC[:]]))
    if not C: return
    C,E,D=np.concatenate(C),np.concatenate(E),np.concatenate(D); sp=np.linalg.norm(D,axis=1); w=D/np.maximum(sp,1e-6)[:,None]; a1=np.cross(w,[.3,.5,.81]); a1/=np.linalg.norm(a1,axis=1)[:,None]; a2=np.cross(w,a1); es=np.stack([E,E,np.maximum(E*1.05,E+sp*dt*.5)],1); RES[0]=com_luz('respingo',*junta(C,es,I2 if len(C)<2500 else I1,np.stack([a1,a2,w],2)),agua)
# coroa de água na primeira batida
COR=[None]
def coroa(ur):
    if COR[0]: bpy.data.objects.remove(COR[0]); COR[0]=None
    s=ur-IMP[0]
    if s<=.0015 or s>.115: return
    p,_=pose(IMP[0]); k=s/.115; nA,nB=220,14; r0=.030+.62*s**.72*.50; alt=max(0,1.55*s-4.9*s*s*1.9)*(1-k*k*.55); g=np.random.default_rng(9); fa=g.uniform(0,6.28,6); A=np.linspace(0,2*np.pi,nA,endpoint=False); on_=sum(np.sin(A*m+fa[j])*w for j,(m,w) in enumerate(((5,.22),(9,.20),(14,.18),(21,.16),(33,.12),(3,.12)))); hh=alt*(1+on_*.85*min(1,s/.02)); V=[]
    for j in range(nB):
        z=j/(nB-1); rr_=r0*(1+.34*z**1.6)+.0; V+= [(p.x+math.cos(a_)*(rr_*.85+.060),p.y+math.sin(a_)*rr_*.95,max(0,hh[i_])*z) for i_,a_ in enumerate(A)]
    F=[(j*nA+i_,j*nA+(i_+1)%nA,(j+1)*nA+(i_+1)%nA,(j+1)*nA+i_) for j in range(nB-1) for i_ in range(nA)]; o=com_luz('coroa',V,F,agua); so=o.modifiers.new('g','SOLIDIFY'); so.thickness=.0011*(1-.6*k); su_=o.modifiers.new('s','SUBSURF'); su_.levels=su_.render_levels=1; COR[0]=o
# ---------- luz ----------
def area(nome,s,sy=None):
    L=bpy.data.lights.new(nome,'AREA'); L.shape='RECTANGLE'; L.size=s; L.size_y=sy or s; o=bpy.data.objects.new(nome,L); CO.objects.link(o); o.visible_camera=False; return o
mira=lambda o,p:setattr(o,'rotation_euler',(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler())
VM,AZ,KY,PO=area('verm',1.6,.5),area('azul',1.6,.5),area('chave',1.4),area('poste',.5); VM.data.color=(1,.012,.008); AZ.data.color=(.015,.09,1); KY.data.color=(.80,.90,1); PO.data.color=(1,.90,.78)
SEMCHAO=bpy.data.collections.new('sem_chao')
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.name!='chao' and o.name[:4] not in('guia','calc'): SEMCHAO.objects.link(o)
SOCHAO=bpy.data.collections.new('so_chao'); SOCHAO.objects.link(CH); [SOCHAO.objects.link(o) for o in RUA if o.name[:4] in('guia','calc')]
for o in(VM,AZ,KY,PO): o.light_linking.receiver_collection=SEMCHAO
FV,FA,FB=area('fv',.10,.16),area('fa',.10,.16),area('fb',.05,.05); FV.data.color=VM.data.color; FA.data.color=AZ.data.color; FB.data.color=(1,.86,.66)
for o in(FV,FA,FB): o.light_linking.receiver_collection=SOCHAO
RV,RA=area('rv',.5,1.8),area('ra',.5,1.8); RV.data.color=VM.data.color; RA.data.color=AZ.data.color
S.world=bpy.data.worlds.new('w'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam')); CO.objects.link(cam); S.camera=cam; cam.data.sensor_width=36; cam.rotation_mode='QUATERNION'
# câmera na mão de alguém agachado: segue com atraso, por isso a lata se aproxima e se afasta
def media(fun,f,lar=9):
    w=[(fun(f+d),math.exp(-(d/lar)**2*2)) for d in range(-2*lar,lar+1)]; k=sum(x[1] for x in w); return sum((p*q for p,q in w),Vector())/k
def lugar(f): MODO[0]='B'; f=cl(f,fR,fD-1); return pose(real(f)-CAI)[0]
def eixo_(f): MODO[0]='B'; f=cl(f,fR,fD-1); return pose(real(f)-CAI)[1]@Vector((0,0,1))
def camera(f):
    t=tq(f); ur=real(f)-CAI; tr=Vector((.0016*math.sin(t*2.1)+.0008*math.sin(t*5.3),.001*math.sin(t*1.7),.0014*math.sin(t*2.7)+.0006*math.sin(t*6.1)))
    if f<fB:
        Wd=8.6; h=math.tan(math.radians(17)); return Vector((.16+.02*math.sin(t*1.7),-Wd*9/16/2/h,1.40+.012*math.sin(t*2.3))),Vector((.16+.012*math.sin(t*1.3),0,1.40)),36/(2*h*16/9),5.6,7.2
    if f<fR:                             # perto do chão, esperando a lata chegar
        MODO[0]='B'; k=(t-CB)/(CR-CB); p=pose(U0)[0]; c=Vector((p.x-.10,p.y-.60,.075)); return c+tr,Vector((p.x+.0,p.y,mx(.088,.062,su(.3,1,k)))),44,3.2,(p-c).length-.03
    if f<fD:
        p=lugar(f); m_=media(lugar,f); e=media(eixo_,f,14); e=Vector((e.x,e.y,0)).normalized(); fr=Vector((e.y,-e.x,0)); fr=fr if fr.y<0 else -fr; r=.375; c=m_+fr*r*math.cos(EL_C)+Vector((0,0,r*math.sin(EL_C)-.004)); al=p.lerp(m_,.45)+e*-.012+Vector((0,0,.010)); return c+tr,al,48,4.0,(c-p).length-.028
    MODO[0]='D'; k=(t-CD)/(25.4-CD); p=pose(ur)[0]; al=Vector((mx(p.x,pf.x,.35),mx(p.y,pf.y,mx(.22,1,su(.1,.6,k))),.03))-Vector((.015,0,0)); r=mx(.60,.37,su(.05,1,k)); el=mx(math.radians(24),EL_D,su(.05,.8,k)); c=al+Vector((.02*(1-k),-math.cos(el)*r,math.sin(el)*r)); return c+tr,al,46,mx(3.4,4.5,k),(c-p).length-.03
def X_(t):
    u=t-16.2; return 2.62 if u<.6333 else 2.62-.572-(u-.6333)*5.84
def por_quadro(f):
    t=tq(f); ur=real(f)-CAI; A,B,C=f<fB,fB<=f<fD,f>=fD; M_='A' if A else 'B'; ini=1 if A else fB if f<fR else fR if B else fD; fim=fB-1 if A else fR-1 if f<fR else fD-1 if B else N+2
    # estado animado com chaves nos vizinhos, para o borrão de movimento sair certo
    for g in(f-1,f,f+1):
        dentro=ini<=g<=fim
        u=real(g)-CAI if dentro else ur-(real(2*f-g)-CAI-ur)
        MODO[0]=M_; p,q=pose(max(0,u)); lata.location=p; lata.rotation_quaternion=q; lata.keyframe_insert('location',frame=g); lata.keyframe_insert('rotation_quaternion',frame=g)
        i=(CAI+u-T0)*FPS
        for o,m in gente:
            if m: m.eval_frame=cl(i,0,len(PCc)-1.01); m.keyframe_insert('eval_frame',frame=g)
        Mx=mochila(i); moc.rotation_mode='QUATERNION'; moc.location=Mx.translation; moc.rotation_quaternion=Mx.to_quaternion(); moc.keyframe_insert('location',frame=g); moc.keyframe_insert('rotation_quaternion',frame=g)
        for c_ in(ch1,ch2,ch3): c_.location=VC*(u if c_ is None else u-(14.4-CAI) if c_ is ch1 else u-.36); c_.keyframe_insert('location',frame=g)
        cp,ca,le_,fs,fo=camera(g if dentro else f); cam.location=cp; cam.rotation_quaternion=(ca-cp).to_track_quat('-Z','Y'); cam.keyframe_insert('location',frame=g); cam.keyframe_insert('rotation_quaternion',frame=g)
    for ob in[lata,moc,cam,ch1,ch2,ch3]+[]:
        for fc in curvas(ob): 
            for k in fc.keyframe_points: k.interpolation='LINEAR'
    cp,ca,le_,fs,fo=camera(f); cam.data.lens=le_; cam.data.dof.use_dof=not A; cam.data.dof.aperture_fstop=fs; cam.data.dof.focus_distance=fo
    lata.hide_render=False
    for o in pcs+[G]: o.hide_render=t<CAI
    for o,_ in gente: o.hide_render=not A or t<14.9
    LT.hide_render=not A; CLR.hide_render=not A; ch1.hide_render=not A; ch2.hide_render=True; ch3.hide_render=A; CH.hide_render=A
    for o in RUA: o.hide_render=A
    MODO[0]=M_
    # giroflex: vermelho e azul alternando; na câmera lenta, a luz também desacelera
    fr=1.6; F_=t*2*math.pi*fr if A else CB*2*math.pi*fr+(t-CB)*2*math.pi*(.62 if B else .85); vm=max(0,math.sin(F_))**1.3; az=max(0,-math.sin(F_))**1.3
    for o in(RV,RA,FV,FA,FB): o.data.energy=0
    for o in(VM,AZ,KY,PO,RV,RA,FV,FA,FB): o.visible_camera=False
    KY.visible_glossy=not B
    if A:
        xc=mx(11,-11,cl((t-15.4)/2.6)); per=1/(1+(xc/6.5)**2); on_=su(14.4,16.0,t); cx=lambda k:Vector((xc+k,-3.0,1.5)); VM.location=cx(.5); AZ.location=cx(-.5); mira(VM,(xc*.35,-.6,1.1)); mira(AZ,(xc*.35,-.6,1.1)); e=on_*(.25+per)*1500; VM.data.energy=vm*e*.26; AZ.data.energy=az*e*.36; xr=mx(X_(real(f))+2.3,X_(real(f))-2.3,cl((t-15.9)/1.3)); RV.location=(xr,1.7,1.7); RA.location=(2*X_(real(f))-xr,1.9,1.5); mira(RV,(X_(real(f)),-.75,1.0)); mira(RA,(X_(real(f)),-.75,1.0)); RV.data.energy=on_*(.35+per)*vm*5200; RA.data.energy=on_*(.35+per)*az*6500; KY.data.energy=0; PO.data.energy=0
        pu=cl((vm+az*.9)*min(1,per*1.25)*on_); a0=az/(vm+az+1e-4); col=[mx(.96,mx(1,.10,a0),pu),mx(.96,mx(.06,.24,a0),pu),mx(.95,mx(.05,1,a0),pu)]; em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=5.5; eg.inputs[0].default_value=(mx(1,.012,a0),mx(.014,.07,a0),mx(.010,1,a0),1); ml.inputs[1].default_value=.16*(vm+az)*per*on_; mp.inputs['Location'].default_value=(-xc*.42*.125,0,-1.2*.17)
    elif B:
        for o_,e_ in((GV,vm),(GA,az)): o_.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=2+e_*150
        gente_fora=1
        p=pose(ur)[0]; VM.location=p+Vector((-.95,.35,.30)); AZ.location=p+Vector((.95,.40,.10)); VM.data.size=AZ.data.size=.55; VM.data.size_y=AZ.data.size_y=.9; mira(VM,p); mira(AZ,p); VM.data.energy=3+vm*34; AZ.data.energy=5+az*62; KY.location=p+Vector((-.35,-.75,.95)); KY.data.size=KY.data.size_y=.5; mira(KY,p); KY.data.energy=9; PO.location=p+Vector((.15,.9,1.1)); mira(PO,p); PO.data.energy=14; FV.location=(p.x-.7,2.4,.55); FA.location=(p.x+.6,2.7,.5); FB.location=(p.x+.05,4.2,2.6); [mira(o,(p.x,-1.2,0)) for o in(FV,FA,FB)]; FV.data.energy=(.6+vm*5)*.05; FA.data.energy=(.9+az*8)*.05; FB.data.energy=.25; a0=az/(vm+az+1e-4); em.inputs[0].default_value=(mx(1,.35,a0),mx(.45,.5,a0),mx(.42,1,a0),1); em.inputs[1].default_value=.28; eg.inputs[0].default_value=(mx(1,.012,a0),mx(.014,.07,a0),mx(.010,1,a0),1); ml.inputs[1].default_value=.05*(vm+az); mp.inputs['Location'].default_value=(-1.6*.125,0,-.8*.17)
    else:
        k=(t-CD)/(25.4-CD); q=mx(1,.52,su(.25,.75,k)); VM.location=pf+Vector((-1.15,.75,.42)); AZ.location=pf+Vector((1.15,.70,.36)); VM.data.size=AZ.data.size=.7; VM.data.size_y=AZ.data.size_y=.5; mira(VM,pf); mira(AZ,pf); VM.data.energy=(2+vm*34)*q; AZ.data.energy=(3+az*60)*q; KY.location=pf+nf*.55+Vector((-.25,0,1.0)); KY.data.size=KY.data.size_y=.6; mira(KY,pf); KY.data.energy=mx(9,13,su(.2,.8,k)); KY.location=pose(ur)[0]+Vector((-.25,-.55,1.0)); mira(KY,pose(ur)[0]); PO.location=pose(ur)[0]+Vector((.2,1.1,1.3)); mira(PO,pf); PO.data.energy=20; FV.location=(pf.x-.75,2.3,.62); FA.location=(pf.x+.62,2.6,.55); FB.location=(pf.x+.10,4.2,2.4); alto=su(.3,.75,k); FV.location=FV.location.lerp(Vector((pf.x-1.0,pf.y+1.75,1.55)),alto); FA.location=FA.location.lerp(Vector((pf.x+.95,pf.y+1.85,1.50)),alto); FB.location=FB.location.lerp(Vector((pf.x-.1,pf.y+2.1,2.3)),alto); [mira(o,(pf.x,pf.y,0)) for o in(FV,FA,FB)]; FV.data.size=FA.data.size=mx(.10,.55,alto); FV.data.size_y=FA.data.size_y=mx(.16,.30,alto); FB.data.size=mx(.05,.9,alto); FB.data.size_y=mx(.05,.10,alto); FV.data.energy=(.8+vm*7)*mx(1,.9,k); FA.data.energy=(1.1+az*11)*mx(1,.9,k); FB.data.energy=mx(7,6,alto)
    if B or C:
        h=ondas(max(.22,ur)); px=np.ones((NG*NG,4),np.float32); px[:,:3]=(h.ravel()*.5+.5)[:,None]; IMG.pixels.foreach_set(px.ravel()); IMG.update()
    S.frame_set(f); respingos(ur); coroa(ur)
def curvas(o):
    ad=o.animation_data; ac=ad.action
    try: return list(ac.fcurves)
    except AttributeError: return [fc for l in ac.layers for s in l.strips for b in s.channelbags for fc in b.fcurves]
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; R.resolution_x=a.larg; R.resolution_y=a.larg*9//16; S.cycles.samples=a.am; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.02; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=9; S.cycles.transmission_bounces=7; S.cycles.transparent_max_bounces=12; S.cycles.caustics_refractive=False; S.cycles.caustics_reflective=False; S.cycles.sample_clamp_indirect=4; S.cycles.sample_clamp_direct=12
R.use_motion_blur=True; R.motion_blur_shutter=.5; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGB'; R.use_persistent_data=False; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; os.makedirs('saida',exist_ok=True)
fs=[int(x) for x in a.q.split(',')] if a.q else [f for f in range(1,N+1) if (f-1)%a.de==a.parte]
for f in fs:
    t=time.time(); por_quadro(f); t1=time.time(); R.filepath=os.path.abspath(f'saida/q{f:04d}.png'); bpy.ops.render.render(write_still=True); print('QUADRO',f,'monta',round(t1-t,1),'rende',round(time.time()-t1,1),flush=True)
