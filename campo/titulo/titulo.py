# TÍTULO: CRIME HEDIONDO levado a bala, 24 quadros por segundo. Tudo em milímetros reais, cena em decímetros (1 unidade = 100 mm). Asen Studios.
# Letras de 38,7 mm de altura, a mesma de uma cápsula 7,62x39: ela cabe exatamente no lugar do I.
import bpy,bmesh,os,math,json,time,argparse,numpy as np
from mathutils import Vector,Quaternion,Matrix
ap=argparse.ArgumentParser(); ap.add_argument('--parte',type=int,default=0); ap.add_argument('--de',type=int,default=1); ap.add_argument('--q',default=''); ap.add_argument('--larg',type=int,default=1920); ap.add_argument('--am',type=int,default=64); a=ap.parse_args()
FPS=24; N=216; mm=.01
cl=lambda x,p=0,q=1:min(q,max(p,x)); su=lambda p,q,x:(lambda k:k*k*(3-2*k))(cl((x-p)/(q-p))); mx=lambda p,q,k:p+(q-p)*k
# MONTAGEM: A plano aberto, letras surgem | B macro, a bala chega no I em câmera lentíssima | C aberto, o segundo tiro, seco | D rente ao chão, a cápsula cai na poça | E aberto, as duas param em pé
CB,CC,CD_,CE=1.875,3.5417,4.5417,6.0417; T1=CB; BATE=2.46; T2=3.60
fB,fC,fD_,fE=[int(round(x*FPS))+1 for x in(CB,CC,CD_,CE)]
def plano(f): return 'A' if f<fB else 'B' if f<fC else 'C' if f<fD_ else 'D' if f<fE else 'E'
def uA(t,p): return -1. if p=='A' else (t-BATE)*mx(.034,.016,su(BATE,CC,t)) if p=='B' else .22+(t-CC)*.42 if p=='C' else .75+(t-CD_)*.1 if p=='D' else 1.2+(t-CE)
def uB(t,p): return -1. if p in'AB' else (t-T2)*.34 if p=='C' else .42+(t-CD_)*.10 if p=='D' else .9+(t-CE)
CH0=5.02                                 # a cápsula toca a poça
def uC(t,p):
    if p in'ABC': return 0.
    if p=='D': d=t-CH0; return .5+d*(.095 if d<0 else .095+.030*d)
    d=t-CE; return .632+d*.44+.09*d*d if d<1.2 else .632+1.2*.44+.09*1.44+(d-1.2)*.66
rng=np.random.default_rng(4)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; CO=S.collection; S.render.fps=FPS
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
def mat(nome,**k):
    m=bpy.data.materials.new(nome); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    for n,v in k.items(): b.inputs[n.replace('_',' ')].default_value=v
    return m,b
def relevo(m,b,esc,forca,dist,det=8,rug=None):
    nt=m.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=esc; no.inputs['Detail'].default_value=det; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=forca; bp.inputs['Distance'].default_value=dist; nt.links.new(tc.outputs['Object'],no.inputs[0]); nt.links.new(no.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    if rug: mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value,mr.inputs[4].default_value=rug; nt.links.new(no.outputs[0],mr.inputs[0]); nt.links.new(mr.outputs[0],b.inputs['Roughness'])
    return no
def foto(m,b,pasta,esc,mundo=True,claro=1,sat=1,forca=1,rug=1,contr=1):   # material de foto escaneada (CC0, Poly Haven), projetado de caixa
    nt=m.node_tree; L=nt.links; g=nt.nodes.new('ShaderNodeNewGeometry'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/esc,)*3; L.new(g.outputs['Position'],mp.inputs[0]) if mundo else L.new(nt.nodes.new('ShaderNodeTexCoord').outputs['Object'],mp.inputs[0]); T={}
    for n in('cor','normal','arm'):
        i=nt.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(f'tex/{pasta}/{n}.jpg'),check_existing=True); i.projection='BOX'; i.projection_blend=.25; L.new(mp.outputs[0],i.inputs[0]); T[n]=i
        if n!='cor': i.image.colorspace_settings.name='Non-Color'
    h=nt.nodes.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=claro; bc=nt.nodes.new('ShaderNodeBrightContrast'); bc.inputs['Contrast'].default_value=contr-1; L.new(T['cor'].outputs[0],h.inputs['Color']); L.new(h.outputs[0],bc.inputs[0]); L.new(bc.outputs[0],b.inputs['Base Color'])
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=forca; bp.inputs['Distance'].default_value=.006; L.new(T['cor'].outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    sp=nt.nodes.new('ShaderNodeSeparateColor'); L.new(T['arm'].outputs[0],sp.inputs[0]); return T,sp,bp,bc
gesso,gb=mat('gesso',Roughness=.72); foto(gesso,gb,'piso',1.5,True,2.7,.28,1.0,1,1.15)
gesso2,g2=mat('gesso2',Roughness=.72); foto(gesso2,g2,'piso',1.5,False,2.7,.28,1.0,1,1.15)
miolo,mb=mat('miolo',Roughness=.95); foto(miolo,mb,'piso',.6,False,1.6,.25,1.0)
# ---------- letras ----------
ALT=.387; fonte=bpy.data.fonts.load(os.path.abspath('logo.ttf')); ESP=.052
def letra(c):
    cu=bpy.data.curves.new(c,'FONT'); cu.body=c; cu.font=fonte; cu.size=1; cu.extrude=0; cu.resolution_u=10; o=bpy.data.objects.new(c,cu); CO.objects.link(o); bpy.context.view_layer.update(); return o,cu
prov,cu=letra('H'); bpy.context.view_layer.update(); hcap=prov.dimensions.y; esc=ALT/hcap; bpy.data.objects.remove(prov)
from bpy import data as D
TXT='CRIME HEDIONDO'; x=0.; pos=[]; objs=[]; EM=ALT/.8
from json import load
AV=load(open('avancos.json'))
for c in TXT:
    if c==' ': x+=.115; continue
    pos.append((c,x)); x+=AV[c]*EM+.004
tot=x-.004; IS=[]
for c,px in pos:
    px-=tot/2
    if c=='I': IS.append(px+0.115*EM); continue
    o,cu=letra(c); cu.size=esc; cu.extrude=ESP/2; cu.bevel_depth=.0022; cu.bevel_resolution=2; cu.materials.append(gesso); o.rotation_euler=(math.pi/2,0,0); o.location=(px,0,0); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); me=D.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); D.objects.remove(o); o=D.objects.new('letra',me); me.materials.clear(); me.materials.append(gesso); CO.objects.link(o); objs.append(o)
print('largura',tot,'Is',IS)
# ---------- os dois Is, já partidos em cacos (Voronoi) e montados no lugar ----------
LI=0.15*EM
def cacos(cx,zi,n,seed):
    g=np.random.default_rng(seed); P=np.column_stack([g.uniform(-LI/2,LI/2,n),g.uniform(-ESP/2,ESP/2,n),np.clip(np.where(g.random(n)<.6,g.normal(zi,.055,n),g.uniform(0,ALT,n)),.003,ALT-.003)]); L=[]
    for i in range(n):
        b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=(LI,ESP,ALT),verts=b.verts); bmesh.ops.translate(b,vec=(0,0,ALT/2),verts=b.verts)
        for f in b.faces: f.material_index=0
        for j in np.argsort(((P-P[i])**2).sum(1))[1:26]:
            m_=(P[i]+P[j])/2; no=P[j]-P[i]; r=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=m_,plane_no=no,clear_outer=True); ed=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
            if ed:
                q=bmesh.ops.contextual_create(b,geom=ed)
                for f in q.get('faces',[]): f.material_index=1
        if len(b.verts)<4: b.free(); continue
        bmesh.ops.recalc_face_normals(b,faces=b.faces); c_=sum((v.co for v in b.verts),Vector())/len(b.verts); vol=b.calc_volume(signed=False); bmesh.ops.translate(b,vec=-c_,verts=b.verts); me=D.meshes.new('caco'); b.to_mesh(me); b.free(); me.materials.append(gesso2); me.materials.append(miolo); o=D.objects.new('caco',me); CO.objects.link(o); o.rotation_mode='QUATERNION'; L.append([o,Vector((cx+c_.x,c_.y,c_.z)),vol])
    return L
Z=[.235,.205]; DIRB=[Vector((-.80,.60,-.015)).normalized(),Vector((-.955,.265,.02)).normalized()]
CAC=[]
for k in(0,1):
    imp=Vector((IS[k]+LI*.2,-ESP/2,Z[k])); g=np.random.default_rng(20+k)
    for o,c,vol in cacos(IS[k],Z[k],150,60+k):
        d=c-imp; r=d.length; v=d.normalized()*float(1.0/(.18+r*5.5))*1.0+DIRB[k]*float(3.4*math.exp(-r*9))+Vector((g.normal(0,.35),g.normal(0,.55),g.normal(.35,.35))); v*=4.6; ax=Vector(g.normal(0,1,3)).normalized(); w_=g.uniform(6,46)*(1+.6/(r*9+.3)); ray=max(.006,(vol*.24)**(1/3)); CAC.append((o,c,v,ax,w_,ray,k,g.uniform(.16,.34)))
GR=98.1                                                              # gravidade em dm/s2 (9,81 m/s2)
def voo(c,v,ray,rest,u,kk):               # queda com quiques, arrasto no chão
    if u<=0: return c.copy(),0.
    p=c.copy(); vz=v.z; t=0.; vx,vy=v.x,v.y; giro=0.; k=1.
    for _ in range(9):
        disc=vz*vz+2*GR*max(0,p.z-ray); tt=(vz+math.sqrt(max(0,disc)))/GR
        if t+tt>=u: dt=u-t; return Vector((p.x+vx*dt,p.y+vy*dt,p.z+vz*dt-.5*GR*dt*dt)),giro+dt*k
        p=Vector((p.x+vx*tt,p.y+vy*tt,ray)); t+=tt; giro+=tt*k; vz=(GR*tt-vz)*rest; vx*=.55; vy*=.55; k*=.45
        if vz<.35: break
    dt=u-t; s=.02*(1-math.exp(-dt/.02)); return Vector((p.x+vx*s,p.y+vy*s,ray)),giro+k*s
def limpa(p,k,u):                         # nada fica no caminho de onde a cápsula vai parar
    d=Vector((p.x-IS[k],p.y,0)); L=d.length; m=su(.03,.12,u)*su(.05,.0,p.z); return p+(d/L if L>1e-4 else Vector((1,0,0)))*max(0,.10-L)*m
# poeira: grãos finos que saem do furo, freiam no ar e descem devagar
def grao(k,n,seed):
    g=np.random.default_rng(seed); V=g.normal(0,1,(n,3)); V/=np.linalg.norm(V,axis=1)[:,None]; V=V*(g.random(n)**1.6*13)[:,None]+np.array(DIRB[k])*(g.random(n)**2*22)[:,None]*np.where(g.random(n)<.72,1,-.55)[:,None]; return V,np.exp(g.normal(-6.7,.55,n)),g.uniform(.008,.030,n)
PO=[grao(0,2600,5),grao(1,2600,6)]
po_,pb=mat('po',Base_Color=(.86,.83,.78,1),Roughness=1); ob_po=[None,None]; ico=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1.]]); icf=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
_b=bmesh.new(); bmesh.ops.create_icosphere(_b,subdivisions=1,radius=1); GV=np.array([x.co[:] for x in _b.verts]); GF=np.array([[y.index for y in x.verts] for x in _b.faces]); _b.free()
_q=np.random.default_rng(8); GVAR=[GV*_q.uniform(.55,1.25,(len(GV),1))*_q.uniform(.6,1.2,3) for _ in range(24)]; GQ=np.linalg.qr(_q.normal(0,1,(2600,3,3)))[0]; GI=_q.integers(0,24,2600)      # grão de pedra quebrada, nenhum igual ao vizinho
def poeira(k,u):
    if ob_po[k]: o=ob_po[k]; me=o.data; D.objects.remove(o); D.meshes.remove(me); ob_po[k]=None
    if u<=0 or u>1.2: return
    V,R,tau=PO[k]; P=np.array([IS[k],0,Z[k]])+V*(tau*(1-np.exp(-u/tau)))[:,None]; P[:,2]-=2.2*np.maximum(0,u-.02)*(R/.0012); vivo=P[:,2]>.002; P,R2=P[vivo],R[vivo]*(1-su(.25,1.1,u)*.75)
    if not len(P): return
    ii=np.nonzero(vivo)[0]; gv=np.array(GVAR)[GI[ii]]; X=(np.einsum('nij,nkj->nki',GQ[ii],gv)*R2[:,None,None]*1.15+P[:,None]).reshape(-1,3); F=(GF[None]+np.arange(len(P))[:,None,None]*len(GV)).reshape(-1,3); me=D.meshes.new('po'); me.from_pydata(X.tolist(),[],F.tolist()); me.materials.append(po_); o=D.objects.new('po',me); CO.objects.link(o); ob_po[k]=o
# ---------- cápsula 7,62x39 deflagrada, medidas reais em mm ----------
def torno(nome,pf,m,seg=128):
    V=[(r*mm*math.cos(2*math.pi*i/seg),r*mm*math.sin(2*math.pi*i/seg),z*mm) for r,z in pf for i in range(seg)]; F=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(len(pf)-1) for i in range(seg)]; me=D.meshes.new(nome); me.from_pydata(V,[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=D.objects.new(nome,me); CO.objects.link(o); s=o.modifiers.new('e','EDGE_SPLIT'); s.split_angle=math.radians(38); return o
lat,lb=mat('latao',Base_Color=(.86,.60,.26,1),Metallic=1,Roughness=.24); nt=lat.node_tree; relevo(lat,lb,26,.10,.002,6,(.17,.36)); tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Object'],sx.inputs[0]); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[2].default_value=.387; nt.links.new(sx.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],cr.inputs[0]); e=cr.color_ramp.elements; e[0].color=(.83,.57,.24,1); e[1].color=(.10,.075,.06,1); e[1].position=1.0
for p,c in((.70,(.86,.60,.27,1)),(.80,(.62,.40,.28,1)),(.87,(.42,.36,.40,1)),(.95,(.45,.31,.18,1))): q=e.new(p); q.color=c       # a boca azula e escurece com o fogo
nt.links.new(cr.outputs[0],lb.inputs['Base Color'])
PF=[(0,.9),(2.55,.9),(2.62,.35),(2.9,.35),(3.0,0),(5.35,0),(5.67,.3),(5.67,1.45),(5.03,1.6),(5.03,2.45),(5.62,3.3),(5.60,6),(5.04,30.5),(4.95,30.9),(4.36,32.9),(4.31,33.3),(4.30,38.5),(4.22,38.7),(3.98,38.7),(3.94,38.5),(3.94,33.4),(4.6,30.4),(5.1,6),(0,5)]
CAPS=[]
for k in(0,1): o=torno('capsula',PF,lat); o.rotation_mode='QUATERNION'; CAPS.append(o)
L_,R_=.387,.0567
UB=[.50,.80]                                           # primeira batida de cada uma
Hq=[(.20,.050),(.055,.022),(.010,.006)]                              # altura dos quiques (dm)
Hq=[.20,.055,.010]; Dq=[2*math.sqrt(2*h/GR) for h in Hq]
CT=[]                                                                # instantes de contato, para o som
for k in(0,1): c=[UB[k]]; [c.append(c[-1]+d) for d in Dq]; CT.append(c)
def capsula(k,u):
    s=1 if k==0 else -1; c=CT[k]; az=(.55,2.4)[k]; th1=math.radians(52)
    if u<c[0]: d=u-c[0]; th=th1-58*d; alt=-GR*.5*d*d-d*22; of=Vector((.62*s*-d*4.2,-1.9*-d,0)); quique=alt
    elif u<c[1]: q=(u-c[0])/Dq[0]; th=mx(th1,math.radians(-360+17),q); quique=4*Hq[0]*q*(1-q); of=Vector((0,0,0))
    elif u<c[2]: q=(u-c[1])/Dq[1]; th=mx(math.radians(17),math.radians(-11),q); quique=4*Hq[1]*q*(1-q); of=Vector((0,0,0))
    elif u<c[3]: q=(u-c[2])/Dq[2]; th=math.radians(mx(-11,-8,q)); quique=4*Hq[2]*q*(1-q); of=Vector((0,0,0))
    else:                                                            # gira na borda da base cada vez mais depressa, até parar em pé
        d=u-c[3]; q=cl(d/.62); th=math.radians(-8)*(1-q)**1.35; quique=0; of=Vector((0,0,0)); az+=s*(26*d+30*d*d)*(1 if q<1 else 0)
    # desvio que some a cada quique, para terminar exatamente no lugar do I
    lon=.17*(1-su(c[0]-.10,c[1],u))+.035*(1-su(c[1],c[3],u)); of+=Vector((s*lon,-.55*lon,0)); ei=Vector((math.cos(az),math.sin(az),0)); q=Quaternion(ei,th)@Quaternion((0,0,1),.8*k+u*2.2*max(0,1-u/1.2)); sen,co=abs(math.sin(th)),math.cos(th)
    zc=abs(co)*L_/2+sen*R_; ctr=Vector((IS[k],0,zc+quique))+of; base=ctr-(q@Vector((0,0,L_/2)))
    if u>=c[2]:                                                      # apoiada: a borda que toca não escorrega
        f=su(c[2],c[3],u); base.x=mx(base.x,IS[k]+0,f*.0)
    return base,q
# ---------- riscos das balas ----------
ri,rb_=mat('risco'); nt=ri.node_tree; em=nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value=(1,.50,.18,1); tr=nt.nodes.new('ShaderNodeBsdfTransparent'); mi=nt.nodes.new('ShaderNodeMixShader'); uvn=nt.nodes.new('ShaderNodeUVMap'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(uvn.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[0],mi.inputs[0]); nt.links.new(tr.outputs[0],mi.inputs[1]); nt.links.new(em.outputs[0],mi.inputs[2]); nt.links.new(mi.outputs[0],nt.nodes['Material Output'].inputs[0])
ob_r=[None,None]
def risco(k,t):
    if ob_r[k]: o=ob_r[k]; me=o.data; D.objects.remove(o); D.meshes.remove(me); ob_r[k]=None
    d=t-(T1,T2)[k]
    if k==0 or d<-1/FPS or d>.45: return 0
    f=1.0 if d<1.5/FPS else math.exp(-(d-1.5/FPS)*16); a0=Vector((IS[k],0,Z[k])); cab=mx(3.2,-5.2,cl((d+1/FPS)/(2/FPS))); n=60; V=[];F=[];A=[]
    r=.0030*f+.0014; m_=8
    for i in range(n+1):
        s=mx(3.6,cab*-1*-1,i/n); p=a0-DIRB[k]*s if False else a0+DIRB[k]*(-s); p=p+Vector((0,.004*math.sin(s*9+k)*(1-f),.012*math.sin(s*5.3+k*2)*(1-f)))
        for j in range(m_): an=2*math.pi*j/m_; V.append((p.x,p.y+r*math.cos(an),p.z+r*math.sin(an))); A.append(f*.9*su(0,.30,i/n)*su(1.0,.62,i/n)*(.55+.45*math.exp(-((s)/.35)**2)))
    for i in range(n):
        for j in range(m_): F.append((i*m_+j,i*m_+(j+1)%m_,(i+1)*m_+(j+1)%m_,(i+1)*m_+j))
    me=D.meshes.new('r'); me.from_pydata(V,[],F); uv=me.uv_layers.new()
    for l in me.loops: uv.data[l.index].uv=(A[l.vertex_index],0)
    me.materials.append(ri); o=D.objects.new('risco',me); CO.objects.link(o); em.inputs[1].default_value=(1.8,6,17)[0]+15*f; ob_r[k]=o; return f
# ---------- projétil 7,92 x 26 mm, camisa de cobre com as marcas das raias ----------
cob,cbb=mat('cobre',Base_Color=(.80,.36,.17,1),Metallic=1,Roughness=.21); relevo(cob,cbb,34,.12,.002,6,(.14,.34))
PJ=[(0,0),(.35,.15),(.9,1.1),(1.6,3.),(2.3,5.4),(2.95,8.2),(3.5,11.4),(3.86,15.),(3.96,17.),(3.96,18.3),(3.82,18.5),(3.82,19.2),(3.96,19.4),(3.96,23.6),(3.6,25.4),(3.35,25.8),(0,25.8)]
bala=torno('bala',PJ,cob,160); bala.rotation_mode='QUATERNION'
for v in bala.data.vertices:              # seis raias inclinadas gravadas pelo cano
    an=math.atan2(v.co.y,v.co.x); z=v.co.z/mm
    if 15<z<24.5: k_=max(0,math.cos(4*(an+z*.055)))**10; q=1-.055*k_; v.co.x*=q; v.co.y*=q
MIRA0=Vector((IS[0]+.004,-ESP/2,Z[0]))
def projetil(t): d=t-BATE; s_=d*.86 if d<0 else d*.40; return MIRA0+DIRB[0]*s_,DIRB[0].to_track_quat('-Z','Y')@Quaternion((0,0,1),t*5.2)
agua,agb=mat('agua',Base_Color=(1,1,1,1),Roughness=0,IOR=1.33,Transmission_Weight=1); ob_g=[None]
g_g=np.random.default_rng(31); NG_=150; gan=g_g.uniform(0,6.283,NG_); gvr=g_g.uniform(1.0,5.2,NG_); gvz=g_g.uniform(2.2,9.5,NG_)*(1-gvr/9); gr=np.exp(g_g.normal(-5.25,.45,NG_))
def respingo(u,px,py):
    if ob_g[0]: o=ob_g[0]; me=o.data; D.objects.remove(o); D.meshes.remove(me); ob_g[0]=None
    if u<=0 or u>.30: return
    P=np.stack([px+np.cos(gan)*(.045+gvr*u),py+np.sin(gan)*(.045+gvr*u),gvz*u-.5*GR*u*u],1); vv=P[:,2]>0; P,Rr=P[vv],gr[vv]
    if not len(P): return
    b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=2,radius=1); V0=np.array([x.co[:] for x in b.verts]); F0=np.array([[y.index for y in x.verts] for x in b.faces]); b.free()
    X=(V0[None]*Rr[:,None,None]+P[:,None]).reshape(-1,3); F=(F0[None]+np.arange(len(P))[:,None,None]*len(V0)).reshape(-1,3); me=D.meshes.new('g'); me.from_pydata(X.tolist(),[],F.tolist()); me.materials.append(agua); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=D.objects.new('gotas',me); CO.objects.link(o); ob_g[0]=o
# ---------- chão molhado ----------
ch,cb=mat('chao'); T_,sp_,bp_,bc_=foto(ch,cb,'asfalto',3.4,True,.20,.5,.9,1,1.0); nt=ch.node_tree; L=nt.links       # asfalto de foto, encharcado: nas poças a água cobre a pedra e vira espelho
g_=nt.nodes.new('ShaderNodeNewGeometry'); no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=.62; no.inputs['Detail'].default_value=5; L.new(g_.outputs['Position'],no.inputs[0]); pm=nt.nodes.new('ShaderNodeMapRange'); pm.inputs[1].default_value=.40; pm.inputs[2].default_value=.60; L.new(no.outputs[0],pm.inputs[0])      # 0 = poça, 1 = asfalto molhado
fo_=nt.nodes.new('ShaderNodeMapRange'); fo_.inputs[3].default_value=.05; fo_.inputs[4].default_value=.85; L.new(pm.outputs[0],fo_.inputs[0]); L.new(fo_.outputs[0],bp_.inputs['Strength'])
ro_=nt.nodes.new('ShaderNodeMapRange'); ro_.inputs[3].default_value=.035; ro_.inputs[4].default_value=.30; L.new(pm.outputs[0],ro_.inputs[0]); L.new(ro_.outputs[0],cb.inputs['Roughness'])
me=D.meshes.new('chao'); me.from_pydata([(-30,-12,0),(30,-12,0),(30,40,0),(-30,40,0)],[],[(0,1,2,3)]); me.materials.append(ch); CO.objects.link(D.objects.new('chao',me))
# ---------- luz e câmera ----------
def luz(nome,tam,tam2,cor):
    l=D.lights.new(nome,'AREA'); l.shape='RECTANGLE'; l.size=tam; l.size_y=tam2; l.color=cor; o=D.objects.new(nome,l); CO.objects.link(o); o.rotation_mode='QUATERNION'; o.visible_camera=False; return o
def mira(o,p,al): o.location=p; o.rotation_quaternion=(Vector(al)-Vector(p)).to_track_quat('-Z','Y')
BRI=luz('brilhoE',.22,3.0,(1,.90,.76)); BRD=luz('brilhoD',.10,3.0,(.72,.84,1)); LATAO=D.collections.new('so_latao'); [LATAO.objects.link(o) for o in [*CAPS,bala]]; mira(BRI,(-2.6,-2.2,1.0),(-.2,0,.2)); mira(BRD,(2.9,-1.7,1.0),(0,0,.2)); [setattr(o.light_linking,'receiver_collection',LATAO) for o in(BRI,BRD)]
CH=luz('chave',5.0,.5,(1,.95,.88)); CT_=luz('contra',7.0,.6,(.62,.76,1)); LD=luz('lado',.5,1.6,(1,.78,.55)); FG=[luz('fogo%d'%k,.35,.35,(1,.60,.27)) for k in(0,1)]; RIM=luz('recorte',1.2,.35,(1,.93,.84)); RIM.data.energy=0; KB=luz('macro',.9,.5,(1,.90,.78)); KB.data.energy=0
mira(CH,(-.6,-2.6,2.7),(0,0,.15)); mira(CT_,(.6,2.6,1.5),(0,0,.2)); mira(LD,(-3.4,-.9,.8),(0,0,.2)); mira(FG[0],(2.6,-1.0,.55),(IS[0],0,.2)); mira(FG[1],(3.4,-1.2,.50),(IS[1],0,.2))
cam=D.objects.new('cam',D.cameras.new('cam')); CO.objects.link(cam); S.camera=cam; cam.data.sensor_width=36; cam.data.lens=70; cam.rotation_mode='QUATERNION'; cam.data.clip_start=.01; cam.data.dof.use_dof=True
def camera(t,p):
    e=su(0,9,t); tre=Vector((0,0,0)); d=t-T2
    if p=='C' and 0<=d<.9: tre=Vector((math.sin(d*96),0,math.cos(d*81)))*.030*math.exp(-d*8)
    if p in'ACE': r=(mx(1.10,1.05,su(0,CB,t)) if p=='A' else mx(.93,.915,(t-CC)/1.) if p=='C' else mx(1.045,1.0,su(CE,9,t)))*tot/.70*70/36; el=math.radians(mx(4.6,6.0,e)); az=math.radians(-3.2 if p=='A' else 4.5 if p=='C' else mx(-2.2,0,su(CE,8.6,t))); al=Vector((0,0,.125))+tre*.5; return al+Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))*r+tre*.6,al,70,.9,r-.03
    if p=='B':                              # macro: acompanha a bala e chega junto no I
        k=su(CB,BATE+.1,t); q=(t-CB)/(CC-CB); d=t-BATE; x=IS[0]; imp=Vector((math.sin(d*120),0,math.cos(d*101)))*.006*math.exp(-d*7) if d>0 else Vector((0,0,0)); al=Vector((x+mx(.17,-.01,k),-.02,mx(.235,.225,k)))+imp; po=Vector((x+mx(.34,-.20,q),-1.18,mx(.17,.25,q)))+imp*.5; b=projetil(t)[0]; fo=mx((b-po).length,(Vector((x,-.03,.23))-po).length,su(BATE-.16,BATE+.05,t)); return po,al,mx(80,72,q),1.6,fo-.02
    k=su(CD_,CE,t); al=Vector((IS[0]+mx(.03,.01,k),-.02,mx(.150,.175,k))); po=Vector((IS[0]-mx(.40,.30,k),-.92,mx(.050,.075,k))); return po,al,46,.55,(Vector((IS[0],-.03,.15))-po).length
def chaves(o,g):
    o.keyframe_insert('location',frame=g); o.keyframe_insert('rotation_quaternion',frame=g)
def curvas(o):
    ac=o.animation_data.action
    try: return list(ac.fcurves)
    except AttributeError: return [fc for l in ac.layers for s in l.strips for b in s.channelbags for fc in b.fcurves]
def por_quadro(f):
    t=(f-1)/FPS; P=plano(f); objs_=[cam,bala,*CAPS,*[c[0] for c in CAC]]
    for o in objs_: o.animation_data_clear()
    for g in(f-1,f,f+1):                    # os vizinhos do borrão ficam dentro do mesmo plano
        tg=(g-1)/FPS; p,al,_,_,_=camera(tg,P); cam.location=p; cam.rotation_quaternion=(al-p).to_track_quat('-Z','Y'); chaves(cam,g)
        for k in(0,1): p,q=capsula(k,uC(tg,P)); CAPS[k].location=p; CAPS[k].rotation_quaternion=q; chaves(CAPS[k],g)
        p,q=projetil(tg); bala.location=p-q@Vector((0,0,0)); bala.rotation_quaternion=q; chaves(bala,g)
        for o,c,v,ax,w_,ray,k,re in CAC:
            uk=(uA,uB)[k](tg,P); p,gi=voo(c,v,ray,re,uk,k); p=limpa(p,k,uk) if uk>0 else p; o.location=p; o.rotation_quaternion=Quaternion(ax,w_*gi); chaves(o,g)
    for o in objs_:
        for fc in curvas(o):
            for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    u=uC(t,P); bala.hide_render=P!='B'
    for k in(0,1): CAPS[k].hide_render=P in'ABC' or (P=='D' and k==1) or u<CT[k][0]-.085; poeira(k,(uA,uB)[k](t,P))
    respingo(u-.5 if P=='D' else -1,*[x for x in capsula(0,.5)[0]][:2]); risco(1,t if P=='C' else -9); ab=su(.15,1.7,t)
    BRI.data.energy=26*ab; BRD.data.energy=14*ab; CH.data.energy=58*ab; CT_.data.energy=95*ab; LD.data.energy=125*ab; CT_.visible_glossy=False; RIM.data.energy=0; KB.data.energy=0
    d=t-CB; FG[0].data.energy=(120*math.exp(-d*5) if P=='B' else 0); d=t-T2; FG[1].data.energy=150*math.exp(-max(0,d)*13) if P=='C' and d>-.5/FPS else 0
    if P=='B': mira(RIM,(IS[0]-.9,1.5,.75),(IS[0],0,.24)); RIM.data.energy=30; mira(KB,(IS[0]+.9,-1.5,1.1),(IS[0]+.1,-.05,.22)); KB.data.energy=7; LD.data.energy=40; CH.data.energy=30
    if P=='D': mira(RIM,(IS[0]+.8,1.6,.55),(IS[0],0,.12)); RIM.data.energy=34; mira(KB,(IS[0]-1.4,-.9,.9),(IS[0],-.05,.15)); KB.data.energy=5; LD.data.energy=45; CH.data.energy=26
    _,_,le_,fs_,fo_c=camera(t,P); cam.data.lens=le_; cam.data.dof.focus_distance=fo_c; cam.data.dof.aperture_fstop=fs_; S.frame_set(f)
if a.q=='tempos': tt=np.arange(0,9,.001); uu=np.array([uC(x,plano(int(x*FPS)+1)) for x in tt]); g_=lambda x:round(float(tt[np.argmax(uu>=x)]),3); print(json.dumps({'cortes':[CB,CC,CD_,CE],'bate':BATE,'t2':T2,'cont':[[g_(x) for x in c] for c in CT],'fim':[g_(c[3]+.62) for c in CT]})); raise SystemExit
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; R.resolution_x=a.larg; R.resolution_y=a.larg*9//16; S.cycles.samples=a.am; S.cycles.use_adaptive_sampling=True; S.cycles.adaptive_threshold=.02; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; S.cycles.max_bounces=6; S.cycles.sample_clamp_indirect=4; S.cycles.sample_clamp_direct=14; S.cycles.caustics_reflective=False
R.use_motion_blur=True; R.motion_blur_shutter=.5; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGB'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; os.makedirs('saida',exist_ok=True)
fs=[int(x) for x in a.q.split(',')] if a.q else [f for f in range(1,N+1) if (f-1)%a.de==a.parte]
for f in fs:
    t=time.time(); por_quadro(f); t1=time.time(); R.filepath=os.path.abspath(f'saida/t{f:04d}.png'); bpy.ops.render.render(write_still=True); print('QUADRO',f,'monta',round(t1-t,1),'rende',round(time.time()-t1,1),flush=True)
