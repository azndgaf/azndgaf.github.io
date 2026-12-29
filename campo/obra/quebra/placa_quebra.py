# Placa de rua: tubo galvanizado de 2 polegadas, disco e retângulo de alumínio com película, bloco de concreto na calçada. Dobra no pé e no para-choque, com o tubo achatando na dobra
import sys,os,pickle; AQ=os.path.dirname(os.path.abspath(__file__)); PT=AQ+'/../perto/'; sys.path[:0]=[AQ,PT]; from ajuda import *; import numpy as np; from amassa import Modelo
SAI='/tmp/q/placa/'; os.makedirs(SAI,exist_ok=True); comeca(); random.seed(4)
GAL=mat('galvanizado',(.42,.43,.44),.44,1,.75,(.15,.09,.05),1,0,.12,1.5); ACO=mat('aco_rasgado',(.55,.55,.56),.28,1,.2,(.2,.12,.08),0); FER=mat('ferrugem',(.105,.030,.010),.88,0,1.0,(.018,.009,.006),.2,0,1.3,9); ALU=mat('aluminio',(.52,.53,.54),.36,1,.5,(.16,.14,.11),.9); BRA=mat('pelicula_branca',(.72,.71,.67),.34,0,.55,(.26,.22,.15),.9); VER=mat('pelicula_vermelha',(.50,.022,.018),.32,0,.5,(.16,.05,.03),.9); PRE=mat('pelicula_preta',(.014,.014,.015),.36,0,.4,(.09,.08,.06),.8); CON=mat('concreto_base',(.24,.232,.21),.85,0,.9,(.06,.05,.04),.4,0,1.3); PAP=mat('adesivo_papel',(.58,.53,.42),.7,0,.7,(.2,.15,.09),.4); INOX=mat('inox',(.55,.55,.56),.26,1,.4,(.12,.09,.07),1)
H=3.0; RT=.0254; ZP=2.62; RP=.25; XF=-RT-.024      # face da placa olha para -X, de onde vem o carro
n0=len(G); lv=np.unique(np.round(np.r_[np.linspace(-.02,1.0,171),np.linspace(1.0,H,60)],4)); nn=36; vs=[];fs=[]
for z in lv:
    for k in range(nn): a=2*pi*k/nn; r=RT+.0002*noise.noise(V((math.cos(a)*3,math.sin(a)*3,z*9))); vs.append((math.cos(a)*r,math.sin(a)*r,z))
for i in range(len(lv)-1): fs+=[(i*nn+k,i*nn+(k+1)%nn,(i+1)*nn+(k+1)%nn,(i+1)*nn+k) for k in range(nn)]
obj('tubo',vs,fs,GAL); torno([(-.03,RT+.0016),(.012,RT+.0016),(.016,RT*.8),(.017,0)],(0,0,H-.012),(0,0,1),mat('tampao',(.013,.013,.014),.55,0,.5),36)
P=lambda e:(lambda u,w:V((XF-e,-u,w)))      # quem olha a placa vê u para a direita
def tira(c,l,h,z,m): 
    pass
for z in(2.80,2.44,2.06): tubo([(math.cos(a)*(RT+.002),math.sin(a)*(RT+.002),z) for a in[-pi*.62+pi*1.24*i/24 for i in range(25)]],.0022,GAL,6) if 0 else None
poste=G[n0:]; n0=len(G)
def chapa(per,e0,e1,m,c):   # chapa fina com beira virada
    n=len(per); vs=[V((XF-e,-(u),w)) for e in(e0,e1) for u,w in per]; return obj('chapa',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,False)
def disco(R0_,R1_,e,m,ns=96,nr=26,fura=None,frente=True):
    vs=[];fs=[]; R_=[R0_+(R1_-R0_)*i/nr for i in range(nr+1)]
    for r in R_:
        for k in range(ns): a=2*pi*k/ns; vs.append((math.cos(a)*r,math.sin(a)*r))
    for i in range(nr): fs+=[(i*ns+k,i*ns+(k+1)%ns,(i+1)*ns+(k+1)%ns,(i+1)*ns+k) for k in range(ns)]
    if R0_<1e-6: pass
    if fura: tr=[t for q in fs for t in((q[0],q[1],q[2]),(q[0],q[2],q[3]))]; vs,fs=corta(vs,tr,fura)
    return obj('pel',[V((XF-e,-u,ZP+w)) for u,w in vs],fs if frente else [q[::-1] for q in fs],m)
des=lambda s,g=.55:(lambda u,w:g+.9*noise.noise(V((u*13,w*13,s)))+.5*noise.noise(V((u*55,w*55,s)))+.25*noise.noise(V((u*170,w*170,s)))+min(0,(RP-math.hypot(u,w)-.012)*18))      # película comida na beira
disco(1e-5,RP,.0,ALU); disco(1e-5,RP,-.002,ALU,frente=False); tubo([(XF+.001,-math.cos(a)*RP,ZP+math.sin(a)*RP) for a in[2*pi*i/120 for i in range(120)]],.0016,ALU,6,True)
disco(1e-5,RP-.004,.0004,BRA,fura=des(3)); disco(RP-.052,RP-.004,.0008,VER,120,8,des(3))
def faixa(ang,larg,m,e):   # barra atravessada
    p,f=grade(2*(RP-.05),larg,90,10); c,s=math.cos(ang),math.sin(ang); q=[(u*c-w*s,u*s+w*c) for u,w in p]; q,f=corta(q,f,lambda u,w:min(des(3)(u,w),(RP-.03-math.hypot(u,w))*9)); obj('faixa',[V((XF-e,-u,ZP+w)) for u,w in q],f,m)
pinta('E',(0,ZP),.31,PRE,P(.0008),.3,.78,3,.010,.012); faixa(-pi/4,.036,VER,.0012)
RW,RH,ZR=.42,.30,2.12; pr=[(sx*(RW/2-.02)+.02*math.cos(a),sy*(RH/2-.02)+.02*math.sin(a)) for sx,sy,a0 in((1,1,0),(-1,1,pi/2),(-1,-1,pi),(1,-1,1.5*pi)) for a in[a0+pi/2*i/6 for i in range(7)]]
p,f=grade(RW,RH,44,32); red=lambda u,w:min(1,(.02-math.hypot(max(0,abs(u)-RW/2+.02),max(0,abs(w)-RH/2+.02)))*50); a,b=corta(p,f,red); obj('chapa',[V((XF,-u,ZR+w)) for u,w in a],b,ALU); obj('chapa',[V((XF+.002,-u,ZR+w)) for u,w in a],[q[::-1] for q in b],ALU); q=[(u,w+ZR) for u,w in pr]; chapa(q,0,-.002,ALU,0)
g2=lambda u,w:min(red(u,w)-.12,.62+.9*noise.noise(V((u*12,w*12,8)))+.5*noise.noise(V((u*60,w*60,8)))+.25*noise.noise(V((u*170,w*170,8)))); a,b=corta(p,f,g2); obj('pel',[V((XF-.0004,-u,ZR+w)) for u,w in a],b,BRA)
for i,(tx,tm,y) in enumerate((('CARGA E',.064,.088),('DESCARGA',.064,.022),('7h às 10h',.050,-.046),('seg. a sáb.',.036,-.100))): pinta(tx,(0,ZR+y),tm,PRE,P(.0008),RW*.86,.72,i+5,.009)
for x,z,l,h,s in((.09,2.52,.09,.06,1),(-.12,2.045,.07,.05,2)): p2,f2=grade(l,h,26,18); a,b=corta(p2,f2,lambda u,w:.35+noise.noise(V((u*40,w*40,s)))+.5*noise.noise(V((u*150,w*150,s)))-max(0,.5-min(l/2-abs(u),h/2-abs(w))/.01)); obj('adesivo',[V((XF-.0011-.0004*noise.noise(V((u*90,w*90,s))),-u-x,z+w)) for u,w in a],b,PAP)
for z in(ZP+.14,ZP-.14,ZR+.09,ZR-.09):   # parafuso francês na frente, abraçadeira atrás
    torno([(0,.0095),(.0015,.0092),(.0040,.006),(.0048,0)],(XF-.0008,0,z),(-1,0,0),INOX,20); caixa((XF+.013,0,z),(.021,.030,.036),GAL,.002); tubo([(math.cos(a)*(RT+.0025),math.sin(a)*(RT+.0025),z) for a in[-2.3+4.6*i/26 for i in range(27)]],.0030,GAL,7)
placa=G[n0:]; n0=len(G)
# pé: remendo de cimento na calçada, que o tubo arranca de um lado
vs=[];fs=[]; ns,nr=72,16
for i in range(nr+1):
    for k in range(ns): a=2*pi*k/ns; r=RT*.98+(.155-RT)*i/nr*(1+.16*noise.noise(V((math.cos(a)*1.6,math.sin(a)*1.6,2)))+.06*noise.noise(V((math.cos(a)*6,math.sin(a)*6,2)))); t=i/nr; vs.append((math.cos(a)*r,math.sin(a)*r,.024*(1-t**2.2)+.0025*noise.noise(V((math.cos(a)*r*30,math.sin(a)*r*30,1)))*(1-t)-.001*t))
for i in range(nr): fs+=[(i*ns+k,(i+1)*ns+k,(i+1)*ns+(k+1)%ns,i*ns+(k+1)%ns) for k in range(ns)]
obj('pe',vs,fs,CON); base_=G[n0:]
dep=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update(); dep=bpy.context.evaluated_depsgraph_get()
for o in G:
    if o.modifiers: me=bpy.data.meshes.new_from_object(o.evaluated_get(dep)); o.modifiers.clear(); o.data=me
# ---- física
MO={}
for K,PAR in((15,.92),(30,2.0)):
    M=Modelo(); nr=12; zz=np.unique(np.round(np.r_[np.linspace(0,1.0,51),np.linspace(1.0,H,26)],4)); an=2*pi*np.arange(nr)/nr; C=np.array([[(RT*math.cos(a),RT*math.sin(a),z) for z in zz] for a in an]); fx=np.array([[z<.02 for z in zz] for a in an]).ravel(); I=M.poe(C.reshape(-1,3),20,'tubo',fx).reshape(nr,len(zz)); M.malha(I,2600,700,.03,fechaU=True); [M.haste(I[k],I[(k+nr//2)%nr],160,.03) for k in range(nr//2)]
    def pano(L_,H_,z,n,m,gr,dentro=None):
        q=np.array([(XF,-u,z+w) for u in np.linspace(-L_/2,L_/2,n) for w in np.linspace(-H_/2,H_/2,m)]); J=M.poe(q,1.6,gr).reshape(n,m); M.malha(J,420,60,.02); return J
    for J,z in((pano(.5,.5,ZP,11,11,'placa'),ZP),(pano(RW,RH,ZR,9,7,'placa'),ZR)):
        X=M.P(); al=J.ravel()[np.abs(X[J.ravel()][:,1])<.07]; print('presa',M.liga(al,I.ravel(),4,1500,9,.09))
    v=K/3.6; obs=[(-.62,-.80,.42,-.62,.80,.42),(-.62,-.80,.56,-.62,.80,.56),(-.72,-.75,.70,-.72,.75,.70),(-.98,-.72,.80,-.98,.72,.80),(-1.30,-.70,.86,-1.30,.70,.86),(-1.62,-.68,.94,-1.62,.68,.94),(-1.86,-.62,1.12,-1.86,.62,1.12),(-2.1,-.58,1.30,-2.1,.58,1.30)]; ro=[.12,.12,.10,.10,.10,.10,.10,.10]
    M.roda(obs,ro,(v,0,0),PAR/v/.775,PAR/v/.775+.9,recuo=.18,dt=2e-5,quadros=60,atrito=.35)
    Q=M.p1; print('topo',Q[I[:,-1]].mean(0).round(2),'para-choque',Q[I[:,27]].mean(0).round(2)); pickle.dump(dict(hist=M.hist,I=I),open(SAI+'h%d.pkl'%K,'wb')); MO[K]=M
from lixeira_util import junta,veste_em
for nome,os_,gr in(('poste_placa',poste,['tubo']),('placa',placa,['placa']),('pe',base_,None)):
    o=junta(os_,nome)
    for K,M in MO.items(): gr and veste_em(o,M,gr,'dobrada_%d'%K,K=(6 if nome=='poste_placa' else 5))
bpy.ops.wm.save_as_mainfile(filepath=SAI+'p.blend')
