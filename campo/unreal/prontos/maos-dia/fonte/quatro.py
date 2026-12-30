from pega import *; from pecas import *; from aparece import *
import sys,time,json,itertools
ALT=dict(ele=1.0,ela=.915)
def spec(n,q):
    a=ALT[q]
    if n=='porta_da_loja':   # rua em -x; ele olha para +x, direita = +z
        x0=pose((36,46,46,40),(64,70,66,58),(43,44,40,36),abre=(4,-2,-1,-6),pol=(-.30,-.25,-.08),p2=(-2,34)); y=1.13 if q=='ele' else 1.07
        return dict(barra=1,trava=[2,8,2],x0=x0,R0=base([.92,.27,-.25],[-.25,-.05,-.95]),alvo=np.array([-.0868,y,.9275]),na=[.076,.029,0],cotovelo=5,ombro=[-.62*a,1.45*a,1.04],con={**{d+'_03':(1.7,3.0) for d in DD},**{d+'_02':(1.0,.7) for d in DD},**{d+'_01':(.8,.4) for d in DD},'palma_nos':(1.6,1.2),'tenar':(1.0,.5),'thumb_03':(1.7,3.0),'thumb_02':(.4,.6)})
    if n=='geladeira':       # frente em +z; olha para -z, direita = +x
        x0=pose((36,44,46,42),(68,80,72,62),(46,46,42,38),abre=(4,-2,-1,-6),pol=(-.15,-.05,-.05),p2=(8,32)); y=.775 if q=='ele' else .735
        return dict(barra=1,trava=[2,8,2],x0=x0,R0=base([-.2,.27,-.92],[-.95,-.05,.2]),alvo=np.array([.6043,y,.0677]),na=[.077,.026,0],cotovelo=5,ombro=[.72,1.45*a-.213,.60*a+.04],con={**{d+'_03':(1.7,3.0) for d in DD},**{d+'_02':(1.0,.8) for d in DD},**{d+'_01':(.8,.3) for d in DD},'palma_nos':(.9,.6),'thumb_03':(1.7,3.0),'thumb_02':(.4,.6)})
    if n=='tomate':
        x0=pose((38,40,44,48),(38,40,42,44),(20,22,24,26),abre=(6,0,-6,-10),p2=(10,14)); 
        return dict(x0=x0,R0=base([-.35,-.45,-.85],[-.25,-.85,.45]),alvo=np.array([0,.003,0]),na=[.112,.062,.018],ombro=[.16,1.45*a-.88,.44],con={**{d+'_03':(1.8,2.4) for d in DD[:3]},'pinky_03':(.6,.7),'thumb_03':(2.0,2.8)},marca={'thumb_03':((-.014,-.002,.034),.30),'index_03':((-.012,-.003,-.036),.12),'middle_03':((.008,-.005,-.037),.12),'ring_03':((.026,-.003,-.027),.12)})
    if n=='limao':
        x0=pose((46,48,54,60),(44,46,50,56),(24,26,30,34),abre=(4,0,-4,-8),p2=(14,20)); 
        return dict(x0=x0,R0=base([-.35,-.50,-.80],[-.25,-.80,.50]),alvo=np.array([0,-.001,0]),na=[.118,.056,.022],ombro=[.16,1.45*a-.88,.44],con={'index_03':(1.7,2.5),'middle_03':(1.7,2.5),'ring_03':(1.0,1.6),'thumb_03':(1.9,3.0)},marca={'thumb_03':((-.010,-.004,.024),.30),'index_03':((-.010,-.004,-.0245),.12),'middle_03':((.010,-.005,-.0245),.12)})
    if n=='garrafa':
        x0=pose((36,38,42,46),(40,44,46,46),(24,26,28,30),abre=(3,0,-3,-6),p2=(12,18)); 
        return dict(x0=x0,R0=base([-.28,.06,-.95],[-.95,-.05,.28]),trava=[4,8,4],cotovelo=6,alvo=np.array([0,-.018 if q=='ele' else -.024,0]),na=[.098,.054,0],ombro=[.15,1.45*a-1.08,.50],con={**{d+'_03':(1.8,2.4) for d in DD},**{d+'_02':(1.0,.8) for d in DD},'index_01':(.8,.4),'middle_01':(.8,.4),'palma_nos':(1.0,.8),'thumb_03':(2.0,2.6),'thumb_02':(.6,.4)})
CAMPO={}
def faz_campo(n,V,F):
    h=.0012 if n in('geladeira','porta_da_loja','volante','guidao') else .001; f=f'/tmp/campo_{n}.npz'
    if os.path.exists(f): return dict(np.load(f))
    C=campo(V,F,*PECA[n]['caixa'],h=h)
    if 'toca' in PECA[n]: k=PECA[n]['toca'](V); C['g2']=campo(V,F[k[F].all(1)],*PECA[n]['caixa'],h=h)['g']      # o dedo procura só o puxador; desviar, desvia de tudo
    np.savez(f,**C); return C
def camp(n):
    if n not in CAMPO: V,F=malha(n); CAMPO[n]=(faz_campo(n,V,F),(V,F))
    return CAMPO[n]
def aperta(M,n,nst=5,seed=0,**kw):
    """abre a mão em volta da peça, encosta a palma e vai fechando; várias saídas, fica a melhor"""
    s=spec(n,M.q); C,_=camp(n); r=np.random.default_rng(seed); best=None; k=M.k; na=np.array(s['na'])*k; kw=dict(marca=s.get('marca'),**kw); p0=s['alvo']-s['R0']@na; trava=np.ones(NX); trava[:3]=s.get('trava',4.); trava[29]=s.get('cotovelo',1.)
    if s.get('barra'): trava[6:22]=2.2; trava[24:29]=1.5
    for t in range(nst):
        x1=s['x0'].copy(); x1[:3]=p0; x=x1.copy(); x[6:22]*=.35 if s.get('barra') else .7; x[27:29]*=.3
        if t: x[3:6]=r.normal(0,.12,3); x[:3]+=r.normal(0,.004,3); x[24:27]=x1[24:27]+r.normal(0,.35,3); x[29]=r.normal(0,.4)
        irmao=f"x_{n}_{'ela' if M.q=='ele' else 'ele'}.npy"
        if t==1 and os.path.exists(irmao): x=np.load(irmao).copy()
        for fase in ((.35,.7,1.) if s.get('barra') else (1.,)):
            y1=x1.copy(); y1[6:22]*=fase; c=ctx(M,C,{q:(a,w*(fase if fase==1 else .25)) for q,(a,w) in s['con'].items()},y1,s['R0'],s['ombro'],px=trava,**kw); x,f=lm(M,x,c,45 if fase==1 else 12)
        P=np.asarray(posa(M,x,c)[0]); d=dist(*camp(n)[1],P)*1000; f+=30*max(0,-d.min()-3)
        if best is None or f<best[1]: best=(x,f,c)
    return best
def relata(M,x,c,ml):
    P,R,O,p,El,fal=posa(M,x,c); d=dist(*ml,P)*1000; reg={r:round(float(-d[M.R[r]].min()),1) for r in M.rn if d[M.R[r]].min()<.3}; ou=d[M.carne==0].min(); return dict(polpa=round(float(-d[M.carne>0].min()),2),resto=round(float(-ou),2),punho=p.round().tolist(),estica=round(fal*1000,1),toca=reg)
if __name__=='__main__':
    ns=sys.argv[2].split(',') if len(sys.argv)>2 else ['porta_da_loja','geladeira','tomate','limao','garrafa']
    for q in sys.argv[1].split(','):
        M=carrega(q)
        for n in ns:
            t=time.time(); x,f,c=aperta(M,n,int(os.environ.get('NST','8'))); np.save(f'x_{n}_{q}.npy',x); print(q,n,round(f,1),round(time.time()-t),'s',json.dumps(relata(M,x,c,camp(n)[1])),flush=True); print('   graus',(x[6:29]/G).round().astype(int).tolist(),'ombro',x[30:].round(2).tolist())
