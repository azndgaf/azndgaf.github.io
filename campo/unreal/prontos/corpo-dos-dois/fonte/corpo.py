"""Corpo dos dois na tabela de campo/gente/CORPO.md. python3 corpo.py ela|ele -> corpo_<n>.npz (X,F,W,J). cm, pose de repouso, origem no meio dos olhos."""
import numpy as np,sys,osso as o
from scipy.spatial import ConvexHull
sm,nor=o.sm,o.nor
AL=dict(ela=dict(alt=168.,ubr=31.1,abr=24.4,mao=17.5,volta=dict(braco=27.,ante=23.,punho=15.5,peito=88.,cintura=69.,quadril=96.)),ele=dict(alt=181.,ubr=33.6,abr=26.4,mao=19.,volta=dict(braco=34.,ante=28.5,punho=17.5,peito=102.,cintura=81.,quadril=97.)))
def volta(P): return ConvexHull(P).area if len(P)>8 else np.nan
def anel(X,m,p,d,h=.35):
    d=nor(d);t=(X-p)@d;k=m&(np.abs(t)<h);u=nor(np.cross(d,[.3,.1,1.]));v=np.cross(d,u);return volta(np.stack([(X[k]-p)@u,(X[k]-p)@v],1))
def medidas(n,X,W,j):
    I=o.IX;r={};mb=W[:,[I['upperarm_l'],I['lowerarm_l'],I['hand_l'],I['clavicle_l']]].sum(1)>.55;a,b,c=j('upperarm_l'),j('lowerarm_l'),j('hand_l');mm=W[:,I['hand_l']]>.6;d=nor(c-b)
    r['altura']=np.ptp(X[:,1]);r['ombro ao punho']=np.linalg.norm(b-a)+np.linalg.norm(c-b);r['mao']=(((X[mm]-c)@nor(X[mm].mean(0)-c)).max());r['braco']=anel(X,mb,a+(b-a)*.55,b-a);r['ante']=np.nanmax([anel(X,mb,b+(c-b)*t,c-b) for t in(.18,.24,.30,.36)]);r['meio do antebraco']=anel(X,mb,b+(c-b)*.55,c-b);r['punho']=np.nanmin([anel(X,mb,b+(c-b)*t,c-b) for t in(.92,.96,1.)])
    mt=W[:,[I[f'{k}_{s}'] for k in('upperarm','lowerarm','hand') for s in 'lr']].sum(1)<.5;R=lambda y:volta(X[mt&(np.abs(X[:,1]-y)<.35)][:,[0,2]]);s5,pe,cx=j('spine_05')[1],j('pelvis')[1],j('thigh_l')[1];Y=lambda a,b:np.arange(a,b,1.)
    r['peito']=np.nanmax([R(y) for y in Y(s5-4,s5+7)]);r['cintura']=np.nanmin([R(y) for y in Y(j('spine_03')[1]-2,j('spine_04')[1]+3)]);r['quadril']=np.nanmax([R(y) for y in Y(cx-5,pe+4)]);return r
def refaz(n):
    A=AL[n];X,F=o.corpo(n);W=np.load(f'peso_{n}.npz')['W'].astype(float);J0=lambda b,f=False:o.junta(n,b,f);y0=-11.8;f=(A['alt']-(X[:,1].max()-y0))/(y0-X[:,1].min())      # a cabeça aprovada não muda
    esc=dict(upperarm=A['ubr']/np.linalg.norm(J0('lowerarm_l')-J0('upperarm_l')),lowerarm=A['abr']/np.linalg.norm(J0('hand_l')-J0('lowerarm_l')));N={};M=[]
    m0=medidas(n,X,W,J0)
    for b,p in o.PAI:
        c=b[:-2] if b[-2:]in('_l','_r') else b;j=J0(b);e=J0(b,True) if b!='root' else j;S=np.eye(3);d=nor(e-j) if b!='root' else np.array([0,1.,0])
        if c in esc: S=np.eye(3)+(esc[c]-1)*np.outer(d,d)
        elif c=='hand': S=np.eye(3)*(A['mao']/m0['mao'])
        elif c in('head','neck_02'): S=np.eye(3)
        elif c=='clavicle': S=np.diag([1.02 if n=='ela' else 1.03,1,1])
        elif c in('foot','ball'): S=np.eye(3)*(1. if n=='ela' else 1.04)
        else: S=np.diag([1,f,1])
        if p is None: pj=j.copy()
        else: P=M[o.IX[p]];pj=P[:3,:3]@(j-J0(p))+N[p]
        N[b]=pj;Q=np.eye(4);Q[:3,:3]=S;Q[:3,3]=pj;M.append(Q)
    # leva: âncora na cabeça
    T=np.stack([np.c_[m[:3,:3],(m[:3,3]-m[:3,:3]@J0(b))] for m,(b,_) in zip(M,o.PAI)]);Y=np.einsum('vb,bij->vij',W,T);X1=np.einsum('vij,vj->vi',Y[:,:,:3],X)+Y[:,:,3];d=N['head']-J0('head');X1=X1-d;N={k:v-d for k,v in N.items()};fim={}
    for b,_ in o.PAI:
        if b=='root': continue
        c=b[:-2] if b[-2:]in('_l','_r') else b
        if c in('hand','ball','head'): fim[b]=M[o.IX[b]][:3,:3]@(J0(b,True)-J0(b))+N[b]
    j=lambda b:N[b];V=A['volta'];I=o.IX
    for it in range(7):
        r=medidas(n,X1,W,j);k={q:np.clip(V[q]/r[q],.8,1.25) for q in V}
        for s in 'lr':
            a,b,c=j(f'upperarm_{s}'),j(f'lowerarm_{s}'),j(f'hand_{s}');w1,w2=W[:,I[f'upperarm_{s}']],W[:,I[f'lowerarm_{s}']]
            for p,q,w,kn in((a,b,w1,([-.1,.18,.55,.85,1.1],[1,1+(k['braco']-1)*.35,k['braco'],(k['braco']*.4+k['ante']*.6),(k['ante']+1)/2])),(b,c,w2,([-.1,.10,.27,.55,.80,.97,1.1],[(k['ante']+1)/2,k['ante'],k['ante'],k['ante']*.65+k['punho']*.35,k['ante']*.25+k['punho']*.75,k['punho'],1]))):
                L=np.linalg.norm(q-p);d=(q-p)/L;t=(X1-p)@d;m=np.interp(t/L,*kn);v=X1-p-t[:,None]*d;X1=X1+v*((m-1)*w)[:,None]
        wt=1-W[:,[I[f'{q}_{s}'] for q in('upperarm','lowerarm','hand') for s in 'lr']].sum(1);y=X1[:,1];m=np.interp(y,[j('thigh_l')[1]-16,j('thigh_l')[1]-3,j('pelvis')[1]+2,j('spine_04')[1]-1,j('spine_05')[1]+1,j('upperarm_l')[1]-1,j('upperarm_l')[1]+4],[1,k['quadril'],k['quadril'],k['cintura'],k['peito'],1,1]);cz=np.interp(y,sorted([j(b)[1] for b in('pelvis','spine_02','spine_03','spine_04','spine_05','neck_01')]),[j(b)[2] for b in sorted(('pelvis','spine_02','spine_03','spine_04','spine_05','neck_01'),key=lambda b:j(b)[1])]);e=((m-1)*np.clip(wt,0,1)*(y<j('neck_01')[1]))[:,None];X1=X1+(X1-np.stack([0*y,y,cz],1))*e
    # ela: antebraço com músculo e ombro com volume; ele já tem
    if n=='ela':
        for s in 'lr':
            a,b=j(f'upperarm_{s}'),j(f'lowerarm_{s}');d=nor(b-a);t=(X1-a)@d;v=X1-a-t[:,None]*d;fora=np.clip((X1[:,0]-a[0])*np.sign(a[0])/6,0,1);X1=X1+nor(v)*(.45*np.exp(-((t-4.5)/4.)**2)*fora*W[:,I[f'upperarm_{s}']])[:,None]
    return X1,F,W,N,fim,m0,medidas(n,X1,W,j)
if __name__=='__main__':
    for n in sys.argv[1:]:
        X,F=o.corpo(n);W=o.pesos(n,X,F);np.savez_compressed(f'peso_{n}.npz',W=W.astype('f4'));print(n,'ossos sem dono:',[o.NO[i] for i in range(1,len(o.NO)) if W[:,i].max()<.5])
        X1,F,W,N,fim,m0,m1=refaz(n);V={**AL[n]['volta'],'altura':AL[n]['alt'],'ombro ao punho':AL[n]['ubr']+AL[n]['abr'],'mao':AL[n]['mao']}
        for k in m1: print('  %-18s antes %6.1f  agora %6.1f  tabela %s'%(k,m0[k],m1[k],V.get(k,'-')))
        np.savez_compressed(f'corpo_{n}.npz',X=X1,F=F,W=W.astype('f4'),J=np.stack([N[b] for b in o.NO]),nomes=np.array(o.NO),fim_n=np.array(list(fim)),fim=np.stack(list(fim.values())))
