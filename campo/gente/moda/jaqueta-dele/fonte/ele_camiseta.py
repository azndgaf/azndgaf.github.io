from veste import *;import time,sys
def faz(c,campo,h=.008,L=dict()):
    k=dict(peito=.275,barra=.272,comp=.675,ombro=.222,desce=.05,cava=.255,gl=.088,gf=.105,gt=.022,mcomp=.225,cap=.105,mbarra=.19);k.update(L)
    z0=c.topo(.095)+.012
    P=Peca(h)
    def corpo_(gd,frente):
        S=1 if frente else -1;n=lambda a,s:a+('+' if s*S>0 else '-')
        cav=bez((k['peito'],-k['cava']),(k['ombro']+.0,-k['cava']+.0),(k['ombro']-.022,-k['cava']*.55),(k['ombro'],-k['desce']))
        omb=reta((k['ombro'],-k['desce']),(k['gl'],0));g=bez((k['gl'],0),(k['gl']*.95,-gd*.75),(k['gl']*.6,-gd),(0,-gd))
        lat=reta((k['barra'],-k['comp']),(k['peito'],-k['cava']))
        gg=np.r_[g,(g[::-1]*[-1,1])[1:]]
        ar=[('barra',reta((-k['barra'],-k['comp']),(k['barra'],-k['comp']))),(n('lat',1),lat),(n('cava',1),cav),(n('ombro',1),omb),('gola',gg)]
        ar+=[(n('ombro',-1),omb[::-1]*[-1,1]),(n('cava',-1),cav[::-1]*[-1,1]),(n('lat',-1),lat[::-1]*[-1,1])]
        return ar,comp(cav),comp(gg)
    larg=lambda y:np.interp(-y,[0,k['desce'],k['cava'],k['comp']],[k['peito'],k['peito'],k['peito'],k['barra']])
    F,cf,lf=corpo_(k['gf'],True);B,cb,lb=corpo_(k['gt'],False)
    P.painel('frente',F,tronco(c,z0,True,larg));P.painel('costas',B,tronco(c,z0,False,larg))
    lo,hi=.1,.35
    for _ in range(40):
        wb=(lo+hi)/2
        if comp(cabeca(wb,k['cap']))>cf*1.015:hi=wb
        else:lo=wb
    print('manga',2*wb,'gola',lf+lb)
    cab=cabeca(wb,k['cap']);mb=k['mbarra'];mc=k['mcomp']
    M=[('barra',reta((-mb,-mc),(mb,-mc))),('sub+',reta((mb,-mc),(wb,-k['cap']))),('cavaT',cab[::-1]),('cavaF',cab*[-1,1]),('sub-',reta((-wb,-k['cap']),(-mb,-mc)))]
    r0=lambda s:np.interp(s,[0,k['cap'],mc],[wb,wb,mb])
    P.painel('manga+',M,manga(c,1,r0,avanco=-.03));P.painel('manga-',[({'cavaT':'cavaT','cavaF':'cavaF','sub+':'sub-','sub-':'sub+'}.get(a,a),q) for a,q in esp(M)],
        (lambda f:lambda U:f(U*[-1,1])*[-1,1,1])(manga(c,1,r0,avanco=-.03)))
    # ribana da gola
    e=.9;hg=.021;a,b=lf*e,lb*e
    R=[('bf',reta((0,0),(a,0))),('bt',reta((a,0),(a+b,0))),('d',reta((a+b,0),(a+b,hg))),('topo',reta((a+b,hg),(0,hg))),('e',reta((0,hg),(0,0)))]
    def pr(U):
        t=np.where(U[:,0]<a,U[:,0]/a*np.pi,np.pi+(U[:,0]-a)/b*np.pi);X=-np.cos(t);Y=-np.sin(t);yy=TABn
        return np.c_[X*.105,yy+Y*.105,z0+.005-.05*np.clip(np.sin(t),0,1)+U[:,1]]
    TABn=(c.y_em(z0+.0,0)[0]+c.y_em(z0+.0,0)[1])/2
    P.painel('gola',R,pr)
    for s in '+-':
        P.cose('frente','lat'+s,'costas','lat'+s);P.cose('frente','ombro'+s,'costas','ombro'+s)
        P.cose('frente','cava'+s,'manga'+s,'cavaF');P.cose('costas','cava'+s,'manga'+s,'cavaT');P.cose('manga'+s,'sub+','manga'+s,'sub-')
    P.cose('frente','gola','gola','bf');P.cose('costas','gola','gola','bt');P.cose('gola','d','gola','e')
    P.malha();print('vertices',len(P.x));return P
def simula(P,campo,t0=time.time()):
    P.molas(estica=2e-7,dobra=4e-4,comprime=2e-6)
    a,b=P.P['gola']['faixa'];m=(P.e[:,0]>=a)&(P.e[:,0]<b)&(P.e[:,1]>=a)&(P.e[:,1]<b);hy=(P.uv[P.e[m,0],1]+P.uv[P.e[m,1],1])/2;dx=abs(P.uv[P.e[m,0],0]-P.uv[P.e[m,1],0])/np.maximum(np.linalg.norm(P.uv[P.e[m,0]]-P.uv[P.e[m,1]],axis=1),1e-9);P.L[m]*=1-(.03+.13*hy/.021)*dx;P.C[m]*=.05;P.Cc[m]*=.05   # ribana puxa em cima e fica em pe
    P.sim(campo,60,sub=12,grav=0,amort=6,rampa=40,atr=.1,vmax=1.5,auto=False);print('costurou',time.time()-t0)
    P.sim(campo,240,sub=16,grav=9.8,amort=2,atr=.35);P.sim(campo,120,sub=16,grav=9.8,amort=8,atr=.6);print('assentou',time.time()-t0)
    d=np.linalg.norm(P.x[P.cs[:,0]]-P.x[P.cs[:,1]],axis=1);print('costura aberta max mm',1000*d.max(),'med',1000*d.mean())
    v=P.x[P.e[:,0]]-P.x[P.e[:,1]];l=np.linalg.norm(v,axis=1)/P.L;print('estica p50 p99 max',np.percentile(l,[1,50,99,100]))
def cintos(q):
    import os,pickle
    f=f'extras2_{q}.pkl'
    return [(d['x'],d['f']) for d in pickle.load(open(f,'rb'))['jogo'] if d['peca']=='cinto' or (d['peca']=='calca' and d['mat'].endswith('calca'))] if os.path.exists(f) else []
def principal():
    import pickle,ver
    from calca import salva
    c=Corpo('ele');K=Campo(c.v,c.f,extra=[ver.solda(pickle.load(open('ele_calca.pkl','rb')))]+cintos('ele'));P=faz(c,K,h=float(sys.argv[1]));simula(P,K);salva(P,'ele_camiseta')
if __name__=='__main__':principal();sys.exit()
if 0:
    import pickle
    c=Corpo('ele');K=Campo(c.v,c.f);P=faz(c,K,h=float(sys.argv[1]) if len(sys.argv)>1 else .009);x0=P.x.copy();simula(P,K)
    np.savez('ele_camiseta.npz',x=P.x,x0=x0,f=P.f,uv=P.uv,pn=P.pn)
    pickle.dump(dict(x=P.x,f=P.f,uv=P.uv,pn=P.pn,cs=P.cs,ordem=P.ordem,idx=P.idx),open('ele_camiseta.pkl','wb'))
