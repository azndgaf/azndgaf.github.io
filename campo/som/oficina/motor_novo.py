#!/usr/bin/env python3
"""Monta arquivos/motor-novo/: lacos por giro, em pe embaixo e aliviando, de fora e de dentro, 1.5 (Mazda) e 1.3 (Swift)."""
from motores import *
GIROS=[900]+list(range(1500,6501,500));DUR=3.6
MZ='fs19024';MZ2='fs19025';GF='fs425869';RV='fs106553';SW='cm-Suzuki-Swift';SX='cm-Suzuki-SX4';SA='cm-Citro-n-Saxo';PD='cm-Fiat-Panda';EX='fs433584';KG='fs425655';IN='fs152661'
J={MZ:[(2.3,10.05),(11.6,16.2),(3.9,5.3)],SX:[(9,16.5),(31,40),(46,59),(68,82)],SW:[(20.3,36)],KG:[(2.5,33)],IN:[(1.6,13)]}
def fontes(carro,modo,R):  # (gravacao, janelas, peso)
    if carro=='15':
        if R==900:return [(MZ2,[(3.4,9.9)],1)]
        if modo=='carga':return [(MZ,J[MZ],1),(GF,None,.8)] if R==1500 else [(MZ,J[MZ],1)] if R<=3000 else [(MZ,J[MZ],.8),(GF,None,1)] if R==3500 else [(GF,None,1)]
        return [(MZ2,[(1.2,4)],1),(RV,None,1)] if R==1500 else [(MZ,None,1),(MZ2,[(1,4),(10.6,14.4)],.8),(RV,None,.5)] if R==2000 else [(MZ,None,1),(RV,None,.7)] if R<=3000 else [(RV,None,1)]
    if R==900:return [(SW,[(20.4,24)],1)]
    if modo=='carga':return [(PD,None,1)] if R<=2000 else [(PD,None,.6),(SX,J[SX],.6),(SW,J[SW],.6)] if R==2500 else [(SX,J[SX],1),(SW,J[SW],.8)] if R<=4500 else [(SX,J[SX],1)]
    return [(SW,J[SW],1),(EX,None,.8)] if R<=2000 else [(SW,J[SW],.7),(EX,None,1)] if R<=3000 else [(SW,J[SW],1)] if R<=4500 else [(SW,J[SW],.8),(SA,None,1)] if R==5000 else [(SA,None,1)]
def pega(k,jan,modo,R):
    T=trechos(k,R,None if R<=1200 else modo,jan,minimo=.1,mx=1.2 if (R==1200 and k==SW) else MAX);G=[nivel(g) for g in(prende(k,a,b,R) for a,b in T) if len(g)];return [g/np.sqrt((g**2).mean()) for g in G],T
def laco(carro,modo,R,dur=DUR,so=None):
    C=ciclo(R);o=0;inf=[]
    for q,(k,jan,p) in enumerate(so or fontes(carro,modo,R)):
        G,T=pega(k,jan,modo,R)
        if not G:print('   sem material',carro,modo,R,k);continue
        G=sorted(G,key=len,reverse=True);t_=0;H=[]
        for g in G:
            if t_>2.2*S:break
            H.append(g);t_+=len(g)
        G=acerta(H,C);y=monta(G,C,dur,hash((R,q))%999);y=tira(y,C,(11,22,33,44)) if k==GF and so is None else y;y/=np.sqrt((y**2).mean())
        if not np.isscalar(o):
            m=lambda z:baixa(z.reshape(-1,C).mean(0),500);A=m(o);B=m(y);s=max(range(4),key=lambda s:np.dot(np.roll(B,s*(C//4)),A));y=np.roll(y,s*(C//4))
        t,r=trilha(k);est=[np.interp(np.linspace(a,b,9),t,r) for a,b in T];o=o+p*y;inf.append((k,round(sum(len(g) for g in G)/S,2),round(100*max(max(R/e.min(),e.max()/R)-1 for e in est))))
    return nivel(np.tile(o,3),.6,.3)[len(o):2*len(o)],inf
if __name__=='__main__':
    import pickle
    L={}
    for c in('15','13'):
        for m in('carga','alivio'):
            for R in GIROS:L[c,m,R]=laco(c,m,R);print(c,m,R,L[c,m,R][1],flush=True)
    for n,k,j in(('ka',KG,J[KG]),('in',IN,None)):
        for m in('carga','alivio'):
            for R in GIROS[1:]:
                G,_=pega(k,j,m,R)
                if sum(map(len,G))>.5*S:L[n,m,R]=(np.concatenate(G),[])
    G,_=pega(EX,None,'carga',2500);L['ex','carga',2500]=(np.concatenate(G),[]);pickle.dump(L,open('/tmp/ab/lacos.pkl','wb'))
    print('nivel cru por giro (dB)')
    for n,k in(('golf',GF),('rover',RV),('sx4',SX),('swift',SW),('mazda',MZ),('saxo',SA),('kangoo dentro',KG),('dentro CC0',IN)):
        for m in('carga','alivio'):
            o=[]
            for R in GIROS:
                T=trechos(k,R,m,J.get(k),mx=1.08);y=np.concatenate([som(k)[int(a*2*S):int(b*2*S):2] for a,b in T]) if T else np.zeros(0);o.append(f"{10*np.log10((y**2).mean()):4.0f}" if len(y)>.15*S else '   .')
            print(f'{n:14s}{m:7s}',*o)
