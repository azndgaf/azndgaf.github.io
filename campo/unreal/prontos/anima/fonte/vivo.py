"""O corpo inteiro: ossos, pele, pernas por IK e braços pelo resolvedor de contato.
Y para cima, frente +Z, direita dele -X. Em repouso todo osso tem giro zero; aqui se guarda o giro do osso no mundo."""
from pega import *; import json,sys
RX=lambda a:np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]); RY=lambda a:np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); RZ=lambda a:np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
def F_(d,e): d=un(d); e=un(e-d*(e@d)); return np.stack([d,e,np.cross(d,e)],1)
def vira(d0,e0,d1,e1): return F_(d1,e1)@F_(d0,e0).T
def giro(R): c=np.clip((np.trace(R)-1)/2,-1,1); return np.degrees(np.arccos(c))
def eixo(v,a): v=un(v); K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def torce(R,v):      # quanto R gira em volta de v
    v=un(v); w=R@v; h=np.cross(w,v); s=np.linalg.norm(h); A=np.eye(3) if s<1e-8 else eixo(h/s,np.arctan2(s,w@v)); T=A@R; e=un(np.cross(v,[.3,.7,.2])); return np.arctan2(np.cross(e,T@e)@v,e@(T@e))
ESP=np.diag([-1.,1,1])
class Corpo:
    def __init__(s,q):
        z=np.load(f'/home/claude/mh/w/corpo_{q}.npz'); s.q=q; s.V=z['V'];s.F=z['F'];s.J=z['J'];s.W=z['W'];s.nomes=[str(n) for n in z['nomes']];s.pai=z['pai'];s.olhos=z['olhos'];s.ix={n:i for i,n in enumerate(s.nomes)}; ix=s.ix;J=s.J
        # a mão direita deste corpo, no formato do resolvedor
        O=['hand','thumb_01','thumb_02','thumb_03']+[f'{d}_{k}' for d in DD for k in('metacarpal','01','02','03')]+['lowerarm']; s.O=O; b=[ix[o+'_r'] for o in O]; w=s.W[:,b].copy(); w[:,-1]+=s.W[:,ix['lowerarm_twist_01_r']]; K=np.nonzero(w.sum(1)>.55)[0]; m=-np.ones(len(s.V),int);m[K]=range(len(K)); f=m[s.F]; f=f[(f>=0).all(1)]; w=w[K]/w[K].sum(1)[:,None]
        c=J[ix['hand_r']]; ff=un(J[ix['middle_01_r']]-c); t=J[ix['index_01_r']]-J[ix['pinky_01_r']]; t=un(t-ff*(t@ff)); s.B=np.stack([ff,np.cross(t,ff),t]); V=(s.V[K]-c)@s.B.T; X=np.zeros((21,3))
        for i,o in enumerate(O):
            if o.endswith('_03'): a=J[ix[o+'_r']]; g=a-J[ix[o[:-1]+'2_r']]; X[i]=(a+un(g)*.02-c)@s.B.T
        s.M=carrega(q+'_corpo',dict(nomes=np.array(O),J=(J[b]-c)@s.B.T,X=X,V=V,W=w,F=f,FT=f,UV=0,pai=z['pai'])); BRA[q+'_corpo']=(np.linalg.norm(J[ix['upperarm_r']]-J[ix['lowerarm_r']]),np.linalg.norm(J[ix['lowerarm_r']]-c)); s.bra=BRA[q+'_corpo']
        n=np.zeros_like(s.V);P=s.V[s.F];fn=np.cross(P[:,2]-P[:,0],P[:,3]-P[:,1]); [np.add.at(n,s.F[:,a],fn) for a in range(4)]; s.n=n/(np.linalg.norm(n,axis=1)[:,None]+1e-12); s.T=np.concatenate([s.F[:,[0,1,2]],s.F[:,[0,2,3]]])
        if (s.n[:,2]*np.sign(s.V[:,2]))[(s.V[:,1]>1.1)&(s.V[:,1]<1.3)].sum()<0: s.n*=-1; 
        s.L=(np.linalg.norm(J[ix['thigh_r']]-J[ix['calf_r']]),np.linalg.norm(J[ix['calf_r']]-J[ix['foot_r']])); s.arm={d:s.W[:,[i for i,x in enumerate(s.nomes) if x.endswith('_'+d) and any(k in x for k in('upperarm','lowerarm','hand','thumb','index','middle','ring','pinky'))]].sum(1) for d in 'lr'}
        k=s.V[:,1].max(); s.cos=(.592 if q=='ele' else .600)*k       # altura do cós da calça
        s.calca=(s.V[:,1]<s.cos)&(s.V[:,1]>.075*k*.9)&(s.arm['l']<.4)&(s.arm['r']<.4); s.blusa=(s.V[:,1]>=s.cos)&(s.V[:,1]<.825*k)&(s.arm['l']+s.arm['r']<1.1)
    def folga(s,calca=.008,blusa=.008): o=np.zeros(len(s.V)); o[s.calca]=calca; o[s.blusa]=blusa; return s.V+s.n*o[:,None]
    def fk(s,G_,P0):      # G_: giro no mundo de cada osso (N,3,3); devolve as origens
        O=np.zeros((len(s.nomes),3)); O[0]=P0
        for i in range(1,len(s.nomes)): p=s.pai[i]; O[i]=O[p]+G_[p]@(s.J[i]-s.J[p])
        return O
    def pele(s,G_,O,V=None,W=None): V=s.V if V is None else V; W=s.W if W is None else W; T=O-np.einsum('bij,bj->bi',G_,s.J); return np.einsum('vb,bij,vj->vi',W,G_,V,optimize=True)+W@T
    def perna(s,G_,O,d,alvo,yaw,calc=0.,polo=None,ponta=None,rolo=0.):
        """tornozelo no alvo; calc = calcanhar sobe (rad); os dedos ficam no chão"""
        ix=s.ix;J=s.J; h=O[ix['thigh_'+d]]; D=alvo-h; L=np.linalg.norm(D); a,b=s.L; L=min(L,(a+b)*.9995); n=un(D); pz=np.array([np.sin(yaw),0,np.cos(yaw)]) if polo is None else np.array(polo,float); c=(a*a-b*b+L*L)/(2*L); hh=np.sqrt(max(a*a-c*c,1e-9)); e=un(pz-n*(pz@n)); K=h+n*c+e*hh; ax=un(np.cross(e,n))*1.; ax0=np.array([-1.,0,0]) if np.cross([0,0,1.],[0,-1.,0])[0]<0 else np.array([1.,0,0])
        A,B_,C=J[ix['thigh_'+d]],J[ix['calf_'+d]],J[ix['foot_'+d]]; G_[ix['thigh_'+d]]=vira(B_-A,ax0,K-h,ax); G_[ix['calf_'+d]]=vira(C-B_,ax0,(h+n*L)-K,ax); pe0=J[ix['ball_'+d]]-C; y0=np.arctan2(pe0[0],pe0[2]); Rf=RY(yaw-y0)@RY(y0)@RZ(rolo)@RX(calc)@RY(-y0); G_[ix['foot_'+d]]=Rf; G_[ix['ball_'+d]]=RY(yaw-y0)@RY(y0)@RX(0 if ponta is None else ponta)@RY(-y0); return L/(a+b),np.degrees(np.arccos(np.clip(un(K-h)@un(h+n*L-K),-1,1)))
    def braco(s,G_,O,d,H,Rh,El,dedos=None):
        """punho em H com giro Rh (sobre o repouso), cotovelo em El. dedos: giros no mundo relativos à mão"""
        ix=s.ix;J=s.J; S,E0,H0=[J[ix[n+d]] for n in('upperarm_','lowerarm_','hand_')]; h=O[ix['upperarm_'+d]]; e0=np.array([0,0,1.]); n0=np.cross(E0-S,e0); u,f=El-h,H-El; nn=np.cross(u,f); sb=np.linalg.norm(nn)/(np.linalg.norm(u)*np.linalg.norm(f)); nn=un(nn) if sb>.02 else G_[ix['spine_05']]@un(n0)
        Ru=vira(E0-S,n0,u,nn); Rl=vira(H0-E0,n0,f,nn); fd=un(H0-E0); tw=torce(Rl.T@Rh,fd); G_[ix['upperarm_'+d]]=G_[ix['upperarm_twist_01_'+d]]=Ru; Rl2=Rl@eixo(fd,tw*.45); G_[ix['lowerarm_'+d]]=Rl2; G_[ix['lowerarm_twist_01_'+d]]=Rl@eixo(fd,tw*.8); G_[ix['hand_'+d]]=Rh
        for o in s.O[1:-1]: G_[ix[o+'_'+d]]=Rh@(dedos[o] if dedos else np.eye(3))
        return np.degrees(tw)
    def resolve_mao(s,d,g,campo_,con,x0,f,p,H,ombro,marca=None,nst=4,seed=0,ru=.045,mole=.0025,px=None,swi=0.,wp=2.2,viz=5.):
        """resolve no lado direito; o esquerdo entra espelhado"""
        M=s.M; m=ESP if d=='l' else np.eye(3); R0=base(m@np.array(f,float),m@np.array(p,float)); H=m@np.array(H,float); r=np.random.default_rng(seed); best=None; x0=x0.copy(); x0[:3]=H; x0[29]=swi; P=np.ones(NX); P[:3]=1.; P[3:6]=1.5; P[30:]=9
        if px is not None: P=P*px
        for t in range(nst):
            x=x0.copy()
            if t: x[:3]+=r.normal(0,.012,3); x[3:6]=r.normal(0,.12,3); x[24:27]+=r.normal(0,.2,3); x[29]+=r.normal(0,.35)
            c=ctx(M,campo_,con,x0,R0,m@ombro,mole=mole,marca=None if marca is None else {k:(m@np.array(v[0]),v[1]) for k,v in marca.items()},px=P,ru=ru,wp=wp,viz=viz); x,q=lm(M,x,c,40)
            if best is None or q<best[1]: best=(x,q,c)
        x,q,c=best; Rs,Os,_,El,_=[np.asarray(v) for v in cinem(M,jn.asarray(x),c['R0'],c['ombro'],c['bra'])]; pu=[float(v) for v in __import__('pega')._ex[:1]]; _,_,_,ang,_,fal=posa(M,x,c)
        Rm=[m@R@s.B@m for R in Rs]; Rh=Rm[0]; return dict(H=m@x[:3],Rh=Rh,El=m@El,dedos={o:Rh.T@Rm[i] for i,o in enumerate(s.O[:-1])},custo=float(q),punho=ang.round().tolist(),pron=round(np.degrees(pu[0])),falta=round(fal*1000,1),x=x)
    def malha(s,G_,O,sem=(),V=None):
        P=s.pele(G_,O,V); k=np.ones(len(P),bool)
        for d in sem: k&=s.arm[d]<.35
        return P,s.T[k[s.T].all(1)]
if __name__=='__main__':
    for q in('ele','ela'):
        C=Corpo(q); ix=C.ix;J=C.J; print(q,'raios',{n:J[ix[n]].round(3).tolist() for n in('pelvis','spine_01','spine_05','neck_01','head','clavicle_r','upperarm_r','lowerarm_r','hand_r','thigh_r','calf_r','foot_r','ball_r')}); print(' palma em repouso',C.B[1].round(2),'dedos',C.B[0].round(2),'cos',round(C.cos,3),'L',np.round(C.L,3),'reg',min(len(v) for v in C.M.R.values()))
        # três testes de olho: braços soltos
        a=J[ix['upperarm_r']]; u,f=C.bra; print('  braço solto: cotovelo',round(a[1]-u,3),'punho',round(a[1]-u-f,3),'ponta',round(a[1]-u-f-(.19 if q=='ele' else .175),3),'| cintura',round(C.V[:,1].max()*.62,3),'virilha',round(C.V[(abs(C.V[:,0])<.01)&(C.V[:,1]>.5)][:,1].min(),3),'joelho',round(J[ix['calf_r']][1],3)); print('  envergadura',round(2*(abs(a[0])+u+f+(.19 if q=='ele' else .175)),3))
