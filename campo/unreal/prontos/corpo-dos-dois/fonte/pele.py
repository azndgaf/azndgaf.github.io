"""Cor da pele do corpo por região, a partir só das juntas e da normal: serve em qualquer corpo com o esqueleto do MetaHuman."""
import numpy as np,osso as o
sm,nor=o.sm,o.nor
def normais(X,F): n=np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]);N=np.zeros_like(X);[np.add.at(N,F[:,i],n) for i in range(4)];return nor(N)
def rui(P,f,s): r=np.random.default_rng(s);return sum(np.sin(P@r.normal(0,f,3)+r.random()*6.28) for _ in range(7))/2.6
def mascaras(n,X,N,W):
    j=lambda b,f=False:o.junta(n,b,f);I=o.IX;m={k:np.zeros(len(X)) for k in('junta','sol','claro','veia','pelo','dedo')}
    for s,sg in(('l',1),('r',-1)):
        a,b,c,e=j(f'upperarm_{s}'),j(f'lowerarm_{s}'),j(f'hand_{s}'),j(f'hand_{s}',True);u1,u2,uh=nor(b-a),nor(c-b),nor(e-c);L1,L2,Lh=np.linalg.norm(b-a),np.linalg.norm(c-b),np.linalg.norm(e-c);w1,w2,wh=[W[:,I[f'{q}_{s}']] for q in('upperarm','lowerarm','hand')]
        q=X[wh>.8]-c;q=q-(q@uh)[:,None]*uh;v=np.linalg.svd((q-q.mean(0))[::7],full_matrices=False)[2];do=v[np.argmin([np.var(q@v[i])+(1e9 if abs(v[i]@uh)>.7 else 0) for i in range(3)])];do=do*np.sign(do@np.array([sg*1.,.6,0]));m['do_'+s]=do      # dorso da mão
        bk=nor(np.cross(u1,u2));cot=nor(-(nor(a-b)+nor(c-b)));t2=(X-b)@u2/L2;t1=(X-a)@u1/L1;th=(X-c)@uh;br=w1+w2+wh
        ext=nor(do-(do@u2)*u2);de=N@ext;dh=N@do
        m['junta']+=np.exp(-(np.linalg.norm(X-b-cot*3.2,axis=1)/2.9)**2)*sm(-.1,.7,N@cot)*(w1+w2)*.9
        for t_,r_,f_ in((.49,.62,1.),(.70,.42,.75),(.86,.32,.55)): m['junta']+=np.exp(-((th/ (np.linalg.norm(e-c))-t_*(17.5/18.)*1.02)/(.028*1.6))**2)*sm(.35,.85,dh)*wh*f_*.85
        m['dedo']+=sm(.80,1.0,th/(17.5 if n=='ela' else 19))*wh;m['claro']+=sm(-.15,-.75,dh)*wh+.55*sm(-.1,-.8,de)*w2+.35*w1*sm(-.1,-.8,N@nor(np.array([sg*1.,.1,-.3])))
        m['sol']+=(w2*(.45+.55*sm(-.5,.6,de))+wh*sm(-.2,.5,dh)*.9+w1*sm(.44,.52,t1+.012*rui(X,.8,3))*(.6+.4*sm(-.4,.5,N[:,0]*sg)))
        m['veia']+=w2*sm(.45,.95,t2)*sm(-.35,-.85,de)*np.clip(np.exp(-((((X-b)@np.cross(u2,ext))+.35*np.sin(t2*17))/.16)**2)+np.exp(-((((X-b)@np.cross(u2,ext))-1.0+.3*np.sin(t2*13+2))/.13)**2),0,1)+.6*wh*sm(.5,.9,dh)*sm(0,2,th)*sm(9,6,th)*np.clip(rui(X,1.3,11)-1.1,0,1)
        m['pelo']+=w2*sm(-.55,.45,de)*(1-.55*sm(.75,1.,t2))+w1*sm(.7,1.,t1)*.4*sm(-.3,.4,N@ext)+.28*wh*sm(.5,.9,dh)*sm(7,3,th)
        k=j(f'calf_{s}');f=j(f'foot_{s}');m['junta']+=np.exp(-(np.linalg.norm(X-k-[0,0,4.5],axis=1)/3.6)**2)*sm(.1,.8,N[:,2])*.8+.6*np.exp(-(np.linalg.norm(X-f-[0,-4.5,-4.],axis=1)/3.)**2)
        m['junta']+=.30*np.exp(-(np.linalg.norm(X-a-[sg*3.,2.5,0],axis=1)/5.)**2)*sm(.2,.9,N[:,1])
        m['pelo']+=(W[:,I[f'calf_{s}']]*sm(-.6,.2,N[:,2]+.4)*.8 if n=='ele' else 0)
    p=j('neck_01');m['sol']+=np.exp(-((X[:,1]-p[1]+2.5)/5.5)**2)*sm(9.5,6,np.abs(X[:,0]))*(.75+.25*N[:,2]);m['junta']+=.22*np.exp(-((X[:,1]-p[1]+4)/4.)**2)*sm(8,4,np.abs(X[:,0]))*sm(.3,.9,N[:,2])
    return m
TOM=dict(ele=np.array([.47,.275,.185]),ela=np.array([.335,.180,.108]))
def cor(n,X,N,W):
    """multiplicadores pequenos: sol 14%, junta 16%, palma 18%"""
    m=mascaras(n,X,N,W);c=TOM[n][None]*(1+.035*rui(X,.35,1)+.025*rui(X,1.6,2))[:,None];q=lambda k,f,v:1-f*np.clip(m[k],0,1)[:,None]*(1-np.array(v));c=c*q('sol',.75,(.86,.76,.66))*q('junta',.8,(.96,.72,.66))*q('dedo',.7,(1.,.80,.76))*q('veia',.5,(.80,.92,.95));k=.55*np.clip(m['claro'],0,1)[:,None];return c*(1-k)+c*np.array([1.22,1.20,1.22])*k,m
def pelo(n,X,F,N,W,qtd):
    """pelo curto do antebraço: deitado para a mão e para fora, ralo, fino"""
    m=mascaras(n,X,N,W);rn=np.random.default_rng(5);I=o.IX;fc=np.clip(m['pelo'][F].mean(1),0,1)*(W[:,[I[f'{q}_{s}'] for q in('upperarm','lowerarm','hand') for s in 'lr']].sum(1)[F].mean(1)>.6);ar=np.linalg.norm(np.cross(X[F[:,2]]-X[F[:,0]],X[F[:,3]]-X[F[:,1]]),axis=1);p=fc**1.2*ar;i=rn.choice(len(F),qtd,p=p/p.sum());u,v=rn.random((2,qtd,1));f=F[i];mx=lambda A:A[f[:,0]]*(1-u)*(1-v)+A[f[:,1]]*u*(1-v)+A[f[:,2]]*u*v+A[f[:,3]]*(1-u)*v;R=mx(X);Nr=nor(mx(N));s=np.where(R[:,0]>0,1,0);D=np.zeros_like(R)
    for k,sg in((1,'l'),(0,'r')): b,c=o.junta(n,f'lowerarm_{sg}'),o.junta(n,f'hand_{sg}');u2=nor(c-b);do=m['do_'+sg];e=nor(do-(do@u2)*u2);l=np.cross(u2,e);la=np.sign((R-b)@l);D[s==k]=(u2*.75+l*(la*.65)[:,None])[s==k]
    D=nor(D-Nr*(D*Nr).sum(1,keepdims=True));L=(rn.lognormal(-.35,.35,qtd)*(1.05 if n=='ele' else .55)).clip(.2,2.);dr=nor(D+Nr*rn.uniform(.18,.5,qtd)[:,None]+rn.normal(0,.22,(qtd,3)));P=[R-Nr*.02];cv=rn.normal(0,.10,(qtd,3))-Nr*.07
    for k in range(5): dr=nor(dr+cv);P.append(P[-1]+dr*(L/5)[:,None])
    return np.stack(P,1),np.full(qtd,.0022 if n=='ele' else .0013)
