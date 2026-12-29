#!/usr/bin/env python3
"""Motores 1.5 (Mazda) e 1.3 (Swift) para a Unreal. So gravacao: estica o tempo de trechos reais ate o giro ficar parado (no maximo ~15% de tom),
prende na mesma fase da explosao, emenda ciclos inteiros e fecha em circulo. Nenhum tom gerado."""
import numpy as np,random,sys,os
from giro import le,S
from scipy.ndimage import map_coordinates
from scipy.signal import resample_poly
TR='/tmp/ab/tr/';MAX=1.155
_x={};_t={}
def som(k):
    if k not in _x:x=le(k).astype('f4');x-=x.mean();_x[k]=resample_poly(x,2,1).astype('f4')
    return _x[k]
def trilha(k):
    if k not in _t:z=np.load(TR+k+'.npz');_t[k]=(z['t'],z['r'])
    return _t[k]
suave=lambda y,n:np.convolve(np.pad(y,n//2,'edge'),np.hanning(n+2)[1:-1]/np.hanning(n+2)[1:-1].sum(),'same')[n//2:len(y)+n//2]
def ciclo(R):return int(round(S*120/R))
def prende(k,a,b,R):  # trecho a..b s da gravacao -> giro parado em R, fase da explosao presa. Devolve ciclos inteiros
    t,r=trilha(k);x=som(k);C=ciclo(R);R=S*120/C;tt=np.arange(a,b,1/2000);rr=np.interp(tt,t,r);u=np.concatenate([[0],np.cumsum(rr[1:]+rr[:-1])/2/2000/R])
    def puxa(tempo):return map_coordinates(x,[tempo*S*2],order=3,mode='nearest')
    n=int(u[-1]*S);v=np.arange(n)/S;f=R/30
    for volta in range(3):
        y=puxa(np.interp(v,u,tt));q=y*np.exp(-2j*np.pi*f*v);w=max(8,int(S/f*(6 if volta==0 else 4)));w=min(w,n//2);c=suave(q.real,w)+1j*suave(q.imag,w);th=np.unwrap(np.angle(c));nv=v+th/(2*np.pi*f)
        nv=np.maximum.accumulate(nv);nu=np.interp(np.interp(tt,np.interp(v,u,tt),v),v,nv);u=nu-nu[0]+(nu[0]% (120/R));n=int(u[-1]*S);v=np.arange(n)/S
    # segundo aperto: cada ciclo casa com a media corrente dos anteriores (ate 1/14 de ciclo), com o desvio alisado
    for volta in range(2):
        y=puxa(np.interp(v,u,tt));y=baixa(y,1100);M=len(y)//C
        if M<4:break
        Y=y[:M*C].reshape(M,C);mx=C//14;ref=None;L=np.zeros(M);meio=M//2
        for ordem in (range(meio,M),range(meio-1,-1,-1)):
            ref=Y[meio].copy();l=0
            for i in ordem:
                F=np.fft.irfft(np.fft.rfft(Y[i])*np.conj(np.fft.rfft(ref)),C);k2=np.arange(-mx,mx+1);l=k2[int(np.argmax(F[k2]-1e-9*np.abs(k2)))];L[i]=l;ref=.75*ref+.25*np.roll(Y[i],-l)
        L=suave(np.convolve(np.pad(L,1,'edge'),np.ones(3)/3,'valid'),3);d=np.interp(v,(np.arange(M)+.5)*C/S,L/S);nu=np.interp(np.interp(tt,np.interp(v,u,tt),v),v,np.maximum.accumulate(v-d));u=nu-min(0,nu[0]);n=int(u[-1]*S);v=np.arange(n)/S
    c0=int(np.ceil(u[0]*S/C));y=puxa(np.interp(v,u,tt));m=n//C-c0;return y[c0*C:(c0+m)*C].astype(float) if m>1 else np.zeros(0)
def trechos(k,R,modo,janelas=None,minimo=.12,mx=MAX):
    t,r=trilha(k);d=np.gradient(suave(np.log(r),31),t[1]-t[0]);ok=(r>R/mx)&(r<R*mx)
    if modo=='carga':ok&=d>-.02
    if modo=='alivio':ok&=d<.02
    if janelas:ok&=np.any([(t>=a)&(t<=b) for a,b in janelas],0)
    o=[];i=0
    while i<len(t):
        if ok[i]:
            j=i
            while j+1<len(t) and ok[j+1]:j+=1
            if t[j]-t[i]>=max(minimo,3.2*120/R):o.append((t[i],t[j]))
            i=j
        i+=1
    return o
def baixa(y,f):F=np.fft.rfft(y);F[np.fft.rfftfreq(len(y),1/S)>f]=0;return np.fft.irfft(F,len(y))
def nivel(y,exp=.9,j=.22):
    n=int(j*S);p=np.pad(y,n,'reflect') if len(y)>n else np.pad(y,n,'wrap');e=np.sqrt(np.convolve(p**2,np.hanning(n)/np.hanning(n).sum(),'same'))[n:n+len(y)]+1e-6;return y/e**exp*1.
def acerta(G,C):  # qual das 4 explosoes vem primeiro: gira o ciclo ate casar com o primeiro trecho
    med=lambda g:baixa(g[:len(g)//C*C].reshape(-1,C).mean(0),1200);ref=med(G[0]);o=[G[0]]
    for g in G[1:]:
        m=med(g);q=C//4;s=max(range(4),key=lambda s:np.dot(np.roll(m,-s*q),ref));g=g[s*q:];o.append(g[:len(g)//C*C]);ref=ref+np.roll(m,-s*q)
    return [g for g in o if len(g)>=2*C]
def monta(G,C,dur,seed,peca=(.45,1.3)):  # corre pelos trechos reais, em pecas de ciclos inteiros, fecha em circulo
    g=random.Random(seed);N=max(8,int(round(dur*S/C)));tot=sum(len(x)//C for x in G);o=np.zeros(N*C);w=np.zeros(N*C);pos=0;usadas=[]
    while pos<N:
        me=None
        for _ in range(40):
            x=g.choices(range(len(G)),[len(z) for z in G])[0];M=len(G[x])//C;n=max(2,min(M-1,int(round(g.uniform(*peca)*S/C))));n=min(n,N-pos) if N-pos>2 else N-pos
            n=max(1,min(n,M-1));a=g.randrange(0,M-n);col=sum(max(0,min(a+n,q[2])-max(a,q[1]))*(1 if i<4 else .3) for i,q in enumerate(reversed(usadas)) if q[0]==x)/n
            if me is None or col<me[0]:me=(col,x,a,n)
            if col==0:break
        _,x,a,n=me;p=G[x][a*C:(a+n+1)*C];k=C;e=np.ones(len(p));f=np.sin(np.linspace(0,np.pi/2,k))**2;e[:k]=f;e[-k:]=1-f;i=(np.arange(len(p))+pos*C)%(N*C);o[i]+=p*e;w[i]+=e;usadas.append((x,a,a+n));pos+=n
    return o/np.maximum(w,1e-3)
def media(P,f,larg):  # espectro de potencia por banda larga (oitavas)
    c=np.concatenate([[0],np.cumsum(P)]);h=2**(larg/2);a=np.clip((f/h/f[1]).astype(int),0,len(P)-1);b=np.clip((f*h/f[1]).astype(int)+1,1,len(P));return (c[b]-c[a])/(b-a)
CB=np.geomspace(30,15000,90)
def curva(y,larg=1.):
    F=np.abs(np.fft.rfft(y))**2;f=np.fft.rfftfreq(len(y),1/S);m=media(F,np.maximum(f,f[1]),larg);z=10*np.log10(np.interp(CB,f,m)+1e-12);return z-10*np.log10((y**2).mean()*len(y)+1e-12)
def pinta(y,db,corta=30,teto=16000):  # ganho em dB por frequencia (CB), fase zero, em circulo: nao abre a emenda
    f=np.fft.rfftfreq(len(y),1/S);g=np.interp(np.log(np.maximum(f,1)),np.log(CB),db);h=1/(1+(corta/np.maximum(f,1))**6)/(1+(f/teto)**10);return np.fft.irfft(np.fft.rfft(y)*10**(g/20)*h,len(y))
def norma(y,rms=-20):y=y-y.mean();y=y*10**(rms/20)/np.sqrt((y**2).mean());p=np.abs(y).max();return y*min(1,.97/p)
def tira(y,C,ordens,larg=.35):  # abaixa notas presas a volta do motor que nao sao explosao (apito da caixa) ate o nivel do que esta em volta
    F=np.fft.rfft(y);f=np.fft.rfftfreq(len(y),1/S)/(2*S/C);A=np.abs(F)
    for o in ordens:
        v=np.sqrt((A[(np.abs(f-o)>larg)&(np.abs(f-o)<larg*3)]**2).mean());i=np.abs(f-o)<larg;F[i]*=np.minimum(1,v/np.maximum(A[i],1e-12))
    return np.fft.irfft(F,len(y))
