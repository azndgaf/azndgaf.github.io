"""Cor da pele calculada, não pintada: duas camadas (epiderme com melanina, derme com sangue), 380 a 720 nm.
cor.py -> tabela LUT (melanina x sangue) em RGB linear, os três tons calibrados na claridade medida, e o alcance da luz por canal.
Fontes: Jacques 2013 (espalhamento da pele), Prahl (hemoglobina), Donner e Jensen 2006 (a ideia de duas camadas), Wang e Luo 2017 (L* medido)."""
import numpy as np
L=np.arange(400,701,10.)
HbO2=np.array([266232,466840,480360,246072,102580,62816,44480,33209,26629,23684,20932,20035,24202,39956,53236,43016,32613,44496,50104,14400,3200,1506,942,610,442,368,320,294,278,276,290.])
Hb=np.array([223296,303956,407560,528600,413280,103292,23388,16156,14550,16684,20862,25773,31589,39036,46592,53412,53788,45072,37020,28324,14677,9443,6509,5148,4345,3750,3227,2795,2407,2052,1794.])
def sangue(ox=.70): return 2.303*(ox*HbO2+(1-ox)*Hb)*150/64500        # 1/cm
mel=6.6e11*L**-3.33; base=.244+85.3*np.exp(-(L-154)/66.2); esp=46*(L/500)**-1.421      # 1/cm
def g(x,m,a,b): return np.exp(-.5*((x-m)/np.where(x<m,a,b))**2)
cx=1.056*g(L,599.8,37.9,31)+.362*g(L,442,16,26.7)-.065*g(L,501.1,20.4,26.2); cy=.821*g(L,568.8,46.9,40.5)+.286*g(L,530.9,16.3,31.1); cz=1.217*g(L,437,11.8,36)+.681*g(L,459,26,13.8)
D65=np.interp(L,[400,420,440,460,480,500,520,540,560,580,600,620,640,660,680,700],[82.8,93.4,104.9,117.8,115.9,109.4,104.8,104.4,100,95.8,90,87.7,83.7,80.2,78.3,71.6])
XR=np.array([[3.2406,-1.5372,-.4986],[-.9689,1.8758,.0415],[.0557,-.2040,1.0570]]); WP=np.array([.95047,1,1.08883])
PM,RE,CA=1.616,.0277,0.      # calibrados abaixo
def refl(M,B,d=.0060,ox=.70):
    """M fração de melanossomo na epiderme, B fração de sangue na derme, d espessura óptica em cm"""
    M=np.asarray(M,float)[...,None]; B=np.asarray(B,float)[...,None]
    # vaso não é tinta espalhada: o sangue de dentro do vaso faz sombra nele mesmo (achatamento, van Veen 2002)
    a0=sangue(ox); r=.0022; ach=(1-np.exp(-2*r*a0))/(2*r*a0)
    ma=B*a0*ach+(1-B)*base+CA*np.exp(-((L-465)/32)**2)*1.2; ap=esp/(ma+esp); q=np.sqrt(3*(1-ap)); A=2.95      # n=1,4
    Rd=ap/2*(1+np.exp(-4/3*A*q))*np.exp(-q); T=np.exp(-2.1*d*(M*mel[15]*(L/550)**-PM+(1-M)*base)); return Rd*T+RE*(1-T)      # RE: o que a própria camada de cima devolve, sem cor
def rgb(R): S=D65*cy; X=np.stack([(R*D65*c).sum(-1)/S.sum() for c in(cx,cy,cz)],-1); X=X/np.array([(D65*cx).sum(),S.sum(),(D65*cz).sum()])*S.sum()*WP; return np.clip(X@XR.T,0,1)
def lab(c): X=np.asarray(c)@np.linalg.inv(XR).T/WP; f=np.where(X>.008856,np.cbrt(X),7.787*X+16/116); return np.stack([116*f[...,1]-16,500*(f[...,0]-f[...,1]),200*(f[...,1]-f[...,2])],-1)
GANHO=1.3227      # a fórmula do meio infinito perde a luz que volta da gordura clara embaixo da derme; um número só, igual para os três
def cor(M,B,**k): return np.clip(rgb(refl(M,B,**k)*GANHO),0,1)
TONS=dict(claro=(65.,.0094),dele=(56.5,.0094),escuro=(40.,.0094))       # L* do dorso do antebraço com sol; sangue na derme
def acha(Ls,B):
    a,b=.001,.7
    for _ in range(40): m=(a+b)/2; a,b=(m,b) if lab(cor(m,B))[0]>Ls else (a,m)
    return m
NM,NB=128,64; MMAX,BMAX=.60,.12
def lut(): m=(np.arange(NM)/(NM-1))**2*MMAX; b=(np.arange(NB)/(NB-1))**2*BMAX; M,B=np.meshgrid(m,b); return cor(M,B).astype('f4')       # [b,m]
def le(T,M,B):
    x=np.sqrt(np.clip(M/MMAX,0,1))*(NM-1); y=np.sqrt(np.clip(B/BMAX,0,1))*(NB-1); x0=np.minimum(x.astype(int),NM-2); y0=np.minimum(y.astype(int),NB-2); u=(x-x0)[...,None]; v=(y-y0)[...,None]
    return T[y0,x0]*(1-u)*(1-v)+T[y0,x0+1]*u*(1-v)+T[y0+1,x0]*(1-u)*v+T[y0+1,x0+1]*u*v
if __name__=='__main__':
    for n,(Ls,B) in TONS.items():
        M=acha(Ls,B); c=cor(M,B); l=lab(c); print(n,'melanina %.3f'%M,'rgb',c.round(3),'Lab',l.round(1),'C %.1f h %.0f'%(np.hypot(l[1],l[2]),np.degrees(np.arctan2(l[2],l[1]))),'palma',cor(.012+.10*M,.035).round(3),'junta',cor(M*1.25,.04).round(3))
    ma=.015*sangue()+.985*base; mt=np.sqrt(3*ma*(ma+esp)); 
    for a,b,k in((600,700,'R'),(520,570,'G'),(430,490,'B')): s=(L>=a)&(L<=b); print(k,'alcance difuso mm',(10/mt[s]).mean().round(2))
