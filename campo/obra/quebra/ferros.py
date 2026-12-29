# Vergalhão nervurado, enferrujado, dobrado do jeito que cada estado pede. Curvas no referencial da peça.
from ajuda import *; import numpy as np
from concreto import FERROS,NF,af,rf,raio
def verg(P,m,r=.0048,seed=0,ponta=True,nerv=True):
    P=[V(p) for p in P]; L=0; Q=[P[0]]   # passo de 2,4 mm onde aparece
    for a,b in zip(P,P[1:]):
        n=max(1,int((b-a).length/.0024)); Q+=[a.lerp(b,(i+1)/n) for i in range(n)]
    vs=[];fs=[]; K=10; up=None; N=len(Q)
    for i,p in enumerate(Q):
        t=(Q[min(N-1,i+3)]-Q[max(0,i-3)]).normalized(); up=up or t.orthogonal().normalized(); up=(up-t*up.dot(t)).normalized(); w=t.cross(up); s=i*.0024; est=1-.38*max(0,1-(N-1-i)/9)**1.5 if ponta else 1   # a ponta afina: aço estica antes de romper
        for k in range(K): q=2*pi*k/K; h=(s/.0078+k/K*.9)%1; e=(r+(.0008*(h<.26)*(abs(math.sin(q))>.25) if nerv else 0)+.0005*noise.noise(V((q*2.2,s*260,seed))))*est; vs.append(p+(up*math.cos(q)+w*math.sin(q))*e)
    fs=[(i*K+k,i*K+(k+1)%K,(i+1)*K+(k+1)%K,(i+1)*K+k) for i in range(N-1) for k in range(K)]+[tuple(range(K))[::-1],tuple(range((N-1)*K,N*K))]; o=obj('vergalhao',vs,fs,m); return o
def ponto(k,z): return V((float(FERROS[k][0](z)),float(FERROS[k][1](z)),z))
def tocos(alt,sent,dir_,m,seed,comp=(.10,.42)):   # ferros saindo da quebra: sent +1 sobe, -1 desce; dir_ para onde o puxão levou
    rd=random.Random(seed); 
    for k in range(NF):
        z0=alt[k]; e=V((math.cos(af[k]),math.sin(af[k]),0)); L=rd.uniform(*comp); d=(V(dir_)*rd.uniform(.5,1.3)+e*rd.uniform(-.1,.7)+V((rd.uniform(-.5,.5),rd.uniform(-.5,.5),0))); P=[ponto(k,z0-sent*.055),ponto(k,z0-sent*.02),ponto(k,z0+sent*.012)]; n=9; c=P[-1]; t=V((0,0,sent)); cu=rd.uniform(.7,2.2)
        for i in range(n): f=(i+1)/n; t=(t+d*(cu*L*.75/n)*1.6+V((rd.uniform(-.10,.10),rd.uniform(-.10,.10),rd.uniform(-.06,.06)))).normalized(); c=c+t*L/n; P.append(c)
        verg(curva(P,5),m,.0048,k+seed)
def estribo(z,m,abre=0,seed=0,q=lambda p:p,meio=pi,larg=1.35):   # pedaço de laço de arame em volta dos ferros, só no lado aberto
    r=float(rf(z))+.0065; P=[]; l=larg*(1-.12*((seed*7)%3))
    for i in range(41): u=i/20-1; a=meio+u*l; s=abre*max(0,abs(u)-.55)/.45; P.append(q(V((math.cos(a)*r*(1+s*.35),math.sin(a)*r*(1+s*.35),z+.040*s*(1 if u>0 else -.8)+.002*math.sin(i)))))
    verg(P,m,.0021,seed,True,False)
