# dragao da Liberdade, terceira versao: gramatica de xilogravura (Kuniyoshi, anos 1820-40, estudado de olho; desenho nosso).
# regras: juba em massa com fio fino, cabeca de tres quartos com os dois olhos, traco de pincel que engrossa e afina, tinta chapada, cinco cores
import math,random,io,numpy as np,cairosvg
from PIL import Image,ImageFilter,ImageChops
from scipy.interpolate import splprep,splev
E=3; W,H=700,420
NA='#16120e'; PE='#33443d'; PE2='#26352f'; AZ='#1f6a74'; AZ2='#12454d'; SA='#d5705a'; SA2='#e9a78c'; VE='#b93a28'; OC='#d8ae55'; OC2='#a9772f'; CR='#f0e3c2'
def curva(P,n=900):
    P=np.array(P,float); tck,_=splprep(P.T,s=0,k=min(3,len(P)-1)); return np.array(splev(np.linspace(0,1,n),tck)).T
j=lambda P:'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)
def norma(c): d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; return d,np.stack([d[:,1],-d[:,0]],1)
def pincel(P,w,a=.15,b=.15,cor=NA,pico=.45,n=None,op=1,cru=False):   # traco: entra fino, engrossa em 'pico', sai fino
    c=np.array(P,float) if cru else curva(P,n or 40); m=len(c); _,no=norma(c); u=np.linspace(0,1,m); f=np.where(u<pico,a+(1-a)*np.sin(u/pico*math.pi/2)**.9,b+(1-b)*np.cos((u-pico)/(1-pico)*math.pi/2)**.9); q=(w/2*f)[:,None]; return f'<path d="M{j(np.concatenate([c+no*q,(c-no*q)[::-1]]))}Z" fill="{cor}"'+(f' opacity="{op}"' if op<1 else '')+'/>'
def chapa(d,cor,tr=0,op=1): return f'<path d="{d}" fill="{cor}"'+(f' stroke="{NA}" stroke-width="{tr}" stroke-linejoin="round"' if tr else '')+(f' opacity="{op}"' if op<1 else '')+'/>'
def mecha(A,B,n=12,cor=OC,raiz=OC2,fio=.85,cont=2.0,seed=0,q=46):   # massa de pelo: dois lados que se encontram na ponta, e o meio todo riscado de fio
    a,b=curva(A,q),curva(B,q); g=random.Random(seed); idg=f'g{abs(hash((round(A[0][0],1),round(A[0][1],1),round(B[0][1],1),seed)))%10**8}'; r=(a[0]+b[0])/2; p=a[-1]; o=f'<linearGradient id="{idg}" gradientUnits="userSpaceOnUse" x1="{r[0]:.1f}" y1="{r[1]:.1f}" x2="{p[0]:.1f}" y2="{p[1]:.1f}"><stop offset="0" stop-color="{raiz}"/><stop offset=".38" stop-color="{cor}"/><stop offset="1" stop-color="{cor}"/></linearGradient>'+chapa('M'+j(np.concatenate([a,b[::-1]]))+'Z',f'url(#{idg})')
    for k in range(1,n):
        v=k/n+g.uniform(-.012,.012); c=a*(1-v)+b*v; i0=int(g.uniform(0,.10)*q); i1=int(g.uniform(.72,.99)*q); o+=pincel(c[i0:i1],fio*g.uniform(.8,1.25),.5,.15,pico=.3,cru=True)
    return o+pincel(a,cont,.45,.2,pico=.5,cru=True)+pincel(b,cont*1.1,.45,.2,pico=.55,cru=True)
# ---------- corpo
C=curva([(486,112),(520,88),(566,78),(612,96),(637,146),(630,206),(584,238),(490,206),(400,166),(322,128),(254,97),(180,88),(112,108),(68,156),(52,216),(60,268),(92,298),(124,284),(122,258),(104,254)])
_,NO=norma(C); L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]); LT=L[-1]; VIRA=.40
def meia(s): u=s/LT; return 28*min(1,.80+u*1.5)*(1-max(0,(u-.38)/.62)**1.30*.88)
def pt(s,v):
    s=min(max(s,0),LT); i=np.interp(s,L,np.arange(len(L))); f=lambda A:np.array([np.interp(i,np.arange(len(A)),A[:,k]) for k in(0,1)]); return f(C)+f(NO)*meia(s)*v*(1 if s/LT<VIRA else -1)
def corpo(LTV=None):
    LTV=LT if LTV is None else LTV; S=np.linspace(0,LTV,300); aa=np.array([pt(s,1) for s in S]); bb=np.array([pt(s,-1) for s in S]); sil='M'+j(np.concatenate([aa,bb[::-1]]))+'Z'; g=random.Random(4)
    o=f'<path d="{sil}" fill="none" stroke="{CR}" stroke-width="5.4" stroke-linejoin="round" opacity=".50"/><clipPath id="cp"><path d="{sil}"/></clipPath><g clip-path="url(#cp)"><path d="{sil}" fill="{PE2}"/>'
    s=LT; k=0; nf=5; VB=-.34
    while s>-14:
        h=meia(s); p=max(2.6,h*.54)
        if s-p*1.2<=LTV:
            for i in range(nf+1):
                w=(1-VB)/nf*.56; v=VB+(i+(.5 if k%2 else 0))*((1-VB)/nf)
                if v>1.08: continue
                g=random.Random(k*97+i*13+5)
                a,b,m=pt(s-p*.2,v-w),pt(s-p*.2,v+w),pt(s+p*1.02,v); c1,c2=pt(s+p*.86,v-w*1.02),pt(s+p*.86,v+w*1.02); perto=v<VB+.36; verm=g.random()<(.62 if perto else .035); cor=VE if verm else (PE if g.random()<.72 else '#3d4a3a'); d=f'M{a[0]:.1f} {a[1]:.1f}C{c1[0]:.1f} {c1[1]:.1f} {c1[0]:.1f} {c1[1]:.1f} {m[0]:.1f} {m[1]:.1f}C{c2[0]:.1f} {c2[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {b[0]:.1f} {b[1]:.1f}Z'; o+=chapa(d,cor)
                if h>5:   # fio de pincel na borda solta da escama: grosso na barriga dela, fino no encosto
                    t_=np.linspace(0,1,9)[:,None]; q1=(1-t_)**3*a+3*(1-t_)**2*t_*c1+3*(1-t_)*t_**2*c1+t_**3*m; q2=(1-t_)**3*m+3*(1-t_)**2*t_*c2+3*(1-t_)*t_**2*c2+t_**3*b; o+=pincel(np.concatenate([q1,q2[1:]]),h*.092*g.uniform(.85,1.25),.25,.2,pico=g.uniform(.42,.62),cru=True)
                    if h>13:
                        for e in((-.45,0,.45) if verm else (0,)): o+=pincel(np.array([pt(s+p*(.12 if verm else .34),v+w*e*.55),pt(s+p*(.44 if verm else .5),v+w*e*.8),pt(s+p*(.74 if verm else .66),v+w*e)]),h*(.040 if verm else .034),.3,.2,cru=True,op=.9)
                else: o+=f'<path d="{d}" fill="none" stroke="{NA}" stroke-width=".55"/>'
        s-=p; k+=1
    s=LT-6   # fileira de folhas azuis, por dentro da linha das costas
    while s>-10:
        h=meia(s); p=max(4,h*.86)
        if s<=LTV:
            f=lambda a,b:pt(s+p*a,b); P=[f(-.10,.60),f(.10,.44),f(.62,.44),f(1.16,.60),f(.66,.80),f(.14,.80)]; q=lambda i:f'{P[i][0]:.1f} {P[i][1]:.1f}'; o+=chapa(f'M{q(0)}C{q(1)} {q(2)} {q(3)}C{q(4)} {q(5)} {q(0)}Z',AZ if int(s)%3 else '#2a7f86',max(.5,h*.055))+(pincel(np.array([f(.12,.62),f(.5,.61),f(.86,.60)]),h*.045,.3,.2,cru=True) if h>10 else '')
        s-=p
    ba='M'+j([pt(x,VB+.02) for x in S]+[pt(x,-1.06) for x in S[::-1]])+'Z'; o+=chapa(ba,SA); s=LT-4
    while s>-6:   # placa da barriga: borda clara e risco que engrossa
        h=meia(s); p=max(3,h*.40)
        if s<=LTV:
            g=random.Random(int(s*10))
            u=np.linspace(0,1,14); arc=lambda ds,k_:np.array([pt(s+ds+h*.24*math.sin(math.pi*x)*k_+g.uniform(-.2,.2),VB-.0-(1.08+VB-.0)*x*1.0) for x in u]); A,B=arc(0,1),arc(-p*.40,1); o+=chapa('M'+j(np.concatenate([A,B[::-1]]))+'Z',CR if h>7 else SA2,op=.88)+pincel(A,max(.7,h*.085)*g.uniform(.8,1.2),.35,.55,pico=.5,cru=True)
        s-=p
    o+=pincel(np.array([pt(x,VB+.02+.02*math.sin(x/5)) for x in S]),2.1,.8,.4,cru=True)
    g=random.Random(9)
    for _ in range(int(LT/2.6)):   # grao de sombra (bokashi) no lado de baixo das costas
        s=g.uniform(0,LT); h=meia(s); v=1-abs(g.gauss(0,.13)); r_=g.uniform(.35,.8)
        if s>LTV: continue
        q=pt(s,v); o+=f'<circle cx="{q[0]:.1f}" cy="{q[1]:.1f}" r="{r_*min(1,h/16):.2f}" fill="{NA}"/>'
    o+='</g>'; r=np.random.default_rng(2); W_=2.3+1.5*np.interp(S,np.linspace(0,LT,26),r.random(26))
    for P,k_ in((aa,1.12),(bb,.86)): _,n=norma(P); q=(W_*k_/2*np.clip([meia(s)/13 for s in S],.42,1.1))[:,None]; o+=f'<path d="M{j(np.concatenate([P+n*q,(P-n*q)[::-1]]))}Z" fill="{NA}"/>'
    return o
def cauda():
    p=pt(LT,0); d=p-pt(LT-9,0); a0=math.atan2(d[1],d[0]); f=lambda u,v:(p[0]+math.cos(a0)*u-math.sin(a0)*v,p[1]+math.sin(a0)*u+math.cos(a0)*v); m=lambda A,B,n,s:mecha([f(*x) for x in A],[f(*x) for x in B],n,seed=s,cont=1.7,fio=.7)
    return m([(-6,-3),(8,-14),(26,-20),(44,-34)],[(-4,1),(12,-5),(28,-10),(44,-34)],7,1)+m([(-6,4),(10,14),(24,20),(40,36)],[(-4,-1),(14,5),(28,10),(40,36)],7,2)+m([(-6,-4),(14,-9),(34,-5),(60,-8)],[(-6,4),(14,8),(36,6),(60,-8)],10,3)
# ---------- cabeca, tres quartos, virada para a esquerda. origem na nuca
def mexe(P,t,amp,fase,vento=0):
    P=np.array(P,float); n=len(P); return [(x+vento*(i/(n-1))**1.3+amp*(i/(n-1))**1.4*math.sin(t*5.2+fase-i/(n-1)*2.6)*.35,y+amp*(i/(n-1))**1.4*math.sin(t*5.2+fase-i/(n-1)*2.6)) for i,(x,y) in enumerate(P)]
def chifre(P,w,ramo=None,cor=AZ):
    c=curva(P,60); _,n=norma(c); u=np.linspace(0,1,60); W_=(w*(1-u*.90)**.85*(1+.10*np.sin(u*17)))[:,None]; sil=np.concatenate([c+n*W_,(c-n*W_)[::-1]]); o=''
    if ramo: o+=chifre(ramo,w*.55,None,cor)
    o+=f'<path d="M{j(sil)}Z" fill="{cor}"/>'
    for k,v in enumerate((-.62,-.30,.02,.34,.66)): i0=2+k%2*3; i1=54-abs(k-2)*7; o+=pincel((c+n*W_*(v+.10*np.sin(u*13+k)[:,None]))[i0:i1],w*.17,.6,.15,pico=.25,cru=True)
    return o+pincel(c+n*W_,2.3,.7,.3,cru=True)+pincel(c-n*W_,2.0,.7,.3,cru=True)
def espinho(x,y,l,an,w):
    c,s_=math.cos(an),math.sin(an); p=lambda u,v:(x+c*u-s_*v,y+s_*u+c*v); A,B,T=p(-2,-w/2),p(-2,w/2),p(l,-l*.18); m1,m2=p(l*.45,-w*.55),p(l*.5,w*.30); return chapa(f'M{A[0]:.1f} {A[1]:.1f}Q{m1[0]:.1f} {m1[1]:.1f} {T[0]:.1f} {T[1]:.1f}Q{m2[0]:.1f} {m2[1]:.1f} {B[0]:.1f} {B[1]:.1f}Z',CR,1.3)
def dente(x,y,w,h,inc=0,az=True):
    d=f'M{x-w/2} {y}C{x-w*.55+inc*.3} {y+h*.5} {x-w*.1+inc*.8} {y+h*.85} {x+inc} {y+h}C{x+w*.35+inc*.7} {y+h*.7} {x+w*.55+inc*.2} {y+h*.4} {x+w/2} {y}Z'; return chapa(d,CR,1.25)+(pincel(np.array([(x+w*.18,y+h*.08),(x+w*.26+inc*.35,y+h*.4),(x+w*.10+inc*.8,y+h*.75)]),w*.20,.4,.2,cor='#7d9aa0',cru=True) if az else '')
def olho(x,y,r,pis=0,longe=False):   # os dois saem daqui: mesma bola, mesma direcao de olhar. so muda o tamanho
    q=lambda a,b:(x+a*r,y+b*r); S=lambda d:' '.join(z if z.isalpha() else '{:.2f} {:.2f}'.format(*q(*map(float,z.split(',')))) for z in d.split()); c=lambda rr,cor,tr=0,dx=0,dy=0:f'<circle cx="{x+dx*r:.2f}" cy="{y+dy*r:.2f}" r="{rr*r:.2f}" fill="{cor}"'+(f' stroke="{NA}" stroke-width="{tr}"' if tr else '')+'/>'
    o=chapa(S('M -1.55,.35 C -1.60,-.70 -.90,-1.50 .05,-1.50 C 1.05,-1.50 1.55,-.80 1.95,.10 C 1.45,.85 .85,1.28 0,1.28 C -.85,1.28 -1.40,.95 -1.55,.35 Z'),PE2)       # cova escura
    o+=chapa(S('M .55,-.95 C 1.15,-.60 1.45,-.15 1.90,.12 C 1.45,.40 1.05,.75 .60,1.02 Z'),VE,1.3)+c(1.24,VE,1.7)                                                          # canto e aro vermelho
    for i in range(11): a=math.radians(22+i*13.6); o+=pincel(np.array([(x+math.cos(a)*r*1.20,y+math.sin(a)*r*1.20),(x+math.cos(a)*r*1.06,y+math.sin(a)*r*1.06)]),r*.085,.9,.3,cru=True)
    if pis>.5: return o+c(1.02,SA,1.5)+pincel([q(-1.15,.25),q(-.2,.62),q(1.1,.10)],r*.34,.3,.3)+chapa(S('M -1.75,.10 C -1.10,-.35 .10,-.95 1.55,-1.35 C 1.35,-1.95 .30,-2.10 -.60,-1.75 C -1.35,-1.45 -1.80,-.75 -1.75,.10 Z'),PE)
    o+=c(1.0,'#f4cf4d',1.7)+chapa(S('M -.86,.40 C -.40,.95 .45,.98 .88,.35 C .62,.62 .20,.72 -.10,.70 C -.45,.68 -.70,.55 -.86,.40 Z'),'#dd8f2c')      # bola amarela, sombra laranja embaixo
    o+=f'<circle cx="{x-.34*r:.2f}" cy="{y+.06*r:.2f}" r="{.47*r:.2f}" fill="none" stroke="{OC2}" stroke-width="{.085*r:.2f}"/>'+c(.30,NA,0,-.36,.06)+c(.085,CR,0,-.46,-.06)
    o+=chapa(S('M -1.72,.02 C -1.05,-.30 .05,-.62 1.60,-1.12 C 1.45,-1.85 .35,-2.05 -.55,-1.72 C -1.30,-1.42 -1.78,-.80 -1.72,.02 Z'),PE)+pincel([q(-1.82,.16),q(-1.0,-.30),q(.1,-.60),q(1.72,-1.16)],r*.46,.55,.2,pico=.30)     # osso da sobrancelha
    if longe: o+=pincel([q(-1.72,.02),q(-1.35,-1.15),q(-.45,-1.82),q(.6,-1.86),q(1.6,-1.12)],r*.30,.5,.4)
    if not longe: o+=pincel([q(-1.30,-.55),q(-.5,-1.05),q(.6,-1.40)],r*.20,.2,.2)+pincel([q(-1.35,1.05),q(-.5,1.72),q(.7,1.66)],r*.20,.2,.2)+pincel([q(-1.0,1.55),q(-.2,2.05),q(.7,2.0)],r*.14,.2,.2)
    return o
def cabeca(t=0,ab=0,mj=0,vj=0,pis=0):
    X=lambda P,f,k=1:mexe(P,t,mj*k,f,vj*k); o=''
    # juba de tras: massas grandes, ponta de chama
    T=[([(-26,-40),(6,-62),(46,-64),(84,-86),(122,-84)],[(-14,-22),(22,-38),(58,-44),(90,-62),(122,-84)],13),
       ([(-10,24),(6,48),(16,70),(40,84),(60,108)],[(10,8),(30,34),(42,56),(54,76),(60,108)],12),
       ([(-16,-30),(24,-44),(66,-36),(104,-52),(144,-42)],[(-8,-6),(30,-14),(70,-12),(108,-26),(144,-42)],14),
       ([(-8,8),(22,28),(50,40),(74,60),(100,66)],[(0,-10),(38,6),(68,18),(90,40),(100,66)],13),
       ([(-14,-18),(26,-22),(66,-14),(98,-2),(134,8)],[(-10,14),(28,12),(60,16),(94,22),(134,8)],16)]
    for k,(A,B,n) in enumerate(T): o+=mecha(X(A,k*.8),X(B,k*.8),n,seed=k)
    o+=chifre([(-46,-46),(-24,-70),(6,-86),(34,-112)],9.0,[(-12,-77),(-4,-98),(-8,-118)],AZ2)
    o+=f'<path d="M0 -30C-10 -48 -34 -56 -54 -49C-62 -46 -68 -47 -74 -43C-82 -50 -96 -50 -101 -40C-105 -32 -112 -29 -120 -31C-134 -36 -149 -30 -152 -16C-154 -5 -148 5 -139 5C-133 1 -127 1 -121 5C-111 11 -101 8 -94 2C-87 -7 -76 -9 -66 -4C-54 3 -46 14 -34 20C-26 22 -20 16 -14 8C-6 -4 4 -16 0 -30Z" fill="none" stroke="{CR}" stroke-width="5.4" opacity=".28"/>'
    # queixo solto: gira na dobradica
    R=lambda x,y:(-30+(x+30)*math.cos(ab)-(y-8)*math.sin(ab),8+(x+30)*math.sin(ab)+(y-8)*math.cos(ab)); k1,k2,k3=R(-122,36),R(-84,38),R(-46,28)
    o+=f'<path d="M-24 16C-42 -6 -64 -20 -96 -10L-138 1L{k1[0]:.1f} {k1[1]:.1f}C{k2[0]:.1f} {k2[1]:.1f} {k3[0]:.1f} {k3[1]:.1f} -26 14Z" fill="#3b0f0f"/><g transform="rotate({math.degrees(ab):.2f} -30 8)">'
    g0=random.Random(6); Y=lambda P,f:mexe(P,t,mj*.55,f,vj*.35)
    o+=mecha(Y([(-126,44),(-134,60),(-128,78),(-142,96)],0),Y([(-104,50),(-108,66),(-116,82),(-142,96)],0),10,cont=1.8,fio=.75,raiz=VE,seed=11)+mecha(Y([(-108,48),(-112,68),(-100,86),(-108,106)],1),Y([(-82,54),(-86,70),(-90,88),(-108,106)],1),11,cont=1.8,fio=.75,raiz=VE,seed=12)+mecha(Y([(-88,50),(-88,68),(-74,82),(-76,100)],2),Y([(-58,48),(-60,64),(-62,82),(-76,100)],2),11,cont=1.8,fio=.75,raiz=VE,seed=13)
    q='M-16 6C-20 22 -34 36 -54 43C-76 51 -102 52 -120 47C-134 44 -146 34 -143 21C-136 18 -130 26 -122 31C-106 39 -82 38 -66 31C-52 25 -42 18 -36 6Z'; o+=chapa(q,PE,2.6)
    o+=chapa('M-134 25C-128 30 -120 35 -108 37C-88 40 -68 36 -56 27C-48 21 -43 13 -41 6L-46 5C-50 14 -58 22 -70 26C-88 32 -110 31 -121 26C-126 23 -131 21 -134 25Z',SA,1.5)   # gengiva
    o+=mecha([(-46,22),(-70,30),(-92,22),(-112,22),(-124,12)],[(-40,12),(-66,14),(-90,12),(-110,14),(-124,12)],4,cor=VE,raiz='#7c1d18',cont=1.6,fio=.8,seed=21)   # lingua
    for x,y,w,h,i in((-125,27,8,-19,-3),(-112,31,6,-9,0),(-102,33,6,-9,0),(-92,33,6,-9,0),(-82,32,6,-8,0),(-72,29,6,-8,1)): o+=dente(x,y,w,h,i)
    for x,y,l,an in((-136,40,9,2.5),(-128,45,10,2.1),(-56,42,12,1.75),(-45,37,13,1.5),(-35,30,13,1.25)): o+=espinho(x,y,l,an,4)
    for P in([(-118,38),(-100,44),(-78,43),(-60,37)],[(-108,44),(-92,47),(-76,46)]): o+=pincel(P,1.8,.2,.2)
    for i in range(46): u=g0.random(); x=-132+u*96; y=47-9*u*u+g0.uniform(-7,1)*g0.random(); o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{g0.uniform(.5,1.1):.2f}" fill="{NA}"/>'
    o+='</g>'
    # dente de cima
    for x,y,w,h,i in((-134,2,9,24,5),(-118,4,6,10,1),(-108,6,6,10,0),(-98,-1,6,10,0),(-88,-7,6,10,0),(-69,-10,8.5,20,3),(-54,-1,6,10,2)): o+=dente(x,y,w,h,i)
    # massa da bochecha na frente da juba
    o+=mecha(X([(-30,10),(-26,32),(-10,48),(-14,72)],3,.5),X([(0,-6),(8,16),(6,42),(-14,72)],3,.5),12,seed=31)+mecha(X([(-16,-6),(4,12),(24,22),(42,42)],4,.5),X([(-6,-24),(18,-10),(36,8),(42,42)],4,.5),12,seed=32)
    # cranio e focinho
    q='M0 -30C-10 -48 -34 -56 -54 -49C-62 -46 -68 -47 -74 -43C-82 -50 -96 -50 -101 -40C-105 -32 -112 -29 -120 -31C-134 -36 -149 -30 -152 -16C-154 -5 -148 5 -139 5C-133 1 -127 1 -121 5C-111 11 -101 8 -94 2C-87 -7 -76 -9 -66 -4C-54 3 -46 14 -34 20C-26 22 -20 16 -14 8C-6 -4 4 -16 0 -30Z'; o+=chapa(q,PE,3.0)
    g=random.Random(8); o+=f'<clipPath id="cc"><path d="{q}"/></clipPath><g clip-path="url(#cc)">'+chapa('M-152 6L-121 5C-111 11 -101 8 -94 2C-87 -7 -76 -9 -66 -4C-54 3 -46 14 -34 20L-27 21C-35 11 -46 2 -56 -6C-67 -14 -84 -16 -96 -6C-103 0 -110 3 -119 -1C-127 -5 -134 -4 -140 -1L-152 -4Z',SA)
    o+=pincel([(-141,-1),(-130,-5),(-119,-1),(-108,1),(-96,-6),(-83,-14),(-69,-13),(-56,-6),(-44,4),(-33,14),(-27,21)],2.4,.4,.3)+'<path d="M-20 -52C-30 -40 -28 -20 -40 -8L10 -8L10 -60Z" fill="#26352f" opacity=".75"/>'
    for i in range(330):
        a=g.uniform(-150,0); b=-52+abs(g.gauss(0,15)) if i%3 else g.uniform(-20,18)
        if (a+58)**2+(b+24)**2<330: continue
        o+=f'<circle cx="{a:.1f}" cy="{b:.1f}" r="{g.uniform(.45,1.05):.2f}" fill="{NA}" opacity=".85"/>'
    o+='</g>'
    # olho de la (so um pedaco) e sobrancelha dele
    o+=mecha(X([(-90,-42),(-98,-54),(-98,-66),(-108,-78)],5,.4),X([(-76,-44),(-82,-56),(-90,-70),(-108,-78)],5,.4),7,cont=1.5,fio=.65,seed=41)
    o+=olho(-95,-39.5,7.6,pis,longe=True)
    # focinho: narina vermelha em voluta, rugas de pincel
    o+=chapa('M-151 -15C-150 -27 -138 -32 -128 -28C-119 -24 -117 -14 -124 -9C-132 -4 -144 -5 -151 -15Z',SA,2.2)+chapa('M-137 -11C-141 -18 -133 -24 -127 -20C-122 -16 -126 -10 -131 -12C-128 -14 -129 -17 -132 -16C-134 -15 -135 -13 -137 -11Z',NA)+pincel([(-149,-19),(-143,-26),(-134,-28)],2.0,.2,.2,cor=CR)
    for P,w in(([(-120,-28),(-113,-22),(-112,-13),(-117,-6)],2.6),([(-111,-28),(-104,-20),(-104,-11),(-109,-4)],2.3),([(-103,-24),(-96,-17),(-95,-10)],2.0),([(-80,-13),(-70,-10),(-60,-6),(-48,-6)],2.4),([(-76,-8),(-66,-4),(-56,0)],1.7)): o+=pincel(P,w,.15,.15)
    o+=pincel([(-138,-1),(-128,-4),(-118,1),(-106,4),(-95,-3),(-84,-10),(-72,-10),(-60,-4)],1.3,.2,.2,cor=CR)
    # olho de ca: bola saltada, aro vermelho, pupila pequena para a frente, osso da sobrancelha por cima
    o+=olho(-58,-24.5,11.2,pis)
    o+=mecha(X([(-70,-40),(-72,-56),(-60,-66),(-62,-82)],6,.4),X([(-54,-44),(-54,-56),(-52,-68),(-62,-82)],6,.4),8,cont=1.8,fio=.7,raiz=VE,seed=42)+mecha(X([(-58,-42),(-54,-58),(-38,-64),(-34,-80)],7,.4),X([(-38,-42),(-34,-52),(-28,-64),(-34,-80)],7,.4),9,cont=1.8,fio=.7,raiz=VE,seed=43)
    for i in range(13): x=-71+i*2.7; y=-40.5-1.6*math.sin(i*.8)-i*.12; o+=pincel(np.array([(x,y+3.2),(x+.5,y-1),(x+1.4,y-6)]),1.9,.35,.15,cor=PE,cru=True)
    o+=pincel([(-90,-22),(-85,-28),(-84,-36)],2.0,.2,.2)+pincel([(-84,-18),(-79,-25),(-78,-34)],1.7,.2,.2)
    # orelha, chifre de ca
    o+=chapa('M-24 -26C-16 -42 6 -48 24 -44C14 -38 12 -28 0 -22C-8 -18 -18 -18 -24 -26Z',SA,2.4)+pincel([(-18,-27),(-6,-35),(12,-41)],2.6,.2,.2)+pincel([(-14,-23),(-2,-29),(8,-34)],1.5,.2,.2,cor=CR)
    o+=chifre([(-32,-44),(-4,-62),(38,-70),(84,-98)],11.5,[(18,-67),(42,-88),(46,-114)])
    for i in range(11): u=i/10; x=-41+u*17; y=-51.5+u*21; o+=pincel(np.array([(x-5,y+3),(x+1,y-1),(x+8+2*math.sin(i*2.1),y-5+1.5*math.cos(i*1.7))]),3.6,.9,.1,cor=PE,cru=True)+pincel(np.array([(x-3,y+3),(x+2,y-.2),(x+8+2*math.sin(i*2.1),y-4+1.5*math.cos(i*1.7))]),.9,.5,.1,cru=True)
    # voluta no canto da boca e dente de javali
    o+=pincel([(-50,-4),(-36,6),(-24,13),(-12,8)],2.6,.2,.15)+pincel([(-44,-8),(-30,0),(-18,4),(-8,-2)],1.9,.2,.15)
    for x,y,l,an,w in((-30,18,13,1.9,4.2),(-24,16,17,1.45,4.6),(-18,11,19,1.0,4.8),(-12,4,18,.62,4.4),(-8,-5,15,.28,4.0)): o+=espinho(x,y,l,an,w)
    # tufo do beico e bigodes compridos
    o+=mecha(X([(-150,-8),(-162,-10),(-168,-22),(-180,-24)],8,.5),X([(-144,2),(-158,4),(-170,-8),(-180,-24)],8,.5),7,cont=1.6,fio=.65,seed=51)
    for P,f in(([(-122,-12),(-134,-40),(-160,-56),(-190,-50),(-208,-28),(-202,-6),(-186,-4),(-184,-16)],.5),([(-118,-2),(-138,20),(-164,30),(-190,22),(-206,36),(-226,40)],2)): c=curva(X(P,f,1.1),70); o+=pincel(c,6.0,.9,.12,pico=.06,cru=True)+pincel(c,3.3,.9,.10,cor=VE,pico=.06,cru=True)
    return o
def braco(P,w0,w1):
    c=curva(P,60); d,n=norma(c); w=(np.linspace(w0,w1,60)*(1+.10*np.sin(np.linspace(0,7,60))))[:,None]; a,b=c+n*w,c-n*w; o=chapa('M'+j(np.concatenate([a,b[::-1]]))+'Z',PE)
    for i in range(3,56,7):
        for v in((-.55,.1,.7) if (i//7)%2 else (-.2,.4)): m=c[i]+n[i]*w[i]*v; q=np.array([m-n[i]*w[i]*.32-d[i]*1,m-n[i]*w[i]*.2+d[i]*3.4,m+d[i]*4.6,m+n[i]*w[i]*.2+d[i]*3.4,m+n[i]*w[i]*.32-d[i]*1]); o+=pincel(q,1.4,.2,.2,cru=True)
    return o+pincel(a,2.8,.7,.6,cru=True)+pincel(b,2.4,.7,.6,cru=True)
def garra(x,y):   # tres dedos com nó vermelho e unha comprida com sombra azul
    o=''
    for dx,b in((-14,-6),(14,6),(0,0)):
        o+=chapa(f'M{x+dx*.6-7} {y-8}C{x+dx-10} {y-2} {x+dx-9} {y+8} {x+dx-6+b*.2} {y+12}C{x+dx-2+b*.3} {y+15} {x+dx+4+b*.3} {y+15} {x+dx+7+b*.2} {y+11}C{x+dx+10} {y+4} {x+dx+9} {y-3} {x+dx*.6+7} {y-8}Z',PE,2.2)+chapa(f'M{x+dx-6.500} {y+5}C{x+dx-3} {y+1} {x+dx+4} {y+1} {x+dx+7} {y+5}C{x+dx+7} {y+11} {x+dx+4+b*.3} {y+14.500} {x+dx+b*.3} {y+14.500}C{x+dx-4+b*.3} {y+14} {x+dx-7} {y+11} {x+dx-6.500} {y+5}Z',VE,1.5)
        o+=dente(x+dx+b*.35,y+10,8.5,24,-6+b*.5)+pincel(np.array([(x+dx-4,y-1),(x+dx,y+1.5),(x+dx+4,y-1)]),1.4,.2,.2,cru=True)
    return o+chapa(f'M{x-20} {y-3}C{x-19} {y-17} {x+19} {y-17} {x+20} {y-3}C{x+13} {y+4} {x-13} {y+4} {x-20} {y-3}Z',PE,2.4)+pincel([(x-12,y-8),(x-4,y-5),(x+5,y-8)],1.6,.2,.2)+pincel([(x-2,y-11),(x+6,y-9),(x+13,y-7)],1.4,.2,.2)
BR1=[(252,100),(262,118),(262,140)]
def ombro(t=0,vj=0,mj=0):   # tufo e fita de fogo saindo da junta
    X=lambda P,f:mexe(P,t,mj,f,vj*.4); o=''
    for P,w,f in(([(256,104),(282,92),(300,104),(322,96),(344,106)],5.2,.4),([(250,110),(274,112),(292,126),(312,124)],4.0,1.6)): c=curva(X(P,f),50); o+=pincel(c,w+2.6,.8,.05,pico=.12,cru=True)+pincel(c,w,.8,.03,cor=SA,pico=.12,cru=True)+pincel(c[4:40],w*.22,.4,.1,cor=CR,pico=.2,cru=True)
    return o+mecha(X([(244,92),(262,80),(280,82),(296,70)],2),X([(248,112),(266,102),(282,96),(296,70)],2),10,cont=1.8,fio=.7,seed=61)
def ras(svg): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*E}" height="{H*E}">{svg}</svg>'.encode()))).convert('RGBA')
CAB=(508,102,3,.76); AB0=-.10
def tras(): return ras(corpo()+cauda()+ombro()+braco(BR1,11,8)+f'<g transform="translate({CAB[0]} {CAB[1]}) rotate({CAB[2]}) scale({CAB[3]})">{cabeca(ab=AB0)}</g>')
def maos(): return ras('<g transform="translate(262 147) scale(.78) translate(-262 -150)">'+garra(262,150)+'</g>')
def papel_(h,w,sem=3):   # tinta em papel washi: fibra deitada e em pe, e tinta que pega mais num lugar que no outro
    g=np.random.default_rng(sem); r=lambda a,b:np.asarray(Image.fromarray(g.random((max(3,int(h/a)),max(3,int(w/b)))).astype('f4')).resize((w,h),Image.BICUBIC)); f=(r(1.3,9)+r(9,1.3))/2; m=r(70,70)*.6+r(24,24)*.4; pt_=r(1.6,1.6); return 1+.17*(f-.5)+.26*(m-.5),pt_
def tinta(im,tom=.98):
    a=np.asarray(im,'f4')/255; a=a.copy(); h,w=a.shape[:2]; m,p=papel_(h,w); lum=a[...,:3].mean(-1); c=a[...,:3]*m[...,None]*tom; fal=np.clip((p-.86)/.08,0,1)*np.clip((.40-lum)/.25,0,1); c=c*(1-fal[...,None]*.30)+np.array([.94,.89,.76])*fal[...,None]*.30; c=c*np.array([1.02,.995,.93]); a[...,:3]=np.clip(c,0,1); return Image.fromarray((a*255).astype('u1'),'RGBA')
def cena(placa):
    im=Image.new('RGBA',(W*E,H*E)); dr=tinta(tras()); k=(W-620)//2; p=placa.resize((620*E,260*E),Image.LANCZOS); q=Image.new('RGBA',im.size); q.alpha_composite(p,(k*E,104*E)); so=Image.new('RGBA',im.size); so.putalpha(ImageChops.multiply(q.getchannel('A').filter(ImageFilter.GaussianBlur(8*E)).point(lambda v:int(v*.62)),dr.getchannel('A'))); s1=Image.new('RGBA',im.size); s1.putalpha(dr.getchannel('A').filter(ImageFilter.GaussianBlur(3*E)).point(lambda v:int(v*.45))); im.alpha_composite(s1,(E,4*E)); im.alpha_composite(dr); im.alpha_composite(so); im.alpha_composite(q)
    m=tinta(maos()); s2=Image.new('RGBA',im.size); s2.putalpha(m.getchannel('A').filter(ImageFilter.GaussianBlur(2*E)).point(lambda v:int(v*.6))); im.alpha_composite(s2,(4,9)); im.alpha_composite(m); return im
if __name__=='__main__':
    im=cena(Image.open('placa3.png')); im.save('liberdade_dragao3.png'); w,h=2100,1260; g=np.linspace(0,1,h)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(h,w,3)).astype('u1').copy()); n.paste(im,(0,0),im); n.save('q.jpg',quality=93); n.crop((1080,60,1980,700)).save('q2.jpg',quality=92)
