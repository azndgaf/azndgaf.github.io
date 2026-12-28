"""Malha por célula e por nível de detalhe. Tudo em metros, eixos do jogo (x rumo à Consolação, y para cima, z rumo ao centro)."""
import numpy as np, math
# camadas do material único (índice gravado em _camada; o shader de cidade.js escolhe textura e efeito por ela)
CAM = dict(reboco=0, concreto=1, pastilha=2, granito=3, chapa=4, metal=5, calcada=6, asfalto=7, piso=8, casca=9, folha=10, paralelepipedo=11,
           janela=20, vitrine=21, letreiro=22, enrolar=23, tinta=24, luz=25, lona=26, vao=27)
class Malha:
    def __init__(s): s.V=[]; s.N=[]; s.T=[]; s.C=[]; s.L=[]; s.I=[]; s.n=0
    def poli(s, P, uv, cam, cor, suj=(0,0,0,0), n=None):
        """P: 3 ou 4 pontos em ordem anti-horária vista de fora"""
        P=np.asarray(P,float)
        if n is None:
            n=np.cross(P[1]-P[0],P[2]-P[0]); l=np.linalg.norm(n)
            if l<1e-9 and len(P)==4: n=np.cross(P[2]-P[0],P[3]-P[0]); l=np.linalg.norm(n)
            if l<1e-9: return
            n=n/l
        k=len(P); s.V.append(P); s.N.append(np.tile(n,(k,1))); s.T.append(np.asarray(uv,float)); s.L+= [cam]*k
        c=np.empty((k,4)); c[:,:3]=cor; c[:,3]=np.asarray(suj)[:k] if np.ndim(suj) else suj; s.C.append(c)
        s.I+=[s.n,s.n+1,s.n+2]+([s.n,s.n+2,s.n+3] if k==4 else []); s.n+=k
    def tri(s): return len(s.I)//3
class Mundo:
    """quads vão para a célula do ponto e para os níveis pedidos"""
    def __init__(s, cel=128, z0=24): s.c={}; s.cel=cel; s.z0=z0
    def m(s, x, z, l):
        k=(int(math.floor(x/s.cel)),int(math.floor((z-s.z0)/s.cel)),l)
        if k not in s.c: s.c[k]=Malha()
        return s.c[k]
class Plano:
    """parede: origem, direção horizontal u, normal para fora n. Coordenadas (a, b, d): ao longo, altura absoluta, para fora"""
    def __init__(s, W, p0, p1, cel):
        s.W=W; s.p0=np.array(p0,float); d=np.array(p1,float)-s.p0; s.L=float(np.hypot(*d)); s.u=d/max(s.L,1e-9); s.n=np.array([-s.u[1],s.u[0]]); s.cx,s.cz=cel; s.off=0
    def P(s,a,b,d=0): q=s.p0+s.u*a+s.n*d; return (q[0],b,q[1])
    def ret(s,a0,a1,b0,b1,cam,cor,ls=(0,1,2,3),d=0,suj=(.35,.35,.8,.8),esc=1,uv=None,b0b=None,b1b=None):
        if a1-a0<.004 or b1-b0<.004: return
        b0b=b0 if b0b is None else b0b; b1b=b1 if b1b is None else b1b
        P=[s.P(a0,b0,d),s.P(a1,b0b,d),s.P(a1,b1b,d),s.P(a0,b1,d)]      # anti-horário visto de fora
        t=uv or [(a0/esc,b0/esc),(a1/esc,b0b/esc),(a1/esc,b1b/esc),(a0/esc,b1/esc)]
        for l in ls: s.W.m(s.cx,s.cz,l).poli(P,t,cam,cor,suj)
    def q(s,P4,w,h,cam,cor,ls=(0,1),suj=.3,esc=1,o=(0,0)):
        """quad livre: P4 = 4 pontos (a, b, d) anti-horários vistos de fora"""
        P=[s.P(*p) for p in P4]; t=[(o[0]/esc,o[1]/esc),((o[0]+w)/esc,o[1]/esc),((o[0]+w)/esc,(o[1]+h)/esc),(o[0]/esc,(o[1]+h)/esc)]
        for l in ls: s.W.m(s.cx,s.cz,l).poli(P,t,cam,cor,suj)
    def caixa(s,a0,a1,b0,b1,d0,d1,cam,cor,ls=(0,1),suj=.3,esc=1,faces='fetbd'):
        w,h,p=a1-a0,b1-b0,d1-d0; o=(a0,b0)
        if 'f' in faces: s.q([(a0,b0,d1),(a1,b0,d1),(a1,b1,d1),(a0,b1,d1)],w,h,cam,cor,ls,suj,esc,o)
        if 'e' in faces: s.q([(a0,b0,d0),(a0,b0,d1),(a0,b1,d1),(a0,b1,d0)],p,h,cam,cor,ls,suj,esc,o)
        if 'd' in faces: s.q([(a1,b0,d1),(a1,b0,d0),(a1,b1,d0),(a1,b1,d1)],p,h,cam,cor,ls,suj,esc,o)
        if 't' in faces: s.q([(a0,b1,d1),(a1,b1,d1),(a1,b1,d0),(a0,b1,d0)],w,p,cam,cor,ls,suj,esc,o)
        if 'b' in faces: s.q([(a0,b0,d0),(a1,b0,d0),(a1,b0,d1),(a0,b0,d1)],w,p,cam,cor,ls,suj,esc,o)
def fora(W,cel,P,t,cam,cor,ls,suj,c):
    P=[np.array(p,float) for p in P]; n=np.cross(P[1]-P[0],P[2]-P[0])
    if np.dot(n,sum(P)/len(P)-np.array(c,float))<0: P=P[::-1]; t=t[::-1]
    for l in ls: W.m(cel[0],cel[1],l).poli(P,t,cam,cor,suj)
def caixa_mundo(W,c,tam,cam,cor,ls=(0,1),ang=0,suj=.2,esc=1,cel=None,topo=True):
    """caixa solta no mundo: centro da base c, tamanho (x, y, z), giro em y"""
    co,si=math.cos(ang),math.sin(ang); hx,hz=tam[0]/2,tam[2]/2
    q=lambda x,z:(c[0]+x*co-z*si,c[2]+x*si+z*co)
    k=[q(-hx,-hz),q(hx,-hz),q(hx,hz),q(-hx,hz)]; y0,y1=c[1],c[1]+tam[1]; cx,cz=cel or (c[0],c[2])
    for i in range(4):
        a,b=k[i],k[(i+1)%4]; w=math.dist(a,b)
        fora(W,(cx,cz),[(a[0],y0,a[1]),(a[0],y1,a[1]),(b[0],y1,b[1]),(b[0],y0,b[1])],[(0,0),(0,tam[1]/esc),(w/esc,tam[1]/esc),(w/esc,0)],cam,cor,ls,suj,(c[0],(y0+y1)/2,c[2]))
    if topo:
        fora(W,(cx,cz),[(k[0][0],y1,k[0][1]),(k[3][0],y1,k[3][1]),(k[2][0],y1,k[2][1]),(k[1][0],y1,k[1][1])],[(0,0),(0,tam[2]/esc),(tam[0]/esc,tam[2]/esc),(tam[0]/esc,0)],cam,cor,ls,suj,(c[0],(y0+y1)/2,c[2]))
def tubo(W,a,b,r,cam,cor,ls=(0,1),lados=6,r2=None,cel=None,suj=.2,esc=1):
    a=np.array(a,float); b=np.array(b,float); d=b-a; L=np.linalg.norm(d)
    if L<1e-6: return
    d/=L; h=np.array([1,0,0]) if abs(d[1])>.9 else np.array([0,1,0]); u=np.cross(d,h); u/=np.linalg.norm(u); v=np.cross(d,u); r2=r if r2 is None else r2
    cx,cz=cel or (a[0],a[2])
    for i in range(lados):
        t0,t1=2*math.pi*i/lados,2*math.pi*(i+1)/lados; e0=u*math.cos(t0)+v*math.sin(t0); e1=u*math.cos(t1)+v*math.sin(t1)
        fora(W,(cx,cz),[a+e0*r,a+e1*r,b+e1*r2,b+e0*r2],[(i/lados*r*6.28/esc,0),((i+1)/lados*r*6.28/esc,0),((i+1)/lados*r*6.28/esc,L/esc),(i/lados*r*6.28/esc,L/esc)],cam,cor,ls,suj,(a+b)/2)
