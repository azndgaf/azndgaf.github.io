from traco import *
C='c'
def deco(f=26,t=5):
    "1930 de selo de disco: uma perna gorda, o resto fio. O gordo cai sempre do lado da luz"
    V=lambda x,w,y0=0,y1=100: box(x,y0,x+w,y1)
    A=U(Polygon([(34,0),(46,0),(84,100),(84-f,100)]),Polygon([(36,0),(41,0),(5,100),(0,100)]),box(14,66,64,66+t))
    G=U(forma([(78,24,C),(60,0),(34,2),(4,30),(4,72),(34,99),(62,99),(80,76,C),(80,54,C),(50,54,C),(50,59,C),(70,59,C),(70,78),(54,93),(f+8,84),(f+6,20),(50,7),(73,26,C)]))
    Uu=forma([(0,0,C),(f,0,C),(f,68),(40,93),(68,66),(68,0,C),(73,0,C),(73,66),(42,102),(2,74)])
    L=U(V(0,f),box(0,100-t,62,100),Polygon([(57,74),(62,74),(62,100),(50,100)])); H=U(V(0,f),V(70,t),box(0,52,72,52+t))
    Cc=forma([(78,26,C),(60,0),(34,2),(4,30),(4,72),(34,99),(62,99),(80,74,C),(75,72,C),(56,93),(f+8,84),(f+6,20),(50,7),(73,28,C)])
    E=U(V(0,f),box(0,0,60,t),box(0,100-t,64,100),box(0,48,48,48+t),Polygon([(60,0),(60,26),(55,26),(48,5)]),Polygon([(64,100),(64,72),(59,72),(50,95)]))
    return dict(A=A,G=G,U=Uu,L=L,H=H,C=Cc,E=E)
WD=dict(A=88,G=88,U=82,L=68,H=82,C=86,E=72)
def grossa(m=1.6):
    "letra de cartaz pintado, cunha e barriga"
    A=forma([(36,0,C),(60,0,C),(98,100,C),(56,100,C),(54,84,C),(32,84,C),(30,100,C),(-6,100,C)],[[(43,34,C),(50,66,C),(36,66,C)]],mole=m); G=forma([(92,30,C),(70,38,C),(60,26),(44,30),(38,52),(46,74),(58,74),(60,64,C),(50,62,C),(52,46,C),(96,46,C),(94,84),(56,102),(12,88),(0,50),(14,12),(54,-2),(86,10)],mole=m)
    Uu=forma([(-2,0,C),(40,0,C),(40,60),(50,74),(60,60),(60,0,C),(94,0,C),(92,66),(70,98),(26,100),(2,72)],mole=m); L=forma([(0,0,C),(42,0,C),(40,68,C),(62,66,C),(74,54,C),(76,100,C),(0,100,C),(4,50)],mole=m); H=forma([(0,0,C),(40,0,C),(38,36,C),(60,36,C),(60,0,C),(98,0,C),(94,50),(98,100,C),(58,100,C),(60,64,C),(38,64,C),(40,100,C),(0,100,C),(4,50)],mole=m)
    K=forma([(92,34,C),(68,40,C),(58,26),(44,30),(38,52),(46,74),(60,72),(70,60,C),(94,66,C),(78,96),(40,102),(8,84),(0,48),(16,10),(54,-2),(84,8)],mole=m); E=forma([(0,0,C),(80,0,C),(82,32,C),(60,28),(40,30,C),(40,37,C),(66,36,C),(66,62,C),(40,60,C),(40,70,C),(64,72),(86,64,C),(86,100,C),(0,100,C),(4,50)],mole=m); return dict(A=A,G=G,U=Uu,L=L,H=H,C=K,E=E)
WG=dict(A=94,G=100,U=98,L=80,H=102,C=98,E=90)
def lin(t,D,W,g=8):
    x=0;o=[]
    for c in t:
        if c==' ': x+=38; continue
        o.append(mv(D[c],x)); x+=W[c]+g
    return o,x-g
def anel(r,w,cx=0,cy=0): return Point(cx,cy).buffer(r,64).difference(Point(cx,cy).buffer(r-w,64))
def roda(L,T,R,ang0,abre,dentro=False,h=1,cy=0):
    "escreve em roda. dentro = pe para fora, leitura por baixo"
    def f(x,y):
        u=(x/T-.5)*abre
        if not dentro: a=ang0+u; r=R+(100-y)*h; return r*np.sin(a),cy-r*np.cos(a)
        a=ang0-u; r=R-(100-y)*h+100*h; return r*np.sin(a),cy-r*np.cos(a)
    return [warp(g,f) for g in L]
def olho(cx,cy,s=1,n=9,raio=1.0):
    "palpebra fechada; os cilios sao raio de sol de 1930, virado para baixo"
    p=risco([(cx-120*s,cy-14*s,2*s),(cx-70*s,cy+16*s,13*s),(cx,cy+30*s,18*s),(cx+70*s,cy+16*s,13*s),(cx+120*s,cy-14*s,2*s)]); o=[p,risco([(cx-104*s,cy-48*s,1),(cx-54*s,cy-70*s,6*s),(cx+10*s,cy-74*s,7*s),(cx+70*s,cy-60*s,5*s),(cx+108*s,cy-34*s,1)])]
    for i in range(n):
        t=(i/(n-1)-.5)*2; x=cx+t*92*s; y=cy+(30-26*t*t)*s; a=1.571-t*.95; l=(64-14*abs(t))*s*raio*(1 if i%2==0 else .66); o.append(Polygon([(x-4*s*math.sin(a),y+4*s*math.cos(a)),(x+math.cos(a)*l,y+math.sin(a)*l),(x+4*s*math.sin(a),y-4*s*math.cos(a))]).buffer(1*s))
    return U(o)
def agulha(x0,y0,x1,y1,w=16):
    "agulha de costura cega: ponta redonda, buraco que e um olho fechado"
    L=math.hypot(x1-x0,y1-y0); g=U(risco([(0,0,w*.9),(L*.10,0,w*1.5),(L*.24,0,w),(L*.8,0,w*.86),(L,0,w*.72)])).difference(risco([(L*.035,0,1),(L*.10,0,w*.62),(L*.17,0,1)])); g=U(g,risco([(L*.045,-1,.6),(L*.10,w*.10,w*.18),(L*.16,-1,.6)])); return af.translate(af.rotate(g,math.degrees(math.atan2(y1-y0,x1-x0)),origin=(0,0)),x0,y0)
def r1():
    "selo: o nome em volta, a palpebra fechada no meio, e o furo do disco cai como lagrima"
    a,ta=lin('AGULHA',deco(27,6),WD,12); b,tb=lin('CEGA',deco(27,6),WD,14); return roda(a,ta,196,0,2.75,h=1.12)+roda(b,tb,196,math.pi,1.86,True,h=1.12)+[anel(346,10),anel(328,3),anel(172,3),olho(0,-84,1.0,11,.82)]+[af.rotate(Polygon([(-262,0),(-250,-13),(-238,0),(-250,13)]),q,origin=(0,0)) for q in (-28,208)]
def cursiva():
    A=U(risco([(-18,104,5),(6,98,9),(34,52,12),(58,-8,17),(66,-18,14),(64,40,22),(66,92,17),(88,98,8),(104,76,4)]),risco([(8,64,4),(40,54,10),(88,56,4)]),risco([(66,-16,12),(40,-26,9),(6,-10,10),(-14,24,8),(2,36,4)])); g=U(risco([(56,42,8),(30,34,11),(8,60,17),(18,92,15),(44,80,10),(58,46,8)]),risco([(60,36,13),(54,92,17),(38,146,15),(8,154,10),(4,132,7),(50,104,7),(88,72,4)])); u=risco([(-2,48,4),(14,36,14),(8,82,17),(26,96,11),(50,72,8),(58,36,14),(52,84,16),(68,97,9),(88,72,4)]); l=risco([(-4,76,4),(28,34,8),(40,-22,10),(26,-34,9),(12,10,16),(12,84,17),(30,97,9),(50,74,4)]); h=U(risco([(-4,76,4),(28,30,8),(36,-22,10),(24,-34,9),(10,20,16),(4,96,15)]),risco([(8,66,6),(32,38,12),(48,50,16),(44,86,16),(60,97,9),(80,74,4)])); a=U(risco([(52,44,8),(28,34,11),(6,62,17),(16,94,15),(42,80,10),(56,46,8)]),risco([(58,36,14),(52,82,17),(66,97,10),(90,72,4)])); K=risco([(76,14,12),(66,-14,12),(36,-14,13),(4,22,18),(0,64,22),(24,98,18),(58,92,9),(86,66,4)]); e=risco([(0,74,4),(34,60,8),(44,40,11),(26,34,11),(6,58,16),(16,92,16),(42,92,8),(66,68,4)]); return [(A,100),(g,84),(u,84),(l,46),(h,76),(a,112),(K,80),(e,62),(g,84),(a,90)]
def r2():
    x=0;o=[]
    for g,w in cursiva(): o.append(mv(g,x)); x+=w
    r=risco([(x-6,74,5),(x+30,60,9),(x+40,100,14),(x-60,138,20),(x-330,132,14),(x-620,152,17),(x-800,178,3)]); g=U(o+[r]); return [warp(g,lambda X,Y:(X-.24*Y,Y-.09*X))]
def r3():
    a,ta=lin('AGULHA',deco(30,5),WD,12); b,tb=lin('CEGA',deco(30,5),WD,12); k=ta/tb; b=[mv(g,0,122,k,k) for g in b]; y=122+100*k; return a+b+[box(0,-22,ta,-14),box(0,-10,ta,-7),box(0,y+8,ta,y+11),box(0,y+15,ta,y+23)]
def r4():
    a,t=lin('AGULHA CEGA',grossa(),WG,3); g=[warp(q,lambda X,Y:(X,Y+22*np.sin(X/t*6.28))) for q in a]; n=risco([(x,50+22*math.sin(x/t*6.28),13) for x in np.linspace(-70,t+60,30)],n=4); e=agulha(-250,30,-40,46,24); o=[q.difference(n.buffer(4)) if i%2 else q for i,q in enumerate(g)]; m=U([q.buffer(4) for i,q in enumerate(g) if i%2==0]); return o+[n.difference(m),risco([(-240,28,6),(-300,10,6),(-330,60,6),(-270,110,6),(-180,90,2)]),e]
def r5():
    s=risco([(math.cos(t*.2)*(26+t*1.15),math.sin(t*.2)*(26+t*1.15),7) for t in range(0,190)],n=2); a,ta=lin('AGULHA CEGA',grossa(),WG,2); k=.56; fx=box(-ta*k/2-10,-34,ta*k/2+10,34); return [s.difference(fx)]+[mv(g,-ta*k/2,-28,k) for g in a]
def r6():
    a,ta=lin('AGULHA',deco(26,5),WD,8); b,tb=lin('CEGA',deco(26,5),WD,8); q=lambda r:Polygon([(-r*1.75,0),(-r*.9,-r*.62),(r*.9,-r*.62),(r*1.75,0),(r*.9,r*.62),(-r*.9,r*.62)]); m=U(q(300).difference(q(291)),q(282).difference(q(279))); k=.82; return [m]+[mv(g,-ta*k/2,-132,k,k*1.0) for g in a]+[mv(g,-tb*k/2,58,k) for g in b]+[olho(0,0,.62,9,.7)]
def r7():
    "a palpebra e o horizonte do selo; o nome senta em cima dela e os cilios viram raio"
    a,ta=lin('AGULHA',grossa(),WG,1); b,tb=lin('CEGA',grossa(),WG,1); f=lambda T,y0,h,R:(lambda X,Y:(lambda u:(u*R*2,y0+(Y-100)*h*(1-.34*(2*u)**2)+ 64*(1-(2*u)**2)))(X/T-.5))
    A=[warp(g,f(ta,-112,.96,232)) for g in a]; B=[warp(g,f(tb,6,.98,262)) for g in b]; p=risco([(-338,-60,2),(-230,18,15),(0,84,27),(230,18,15),(338,-60,2)]); o=[]
    for i in range(23):
        t=(i/22-.5)*2; x=t*292; y=88-122*t*t+0; an=1.571-t*1.02; l=(150-44*abs(t))*(1 if i%2==0 else .60); w=9 if i%2==0 else 5; o.append(Polygon([(x-w*math.sin(an),y+w*math.cos(an)),(x+math.cos(an)*l,y+math.sin(an)*l),(x+w*math.sin(an),y-w*math.cos(an))]).buffer(1))
    ci=Point(0,-14).buffer(372,64); return A+B+[p,U(o).intersection(Point(0,-14).buffer(330,64)),anel(372,10,0,-14),anel(352,3,0,-14)]
def r8(): D=deco(34,6); a=mv(D['A'],0,0,2.6); c=mv(D['C'],70,30,2.6); return [a.difference(c.buffer(7)),c,anel(210,8,190,150),anel(196,3,190,150)]
def r9():
    x=0;o=[]
    for g,w in cursiva(): o.append(mv(g.buffer(-2.2),x)); x+=w
    g=warp(U(o),lambda X,Y:(X-.2*Y,Y)); f=risco([(x-22,76,3),(x+24,40,5),(x+90,60,5),(x+100,150,5),(x-160,176,5),(x-420,150,5),(x-640,168,5),(x-800,130,5),(x-870,120,4)]); return [g,f,agulha(-150,118,260-150,200,17)]
def r10():
    "o disco risca, a gente insiste: a mesma palavra pula tres vezes no mesmo risco"
    a,ta=lin('AGULHA',grossa(),WG,1); b,tb=lin('CEGA',grossa(),WG,1); k=ta/tb; L=a+[mv(g,0,108,k) for g in b]; Lz=U(L); H_=108+100*k; o=[]; co=[(0,.0),(.30,30),(.52,-26),(.76,20)]
    for i,(c,d) in enumerate(co):
        y0=c*H_; y1=(co[i+1][0] if i<3 else 1.02)*H_; q=Polygon([(-80,y0+14+2),(ta+80,y0-14+2),(ta+80,y1-14-2),(-80,y1+14-2)]) if i else Polygon([(-80,-30),(ta+80,-30),(ta+80,y1-14-2),(-80,y1+14-2)]); 
        if i==3: q=Polygon([(-80,y0+16),(ta+80,y0-12),(ta+80,H_+30),(-80,H_+30)])
        o.append(af.translate(Lz.intersection(q),d,0))
    return o
TODOS=[r1,r2,r3,r4,r5,r6,r7,r8,r9,r10]
