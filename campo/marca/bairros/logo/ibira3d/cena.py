# Ibirapuera: maquete do parque dentro da redoma. Blender/Cycles. tudo modelado aqui, sem arquivo de ninguem
import bpy,math,random,sys,numpy as np
from mathutils import Vector,Matrix,noise
AR=dict(a.split('=') for a in sys.argv[1:] if '=' in a); LARG=int(AR.get('w',1000)); AM=int(AR.get('s',48)); SAIDA=AR.get('o','q.png'); PASSO=AR.get('passe','tudo')
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=random.Random(7); NP=np.random.default_rng(7)
A,B,Hh=3.0,1.95,2.22   # meia largura, meia fundura, altura do vidro
def mat(n,cor=(.8,.8,.8),rough=.6,metal=0,trans=0,emi=None,forca=0,ior=1.45,sss=0,spec=.5):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*cor,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Transmission Weight'].default_value=trans; b.inputs['IOR'].default_value=ior; b.inputs['Specular IOR Level'].default_value=spec
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.03,.05,.02)
    if emi: b.inputs['Emission Color'].default_value=(*emi,1); b.inputs['Emission Strength'].default_value=forca
    return m
def variado(m,c1,c2,esc=6,det=6,bump=0,besc=None,por=None):   # cor que varia por ruido ou por objeto
    nt=m.node_tree; b=nt.nodes['Principled BSDF']; rp=nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(*c1,1); rp.color_ramp.elements[1].color=(*c2,1); rp.color_ramp.elements[0].position=.32; rp.color_ramp.elements[1].position=.70
    if por=='ilha': g=nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(g.outputs['Random Per Island'],rp.inputs[0]); rp.color_ramp.elements[0].position=0; rp.color_ramp.elements[1].position=1
    else: tc=nt.nodes.new('ShaderNodeTexCoord'); n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=esc; n.inputs['Detail'].default_value=det; nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs['Fac'],rp.inputs[0])
    nt.links.new(rp.outputs[0],b.inputs['Base Color'])
    if bump: tc=nt.nodes.new('ShaderNodeTexCoord'); n2=nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=besc or esc*4; n2.inputs['Detail'].default_value=6; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01; nt.links.new(tc.outputs['Object'],n2.inputs['Vector']); nt.links.new(n2.outputs['Fac'],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def malha(n,v,f,m,liso=False):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(map(float,x)) for x in v],[],[tuple(map(int,x)) for x in f]); me.update(); o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); me.materials.append(m)
    if liso: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def copia(o,loc,rot=0,esc=1,tilt=(0,0)): c=bpy.data.objects.new(o.name+'_c',o.data); sc.collection.objects.link(c); c.location=loc; c.rotation_euler=(tilt[0],tilt[1],rot); c.scale=(esc,)*3 if np.isscalar(esc) else esc; return c
def tubo(n,P,r,m,res=8):   # curva com grossura
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=res//2; s=cu.splines.new('POLY'); s.points.add(len(P)-1)
    for i,p in enumerate(P): s.points[i].co=(*p,1); s.points[i].radius=r if np.isscalar(r) else r[i]
    o=bpy.data.objects.new(n,cu); sc.collection.objects.link(o); cu.materials.append(m); cu.use_fill_caps=True; return o
def suaviza(P,n=40):
    from scipy.interpolate import splprep,splev; P=np.array(P,float); t,_=splprep(P.T,s=0,k=min(3,len(P)-1)); return np.array(splev(np.linspace(0,1,n),t)).T
# ---------- lago: contorno na planta, e funcao de dentro/fora
LG=suaviza([(-1.95,-.62),(-1.2,-1.08),(-.2,-1.18),(.9,-1.12),(1.75,-.72),(1.55,-.28),(.72,-.18),(.15,.05),(-.55,-.02),(-1.25,-.22),(-1.95,-.62)],160)
from matplotlib.path import Path
PL=Path(LG)
def dlago(x,y): d=np.min(np.hypot(LG[:,0]-x,LG[:,1]-y)); return -d if PL.contains_point((x,y)) else d
def alt(x,y):
    d=dlago(x,y); z=.05*noise.noise(Vector((x*.9,y*.9,3)))+.10*max(0,y+.2); k=min(1,max(0,d/.16)); k=k*k*(3-2*k); return z*k+.035*k-.10*(1-min(1,max(0,(d+.25)/.25)))*(d<0)
# ---------- chao
gr=mat('grama',rough=.9); variado(gr,(.045,.10,.016),(.13,.21,.035),5,5,.5,60); N=150; gx=np.linspace(-A*.985,A*.985,N*2); gy=np.linspace(-B*.985,B*.985,N); V=[];idx={};F=[]
for j,y in enumerate(gy):
    for i,x in enumerate(gx):
        if (x/A)**2+(y/B)**2<=.985**2: idx[i,j]=len(V); V.append((x,y,alt(x,y)))
for (i,j) in list(idx):
    q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
    if all(k in idx for k in q): F.append([idx[k] for k in q])
malha('chao',V,F,gr,True)
# capim: fio de verdade, um por um
cm=mat('capim',rough=.55,sss=0); variado(cm,(.05,.13,.018),(.22,.32,.06),por='ilha'); V=[];F=[]; n=0
while n<52000:
    x,y=NP.uniform(-A,A),NP.uniform(-B,B)
    if (x/A)**2+(y/B)**2>.96 : continue
    if dlago(x,y)<.03: continue
    if abs(math.hypot(x/(A*.80),y/(B*.80))-1)<.028: n+=1; continue
    z=alt(x,y); h=NP.uniform(.014,.032); a=NP.uniform(0,math.pi); w=.0032; dx,dy=math.cos(a)*w,math.sin(a)*w; t=NP.normal(0,.010,2); k=len(V); V+=[(x-dx,y-dy,z-.003),(x+dx,y+dy,z-.003),(x+t[0],y+t[1],z+h)]; F.append((k,k+1,k+2)); n+=1
malha('capim',V,F,cm)
# pista: anel de asfalto avermelhado
pm=mat('pista',rough=.85); variado(pm,(.19,.075,.045),(.28,.12,.075),30,4,.4,120); V=[];F=[]; K=260
for i in range(K):
    a=2*math.pi*i/K
    for r in(.776,.824): x,y=A*r*math.cos(a),B*r*math.sin(a); V.append((x,y,max(alt(x,y),.0)+.006))
for i in range(K): j=(i+1)%K; F.append((2*i,2*i+1,2*j+1,2*j))
malha('pista',V,F,pm)
# ---------- agua
ag=mat('agua',(.045,.20,.22),.03,0,.25,ior=1.33); nt=ag.node_tree; tc=nt.nodes.new('ShaderNodeTexCoord'); n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=9; n1.inputs['Detail'].default_value=3; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,2.6,1); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.16; bp.inputs['Distance'].default_value=.02; nt.links.new(tc.outputs['Object'],mp.inputs[0]); nt.links.new(mp.outputs[0],n1.inputs['Vector']); nt.links.new(n1.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],nt.nodes['Principled BSDF'].inputs['Normal'])
NA=.008; malha('lago',[(x*1.02,y*1.02,NA) for x,y in LG[:-1]],[list(range(len(LG)-1))],ag)
pe=mat('pedra',rough=.85); variado(pe,(.16,.15,.13),(.42,.40,.36),8,6,.6,40); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1); pb=bpy.context.object; pb.data.materials.append(pe)
for v in pb.data.vertices: v.co*=1+.28*noise.noise(v.co*1.6)
pb.location=(0,0,-50)
for i in range(0,len(LG)-1,2):
    x,y=LG[i]; s=R.uniform(.018,.042); copia(pb,(x+R.uniform(-.02,.02),y+R.uniform(-.02,.02),.010),R.uniform(0,6),(s*R.uniform(.9,1.5),s,s*.62))
# ---------- arvores: tronco com galho, e copa de folha solta
ca=mat('casca',rough=.9); variado(ca,(.07,.045,.028),(.20,.14,.09),14,5,.8,60)
def folha_mat(n,c1,c2): m=mat(n,rough=.5); variado(m,c1,c2,por='ilha'); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=.0; return m
VD=folha_mat('verde',(.018,.060,.010),(.115,.205,.030)); VE2=folha_mat('verde2',(.030,.075,.022),(.16,.24,.07)); AM_=folha_mat('ipeam',(.62,.36,.012),(.95,.70,.05)); RO=folha_mat('ipero',(.55,.11,.26),(.92,.42,.58))
def arvore(n,h,copas,fm,nf,tf=.020,sem=1,tr=.020):
    g=np.random.default_rng(sem); V=[];F=[]
    for cx,cy,cz,r in copas:   # folha na casca de cada bolota, olhando para fora
        k=int(nf*r*r/.03)
        for _ in range(k):
            d=g.normal(size=3); d/=np.linalg.norm(d); rr=r*(g.uniform(.55,1.0)**.5)*(1+.22*noise.noise(Vector(d*2.2+cx*9))); p=np.array([cx,cy,cz])+d*rr*np.array([1,1,.82]); nn=d+g.normal(0,.55,3); nn/=np.linalg.norm(nn); u=np.cross(nn,[0,0,1.]); u/=np.linalg.norm(u)+1e-6; v=np.cross(nn,u); a=g.uniform(0,6.28); u,v=u*math.cos(a)+v*math.sin(a),-u*math.sin(a)+v*math.cos(a); s=tf*g.uniform(.6,1.2); b=len(V); V+=[p-u*s,p-v*s*.45+nn*s*.1,p+u*s,p+v*s*.45+nn*s*.1]; F.append((b,b+1,b+2,b+3))
    o=malha(n,V,F,fm); base=(0,0,-.03); partes=[]
    for cx,cy,cz,r in copas: m=(cx*.25,cy*.25,h*.42); P=suaviza([base,(m[0]*.3,m[1]*.3,h*.22),m,(cx,cy,cz)],14); q=tubo('t',P,list(np.linspace(tr,tr*.28,14)),ca); partes.append(q)
    for q in partes: q.parent=o
    return o,partes
def planta(pr,x,y,rot,e): o,pt=pr; c=copia(o,(x,y,alt(x,y)),rot,e); [setattr(copia(q,(0,0,0)),'parent',c) for q in pt]
def bolas(g,n,h,raio,r0,r1): return [(raio*math.cos(a)*q,raio*math.sin(a)*q,h*g.uniform(.58,1.0)*(1-.20*q*q),g.uniform(r0,r1)) for a,q in((g.uniform(0,6.28),g.uniform(.15,1)) for _ in range(n))]
g=random.Random(3); PR={}
for n,k,h,ra,r0,r1,m,nf,tf,tr in(('figueira',16,.62,.36,.11,.19,VD,520,.020,.034),('redonda',11,.56,.22,.09,.16,VE2,560,.017,.022),('alta',13,.88,.17,.08,.14,VD,560,.016,.021),('ipea',12,.56,.24,.07,.12,AM_,760,.017,.018),('iper',12,.60,.25,.07,.125,RO,760,.017,.018)):
    PR[n]=arvore(n,h,bolas(g,k,h,ra,r0,r1),m,nf,tf,len(PR)+2,tr); PR[n][0].location=(0,0,-60)
for n,x,y,e in(('figueira',-1.95,.55,1.0),('figueira',1.95,.50,1.05),('alta',-1.35,1.05,1.0),('alta',1.42,1.10,1.08),('redonda',-.95,1.25,1.05),('redonda',.98,1.30,1.0),('alta',-.45,1.55,.95),('figueira',.30,1.50,.9),('redonda',-2.35,.02,.85),('redonda',2.38,-.05,.85),('ipea',-1.45,.32,.95),('iper',1.38,.30,1.0),('redonda',-1.75,1.02,.9),('alta',1.95,.95,.9),('ipea',2.12,-.62,.62),('iper',-2.18,-.58,.62),('redonda',2.45,.35,.8),('redonda',-2.5,.42,.8),('redonda',.62,1.62,.9),('alta',-1.02,1.52,.9),('redonda',-.15,1.72,1.0),('figueira',-1.30,1.45,.85),('figueira',1.25,1.48,.85),('redonda',-2.10,.95,.8),('redonda',2.25,.85,.8),('alta',.95,1.62,.8),('redonda',-2.62,.15,.6),('redonda',2.66,.12,.6),('figueira',-.62,1.35,.8)): planta(PR[n],x,y,R.uniform(0,6.28),e)
fl=[];ff=[]   # petala de ipe no chao
for cx,cy,c in((-1.45,.32,0),(1.38,.30,1),(2.12,-.62,0),(-2.18,-.58,1)):
    V=[];F=[]
    for _ in range(420): a,r=NP.uniform(0,6.28),abs(NP.normal(0,.20)); x,y=cx+r*math.cos(a),cy+r*math.sin(a); z=(alt(x,y)+.018) if dlago(x,y)>0 else NA+.002; s=.0085; b=len(V); w=NP.uniform(0,6.28); V+=[(x+s*math.cos(w+q*1.57),y+s*math.sin(w+q*1.57),z+NP.uniform(0,.006)) for q in range(4)]; F.append((b,b+1,b+2,b+3))
    malha('petala',V,F,AM_ if c==0 else RO)
# ---------- obelisco e marquise
con=mat('concreto',(.80,.78,.72),.7); variado(con,(.62,.60,.54),(.86,.84,.78),3,7,.25,40)
ox,oy=.0,.92; z0=alt(ox,oy); b,t,h=.080,.038,.98; V=[(ox+sx*b,oy+sy*b,z0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(ox+sx*t,oy+sy*t,z0+h) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]+[(ox,oy,z0+h+.06)]; malha('obelisco',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],con); V=[]
for s_,zz in((.24,.0),(.24,.05),(.17,.05),(.17,.10)): V+=[(ox+sx*s_,oy+sy*s_,z0-.01+zz) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
malha('degrau',V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(8,9,13,12),(9,10,14,13),(10,11,15,14),(11,8,12,15),(12,13,14,15)],con)
MQ=suaviza([(-1.12,.62),(-.72,.40),(-.30,.52),(.10,.36),(.55,.44),(.98,.66),(.80,.92),(.42,.74),(.06,.66),(-.34,.80),(-.78,.74),(-1.12,.62)],120)[:-1]; n=len(MQ); zt=.245; V=[(x,y,zt) for x,y in MQ]+[(x,y,zt+.030) for x,y in MQ]; malha('marquise',V,[list(range(n))[::-1],list(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],con)
for x,y in((-.92,.62),(-.66,.55),(-.40,.62),(-.14,.56),(.12,.50),(.38,.56),(.62,.60),(.82,.74),(-.62,.68),(.30,.66)): tubo('pilar',[(x,y,alt(x,y)-.02),(x,y,zt+.005)],.0135,con)
# ---------- ponte, poste, banco
md=mat('madeira',rough=.6); variado(md,(.16,.075,.035),(.34,.18,.085),9,5,.4,50); fe=mat('ferro',(.035,.045,.04),.45,.6); lz=mat('lamp',(1,.85,.6),emi=(1,.66,.30),forca=9)
xs=np.linspace(-1,1,26); pc=lambda u:(1.16+u*.40,-.20-u*.16*0+u*.0,.050+.085*(1-u*u))
px=lambda u:(1.02+u*.16,-.20-.0+u*.0)
def ponte(x0,y0,x1,y1):
    d=np.array([x1-x0,y1-y0]); l=np.linalg.norm(d); d/=l; nn=np.array([-d[1],d[0]]); K=24; f=lambda u:.03+.11*math.sin(math.pi*u)
    for i in range(K): u=(i+.5)/K; c=np.array([x0,y0])+d*l*u; V=[(*(c+d*sx*l/K*.43+nn*sy*.085),f(u)+zz) for zz in(0,.012) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; malha('ripa',V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],md)
    for s in(-1,1):
        P=[(*(np.array([x0,y0])+d*l*u+nn*s*.083),f(u)+.085) for u in np.linspace(0,1,24)]; tubo('corrimao',P,.0062,fe)
        for u in np.linspace(.02,.98,9): c=np.array([x0,y0])+d*l*u+nn*s*.083; tubo('haste',[(*c,f(u)),(*c,f(u)+.085)],.0040,fe)
ponte(1.10,-.10,1.30,-1.12)
for x,y in((-1.62,-.18),(-.72,.14),(.42,.16),(1.86,-.20),(-2.28,-.28),(-2.02,-1.02),(2.34,-.62)):
    z=alt(x,y); tubo('poste',[(x,y,z),(x,y,z+.27)],.0058,fe); bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=.021,location=(x,y,z+.285)); bpy.context.object.data.materials.append(lz)
    l=bpy.data.lights.new('p','POINT'); l.energy=.55; l.color=(1,.70,.38); l.shadow_soft_size=.03; lo=bpy.data.objects.new('p',l); lo.location=(x,y-.03,z+.285); sc.collection.objects.link(lo)
# ---------- bichos e barco
pr=mat('pena',(.012,.012,.015),.45); br=mat('branca',(.85,.84,.80),.55); bi=mat('bico',(.62,.045,.02),.35); la=mat('laranja',(.85,.30,.03),.4)
def junta(fn):
    an=set(sc.collection.objects); fn(); nv=[o for o in sc.collection.objects if o not in an]; e=bpy.data.objects.new('grupo',None); sc.collection.objects.link(e); [setattr(o,'parent',e) for o in nv]; return e
def esf(r,loc,esc,m,rot=(0,0,0)): bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=r,location=loc,rotation=rot,scale=esc); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def cisne(pen,bic,pes=1.0):
    def f():
        esf(.060,(0,0,.030),(1.35,.78,.72),pen); esf(.040,(-.072,0,.052),(1.15,.55,.55),pen,(0,.55,0)); [esf(.050,(-.012,s*.030,.046),(1.25,.34,.62),pen,(0,.12,s*.10)) for s in(-1,1)]
        P=suaviza([(.060,0,.040),(.086,0,.075),(.074,0,.118*pes),(.078,0,.158*pes),(.106,0,.170*pes),(.122,0,.158*pes)],22); tubo('pescoco',P,list(np.linspace(.0195,.0105,22)),pen); esf(.0165,(.116,0,.162*pes),(1.25,.85,.9),pen); tubo('bico',[(.128,0,.160*pes),(.146,0,.153*pes),(.160,0,.149*pes)],[.0085,.0060,.0025],bic)
    return junta(f)
def poe(e,x,y,rot,esc=1): e.location=(x,y,NA-.004); e.rotation_euler=(0,0,rot); e.scale=(esc,)*3
poe(cisne(pr,bi),-.72,-.62,.35,1.25); poe(cisne(pr,bi),-1.08,-.50,.10,1.10); poe(cisne(br,la,.72),.12,-.86,2.75,.92); poe(cisne(br,la,.72),.34,-.74,2.6,.80); poe(cisne(br,la,.72),.52,-.90,2.9,.74)
vm=mat('casco',(.46,.030,.020),.35); fa=mat('faixa',(.86,.82,.70),.45)
def barco():
    def f():
        n,m=26,11; V=[]; F=[]
        for i in range(n):
            u=i/(n-1); w=.082*math.sin(math.pi*min(1,u*.86+.14))**.75*(1 if u<.97 else .4); he=.052+.030*abs(2*u-1)**2.4
            for j in range(m): a=math.pi*j/(m-1); V.append((.20*(2*u-1),w*math.cos(a)*-1,he-.062*math.sin(a)**.8*(.55+.45*math.sin(math.pi*min(1,u*.9+.1)))))
        for i in range(n-1):
            for j in range(m-1): F.append((i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j))
        o=malha('casco',V,F,vm,True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.007
        for s_ in(0,m-1): tubo('borda',[V[i*m+s_] for i in range(n)],.0062,fa)
        for x in(-.09,.02,.11): w=.066; malha('banco',[(x-.014,-w,.046),(x+.014,-w,.046),(x+.014,w,.046),(x-.014,w,.046),(x-.014,-w,.040),(x+.014,-w,.040),(x+.014,w,.040),(x-.014,w,.040)],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(2,6,7,3)],md)
        for s_ in(-1,1): tubo('remo',[(.02,s_*.05,.070),(.0,s_*.13,.045),(-.03,s_*.20,.006)],.0038,md); esf(.017,(-.036,s_*.212,.000),(1.5,.5,.22),md)
    return junta(f)
e=barco(); poe(e,-.25,-.36,.42,1.0); e.location.z=NA-.010; e=barco(); poe(e,.86,-.66,-2.55,.92); e.location.z=NA-.010
# chafariz
jt=mat('jato',(.95,.98,1),.1,0,.6,emi=(.8,.9,1),forca=.12)
fx,fy=-.02,-.18+(-.12)
for k in range(64): a=R.uniform(0,6.28); r=R.uniform(.03,.12); h=R.uniform(.18,.40)*(1.15-r*3); P=[(fx+r*math.cos(a)*u,fy+r*math.sin(a)*u*.8,NA+h*4*u*(1-u)*.98) for u in np.linspace(0,1,14)]; tubo('jato',P,list(np.linspace(.0032,.0012,14)),jt,4)
# ---------- base: o concreto branco e as janelas redondas da Oca
def anel(a0,z_,K=220): return [(a0*A*math.cos(2*math.pi*i/K),a0*B*math.sin(2*math.pi*i/K)+0,z_) for i in range(K)]
bc=mat('oca',rough=.55); variado(bc,(.70,.69,.65),(.88,.87,.83),2.2,8,.12,60); pf=[(.0,-.50),(1.085,-.50),(1.10,-.485),(1.10,-.075),(1.085,-.055),(1.035,-.050),(1.030,-.010),(.97,-.005),(.97,-.12),(0,-.12)]; K=220; V=[];F=[]
for r,z_ in pf: V+=anel(max(r,.001),z_,K)
for k in range(len(pf)-1):
    for i in range(K): j=(i+1)%K; F.append((k*K+i,k*K+j,(k+1)*K+j,(k+1)*K+i))
base=malha('base',V,F,bc,False)
jn=mat('janela',(.02,.03,.035),.12); ja=mat('janela_acesa',(.9,.42,.08),emi=(1,.36,.05),forca=.9); Kj=26
def disco(x,y,z_,nx,ny,r,m,pr_=0,n=36): t=np.array([-ny,nx,0]); V=[np.array([x+nx*pr_,y+ny*pr_,z_])+t*r*math.cos(2*math.pi*i/n)+np.array([0,0,1])*r*math.sin(2*math.pi*i/n) for i in range(n)]; return malha('disco',V,[list(range(n))],m)
for i in range(Kj):
    a=2*math.pi*(i+.5)/Kj; x,y=1.10*A*math.cos(a),1.10*B*math.sin(a)
    if y>.4: continue
    nx,ny=math.cos(a)/A,math.sin(a)/B; l=math.hypot(nx,ny); nx/=l; ny/=l; r=.105; P=[(x+nx*.006-ny*r*math.cos(q),y+ny*.006+nx*r*math.cos(q),-.28+r*math.sin(q)) for q in np.linspace(0,2*math.pi,41)]; tubo('aro',P,.017,bc,8); disco(x,y,-.28,nx,ny,r,ja if i%5 in(1,2) else jn,.004)
# ---------- vidro
vi=mat('vidro',(1,1,1),.0,0,1,ior=1.45); n,m=150,48; f=lambda a0,t:(a0*A*math.cos(t),)
def casca(k):
    V=[];F=[]
    for j in range(m+1):
        ph=(math.pi/2)*j/m
        for i in range(n): a=2*math.pi*i/n; V.append((k*A*math.cos(ph)*math.cos(a),k*B*math.cos(ph)*math.sin(a),k*Hh*math.sin(ph)**.97))
    for j in range(m):
        for i in range(n): p=(i+1)%n; F.append((j*n+i,j*n+p,(j+1)*n+p,(j+1)*n+i))
    return V,F
V1,F1=casca(1.0); V2,F2=casca(.986); k=len(V1); Fa=F1+[tuple(k+q for q in reversed(fc)) for fc in F2]+[(i,k+i,k+(i+1)%n,(i+1)%n) for i in range(n)]; vd=malha('redoma',V1,F1,vi,True); vd.location.z=-.008
ou=mat('latao',(.72,.44,.14),.22,1); esf(.085,(0,0,Hh+.14),(1,1,1),ou); tubo('pe',[(0,0,Hh-.01),(0,0,Hh+.02),(0,0,Hh+.05),(0,0,Hh+.09)],[.11,.085,.036,.030],ou,14)
nt=vi.node_tree; [nt.nodes.remove(x) for x in list(nt.nodes)]; out=nt.nodes.new('ShaderNodeOutputMaterial'); mx=nt.nodes.new('ShaderNodeMixShader'); tp=nt.nodes.new('ShaderNodeBsdfTransparent'); tp.inputs[0].default_value=(.965,.985,.985,1); gl=nt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.015; fr=nt.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.32; ge=nt.nodes.new('ShaderNodeNewGeometry'); mu=nt.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; iv=nt.nodes.new('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; nt.links.new(ge.outputs['Backfacing'],iv.inputs[1]); nt.links.new(fr.outputs[0],mu.inputs[0]); nt.links.new(iv.outputs[0],mu.inputs[1]); nt.links.new(mu.outputs[0],mx.inputs[0]); nt.links.new(tp.outputs[0],mx.inputs[1]); nt.links.new(gl.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
# ---------- luz: fim de tarde
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; tc=w.node_tree.nodes.new('ShaderNodeTexCoord'); sp=w.node_tree.nodes.new('ShaderNodeSeparateXYZ'); rp=w.node_tree.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.42; rp.color_ramp.elements[0].color=(.30,.17,.11,1); rp.color_ramp.elements[1].position=.95; rp.color_ramp.elements[1].color=(.22,.36,.60,1); e_=rp.color_ramp.elements.new(.55); e_.color=(.85,.52,.30,1); ma=w.node_tree.nodes.new('ShaderNodeMapRange'); ma.inputs[1].default_value=-1; ma.inputs[2].default_value=1; L_=w.node_tree.links; L_.new(tc.outputs['Generated'],sp.inputs[0]); L_.new(sp.outputs[2],ma.inputs[0]); L_.new(ma.outputs[0],rp.inputs[0]); L_.new(rp.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.95
def area(loc,alvo,e,tam,cor,tamy=None): l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=tam; l.color=cor
def area(loc,alvo,e,tam,cor,tamy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=tam; l.color=cor
    if tamy: l.shape='RECTANGLE'; l.size_y=tamy
    o=bpy.data.objects.new('a',l); o.location=loc; o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); return o
s=bpy.data.lights.new('sol','SUN'); s.energy=5.0; s.angle=.03; s.color=(1,.83,.62); pass; so=bpy.data.objects.new('sol',s); so.rotation_euler=(math.radians(50),math.radians(-8),math.radians(-46)); sc.collection.objects.link(so)
q=area((-5,-6,6),(0,0,.5),560,2.4,(1,.90,.76),1.4); q.visible_glossy=False; q=area((6.5,-3,3.5),(0,0,.6),190,1.2,(.62,.78,1),3.0); q.visible_glossy=False; q=area((0,-9,2.0),(0,0,.5),120,6,(1,.95,.88),2); q.visible_glossy=False
# ---------- camera e saida
cam=bpy.data.cameras.new('c'); cam.lens=80; co=bpy.data.objects.new('c',cam); alvo=Vector((0,0,.78)); co.location=(0,-16.6,3.75); co.rotation_euler=(alvo-co.location).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; cy=sc.cycles; cy.samples=AM; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=12; cy.transmission_bounces=10; cy.transparent_max_bounces=12; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.film_transparent_glass=True; sc.render.film_transparent=True
sc.render.resolution_x=LARG; sc.render.resolution_y=int(LARG*.50); sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.35; sc.render.image_settings.color_mode='RGBA'; sc.render.filepath='/home/claude/ibira3d/'+SAIDA
vd.visible_shadow=False; vd.hide_render=AR.get('vidro','1')=='0'
bpy.ops.render.render(write_still=True)
