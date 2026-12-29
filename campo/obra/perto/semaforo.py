# Semáforo de esquina: coluna, foco de carro repetidor, foco de pedestre com botoeira. Desenho genérico nosso. Lentes separadas por material: lente_vermelha, lente_amarela, lente_verde, ped_pare, ped_siga
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from base import *
comeca(); ACO=mat('aco_pintado',(.028,.030,.032),.40,.3,.55,(.16,.055,.018),1.2,0,.22); PRE=mat('plastico_preto',(.012,.012,.013),.42,0,.40,(.08,.07,.055),1.2,0,.10); INOX=mat('inox',(.52,.52,.53),.24,1,.35,(.10,.09,.08),.4); BOR=mat('borracha',(.015,.015,.016),.6,0,.3); AMA=mat('amarelo_botoeira',(.70,.36,.012),.36,0,.6,(.06,.05,.035),1.2,.4,.12); BRA=mat('letra_branca',(.70,.69,.64),.4,0,.5); PAP=mat('papel_velho',(.55,.50,.38),.8,0,.8,(.22,.17,.10),0); AZU=mat('placa_azul',(.02,.10,.35),.32,0,.4,gota=1.2)
def led(n,cor,on): return mat('lente_'+n if n in('vermelha','amarela','verde') else n,tuple(c*.22+.004 for c in cor),.16,0,0,gota=.5,luz=(cor,3.2 if on else .0))
VM=led('vermelha',(1,.035,.02),1); AM=led('amarela',(1,.42,.02),0); VD=led('verde',(.03,1,.38),0); PP=led('ped_pare',(1,.035,.02),1); PS=led('ped_siga',(.1,1,.5),0); FUN=mat('fundo_led',(.010,.010,.011),.25,0,.1,gota=.6)
# coluna com tampa de inspeção, base de chumbadores
tubo([(0,0,0),(0,0,3.35)],.0571,ACO,48); torno([(0,.0571),(.010,.060),(.022,.052),(.032,.030),(.036,0)],(0,0,3.35),(0,0,1),ACO,48); torno([(0,0),(0,.150),(.014,.150),(.016,.146),(.016,.075),(.05,.0571)],(0,0,.002),(0,0,1),ACO,64)
for i in range(4):
    a=pi/4+pi/2*i; p=(math.cos(a)*.115,math.sin(a)*.115,.018); parafuso(p,(0,0,1),.012,INOX); tubo([V(p),V(p)+V((0,0,.032))],.0055,INOX,12); k=V((math.cos(a),math.sin(a),0)); obj('nervura',[V((0,0,.016))+k*.055,V((0,0,.016))+k*.10,V((0,0,.11))+k*.055]+[V((0,0,.016))+k*.055+k.cross(V((0,0,1)))*.007,V((0,0,.016))+k*.10+k.cross(V((0,0,1)))*.007,V((0,0,.11))+k*.055+k.cross(V((0,0,1)))*.007],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],ACO,False) if 0 else None
caixa((0,-.056,.72),(.085,.012,.26),ACO,.008); [parafuso((0,-.0615,z),(0,-1,0),.005,INOX) for z in(.615,.825)]
# abraçadeira de fita de inox
def fita(z,h=.019): torno([(0,.0573),(0,.0586),(h,.0586),(h,.0573)],(0,0,z),(0,0,1),INOX,48); caixa((.0,.062,z+h/2),(.022,.010,h*1.1),INOX,.002)
def pontos(c,R,m,passo=.0088):
    # LED por LED, em malha hexagonal, cada um uma calota
    vs=[];fs=[]; n=int(R/passo)+1; r=passo*.40
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x=(i+(j%2)*.5)*passo; z=j*passo*.866
            if x*x+z*z>(R-.004)**2: continue
            b=len(vs); o=V(c)+V((x,0,z)); vs+=[o+V((math.cos(q*pi/3)*r,0,math.sin(q*pi/3)*r)) for q in range(6)]+[o+V((math.cos(q*pi/3)*r*.6,-r*.55,math.sin(q*pi/3)*r*.6)) for q in range(6)]+[o+V((0,-r*.75,0))]; fs+=[(b+q,b+6+q,b+6+(q+1)%6,b+(q+1)%6) for q in range(6)]+[(b+6+q,b+12,b+6+(q+1)%6) for q in range(6)]
    obj('led',vs,fs,m)
def pala(c,R,L,m):   # aba: tubo aberto embaixo, mais comprido em cima
    n=56; vs=[];fs=[]; a0=math.radians(-52); a1=math.radians(232)
    for i in range(n+1):
        a=a0+(a1-a0)*i/n; u=2*i/n-1; f=.30+.70*(max(0,1-u*u))**.62
        for k in range(7): t=k/6; vs.append(V(c)+V((math.cos(a)*(R+.004*t),-L*f*t,math.sin(a)*(R+.004*t))))
    for i in range(n):
        for k in range(6): q=i*7+k; fs.append((q,q+1,q+8,q+7))
    o=obj('pala',vs,fs,m); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.0028; s.offset=1
# foco de carro, três lentes de 200 mm, a 2,35 m
X=0; Yb=-.105; z0=2.62
for i,(m,nome) in enumerate(((VM,'v'),(AM,'a'),(VD,'g'))):
    z=z0-i*.262; caixa((X,Yb-.055,z),(.262,.115,.256),PRE,.014); torno([(0,.098),(.004,.106),(.012,.106),(.016,.101)],(X,Yb-.1125,z),(0,-1,0),PRE,72); torno([(0,.0),(0,.099)],(X,Yb-.1165,z),(0,-1,0),FUN,64); pontos((X,Yb-.1175,z),.098,m); pala((X,Yb-.124,z),.104,.185,PRE)
    for sx in(-1,1): caixa((X+sx*.124,Yb-.118,z),(.014,.010,.05),PRE,.003); parafuso((X+sx*.124,Yb-.123,z),(0,-1,0),.003,INOX)
    if i: torno([(0,.055),(.006,.055)],(X,Yb-.055,z+.128),(0,0,1),BOR,40)
# anteparo com faixa branca na borda
caixa((X,Yb-.040,z0-.262),(.46,.004,.98),ACO,.03); 
for sx in(-1,1): caixa((X+sx*.213,Yb-.0425,z0-.262),(.022,.0016,.94),BRA,.0006)
for sz in(-1,1): caixa((X,Yb-.0425,z0-.262+sz*.473),(.40,.0016,.022),BRA,.0006)
for z in(z0+.02,z0-.545): caixa((X,-.066,z),(.06,.085,.045),ACO,.006); fita(z-.010); fita(z+.022,.012)
# foco de pedestre virado para +X (de lado), quadrado de 200 mm
R=Matrix.Rotation(pi/2,3,'Z'); ini=len(G); PB=[(-.10,PP,'pare'),(-.10,PS,'siga')]
def em(q): return R@V(q)
for i,(m,quem) in enumerate(((PP,'pare'),(PS,'siga'))):
    z=2.33-i*.236; c=(0,-.165,z); caixa(em(c),(.235,.11,.232),PRE,.012,R); caixa(em((0,-.2205,z)),(.206,.004,.206),FUN,.004,R); 
    fig=[]; 
    def dentro(x,y):
        if (x)**2+(y-.066)**2<.0145**2: return True
        if quem=='pare': return (abs(x)<.024 and -.004<y<.047) or (.018<abs(x)<.034 and -.004<y<.044) or (.003<abs(x)<.021 and -.080<y<-.002)
        return (abs(x-.002)<.015 and -.010<y<.046) or (abs(x-(-.004-(.030-y)*.75))<.0075 and -.012<y<.040) or (abs(x-(.006+(.036-y)*.72))<.0075 and -.006<y<.042) or (abs(x-(-.012+(y+.010)*.42))<.0095 and -.082<y<-.006) or (abs(x-(.006-(y+.008)*.46))<.0095 and -.076<y<-.006)
    vs=[];fs=[]; p=.0062; r=p*.42
    for ii in range(-15,16):
        for jj in range(-17,18):
            x=(ii+(jj%2)*.5)*p; y=jj*p*.9
            if not dentro(x,y): continue
            b=len(vs); o=V((x,-.2235,z+y)); vs+=[em(o+V((math.cos(q*pi/3)*r,0,math.sin(q*pi/3)*r))) for q in range(6)]+[em(o+V((0,-r*.7,0)))]; fs+=[(b+q,b+6,b+(q+1)%6) for q in range(6)]
    obj('ped',vs,fs,m); caixa(em((0,-.262,z+.114)),(.235,.085,.003),PRE,.001,R)
    for sx in(-1,1): caixa(em((sx*.116,-.255,z+.055)),(.003,.070,.115),PRE,.001,R)
for z in(2.36,2.06): caixa(em((0,-.082,z)),(.055,.06,.04),ACO,.005,R); fita(z-.010)
# botoeira
zb=1.08; caixa(em((0,-.092,zb)),(.105,.070,.215),AMA,.014,R); caixa(em((0,-.1285,zb+.052)),(.082,.003,.070),AZU,.004,R); torno([(0,.031),(.006,.031),(.010,.027)],em((0,-.127,zb-.048)),em((0,-1,0)),ACO,48); torno([(0,.0),(0,.0215),(.013,.0215),(.018,.018),(.020,0)],em((0,-.130,zb-.048)),em((0,-1,0)),INOX,48); fita(zb+.070); fita(zb-.082)
for sx in(-1,1): parafuso(em((sx*.040,-.127,zb+.096)),em((0,-1,0)),.0035,INOX); parafuso(em((sx*.040,-.127,zb-.096)),em((0,-1,0)),.0035,INOX)
def texto(tx,tam,c,rot,m,e=.0003):
    bpy.ops.object.text_add(); q=bpy.context.object; q.data.body=tx; q.data.size=tam; q.data.align_x='CENTER'; q.data.space_line=.85; q.data.resolution_u=4; q.data.extrude=e; bpy.ops.object.convert(target='MESH'); q=bpy.context.object
    for v in q.data.vertices: v.co=V(c)+rot@V((v.co.x,-v.co.z-.0003,v.co.y))
    q.data.materials.clear(); q.data.materials.append(m); G.append(q)
texto('APERTE\ne espere',.0165,em((0,-.1302,zb+.060)),R,BRA)
# conduíte, cabos e resto de adesivo
tubo(curva([(.02,.063,2.15),(.03,.085,2.05),(.02,.066,1.90)],10),.008,BOR,12); tubo(curva([(.03,-.07,z0-.66),(.05,-.02,z0-.78),(.045,.035,z0-.70),(.02,.056,z0-.62)],10),.0075,BOR,12)
def adesivo(z,ang,l,a,m):
    n=54; vs=[];fs=[]; s0=random.random()*40
    for i in range(n+1):
        for j in range(n+1): q=ang+(i/n-.5)*l/.0575; r=.0578+.0035*max(0,noise.noise(V((i*.083,j*.083,s0))))*(j/n)**3; vs.append(V((math.cos(q)*r,math.sin(q)*r,z+(j/n-.5)*a)))
    fs=[(i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1) for i in range(n) for j in range(n) if noise.noise(V((i*.075,j*.13,s0+5)))+.45*noise.noise(V((i*.31,j*.42,s0)))>-.16]; obj('ades',vs,fs,m)
for z,an,l,a,m in((1.52,-1.7,.075,.10,PAP),(1.42,-1.2,.06,.045,AZU),(1.63,-2.1,.05,.05,BRA),(1.33,-1.9,.07,.05,PAP)): adesivo(z,an,l,a,m)
o=fim('semaforo','semaforo.glb')
if len(sys.argv)>1: foto([((1.45,-2.5,1.75),(.02,0,1.75),44,0),((.95,-.85,2.28),(.02,-.10,2.28),42,8)],sys.argv[1],32,900,1100)
