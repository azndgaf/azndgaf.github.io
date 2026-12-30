from traco import *
C='c'
G=dict(U=[[(0,-16,0),(3,30,5),(7,78,6),(28,101,5),(48,78,5),(52,30,5),(55,-34,0)]],L=[[(4,-34,0),(4,40,6),(4,95,6)],[(3,92,5),(30,98,4),(74,92,0)]],T=[[(-18,9,0),(28,4,5),(76,-2,0)],[(28,-24,0),(29,50,6),(28,132,0)]],I=[[(4,-24,0),(5,50,6),(4,124,0)]],
 M=[[(-10,120,0),(4,50,5),(12,-20,0)],[(11,-14,0),(33,60,6),(39,90,1)],[(39,90,1),(46,60,5),(68,-24,0)],[(66,-16,0),(74,50,6),(90,120,0)]],A=[[(-18,122,0),(14,50,4.5),(30,-32,0)],[(28,-28,0),(44,50,6.5),(66,122,0)],[(0,76,0),(30,68,2.6),(58,73,0)]],
 N=[[(0,120,0),(4,40,5),(3,-22,0)],[(2,-12,0),(28,50,6.5),(56,110,0)],[(55,122,0),(55,50,5),(59,-40,0)]],E=[[(52,-6,0),(14,4,5),(6,50,6.5),(14,96,5),(60,102,0)],[(6,50,3),(24,48,3),(50,45,0)]])
W=dict(U=56,L=66,T=58,I=12,M=80,A=52,N=60,E=54)
def let(c,p=1,fund=5): g=U([risco([(x,y,w*p) for x,y,w in s]) for s in G[c]]); return g.buffer(fund*p*.55).buffer(-fund*p*.55)
def lin(t,p=1,gap=30):
    x=0;o=[]
    for c in t:
        if c==' ': x+=50; continue
        o.append(mv(let(c,p),x)); x+=W[c]+gap
    return o,x-gap
def luz(x,y,r=7): return Point(x,y).buffer(r)
def r1():
    "as duas palavras tem o T no mesmo lugar: um T so, que atravessa as duas e vai embora para cima"
    p=2.0; a=[(c,x) for c,x in zip('UL IMA',(0,86,0,268,316,434)) if c!=' ']; b=[(c,x) for c,x in zip('AN ENA',(-14,72,0,258,350,446)) if c!=' ']; t=U(risco([(200,-300,0),(200,-110,6),(201,60,9*p),(202,260,8*p),(200,420,0)]),risco([(128,14,0),(201,2,5*p),(268,-10,0)]),risco([(150,200,0),(201,190,5*p),(246,182,0)]))
    t=t.buffer(6).buffer(-6); return [mv(let(c,p),x) for c,x in a]+[mv(let(c,p),x,186) for c,x in b]+[t,risco([(32,-26,0),(42,-46,7),(58,-72,0)]),luz(200,-314,8)]
def r2():
    "a linha respira: no meio as hastes vao embora para cima e para baixo. A luz e o acento"
    L,T=lin('ULTIMA ANTENA',2.0,26); f=lambda x,y:(lambda u:(x,50+(y-50)*(1.0+np.where(np.abs(y-50)>46,1,0)*0)+np.sign(y-50)*np.clip(np.abs(y-50)-48,0,99)*(1.2+7.0*np.exp(-(u/.42)**2))))((x-T/2)/(T/2)); return [warp(g,f) for g in L]+[luz(38,-66,7)]
def r3():
    a=U(risco([(-150,420,0),(-60,60,6),(0,-420,0)]),risco([(0,-410,0),(66,60,11),(170,420,0)]),risco([(-90,200,0),(0,176,4),(110,196,0)])); L,T=lin('ULTIMA ANTENA',2.0,34); k=.36; return [a.buffer(7).buffer(-7),luz(0,-438,8)]+[mv(g,-T*k/2,452,k) for g in L]
def r4():
    "metal que nao decidiu parar: as letras escorrem umas nas outras e o reflexo embaixo fecha o simbolo"
    a,ta=lin('ULTIMA',1.9,16); b,tb=lin('ANTENA',1.9,16); k=ta/tb; g=U(a+[mv(q,0,150,k,1) for q in b]); po=U([risco([(x0,y0,2),((x0+x1)/2,(y0+y1)/2+dy,5),(x1,y1,2)]) for x0,y0,x1,y1,dy in ((8,90,96,96,16),(92,96,168,60,18),(178,120,176,170,0),(232,50,274,56,-12),(332,60,372,76,14),(60,214,120,206,12),(190,206,262,206,14),(300,206,340,214,12),(380,206,424,226,12))]); g=U(g,po).buffer(9).buffer(-9); return [g,luz(26,-52,7)]
def r5():
    "sigilo: oito letras esticadas para fora do mesmo ponto; o nome aparece em volta"
    o=[]
    for i in range(12):
        a=i*math.pi/6; L=(420 if i%3==0 else 190 if i%3==1 else 190)*(1.18 if i in (0,) else 1); s=math.sin(a); c=-math.cos(a); o.append(risco([(s*14,c*14,9 if i%3==0 else 5),(s*L*.3,c*L*.3,8 if i%3==0 else 4),(s*L,c*L,0)]))
    g=U(o).buffer(20).buffer(-20); g=g.difference(Point(0,0).buffer(17)); q=[]
    for i,c in enumerate('ULTIMAANTENA'):
        a=(i+.5)*math.pi/6 -(math.pi/2 if 0 else 0); l=mv(let(c,1.5),-W[c]/2,-50); l=af.scale(l,.62,.62,origin=(0,0)); l=af.rotate(l,math.degrees(a) if i in (0,1,2,9,10,11) else math.degrees(a)+180,origin=(0,0)); q.append(af.translate(l,math.sin(a)*262,-math.cos(a)*262))
    return [g,luz(0,0,8)]+q
def r6(): 
    L,T=lin('ULTIMA ANTENA',1.5,20); f=lambda x,y:(lambda a:((230+(100-y)*.9)*np.sin(a),-(230+(100-y)*.9)*np.cos(a)))((x/T-.5)*5.5); return [warp(g,f) for g in L]+[Point(0,0).buffer(212,64).difference(Point(0,0).buffer(209.5,64)),luz(0,208,8)]
def r7():
    o=[];y=0
    for i,c in enumerate('ULTIMAANTENA'[::-1]): s=1.5*.875**i; o.append(mv(let(c,1.6),-W[c]*s/2,y-100*s,s,s*.8)); y-=108*s*.8+8
    return o+[risco([(-150,30,5),(-10,y-60,0)],liso=False),risco([(150,30,5),(10,y-60,0)],liso=False),luz(0,y-72,7)]
def r8():
    s=[(-30,80),(0,20),(4,80),(26,100),(50,70),(56,20),(56,90),(76,98),(100,40),(112,-40),(98,-60),(90,0),(94,90),(116,98),(140,40),(150,-30),(146,90),(168,98),(186,40),(186,96),(206,92),(214,40),(230,24),(238,96),(246,48),(268,26),(276,96),(286,46),(306,28),(312,94),(340,90),(372,40),(350,28),(332,66),(350,98),(378,40),(382,96),(410,88)]; g=risco([(x*1.4,y,3+4*abs(math.sin(i*.9))) for i,(x,y) in enumerate(s)],n=8); s2=[(410,88),(450,44),(430,28),(412,66),(430,98),(456,40),(462,96),(480,60),(500,28),(510,94),(534,80),(552,-20),(548,90),(570,98),(590,66),(616,50),(610,28),(590,40),(594,90),(622,94),(640,40),(640,94),(652,48),(674,28),(680,94),(706,88),(738,40),(716,28),(698,66),(716,98),(744,40),(750,96),(860,60)]; h=risco([(x*1.4,y,3+4*abs(math.sin(i*.9))) for i,(x,y) in enumerate(s2)],n=8); return [U(g,h,risco([(130*1.4,30,0),(152*1.4,22,5),(180*1.4,18,0)]),risco([(528*1.4,30,0),(552*1.4,22,5),(580*1.4,18,0)])),luz(258,-4,6)]
def r9():
    a=mv(let('A',2.2),0,0,1.6,2.4); b=af.scale(a,-1,1,origin=(-24,0)); L,T=lin('ULTIMA ANTENA',2,22); k=.42; asas=[risco([(40+i*4,20+i*42,0),(150+i*10,-10+i*40,6-i),(330-i*30,-90+i*50,0)]) for i in range(4)]; w=U(asas); return [a,b,w,af.scale(w,-1,1,origin=(-24,0)),luz(-24,-96,8)]+[mv(g,-24-T*k/2,330,k) for g in L]
def r10():
    L,T=lin('ULTIMA ANTENA',1.8,20); r=np.random.RandomState(3); f=U([box(-50+i*22,26+30*r.rand(),-50+i*22+18*r.rand()+6,62+20*r.rand()) for i in range(48)]); return [g.difference(f) for g in L]+[luz(42,-58,7)]
TODOS=[r1,r2,r3,r4,r5,r6,r7,r8,r9,r10]
