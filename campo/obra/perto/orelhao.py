# Orelhão nosso: capacete de fibra, aparelho, poste e fio. Desenho próprio; operadora Linha Cruzada, marca do jogo.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from base import *
comeca(); FIB=mat('fibra_azul',(.012,.085,.25),.30,0,.45,(.045,.05,.05),1.6,.5,.10); DEN=mat('fibra_dentro',(.42,.40,.34),.45,0,.55,(.10,.075,.045),.0,0,.15); BOR=mat('borracha',(.015,.015,.016),.6,0,.3); ACO=mat('aco_pintado',(.10,.11,.115),.42,.4,.6,(.16,.055,.018),1,0,.25); INOX=mat('inox',(.52,.52,.53),.24,1,.35,(.10,.09,.08),.0); PRE=mat('plastico_preto',(.018,.018,.02),.38,0,.35,(.07,.06,.05),.0,0,.12); TEC=mat('tecla',(.30,.30,.31),.34,1,.5,(.05,.045,.04),0); VER=mat('tela_verde',(.05,.12,.05),.12,0,0,gota=0,luz=((.25,.9,.35),.9)); ADE=mat('papel_velho',(.55,.50,.38),.8,0,.8,(.22,.17,.10),0); LAR=mat('marca_laranja',(.72,.20,.015),.35,0,.4)
Z=1.60
# casca: ovo cortado na frente (inclinado) e embaixo, com beiço
bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=128,v_segments=80,radius=1)
for v in bm.verts:
    x,y,z=v.co; k=1+.10*max(0,-z); v.co=V((x*.425*k,y*.40*k+.02,z*(.50 if z>0 else .62)))
bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,-.085,0),plane_no=V((0,-1,-.24)).normalized(),clear_outer=True); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,-.43),plane_no=(0,0,-1),clear_outer=True)
be=[e for e in bm.edges if e.is_boundary]; viz={}
for e in be:
    a,b=e.verts; viz.setdefault(a,[]).append(b); viz.setdefault(b,[]).append(a)
ini=be[0].verts[0]; laco=[ini]; ant=None; cur=ini
while True:
    nx=[q for q in viz[cur] if q is not ant][0]
    if nx is ini: break
    laco.append(nx); ant,cur=cur,nx
borda=[v.co.copy()+V((0,0,Z)) for v in laco]; vs=[v.co.copy()+V((0,0,Z)) for v in bm.verts]; bm.verts.index_update(); fs=[tuple(v.index for v in f.verts) for f in bm.faces]
o=obj('casca',vs,fs,FIB); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.007; s.offset=-1; o.data.materials.append(DEN); s.material_offset=1; s.material_offset_rim=0
# relaxa a borda e passa o friso de borracha
bs=[]; ac=0
for i,p in enumerate(borda):
    if not bs or (p-bs[-1]).length>.012: bs.append(p)
for _ in range(3): bs=[(bs[i-1]+bs[i]*2+bs[(i+1)%len(bs)])/4 for i in range(len(bs))]
tubo(bs,.0085,BOR,12,True)
# friso laranja de lado a lado e nome em relevo
for k,(h,r) in enumerate(((.20,.0032),(.232,.0018))):
    pts=[]
    for i in range(90):
        a=-.30+(pi+.60)*i/89; f=math.sqrt(1-(h/.50)**2); p=V((math.cos(a)*.425*f,math.sin(a)*.40*f+.02,h)); 
        if p.y>-.12: pts.append(p*1.0+V((0,0,Z))+V((math.cos(a),math.sin(a),0))*.001)
    tubo(pts,r*1.6,LAR,8)
for sx in(-1,1):
    bpy.ops.object.text_add(); t=bpy.context.object; t.data.body='linha\ncruzada'; t.data.size=.092; t.data.extrude=.0016; t.data.bevel_depth=.0005; t.data.align_x='CENTER'; t.data.space_line=.80; t.data.resolution_u=5; bpy.ops.object.convert(target='MESH'); t.data.materials.clear(); t.data.materials.append(ADE if 0 else mat('letra_branca',(.70,.69,.64),.4,0,.5)); su=t.modifiers.new('d','REMESH') if 0 else None
    for v in t.data.vertices:   # enrola na casca
        u,w,e=v.co; h=-.01+w; ang=u/.41; a=(0 if sx>0 else pi)+sx*0+ang*(1)+(.30 if sx>0 else -.30); f=math.sqrt(max(.01,1-(h/(.50 if h>0 else .62))**2))*(1+.10*max(0,-h/.62)); R=1.0016+e*.25; v.co=V((math.cos(a)*.425*f*R,math.sin(a)*.40*f*R+.02,h+Z))
    G.append(t)
# poste, chapa de base, conduíte, braço
tubo([(0,.40,0),(0,.40,1.20)],.038,ACO,32); tubo([(0,.40,1.18),(0,.40,1.655)],.038,ACO,32); torno([(0,.0),(0,.039),(.004,.036),(.006,0)],(0,.40,1.655),(0,0,1),ACO,32); torno([(0,.0),(0,.118),(.010,.118),(.012,.115),(.012,.046),(.030,.043),(.034,.038)],(0,.40,.001),(0,0,1),ACO,48)
for i in range(4): a=pi/4+pi/2*i; parafuso((math.cos(a)*.085,.40+math.sin(a)*.085,.012),(0,0,1),.0095,ACO)
for z in(1.36,1.72): caixa((0,.375,z),(.15,.055,.055),ACO,.006); [parafuso((x,.345,z),(0,-1,0),.0065,INOX) for x in(-.05,.05)]
tubo(curva([(.045,.425,.0),(.047,.428,.5),(.047,.426,1.0),(.03,.40,1.22)],10),.0105,PRE,12); [torno([(0,.0415),(.018,.0415)],(0,.40,z),(0,0,1),INOX,36) for z in(.35,.82)]
# aparelho
Y=.21; caixa((0,Y+.045,1.50),(.30,.11,.46),INOX,.012); caixa((0,Y-.014,1.50),(.272,.012,.432),PRE,.006); caixa((.045,Y-.022,1.655),(.150,.008,.060),PRE,.004); caixa((.045,Y-.0262,1.655),(.128,.002,.040),VER,.001)
for i,l in enumerate('123456789*0#'):
    x=.000+.045*(i%3); z=1.575-.036*(i//3); caixa((x,Y-.026,z),(.031,.012,.025),TEC,.0035)
    bpy.ops.object.text_add(rotation=(pi/2,0,0),location=(x,Y-.0321,z-.006)); t=bpy.context.object; t.data.body=l; t.data.size=.018; t.data.extrude=.0004; t.data.align_x='CENTER'; t.data.resolution_u=3; bpy.ops.object.convert(target='MESH'); bpy.ops.object.transform_apply(); t=bpy.context.object; t.data.materials.clear(); t.data.materials.append(PRE); G.append(t)
caixa((.045,Y-.024,1.395),(.100,.010,.030),INOX,.003); caixa((.045,Y-.0295,1.395),(.070,.002,.0035),PRE,.0005); caixa((.045,Y-.024,1.335),(.070,.012,.036),INOX,.004); caixa((.045,Y-.031,1.338),(.052,.004,.022),PRE,.002)
for x in(-.125,.125):
    for z in(1.30,1.70): parafuso((x,Y-.020,z),(0,-1,0),.0045,INOX)
# gancho e fone, com cordão de aço
X=-.095; caixa((X,Y-.030,1.655),(.050,.030,.020),INOX,.005); caixa((X,Y-.030,1.440),(.050,.024,.016),INOX,.005)
fn=curva([(X,Y-.052,1.70),(X,Y-.070,1.665),(X,Y-.078,1.60),(X,Y-.079,1.52),(X,Y-.070,1.445),(X,Y-.052,1.41)],10); tubo(fn,[.012+.007*abs(2*i/(len(fn)-1)-1)**2 for i in range(len(fn))],PRE,24)
for z,k in((1.695,.12),(1.415,-.12)):
    e=V((0,1,k)); c=V((X,Y-.062,z)); torno([(-.012,.0),(-.012,.020),(-.008,.0265),(.008,.0285),(.017,.0285),(.020,.026),(.020,.0)],c,e,PRE,40)
    n=e.normalized(); u=V((1,0,0)); w=n.cross(u)
    for r,q in((0,1),(.008,6),(.016,12)): [torno([(.0201,.0017),(.0206,.0)],c+(u*math.cos(2*pi*i/q)+w*math.sin(2*pi*i/q))*r,e,INOX,8) for i in range(q)]
cd=curva([(X,Y-.045,1.392),(X-.004,Y-.055,1.30),(X+.02,Y-.075,1.16),(X+.085,Y-.07,1.115),(X+.135,Y-.03,1.17),(X+.140,Y-.004,1.285)],26); tubo(cd,[.0062 if i%2 else .0050 for i in range(len(cd))],INOX,12); torno([(-.002,.012),(.010,.011),(.014,.0065)],cd[-1],(0,-.3,-1),INOX,20)
# papel de anúncio colado e rasgado por dentro, chiclete e cola velha
def papel(c,l,a,g):
    n=16; vs=[];fs=[]
    for i in range(n+1):
        for j in range(n+1): u=(i/n-.5)*l; w=(j/n-.5)*a; q=V((u*math.cos(g)-w*math.sin(g),-.0008-.0045*max(0,noise.noise(V((i*.35,j*.35,c[0]*9))))*(i/n)**2,u*math.sin(g)+w*math.cos(g))); vs.append(V(c)+q)
    for i in range(n):
        for j in range(n):
            if (i+j<2*n-4+3*noise.noise(V((i*.9,j*.9,3)))): p=i*(n+1)+j; fs.append((p,p+n+1,p+n+2,p+1))
    obj('papel',vs,fs,ADE)
# os papeizinhos de sempre: acompanhante, vidente, empréstimo. Nomes inventados, números que não existem (começam em 0). Todos adultos, nada explícito
CORES={'rosa':(.72,.16,.30),'amarelo':(.75,.55,.06),'branco':(.62,.60,.54),'verde':(.20,.50,.16),'laranja':(.75,.25,.04)}
def anuncio(c,l,a,g,cor,linhas,normal=None):
    m=mat('papel_'+cor,CORES[cor],.62,0,.55,(.16,.12,.08),0); M=(normal or Matrix.Identity(3))@Matrix.Rotation(-g,3,'Y'); n=14; vs=[];fs=[]; s0=random.random()*50; canto=random.choice(((n,n),(0,n)))
    def P(u,w,e=0):
        ii,jj=(u/l+.5)*n,(w/a+.5)*n; d=math.hypot(ii-canto[0],jj-canto[1]); solta=.006*max(0,1-d/5.5)**2; return V(c)+M@V((u,-(.0006+solta+.0004*noise.noise(V((ii*.5,jj*.5,s0)))+e),w))
    for i in range(n+1):
        for j in range(n+1): vs.append(P((i/n-.5)*l,(j/n-.5)*a))
    fs=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n) if not(math.hypot(i-(n-canto[0]),j-(n-canto[1]))<1.0+1.4*noise.noise(V((i,j,s0))))]
    obj('papel',vs,fs,m)
    y=a*.40
    for tx,tam in linhas:
        bpy.ops.object.text_add(); q=bpy.context.object; q.data.body=tx; q.data.size=tam; q.data.align_x='CENTER'; q.data.resolution_u=2; q.data.offset=.00012; bpy.context.view_layer.update(); lg=q.dimensions.x; bpy.ops.object.convert(target='MESH'); q=bpy.context.object; k=min(1,l*.90/max(lg,1e-6)); y-=tam*k*.80
        for v in q.data.vertices: v.co=P(v.co.x*k,y+v.co.y*k,.00025)
        y-=tam*k*.42; q.data.materials.clear(); q.data.materials.append(PRE); G.append(q)
anuncio((.108,Y-.0205,1.318),.060,.052,.06,'rosa',[('SAMANTHA, 28',.0095),('atendo no local, 24 h',.006),('0555-0134',.0125)])
anuncio((-.040,Y-.0205,1.318),.066,.046,-.07,'amarelo',[('TRAGO A PESSOA',.0085),('AMADA EM 3 DIAS',.0085),('Mãe Zoraide 0555-0172',.007)])
# na casca, por dentro: gruda seguindo a parede
def casca(ang,h,l,a,g,cor,li):
    f=math.sqrt(1-(h/(.50 if h>0 else .62))**2)*(1+.10*max(0,-h/.62)); p=V((math.cos(ang)*.425*f,math.sin(ang)*.40*f+.02,Z+h)); n=V((math.cos(ang)/.425,math.sin(ang)/.40,h/(.25 if h>0 else .384)*.45)).normalized(); z=V((0,0,1)); z=(z-n*z.dot(n)).normalized(); x=(n.cross(z)).normalized(); anuncio(p-n*.0105,l,a,g,cor,li,Matrix((x,n,z)).transposed())
casca(.50,.06,.074,.105,.06,'branco',[('SHEILA',.021),('loira, 35',.012),('sem frescura',.009),('0555-0119',.017)]); casca(.78,.10,.070,.100,-.10,'verde',[('KELLY',.024),('massagem',.012),('com carinho',.010),('0555-0198',.016)]); casca(.60,-.09,.090,.060,.12,'laranja',[('DINHEIRO NA HORA',.012),('nome sujo? ligue',.009),('0555-0107',.017)]); casca(.28,.02,.066,.095,-.05,'rosa',[('BIANCA',.021),('bonita e discreta',.009),('Augusta',.010),('0555-0163',.016)])
casca(pi-.55,.05,.074,.100,-.08,'amarelo',[('COMPRO OURO',.013),('pago na hora',.010),('Seu Osmar',.012),('0555-0151',.017)]); casca(pi-.80,-.04,.064,.092,.10,'rosa',[('DOIS IRMÃOS',.012),('desentupidora',.010),('0555-0188',.015)])
o=fim('orelhao','orelhao.glb')
if len(sys.argv)>1: foto([((-1.75,-1.55,1.72),(0,.10,1.42),52,0),((-.36,-.62,1.68),(.12,.24,1.56),36,8)],sys.argv[1],30,1000,1000)
