from traco import *
C='c'; V=False
def S(*st,w=38): return U([risco([(x,y,w) for x,y in s],liso=l) for s,l in st])
def arco(cx,cy,rx,ry,w,n=30): return risco([(cx+rx*math.cos(t/n*6.2832),cy+ry*math.sin(t/n*6.2832),w) for t in range(n+1)],n=3)
def coracao(s=1,x=0,y=0,r=0): 
    g=forma([(50,96,C),(18,66),(2,34),(8,10),(28,2),(44,10),(50,24,C),(57,9),(74,1),(94,10),(99,34),(82,66)]).buffer(3).buffer(-1.5); return af.translate(af.rotate(af.scale(g,s,s,origin=(0,0)),r,origin='center'),x,y)
def cara(s=1,x=0,y=0,r=0):
    "quem aprontou: um olho fechado, sobrancelha em pe, sorriso de lado"
    g=U(af.scale(Point(33,40).buffer(6.4),1,1.35),risco([(58,42,2),(67,36,6),(77,41,2)]),risco([(24,25,2),(32,20,5),(42,24,2)]),risco([(36,60,2),(50,66,6),(66,60,6),(74,50,2)]),risco([(70,45,1.5),(76,50,4.5),(78,56,1.5)])); g=af.scale(g,s,s,origin=(0,0)); b=coracao(s); return af.translate(af.rotate(g,r,origin=b.envelope.centroid),x,y)
def baixa(w=38):
    return dict(l=S(([(16,-56),(14,36),(24,88),(46,90)],1),w=w),o=arco(44,54,30,34,w),v=S(([(10,18),(36,84),(64,18)],0),w=w),e=S(([(20,56),(66,52),(66,28),(42,16),(16,38),(20,76),(44,92),(72,84)],1),w=w*.86),z=S(([(12,20),(66,18),(16,88),(72,88)],0),w=w),i=S(([(16,22),(16,90)],0),w=w),n=S(([(14,90),(14,20)],0),([(14,50),(34,22),(60,32),(64,90)],1),w=w),h=S(([(14,-56),(14,90)],0),([(14,50),(34,22),(60,32),(64,90)],1),w=w),s=S(([(66,30),(42,16),(18,30),(42,52),(66,72),(42,92),(12,82)],1),w=w*.9))
LB=dict(l=56,o=92,v=78,e=88,z=84,i=36,n=82,h=82,s=82)
def alta(w=40):
    return dict(L=S(([(18,14),(18,86),(66,86)],0),w=w),O=arco(48,50,32,38,w),V=S(([(12,14),(42,86),(74,14)],0),w=w),E=S(([(66,14),(18,14),(18,86),(68,86)],0),([(18,50),(56,50)],0),w=w*.9),Z=S(([(14,14),(70,14),(16,86),(74,86)],0),w=w),I=S(([(18,14),(18,86)],0),w=w),N=S(([(18,86),(18,14),(68,86),(68,14)],0),w=w*.94),H=S(([(18,14),(18,86)],0),([(68,14),(68,86)],0),([(18,50),(68,50)],0),w=w),S=S(([(68,26),(44,12),(18,28),(44,50),(70,70),(44,88),(14,76)],1),w=w*.94))
LA=dict(L=74,O=102,V=88,E=78,Z=90,I=38,N=92,H=92,S=88)
def lin(t,D,W,gap=4,pos=None):
    x=0;o=[]
    for i,c in enumerate(t):
        dy,r,s=pos[i] if pos else (0,0,1); o.append(mv(D[c],x,dy+100*(1-s),s,r=r)); x+=W[c]*s+gap
    return o,x
def fio(L,b=4.5):
    o=[]
    for i,g in enumerate(L):
        for h in L[i+1:]: g=g.difference(h.buffer(b))
        o.append(g)
    return o
P1=[(0,-5,1.05),(4,6,1),(-4,-5,1.02),(6,4,.98),(-2,-7,1.06),(2,5,1),(-4,-3,1),(4,6,1),(-2,-6,1.04),(3,7,1.02)]
def _base1():
    D=baixa(); W_=dict(LB,o=92); L,x=lin('lovezinhos',D,W_,-2,P1); k=1.42; dx=44
    L=[L[0]]+[None]+[af.translate(g,dx,0) for g in L[2:]]; X0=LB['l']*1.05-14; Y0=-30; h=coracao(k,X0,Y0,-9); b=L[5].bounds; pt=coracao(.44,b[0]-3,b[1]-56,12)
    resto=fio(L[2:]); resto=[g.difference(h.buffer(4.5)) for g in resto]; l=L[0].difference(h.buffer(4.5)); return [l,h]+resto+[pt],cara(k,X0,Y0,-9)
def r1(): L,c=_base1(); L[1]=L[1].difference(c); return L
def r2():
    s=[(-40,70),(0,40),(20,-20),(6,-50),(-8,-10),(4,70),(30,92),(56,60),(80,24),(56,30),(52,74),(80,90),(104,60),(110,28),(120,24),(132,60),(146,90),(170,60),(172,24),(186,30),(196,60),(226,48),(236,24),(214,20),(204,56),(222,90),(254,78),(272,28),(316,24),(276,88),(320,86),(344,30),(342,84),(362,88),(380,30),(382,88),(392,44),(420,26),(432,84),(452,90),(474,-10),(466,-48),(458,0),(462,88),(476,42),(500,28),(512,84),(534,84),(552,34),(580,22),(562,34),(556,76),(584,90),(606,54),(600,28),(622,34),(650,24),(626,34),(656,66),(636,92),(700,100),(740,60)]
    g=risco([(x*1.25,y,17) for x,y in s],n=8); return [g,coracao(.62,905,-8,14)]
def r3():
    D=alta(44); a,x=lin('LOVE',D,LA,-2,[(0,-4,1),(3,4,1),(-3,-3,1),(3,4,1)]); a=[mv(g,0,0,1.62) for g in a]; b,y=lin('ZINHOS',alta(40),LA,-1,[(0,3,1),(4,-3,1),(0,2,1),(4,-3,1),(0,3,1),(3,-4,1)]); k=x*1.62/y; b=[mv(g,2,150,k*.98) for g in b]; return fio(a+b,5)
def r4():
    a,x=lin('LOVE',alta(42),LA,-4); b,y=lin('ZINHOS',alta(38),LA,-4); a=[mv(g,(520-x*1.44)/2,0,1.44) for g in a]; b=[mv(g,(520-y)/2+4,142,1.0,1.75) for g in b]
    def f(X,Y): u=(X-260)/260; t=Y/320; w=np.where(t<.42,1,np.cos((t-.42)/.62*1.42)); topo=-34*np.cos(u*math.pi*1.0)*0+ -46*np.abs(np.sin(u*math.pi))**.8+30; return 260+u*260*w*1.08,Y+topo*np.clip(1-t,0,2)**1.2
    return [warp(g,f) for g in a+b]
def _base5():
    "chaveiro: coracao com cara de quem aprontou, e o nome em conta de plastico no cordao"
    k=3.0; h=coracao(k,-150,-300,-5); an=arco(8,-332,34,34,11); co=[];le=[]
    for i,c in enumerate('LOVEZINHOS'):
        t=(i-4.5)/4.5; x=t*372; y=92-104*t*t; q=Point(x,y).buffer(44); l=af.scale(alta(27)[c],.60,.60,origin=(0,0)); b=l.bounds; l=af.rotate(af.translate(l,x-(b[0]+b[2])/2,y-(b[1]+b[3])/2),-t*24,origin=(x,y)); co.append(q); le.append(l)
    fi=U(risco([(t*430,90-104*t*t*1.0,6) for t in np.linspace(-1,1,20)],n=4)); return [h],[an],co,le,fi,cara(k,-150,-300,-5)
def r5(): h,an,co,le,fi,c=_base5(); return [h[0].difference(c),an[0]]+[q.difference(l) for q,l in zip(co,le)]+[fi.difference(U(co))]
def r6(): L,x=lin('LOVEZINHOS',alta(48),LA,-12,[(0,-9,1),(5,8,1.02),(-6,-7,1.05),(3,7,1),(0,-9,1.05),(6,8,1),(-2,-6,1),(3,7,1.02),(-4,-8,1),(4,9,1.04)]); return fio(L,6)
def r7():
    "o nome e o sorriso; dois coracoes sao os olhos, e um pisca"
    L,x=lin('LOVEZINHOS',alta(42),LA,0); c=x/2
    f=lambda X,Y:(lambda u:(c+(X-c)*.94-(Y-50)*u*.44,Y*(1.16-.18*u*u)+168*(1-u*u)-34))((X-c)/c)
    g=[warp(q,f) for q in L]; ol=coracao(1.5,c-266,-122,-8); pi=risco([(c+104,-22,8),(c+140,-62,28),(c+190,-76,34),(c+240,-60,28),(c+274,-18,8)]); so=risco([(c-268,-146,4),(c-196,-184,20),(c-112,-160,4)]); return fio(g,4)+[ol,pi,so]
def r8():
    D=baixa(); L,x=lin('ovezinhos',D,LB,-2,P1[1:]); h=coracao(1.9,-150,-70,-8); r=risco([(-60,100,22),(-10,150,20),(200,140,18),(500,150,16),(690,130,14),(740,90,12)]); p=forma([(724,96,C),(760,40,C),(772,100,C),(748,88)]); l=af.translate(baixa(30)['l'],-84,-14); return [h.difference(l.buffer(0)),U(r,p)]+fio(L)
def r9():
    a,x=lin('LOVE',alta(42),LA,-2); b,y=lin('ZINHOS',alta(42),LA,-2); a=[mv(g,0,0,1,r=0) for g in a]; A=af.rotate(U(a),-7,origin=(x,100)); B=af.translate(af.rotate(U(b),7,origin=(0,100)),x+12,6); f=risco([(x-60,-8,40),(x+70,24,40)],liso=False); bu=U([Point(x-14+i*14,4+j*12+i*3).buffer(2.6) for i in range(3) for j in range(2)]); return [A.difference(f.buffer(5)),B.difference(f.buffer(5)),f.difference(bu)]
def r10(): h=coracao(3); l=mv(alta(34)['L'],52,40,1.35); z=mv(alta(30)['Z'],138,92,1.2); return [h.difference(U(l,z))]
def _r7(): return r7()
TODOS=[r1,r2,r3,r4,r5,r6,_r7,r8,r9,r10]
