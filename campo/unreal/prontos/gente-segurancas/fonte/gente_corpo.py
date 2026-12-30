"""Corpos do elenco. python3 gente_corpo.py id... ; medidas em cm -> corpo_<id>.npz e corpo/<id>_corpo.glb com osso e peso"""
import sys,numpy as np;sys.path.insert(0,'/home/claude/tmp/rou');import os
AQ='/home/claude/tmp/ele/'
P=dict(  # base, altura, braço, antebraço, mão, voltas, barriga (cm de sobra para a frente), costas curvas em graus
 nelson=('ele',171,31.8,25.0,19.3,dict(braco=33,ante=29.5,punho=18.5,peito=104,cintura=101,quadril=102),1.,16),
 gilson=('ele',176,32.7,25.7,19.0,dict(braco=33.5,ante=28,punho=17.8,peito=108,cintura=104,quadril=104),1.,8),
 marluce=('ela',163,30.2,23.8,17.6,dict(braco=33,ante=25.5,punho=16.5,peito=106,cintura=94,quadril=110),0.,4),
 edmar=('ele',174,32.4,25.4,18.8,dict(braco=30,ante=27,punho=17,peito=96,cintura=82,quadril=94),0.,8),
 odete=('ela',151,28.,22.,16.6,dict(braco=27.5,ante=22.5,punho=15,peito=89,cintura=80,quadril=94),0.,19),
 vando=('ele',180,33.5,26.3,19.4,dict(braco=33,ante=28,punho=17.5,peito=100,cintura=80,quadril=98),0.,1),
 jeferson=('ele',177,33.,25.8,19.0,dict(braco=27,ante=24.5,punho=16.4,peito=89,cintura=74,quadril=90),0.,11))
def faz(i):
    import osso as o,corpo as cp
    n,al,ub,ab,mao,V,bar,cur=P[i];o.NOVO.clear();o.T='/home/claude/tmp/ret/';os.chdir('/home/claude/tmp/rou');sx=cp.AL[n];cp.AL[n]=dict(alt=al,ubr=ub,abr=ab,mao=mao,volta={k:float(v) for k,v in V.items()})
    if bar: cp.AL[n]['volta']['cintura']=V['cintura']*(1-.16*bar)
    X,F,W,N,fim,m0,m1=cp.refaz(n);cp.AL[n]=sx;j=lambda b:N[b]
    # barriga: cresce para a frente e um pouco para os lados, até a volta pedida
    if bar:
        Nn=np.zeros_like(X);f=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]);[np.add.at(Nn,F[:,k],f) for k in range(4)];Nn=o.nor(Nn);I=o.IX;tr=np.clip(1-W[:,[I[f'{q}_{s}'] for q in('upperarm','lowerarm','hand','calf','foot') for s in 'lr']].sum(1),0,1);y0=(j('spine_02')[1]+j('spine_03')[1])/2;h=j('spine_05')[1]-j('pelvis')[1]
        g=np.exp(-((X[:,1]-y0)/(h*.34))**2*np.where(X[:,1]<y0,1.7,1.))*(.30+.70*o.sm(-.55,.75,Nn[:,2]))*tr;d=o.nor(np.stack([Nn[:,0]*.7,Nn[:,1]*.12,np.maximum(Nn[:,2],-.2)+.25],1));X0=X.copy();a,b=0.,18.
        for _ in range(14):
            c=(a+b)/2;X=X0+d*(g*c)[:,None];r=np.nanmax([cp.volta(X[(tr>.5)&(np.abs(X[:,1]-y)<.35)][:,[0,2]]) for y in np.arange(y0-3,y0+3,1.)]);a,b=(c,b) if r<V['cintura'] else (a,c)
        print('  barriga +%.1f cm, volta %.1f'%(c,r))
    m=cp.medidas(n,X,W,j);print(i,{k:round(float(v),1) for k,v in m.items()})
    np.savez_compressed(f'{AQ}corpo_{i}.npz',X=X,F=F,W=W.astype('f4'),J=np.stack([N[b] for b in o.NO]),nomes=np.array(o.NO),fim_n=np.array(list(fim)),fim=np.stack(list(fim.values())),base=n,curva=cur,med=np.array([m[k] for k in m]))
def usa(i):
    import osso as o
    d=np.load(f'{AQ}corpo_{i}.npz');n=str(d['base']);o.NOVO[n]=(dict(zip(d['nomes'].tolist(),d['J'])),dict(zip(d['fim_n'].tolist(),d['fim'])));return n,d['X'].astype(float),d['F'],d['W'].astype(float),float(d['curva'])
if __name__=='__main__':
    for i in sys.argv[1:]: faz(i)
