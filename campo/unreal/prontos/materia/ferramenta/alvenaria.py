# Tijolo de barro com massa espremida, e reboco cru. Panos de 1,20 m que repetem nos dois sentidos. python3 alvenaria.py
from base import *; import scipy.ndimage as nd
L=1.2; n=2048; px=L/n; N=lambda e,s,o=4,g=.55,**k:ruido(n,L,e,s,o,g,**k); g=(np.arange(n)+.5)*px; X,Y=np.meshgrid(g,g)
def areia(m=1024,l=.2):      # grão de areia de verdade: bolinhas de 0,3 a 1,2 mm, para somar por cima de tudo que é massa ou barro
    e=l/m; R=np.random.default_rng(1); h=np.zeros((m,m),f4); cor=np.full((m,m),.5,f4)
    for x,y,r in zip(R.integers(0,m,15000),R.integers(0,m,15000),R.gamma(5,.000075,15000)+.00012):
        k=int(r/e)+1; yy,xx=np.mgrid[-k:k+1,-k:k+1]; d2=(xx*xx+yy*yy)*e*e; b=np.sqrt(np.maximum(r*r-d2,0))*.7; s=np.ix_((y+np.arange(-k,k+1))%m,(x+np.arange(-k,k+1))%m); q=b>h[s]; h[s]=np.where(q,b,h[s]); cor[s]=np.where(q&(b>0),R.beta(2,2),cor[s])
    textura('areia',np.repeat(cor[...,None],3,2),h*.8+.00012*ruido(m,l,.006,3),.9,0,e,e,emenda=True); os.remove(f'{S}/T_areia_orm.jpg')
def amostra(h,passo):      # malha do pano a partir da altura
    m=int(round(L/passo)); a=np.linspace(0,1,m+1); U,V=np.meshgrid(a,a); hh=cv2.copyMakeBorder(cv2.GaussianBlur(cv2.copyMakeBorder(h.astype(f4),8,8,8,8,cv2.BORDER_WRAP),(0,0),1.1)[8:-8,8:-8],2,2,2,2,cv2.BORDER_WRAP); H=cv2.remap(hh,(U*n+1.5).astype(f4),(V*n+1.5).astype(f4),cv2.INTER_LINEAR); I=np.arange(U.size).reshape(U.shape); return dict(P=np.stack([U*L,L-V*L,H],-1).reshape(-1,3),UV=np.stack([U,V],-1).reshape(-1,2),F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4))
def tijolo():
    bw,bh,j=.2,.075,.0115; R=np.random.default_rng(4); fi=(Y/bh).astype(int); des=(fi%2)*.1+R.normal(0,.004,16)[fi]; Xs=(X+des)%L; co=(Xs/bw).astype(int)%6; T=R.random((16,6)); u=Xs-(co+.5)*bw; v=Y-(fi+.5)*bh; r2=lambda s_:R.normal(0,s_,(16,6))[fi,co]; gi=r2(.008); uu=u*np.cos(gi)+v*np.sin(gi)+r2(.0012); vv=v*np.cos(gi)-u*np.sin(gi)+r2(.0008); g1=grao(n,px,.030,.09,1); g2=grao(n,px,.007,.022,2); g3=grao(n,px,.0022,.006,3); g4=grao(n,px,.0011,.0022,4); g5=grao(n,px,.09,.3,5)
    dx,dy=np.abs(uu)-(bw-j)/2,np.abs(vv)-(bh-j)/2; ra=.0045+.0025*T[fi,co]; q=np.hypot(np.maximum(dx+ra,0),np.maximum(dy+ra,0))-ra+np.minimum(np.maximum(dx,dy)+ra,0); bo=-q+.00045*g2+.00016*g3
    cq=R.random((16,6,4)); k=(uu>0)*1+(vv>0)*2; q_=np.hypot(np.abs(uu)-(bw-j)/2,np.abs(vv)-(bh-j)/2); com=np.where(cq[fi,co,k]>.80,(cq[fi,co,k]-.80)*.075+.004,0); bo=np.minimum(bo,q_-com-.0016*g2)      # uma quina em cada cinco, comida
    tij=ss(-.0003,.0008,bo); ou=r2(.0014); inc=r2(1.)*uu*.006+r2(1.)*vv*.010; h=ou+inc+.00034*g1+.00011*g2+.000045*g3-.0030*(1-np.sqrt(np.clip(1-(1-np.clip(bo/.0040,0,1))**2,0,1))); fio=np.sin((uu*.05+vv+.0012*g1)/.0042*6.283+2*T[fi,co]); h+=.00005*fio*ss(-.3,.9,g5)      # risco do corte
    po=np.zeros((n,n),f4); fa=po.copy()
    for x,y,r in zip(R.integers(0,n,5200),R.integers(0,n,5200),R.gamma(3,.00016,5200)+.00025): k=int(r/px)+1; yy,xx=np.mgrid[-k:k+1,-k:k+1]; S_=np.ix_((y+np.arange(-k,k+1))%n,(x+np.arange(-k,k+1))%n); po[S_]=np.maximum(po[S_],ss(1.15,.55,np.hypot(xx,yy*R.uniform(.8,1.5))*px/r)*R.uniform(.4,1))
    for x,y,r,w in zip(R.integers(0,n,64),R.integers(0,n,64),R.gamma(2,.0011,64)+.0012,R.uniform(0,3.1,64)): k=int(r*2.4/px)+2; yy,xx=np.mgrid[-k:k+1,-k:k+1]; S_=np.ix_((y+np.arange(-k,k+1))%n,(x+np.arange(-k,k+1))%n); e=np.hypot((xx*math.cos(w)+yy*math.sin(w))*.5,-xx*math.sin(w)+yy*math.cos(w))*px/r+.22*g2[S_]+.12*g3[S_]; fa[S_]=np.maximum(fa[S_],ss(1.,.35,e))      # menos de uma falha por tijolo
    h=h-(.00045*po+.0016*fa)*tij; prof=.0024+.0009*np.clip(g5,-1.5,1.5); jt=-prof-.0009*(1-np.clip(-bo/.0050,0,1))*-1*0-.0010*np.clip(-bo/.0055,0,1)+.00016*g2+.00006*g3+.00012*np.sin((np.where(dy>dx,X,Y))/.021+3*g1); fj=ss(1.9,2.4,g1+.45*g2); jt=jt-.0032*fj+.0006*ss(.0018,.0,-bo)      # junta frisada de colher, quase lisa, falha rara, filete encostado no tijolo
    H=np.where(tij>.5,np.maximum(h,jt),jt); eh=cv2.GaussianBlur((tij>.5).astype(f4),(0,0),.7); t=T[fi,co]; ba=mx(A3(.385,.140,.072),A3(.475,.220,.120),t); ba=mx(ba,A3(.265,.088,.052),ss(.80,.95,t)*.8); fogo=ss(-.6,1.5,g5+1.1*np.sign(r2(1.))*uu/.1+.35*g1); ba=mx(ba,ba*A3(.62,.52,.50),fogo*.62); ba=mx(ba,A3(.52,.29,.17),ss(.5,1.8,-g5-.5*g1)*.35); ba=ba*(1+.045*g2+.05*g3+.05*g4)[...,None]; ba=mx(ba,A3(.17,.062,.04),np.clip(po*.55+fa*.65,0,1)); cal=ss(1.9,2.8,g1+.6*g2)*.38+ss(.0032,.0002,bo)*ss(.2,1.2,g1)*.5; ba=mx(ba,A3(.50,.46,.40),cal)
    m_=mx(A3(.42,.395,.35),A3(.33,.305,.265),ss(-1,1.4,g1+.4*g5))*(1+.04*g3+.05*g4)[...,None]; m_=mx(m_,A3(.13,.115,.095),fj*.8); cor=mx(m_,ba,eh); cor=cor*(1-.30*np.exp(-(bo/.0011)**2))[...,None]; sal=ss(1.1,2.1,.8*g5+.5*g1+.25*g2); cor=mx(cor,A3(.70,.675,.64),sal*.38); textura('tijolo',cor.astype(f4),H,np.clip(.84+.03*g3+.05*sal-.05*fogo*eh,0,1),0,px,px,ao=(.006,.005),emenda=True,q=90); return H
def reboco():      # desempenado com colher, sem tinta
    a,b,c,d=N(.22,21),N(.035,22),N(.008,23,3),N(.0022,24,2); R=np.random.default_rng(12); h=.0042*(a-.5)+.0012*(b-.5)+.0004*(c-.5); lus=np.zeros((n,n),f4)
    for _ in range(34):      # passada em arco: degrau de um lado, alisado do outro
        cx,cy,ra,a0,da,lar=R.uniform(-.2,1.4),R.uniform(-.2,1.4),R.uniform(.18,.55),R.uniform(0,6.28),R.uniform(.5,1.3),R.uniform(.05,.13)
        for i in(-1,0,1):
            for k in(-1,0,1):
                dx,dy=X-cx-i*L,Y-cy-k*L; rr=np.hypot(dx,dy)-ra; an=(np.arctan2(dy,dx)-a0)%6.283; f=ss(0,.12,an)*ss(da,da-.12,an)
                if not f.any(): continue
                h+=f*(.0009*np.exp(-((rr-lar/2)/.0016)**2)-.0004*np.exp(-((rr-lar/2+.004)/.003)**2)); lus=np.maximum(lus,f*ss(lar/2,lar/2-.02,np.abs(rr))*R.uniform(.3,1))
    ri=np.zeros((n,n),np.uint8); [curva((lambda x,y,g_,l:np.stack([x+np.linspace(0,l,8)*math.cos(g_),y+np.linspace(0,l,8)*math.sin(g_)],1))(R.random(),R.random(),R.uniform(0,6.28),R.uniform(.02,.16)),n,im=ri,w=int(R.integers(1,3))) for _ in range(46)]; ri=cv2.GaussianBlur((ri>0).astype(f4),(0,0),.8); h-=.0006*ri      # grão arrastado
    po=np.zeros((n,n),f4)
    for x,y,r in zip(R.integers(0,n,190),R.integers(0,n,190),R.gamma(1.6,.0010,190)+.0006): k=int(r*1.7/px)+2; yy,xx=np.mgrid[-k:k+1,-k:k+1]; s=np.ix_((y+np.arange(-k,k+1))%n,(x+np.arange(-k,k+1))%n); po[s]=np.maximum(po[s],ss(1.15,.75,np.hypot(xx*R.uniform(.7,1),yy)*px/r+1.1*(c[s]-.5)+.6*(b[s]-.5)))
    h-=.0030*po; tr=np.zeros((n,n),np.uint8)
    for k in range(5): x,y,g_=R.random(),R.random(),R.uniform(0,6.28); q=np.linspace(0,1,120); o=nd.gaussian_filter1d(R.normal(0,1,120).cumsum(),2)*.0016; o-=o[0]; curva(np.stack([x+q*.3*math.cos(g_)-o*math.sin(g_),y+q*.3*math.sin(g_)+o*math.cos(g_)],1),n,im=tr)
    dt=perto(tr,px,.01); fr=ss(.0011,.0002,dt); h-=.0012*fr; cor=mx(A3(.42,.395,.35),A3(.30,.275,.235),ss(.25,.75,.6*a+.4*b))*(.86+.24*d)[...,None]; cor=mx(cor,cor*.86,lus*.5); um=ss(.60,.72,N(.35,31)); cor=mx(cor,cor*A3(.62,.60,.57),um*.75); bd=np.exp(-((um-.35)/.22)**2)*ss(.3,.6,c); cor=mx(cor,A3(.74,.72,.69),bd*.75); cor=mx(cor,A3(.09,.08,.068),np.clip(po*.55+fr*.9,0,1)); textura('reboco_cru',cor,h,np.clip(.90-.16*lus-.05*um+.05*bd,0,1),0,px,px,ao=(.008,.004),emenda=True,q=88); return h
if __name__=='__main__': areia(); gltf('tijolo_pano',[dict(nome='tijolo_pano',mat='tijolo',**amostra(tijolo(),.0042))],{'tijolo':{}}); gltf('reboco_pano',[dict(nome='reboco_pano',mat='reboco_cru',**amostra(reboco(),.008))],{'reboco_cru':{}})
