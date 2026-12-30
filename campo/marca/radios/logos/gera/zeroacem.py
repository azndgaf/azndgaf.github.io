from traco import *
C='c'
def lamina(m=.8):
    Z=forma([(0,0,C),(132,0,C),(122,28),(56,73,C),(126,73,C),(150,100,C),(-14,100,C),(-2,72),(64,28,C),(14,28,C)],mole=m)
    E=lambda k=0:forma([(8,0,C),(124+k,0,C),(104+k,25,C),(40,25,C),(37,38,C),(100+k,38,C),(84+k,59,C),(33,59,C),(29,75,C),(106+k,75,C),(88+k,100,C),(-10,100,C)],mole=m)
    R=forma([(8,0,C),(94,0),(122,12),(118,40),(92,58,C),(134,100,C),(88,100,C),(62,63,C),(35,63,C),(26,100,C),(-12,100,C)],[[(41,24,C),(80,24),(85,32),(76,41),(37,41,C)]],mole=m)
    O=forma([(34,0,C),(104,0),(128,20,C),(118,78),(88,100,C),(18,100),(-6,80,C),(4,22)],[[(47,25,C),(92,25,C),(82,75,C),(34,75,C)]],mole=m)
    A=forma([(62,0,C),(100,0,C),(126,100,C),(86,100,C),(82,82,C),(44,82,C),(30,100,C),(-16,100,C)],[[(74,28,C),(79,60,C),(56,60,C)]],mole=m)
    K=forma([(34,0,C),(126,0,C),(106,27,C),(50,27),(38,40),(34,62),(42,74,C),(110,74,C),(92,100,C),(16,100),(-8,82),(2,24)],mole=m)
    M=forma([(6,0,C),(50,0,C),(72,48,C),(112,0,C),(158,0,C),(161,100,C),(114,100,C),(118,50,C),(80,94,C),(62,94,C),(42,48,C),(28,100,C),(-14,100,C)],mole=m)
    return dict(Z=Z,E=E(),E2=E(6),R=R,O=O,A=A,C=K,M=M)
W=dict(Z=138,E=116,E2=118,R=130,O=130,A=126,C=118,M=162)
SEQ=['Z','E','R','O',' ','A',' ','C','E2','M']
def linha(seq=SEQ,gap=6,esp=34,D=None):
    D=D or lamina(); x=0;o=[]
    for k in seq:
        if k==' ': x+=esp; continue
        o.append(mv(D[k],x)); x+=W[k]+gap
    return o,x
def lam(x0,y0,x1,y1,w): "faixa que afina: rastro"; return risco([(x0,y0,.1),((x0*2+x1)/3,(y0*2+y1)/3,w*.45),(x1,y1,w)],liso=False,seco=True)
def r1():
    "acelera: letra cresce e deita, a borracha fica no chao"
    L,T=linha(gap=1,esp=22); k=1.7
    f=lambda x,y:((np.exp(k*x/T)-1)/(np.e**k-1)*T*1.12-(y-100)*(.18+.42*x/T), 100-(100-y)*(.42+1.75*np.clip(x/T,0,2)**1.6)-.05*x)
    return [warp(q,f) for q in L]
def script():
    Z=U(risco([(6,14,8),(30,-2,22),(70,4,20),(92,-8,16),(60,36,16),(10,92,18),(44,86,20),(90,100,22),(120,78,8)]),risco([(26,48,6),(56,42,14),(84,40,5)]))
    e=risco([(-6,74,8),(26,66,10),(44,44,16),(30,30,14),(10,54,20),(18,88,22),(44,92,14),(70,66,8)])
    r=risco([(-4,72,8),(18,34,18),(30,28,12),(36,42,12),(52,38,14),(50,66,20),(58,92,16),(80,68,8)])
    o=U(risco([(36,30,12),(10,46,18),(10,82,20),(34,94,18),(54,70,18),(44,36,14),(28,34,10)]),risco([(44,40,8),(62,50,9),(84,42,7)]))
    a=U(risco([(50,36,12),(26,32,14),(6,60,20),(18,92,18),(44,76,12),(56,44,12)]),risco([(58,30,16),(52,66,20),(62,92,16),(88,66,7)]))
    c=risco([(74,20,16),(66,-4,18),(28,6,20),(0,52,26),(20,96,24),(60,92,14),(88,66,8)])
    m=U(risco([(0,36,12),(14,34,18),(10,92,18)]),risco([(12,64,8),(34,32,16),(40,54,20),(36,92,18)]),risco([(40,62,8),(62,30,16),(70,54,20),(68,86,18),(90,94,14),(130,60,6)]))
    return [(Z,104),(e,58),(r,66),(o,104),(a,112),(c,78),(e,58),(m,110)]
def r2():
    x=0;o=[]
    for g,w in script(): o.append(mv(g,x)); x+=w
    t=risco([(x-30,92,10),(x+66,60,16),(x+90,96,28),(x-40,136,34),(300,142,26),(60,160,20),(-120,196,2)])
    q=U(o+[t]); return [warp(q,lambda x,y:(x-.36*y,(y-70)*(.8+.5*x/700)+70-.17*x))]
def r3():
    D=lamina(); a,ta=linha(['Z','E','R','O'],2); b,tb=linha(['C','E2','M'],2); k=ta/tb
    a=[mv(g,0,0,1,1,sk=-14) for g in a]; b=[mv(g,-22,118,k,1.1,sk=-14) for g in b]
    fa=lam(-260,92,30,92,14); fb=risco([(ta-50,215,16),(ta+120,216,9),(ta+290,216,.1)],liso=False,seco=True)
    A=mv(D['A'],ta-38,12,.8,sk=-14); return a+b+[A,fa,fb]
def r4():
    L,T=linha(gap=2,esp=18); return [warp(q,lambda x,y:(x*.55-.10*y,100-(100-y)*(.55+3.1*np.clip(x/T,0,2)**2.6))) for q in L]
def r5():
    L,T=linha(gap=4,esp=30); g=[mv(q,0,0,sk=-20) for q in L]; b=forma([(60,-14,C),(T+190,-14,C),(T+60,6,C),(44,8,C)]); p=risco([(T-60,97,6),(T+40,97,4),(T+170,97,.1)],liso=False,seco=True); return g+[b,p]
def farpa(g,n,L,seed,peso=1):
    r=np.random.RandomState(seed); o=[g]
    for q in getattr(g,'geoms',[g]):
        e=q.exterior
        for i in range(n):
            d=(i+r.rand()*.7)/n*e.length; p,p2=e.interpolate(d),e.interpolate(d+1); a=math.atan2(p2.y-p.y,p2.x-p.x); 
            nx,ny=math.sin(a),-math.cos(a)
            if q.contains(Point(p.x+nx*2,p.y+ny*2)): nx,ny=-nx,-ny
            l=L*(.5+r.rand()); s=1 if nx>0 else -1
            o.append(risco([(p.x-nx*4,p.y-ny*4,L*.30*peso),(p.x+nx*l*.45,p.y+ny*l*.45,L*.16*peso),(p.x+nx*l*.8+s*l*.5,p.y+ny*l*.8,.1)]))
    return U(o)
def r6():
    L,T=linha(gap=0,esp=20); g=[warp(q,lambda x,y:(x-.3*y+14*np.sin(y/30),y+10*np.sin(x/60))) for q in L]; return [farpa(q,5,34,i+3) for i,q in enumerate(g)]
def r7():
    L,T=linha(gap=4,esp=28); return [warp(q,lambda x,y:((lambda k:(x*k*1.5, 60+(y-60)*k*1.9-60*k))(.34/(1.0-.70*np.clip(x/T,-.1,1.1))))) for q in L]
def r8():
    L,T=linha(gap=2,esp=22); g=[mv(q,0,0,.62,.8,sk=-16) for q in L]; o=[]
    r=np.random.RandomState(4)
    for i in range(3):
        a0=r.rand()*6.28; n=60; R=170+i*17; pts=[(290+R*1.25*math.cos(a0+t*5.6/n),40+R*.62*math.sin(a0+t*5.6/n),3+11*abs(math.sin(t/n*3.1))) for t in range(n)]; o.append(risco(pts,n=3))
    an=U(o).difference(U(g).buffer(9)); return g+[an]
def r9():
    L,T=linha(gap=3,esp=24); g=U([mv(q,0,0,sk=-22) for q in L]); o=[]
    for i,y in enumerate([12,27,43,58,74,88]): o.append(risco([(-60,y,7),(T*.45,y,4),(T*(.95-.06*i),y,.1)],liso=False))
    s=[lam(-260+30*i,y,20,y,9) for i,y in enumerate([6,20,35,50,66,81,95])]; return [g.difference(U(o)),U(s).difference(U(o))]
def r10():
    D=lamina(); z=mv(D['Z'],0,0,2.6,2.2,sk=-14); L,T=linha(gap=2,esp=20); t=[mv(q,-60,88,.62,.52,sk=-14) for q in L]; fx=U(t).convex_hull.buffer(8)
    return [z.difference(fx)]+t
TODOS=[r1,r2,r3,r4,r5,r6,r7,r8,r9,r10]
