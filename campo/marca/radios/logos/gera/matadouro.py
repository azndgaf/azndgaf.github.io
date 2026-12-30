from traco import *
C='c'
G=dict(
 M=[[(-2,114,0),(8,66,12),(10,12,15),(-6,-22,0)],[(4,-6,0),(22,36,15),(36,78,3)],[(35,80,2),(50,38,14),(64,-8,0)],[(56,-20,0),(63,34,15),(60,82,11),(74,116,0)]],
 A=[[(-4,116,0),(12,74,10),(28,14,13),(38,-20,0)],[(26,-14,0),(42,38,15),(50,82,11),(66,116,0)],[(-6,76,0),(28,62,7),(66,72,0)]],
 T=[[(-12,20,0),(16,3,13),(50,6,13),(78,-14,0)],[(33,-6,6),(35,46,15),(30,90,9),(36,128,0)]],
 D=[[(2,-18,0),(12,18,13),(10,80,13),(0,116,0)],[(-8,-2,0),(36,6,12),(60,48,16),(38,92,11),(-10,104,0)]],
 O=[[(36,-20,0),(8,16,10),(1,52,15),(14,90,10),(38,114,0)],[(22,-12,0),(52,12,12),(60,50,15),(48,90,10),(20,108,0)]],
 U=[[(-6,-20,0),(8,18,13),(9,68,14),(30,100,10),(50,72,12),(55,20,13),(68,-20,0)]],
 R=[[(0,-18,0),(12,18,13),(10,80,12),(0,118,0)],[(-8,2,0),(36,4,11),(50,26,13),(34,48,9),(2,56,0)],[(18,46,3),(40,76,13),(52,98,8),(78,118,0)]],
 **{'6':[[(50,-24,0),(18,20,12),(5,62,15),(22,98,11),(46,80,12),(38,54,9),(6,64,0)]]})
LG=dict(M=80,A=68,T=70,D=68,O=66,U=66,R=72)
def esp(st,seed,n=2,L=18):
    "traco com espinhos: o espinho nasce no traco e aponta para tras, como galho de limoeiro"
    r=np.random.RandomState(seed); o=[risco(st)]; c=_c(st)
    for i in range(n):
        k=int(len(c)*(.18+.64*(i+r.rand()*.8)/n)); k=min(max(k,2),len(c)-3); d=c[k+1,:2]-c[k-1,:2]; d/=np.hypot(*d)+1e-6; s=1 if (i+seed)%2 else -1; nr=np.array([-d[1],d[0]])*s; p=c[k,:2]; w=c[k,2]; l=L*(.6+.8*r.rand())
        a=p+nr*w*.2; b=p+nr*(w*.5+l*.5)-d*l*.12; e=p+nr*(w*.5+l)-d*l*.75; o.append(risco([(*a,w*.75),(*b,w*.3),(*e,.1)]))
    return U(o)
from traco import _cr as _c
def letra(k,seed=0,n=2,L=16,peso=1): return U([esp([(x,y,w*peso) for x,y,w in s],seed*7+i,n,L) for i,s in enumerate(G[k])])
def galho(x,y,ang,comp,w,seed,niv=2,curva=.5):
    "galho que bifurca: cada filho sai mais fino e curva para o lado de fora"
    r=np.random.RandomState(seed); p=[(x-math.cos(ang)*w,y-math.sin(ang)*w,.1),(x,y,w)]; a=ang; n=5; s=1 if seed%2 else -1; o=[]
    for i in range(1,n+1):
        a+=curva*s*(.25+.3*r.rand())*(1 if i<4 else -1.6); x+=math.cos(a)*comp/n; y+=math.sin(a)*comp/n; p.append((x,y,w*(1-i/n)**.8))
        if niv and i<n: b=a-s*(.7+.5*r.rand())*(1 if i%2 else -1); o.append(galho(x,y,b,comp*(.42+.2*r.rand())*(1-.1*i),w*(1-i/n)**.8*.8,seed*3+i,niv-1,curva))
    return U([risco(p)]+o)
def esp_x(g,cx): return af.scale(g,-1,1,origin=(cx,0))
def dupla(gs,cx): "o que nasce de um lado nasce do outro"; g=U(gs); return U(g,esp_x(g,cx))
def nome(gap=2,n=2,L=16,peso=1,s0=1): 
    x=0;o=[]
    for i,k in enumerate('MATADOURO'): o.append(mv(letra(k,i+s0,n,L,peso),x)); x+=LG[k]+gap
    return o,x-gap
def tres(cx,y,s=1,gap=58,sy=None,seed=20,peso=1):
    o=[letra('6',seed+i,2,14,peso) for i in range(3)]; return [mv(g,cx+(i-1)*gap*s-26*s,y,s,sy) for i,g in enumerate(o)]
def vao(cx,T,f): return lambda x,y:f((x-cx)/(T/2),x,y)
def espelho(L,cx,p=.32):
    "a palavra e o avesso dela, fino: fecha a simetria e esconde o nome na primeira olhada"
    return esp_x(U(L),cx)
def r1():
    "cabeca de boi: o nome e a testa, o M e o O viram chifre, o 666 e a venta"
    T=nome(1)[1]; cx=T/2
    f=lambda x,y:(lambda u:(cx+(x-cx)*(1.02-.0016*(y-50)*(1-u*u)),y*(1.70-.52*u*u)+30*u*u-26*(1-u*u)))((x-cx)/cx)
    g=[warp(q,f) for q in nome(1,1,14,1.12)[0]]; av=[warp(q,f) for q in nome(1,1,14,.34,3)[0]]
    ch=[risco([(44,64,10),(4,78,30),(-40,80,42),(-100,56,44),(-160,-2,38),(-186,-92,27),(-164,-178,15),(-112,-232,0)]),risco([(-60,84,0),(-116,58,5),(-168,4,6),(-204,-90,4),(-192,-150,0)]),
        galho(-60,78,2.3,100,12,4,2),galho(-120,52,2.7,100,11,6,2),galho(-172,-10,3.0,90,10,3,2),galho(-190,-90,3.5,70,8,5,1),galho(-70,34,-1.9,70,8,8,1),galho(-128,0,-1.5,60,7,9,1),galho(20,78,1.9,110,12,5,2)]
    cara=[risco([(74,112,8),(98,172,22),(150,236,24),(182,318,22),(214,388,21),(cx-66,432,15),(cx-30,452,9),(cx-12,440,0)]),
          risco([(96,176,0),(142,166,13),(196,172,18),(236,204,8),(cx-34,250,0)]),risco([(118,196,0),(160,228,9),(206,236,12),(236,206,5)]),
          risco([(cx-14,176,0),(cx-20,214,8),(cx-46,246,10),(cx-84,262,0)]),
          risco([(cx-6,470,0),(cx-10,440,5),(cx-5,414,0)]),risco([(236,214,0),(222,262,9),(230,312,11),(222,356,0)]),galho(112,196,2.6,110,12,4,2),galho(160,262,2.8,90,10,7,2),galho(186,340,2.6,80,9,3,2),galho(200,398,2.0,70,9,8,2),galho(cx-50,436,1.8,60,8,5,1)]
    return [U(g),dupla(av,cx),dupla(ch,cx),dupla(cara,cx),U(tres(cx,278,.92,54,1.12,peso=1.0))]
def r2():
    "o nome e o avesso dele: simetria perfeita, o traco grosso e que le"
    T=nome(1)[1]; cx=T/2; f=lambda x,y:(lambda u:(x+12*u*np.abs(u),(y-50)*(.95+.95*u*u)+50-26*u*u))((x-cx)/cx)
    g=[warp(q,f) for q in nome(1,2,18,1.25)[0]]; av=[warp(q,f) for q in [mv(letra('M',4,1,10,.15))]+nome(1,2,16,.38,4)[0][1:]]
    b=[galho(0,-60,-2.3,170,14,3),galho(-14,20,3.3,150,12,8),galho(-10,80,2.9,170,13,6),galho(14,112,2.1,170,14,9),galho(92,104,1.9,130,11,12),galho(172,92,1.7,110,10,5),galho(238,84,1.8,120,9,4),galho(80,-40,-2.0,110,10,14),galho(166,-10,-1.8,90,9,15),galho(240,-14,-1.9,90,8,3),galho(cx-34,-4,-1.95,120,9,11)]
    return [U(g),dupla(av,cx),dupla(b,cx),U(tres(cx,176,.85,56,1.0,peso=1.1))]
def r3():
    "trilho de camara fria: cada letra num gancho; os tres que sobraram sao 6"
    L,T=nome(5,1,14,1.1); cx=T/2; r=np.random.RandomState(5); o=[]; h=[]
    for i,g in enumerate(L):
        b=g.bounds; m=(b[0]+b[2])/2; d=[0,14,4,20,30,22,6,16,0][i]; g=mv(g,0,d,1,1.12+.10*abs(i-4)/2,r=[-3,2,-1,3,0,-3,2,-2,3][i]); o.append(g)
        h.append(risco([(m-3,-84,6),(m-2,-56,8),(m+9,-34,9),(m+7,-10+d*.6,9),(m-6,2+d*.6,7),(m-15,-10+d*.6,0)]))
    tr=U(risco([(-150,-92,0),(-60,-88,13),(cx,-90,15),(T+60,-88,13),(T+150,-92,0)]),risco([(-90,-104,0),(cx,-104,4),(T+90,-104,0)]))
    s=[mv(letra('6',30+i,1,14,1.0),cx+(i-1)*132-28,206+(24 if i==1 else 0),1.25,1.7) for i in range(3)]
    k=[risco([(cx+(i-1)*132+34,120+(24 if i==1 else 0),0),(cx+(i-1)*132+36,150+(24 if i==1 else 0),6),(cx+(i-1)*132+30,190+(24 if i==1 else 0),7),(cx+(i-1)*132+14,212+(24 if i==1 else 0),8)]) for i in range(3)]
    q=[galho(14,112,2.4,130,11,6)]
    return [U(o),U(tr,h),U(s,k),dupla(q,cx)]
def r4():
    L,T=nome(1,2,14); cx=T/2; c=[]
    for i in range(6): y=-70-i*34; k=230-i*26; c.append(risco([(cx-6,y,13),(cx-k*.5,y-34,15),(cx-k,y+10,11),(cx-k*.92,y+66-i*4,0)]))
    for i in range(3): y=150+i*30; k=170-i*45; c.append(risco([(cx-6,y,12),(cx-k*.6,y+18,12),(cx-k,y+4,0)]))
    es=U([forma([(cx-10,y,C),(cx,y-9),(cx+10,y,C),(cx+16,y+13),(cx+8,y+25,C),(cx,y+21),(cx-8,y+25,C),(cx-16,y+13)]) for y in range(-262,-30,29)]); return [U(L),dupla(c,cx),es,U(tres(cx,250,.7))]
def lin(t,s0,n=2,L=16,p=1):
    x=0;o=[]
    for i,k in enumerate(t): o.append(mv(letra(k,i+s0,n,L,p),x)); x+=LG[k]+2
    return o,x
def r5():
    a,ta=lin('MATA',2,2,16,1.1); b,tb=lin('DOURO',7,2,16,1.1); k=1.25; b=[mv(g,(ta*1.25-tb)/2,140) for g in b]; a=[mv(g,0,0,1.25) for g in a]; cx=ta*.625
    q=[galho(-4,10,-2.5,150,13,3),galho(0,120,2.7,130,12,6),galho(20,230,2.4,130,12,9),galho(cx-70,-10,-1.7,120,10,2)]; return [U(a),U(b),dupla(q,cx),U(tres(cx,270,.75))]
def r6():
    L,T=nome(0,3,24,.95); cx=T/2; r=np.random.RandomState(2); q=[galho(10+i*30,(-14 if i%2 else 112),(-1.57 if i%2 else 1.57)+(r.rand()-.5)*.8,70,8,40+i,2) for i in range(11)]; return [U(L),dupla(q,cx),U(tres(cx,170,.6))]
def r7():
    L,T=nome(2,1,14); cx=T/2; g=[warp(q,lambda x,y:(x,np.where(y>60,60+(y-60)*(1+2.4*np.clip(1-np.abs((x-cx)/cx),0,1)**1.2),y))) for q in L]; q=[galho(4,-6,-2.4,120,12,7),galho(0,80,2.9,120,11,8)]; return [U(g),dupla(q,cx),U(tres(cx,-150,.8))]
def r8():
    L,T=nome(1,2,16); cx=T/2; q=[risco([(20+i*66,6,12),(18+i*62,-60-i*26,10),(30+i*66,-130-i*44,0)]) for i in range(5)]+[galho(16+i*66,-40-i*20,-2.2,60+8*i,7,9+i,1) for i in range(5)]+[galho(0,90,2.7,120,11,8)]; return [U(L),dupla(q,cx),U(tres(cx,132,.8))]
def r9():
    L,T=nome(1,1,14); cx=T/2; q=[risco([(30,100,12),(24,-60,16),(60,-190,16),(150,-280,14),(cx-6,-330,0)]),risco([(cx-8,-10,0),(cx-14,-120,8),(cx-10,-250,0)]),galho(26,-60,3.5,100,10,3),galho(60,-190,-2.4,110,10,6),galho(130,-262,-1.9,90,9,5),galho(20,100,2.4,120,11,9)]; return [U(L),dupla(q,cx),U(tres(cx,-160,1.1,60))]
def r10():
    m=letra('M',3,2,16,1.25); m=mv(m,0,0,3.2,2.8); b=m.bounds; cx=(b[0]+b[2])/2; L,T=nome(1,1,12); k=.62; n=[mv(g,cx-T*k/2,330,k) for g in L]; return [m,U(tres(cx,-10,.7,50)),U(n)]
TODOS=[r1,r2,r3,r4,r5,r6,r7,r8,r9,r10]
