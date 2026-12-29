# (executado por monta.py) pátio, plantas, moto, obra parada, varal, dentro das casas e fundo
POCA=[(6.3,-2.55,1.10,.46,.018),(9.6,-4.45,1.15,.50,.020),(15.3,-2.5,.8,.36,.014),(3.0,-3.9,1.1,.5,.018),(1.2,-2.45,.6,.32,.014),(5.6,-5.6,1.4,.6,.022),(11.3,-6.1,1.2,.5,.02),(7.1,-4.35,.50,.28,.010)]
YC=-3.35
def halo(x,y):   # beira úmida em volta da poça
    k=0
    for cx_,cy_,a,b,d in POCA: k=max(k,1-abs(((x-cx_)/a)**2+((y-cy_)/b)**2+.35*dn((x*1.6,y*1.6,2))+.25*dn((x*5,y*5,3))-.9)/.75)
    return max(0,min(1,k))
def base_z(x,y): return -.034*min(1,max(0,-y/3.35))+.012*max(0,(-3.35-y)/3.5)+.010*dn((x*.55,y*.55,4))+.0035*dn((x*2.1,y*2.1,8))
def funda(x,y): 
    k=0
    for cx_,cy_,a,b,d in POCA: q=((x-cx_)/a)**2+((y-cy_)/b)**2+.35*dn((x*1.6,y*1.6,2)); k=max(k,.55*d*(lambda t:t*t*(3-2*t))(max(0,min(1,(1.15-q)/1.15))))
    return k
JX=[-1.2+1.58*k for k in range(12)]; JY=[-1.52,-4.95,-6.6]
RACHA=[curva([(2.1,-1.52),(2.5,-1.95),(2.35,-2.5),(2.9,-3.2)],8),curva([(7.9,-3.5),(8.3,-4.0),(8.9,-4.15),(9.3,-4.95)],8),curva([(10.0,-1.55),(10.6,-1.9),(10.8,-2.6),(11.7,-3.1)],8),curva([(12.0,-3.5),(12.3,-4.2),(13.1,-4.5)],8)]; RP_=np.array([q for c in RACHA for q in c],float)
def chao(x,y):
    z=base_z(x,y)-funda(x,y); dj=min(min(abs(x-j) for j in JX) if y<-1.52 else 9,min(abs(y-j) for j in JY)); z-=.010*math.exp(-(dj/.011)**2); dr=np.min(np.hypot(RP_[:,0]-x-.012*dn((x*9,y*9,1)),RP_[:,1]-y)); z-=.008*math.exp(-(dr/.012)**2); return z,dj,dr
Xg=np.r_[np.arange(-2.6,17.6,.030)]; Yg=np.r_[np.arange(-7.6,-1.45,.030),np.arange(-1.45,.031,.045)]; nyg=len(Yg); vs=np.empty((len(Xg)*nyg,3)); cs=np.empty_like(vs); k=0
for x in Xg:
    for y in Yg:
        z,dj,dr=chao(x,y); vs[k]=(x,y,z); q=1.0+.12*dn((x*.8,y*.8,1))+.10*dn((x*3.3,y*3.3,6)); q*=.90 if int((x+1.2)/1.58)%3==1 and y<-1.52 else 1.0; c=np.array([.80,.785,.755])*q
        f=funda(x,y); c*=1-.30*min(1,f/.010); c*=1-.34*halo(x,y); lim=math.exp(-(dj/.035)**2)*max(0,.5+dn((x*4,y*4,3)))+1.0*math.exp(-((y-YC)/.30)**2)*max(0,.35+dn((x*2.5,y*2.5,5)))+.9*math.exp(-(-y/.12)) *max(0,.4+dn((x*3,1,5))); lim=min(.8,lim); c=c*(1-lim)+np.array([.23,.27,.15])*lim; c*=1-.45*math.exp(-(dr/.02)**2)
        ol=max(0,1-(((x-xb-1.55)/.40)**2+((y+1.05)/.26)**2)+.7*dn((x*7,y*7,2))); c*=1-.55*min(1,ol); 
        if x>9.7: ar=max(0,.62-(((x-12.55)/1.9)**2+((y+1.35)/1.15)**2)+.55*dn((x*2.4,y*2.4,7))); c=c*(1-min(.75,ar))+np.array([.62,.50,.35])*min(.75,ar)
        cs[k]=np.clip(c,0,1); k+=1
g=lambda i,j:i*nyg+j; can=lambda y:YC-.125<y<YC+.125; pat.add(vs,[(g(i,j),g(i+1,j),g(i+1,j+1),g(i,j+1)) for i in range(len(Xg)-1) for j in range(nyg-1) if not(can(Yg[j]) and can(Yg[j+1]))],'cimento',cs,suja=0)
HZ=lambda x,y:chao(x,y)[0]
# água parada nas poças e na canaleta
ag=Peca('agua_pocas'); S_=.04   # filme raso: plano onde junta água, colado no chão na beira molhada
for cx_,cy_,a,b,d in POCA:
    q_=lambda x,y:((x-cx_)/a)**2+((y-cy_)/b)**2+.35*dn((x*1.6,y*1.6,2))+.16*dn((x*6,y*6,3)); fz=min(chao(cx_+u*a,cy_+v*b)[0] for u in(-.3,0,.3) for v in(-.3,0,.3)); nivel=fz+.0060; X_=np.arange(cx_-a*1.7,cx_+a*1.7,S_); Y_=np.arange(cy_-b*1.9,cy_+b*1.9,S_); n=len(Y_); v=[(x,y,0.) for x in X_ for y in Y_]; f=[t for i in range(len(X_)-1) for j in range(n-1) for t in((i*n+j,(i+1)*n+j,(i+1)*n+j+1),(i*n+j,(i+1)*n+j+1,i*n+j+1))]
    v,f=corta(v,f,lambda x,y,z:min(1.75-q_(x,y),(abs(y-YC)-.14)*8)); us=sorted({k for t in f for k in t}); mp={k:m for m,k in enumerate(us)}; v=[v[k] for k in us]; f=[tuple(mp[k] for k in t) for t in f]; w=[];U_=[]
    for x,y,_ in v: z=chao(x,y)[0]; borda=max(0,min(1,(1.75-q_(x,y))/1.75)); pr=nivel-z; w.append((x,y,max(nivel,z+.0010))); U_.append(min(1,.30*borda/.55 if pr<0 else .34+.10*min(1,borda)+.56*min(1,pr/.009)))
    f and ag.add(w,f,'poca','#ffffff',[[(U_[k],.5) for k in t] for t in f],True,0)
# canaleta com grelha
cn=Peca('canaleta'); gr(cn,lambda u,v:(-2.6+20.2*u,*[(YC-.125,-.045),(YC-.115,-.20),(YC+.115,-.20),(YC+.125,-.045)][int(round(v*3))]),80,3,'cimento','#6e6a60'); gr(ag,lambda u,v:(-2.6+20.2*u,YC-.112+.224*v,-.165),30,2,'poca',uv=lambda u,v:(.8,.5),suja=0)
for i in range(int(20/.52)):
    x=-2.4+.52*i; zz=(HZ(x,YC-.20)+HZ(x,YC+.20))/2-.004; t=r.gauss(0,.006); c_=lin('#8b8f90')*r.uniform(.8,1.1)
    if i in(23,): continue
    for s in(-1,1): bx(cn,(x+.25,YC+s*.108,zz-.012),(.505,.012,.026),'zinco',c_,.002,Ry(t))
    for q in range(13): bx(cn,(x+.018+.0388*q,YC,zz-.012-t*(q-6)*.0388),(.010,.21,.024),'zinco',c_,.002)
# frente da Dona: vermelhão encerado com beira de caco; frente de B cimento liso; C contrapiso
vm=Peca('piso_a'); [gr(vm,lambda u,v:(-.05+4.72*u,-1.42*v,.050+.0015*dn((u*18,v*7,2))),110,40,'vermelhao','#ffffff',suja=.6)]; bx(vm,(2.31,-1.465,.022),(4.72,.09,.070),'cimento','#a9a196',.012); bx(vm,(4.70,-.73,.022),(.09,1.50,.070),'cimento','#a9a196',.012); r2=random.Random(12)
for i in range(62): x=.03+.0745*i; q=[(x+.031*math.cos(a)*r2.uniform(.75,1.1),-1.39+.026*math.sin(a)*r2.uniform(.75,1.1)) for a in np.linspace(0,6.28,r2.choice((5,6,7)))[:-1]]; n=len(q); vm.add([(a,b,.0545) for a,b in q]+[(a,b,.046) for a,b in q],[tuple(range(n))]+[(j,n+j,n+(j+1)%n,(j+1)%n) for j in range(n)],'azulejo',['#d9b063','#e9e4d6','#3d6d8c','#8c3a2a','#2f5a45'][r2.randrange(5)],[[(.06,.30)]*n]+[[(.06,.30)]*4]*n,False)
for j in(1,2,3): bx(vm,(2.31,-.0-.355*j*1.0,.0505),(4.70,.004,.003),'cimento','#5a2a20',.0005) if 0 else None
# mureta entre os lotes, com planta em lata em cima da de A
mu=Peca('muretas')
def mureta(x,l,h,cor,cap): gr(mu,lambda u,v:(lambda q:(x+q[0],-l*u-.0,q[1]))([(-.06,0),(-.06,h),(.06,h),(.06,0)][int(round(v*3))]) if 0 else (x-.06,-l*u,h*v),50,18,'reboco',cor,suja=1.8); gr(mu,lambda u,v:(x+.06,-l*u,h*v),50,18,'reboco',cor,suja=1.8); gr(mu,lambda u,v:(x-.06+.12*u,-l,h*v),5,18,'reboco',cor,suja=1.8); bx(mu,(x,-l/2-.01,h+.018),(.17,l+.05,.045),'cimento',cap,.010)
mureta(4.80,1.45,.62,'#d9b063','#b7b0a4')
# ---- plantas da Dona
def pot(x,y,z,tipo): return z
xm=4.80; zt=.662; 
for k,(y,t) in enumerate(((-.22,'ger'),(-.50,'esp'),(-.80,'jib'),(-1.06,'ger2'),(-1.30,'bab'))):
    cc=['#e8e4d8','#b8332a','#3f6d8a','#d9a22f','#5b7f4a'][k]; h=[.18,.24,.17,.20,.14][k]; q=[.075,.085,.08,.08,.085][k]; z=lata(pla,(xm+r.gauss(0,.006),y,zt+.0),q,h,cc,k+3,['#c03a2b',None,'#e8e4d8','#fff6e0',None][k])
    if t=='ger': geranio(pla,(xm,y),z,5)
    if t=='ger2': geranio(pla,(xm,y),z,9,'#e58aa0',26)
    if t=='esp': espada(pla,(xm,y),z,11,.52,4)
    if t=='bab': babosa(pla,(xm,y),z,2)
    if t=='jib': jiboia(pla,(xm,y),z,[[(xm-.02,y,z),(xm-.09,y-.02,z+.05),(xm-.14,y+.03,z-.12),(xm-.13,y+.06,z-.38),(xm-.17,y+.02,z-.58)],[(xm+.02,y,z),(xm+.10,y+.03,z+.05),(xm+.15,y-.03,z-.10),(xm+.12,y-.10,z-.34)],[(xm,y,z),(xm-.05,y-.08,z+.07),(xm-.12,y-.13,z-.06),(xm-.12,y-.18,z-.30),(xm-.15,y-.16,z-.50)],[(xm,y,z),(xm+.03,y+.05,z+.10),(xm+.06,y+.02,z+.19)]],7)
z=vaso(pla,(2.36,-.26,.050),.17,.30); espada(pla,(2.36,-.26),z,22,.92,8); z=vaso(pla,(2.80,-.21,.050),.12,.21,'#e9d6c6'); geranio(pla,(2.80,-.21),z,15,'#d8412f',34); z=lata(pla,(3.20,-.20,.050),.115,.26,'#dfe3e2',21,'#2d6a9c'); samambaia(pla,(3.20,-.20),z,20,.36,3); z=vaso(pla,(4.42,-.28,.050),.15,.25,'#f2dccb'); babosa(pla,(4.42,-.28),z,5,22,.40); z=lata(pla,(3.62,-.17,.050),.08,.19,'#c4a13a',33); capim(pla,(3.62,-.17,z),60,.20,5,'#7da23f')
# samambaia pendurada na cobertura
sx,sy=.36,-.78; zz=2.40+.16*sy-.05; vaso(pla,(sx,sy,zz-.52),.115,.15,'#e6cbb9'); [tb(pla,[(sx+.115*math.cos(a),sy+.115*math.sin(a),zz-.385),(sx,sy,zz-.02)],.0016,'zinco','#ffffff',4) for a in(.3,2.4,4.5)]; samambaia(pla,(sx,sy),zz-.40,34,.52,11)
# mato que ninguém plantou: junta, pé de parede, canaleta
for _ in range(95):
    q=r.random(); x=r.uniform(-1.5,16.5); y=r.choice(JY[:2])+r.gauss(0,.01) if q<.35 else r.uniform(-5,-1.6) if q<.55 else YC+r.choice((-1,1))*.14 if q<.8 else -.03
    if q>=.35 and q<.55: x=min(JX,key=lambda j:abs(j-x))+r.gauss(0,.008)
    if y>-1.5 and(x<4.9 or 0<x-xb-3.2<1.1 or xc+.5<x<xc+1.7): continue
    capim(pla,(x,y,HZ(x,y)+.004),r.randint(6,22),r.uniform(.03,.13),_,['#6f8a3a','#86913f','#5d7a34'][_%3])
rl=random.Random(31)   # folha caída, encostada onde o vento larga
for _ in range(210):
    q=rl.random(); x=rl.uniform(-2,16.5); y=-.05-abs(rl.gauss(0,.10)) if q<.35 else YC+rl.gauss(0,.22) if q<.6 else rl.uniform(-7,-1.6); a=rl.uniform(0,6.28)
    if y>-1.5 and x<4.9: continue
    if y>-.5 and(xb+3.0<x<xb+4.3 or xc+.6<x<xc+1.7 or xc+1.6<x): continue
    folha(pla,(x,y,HZ(x,y)+.005),(math.cos(a),math.sin(a),.12),rl.uniform(.03,.075),rl.uniform(.015,.032),.25,['#8a6a34','#6d4a28','#a08a3c','#5a5a2c'][_%4],rl.uniform(-.5,.5),4,'oval')
# amarelinha pintada no chão, já gasta
am=Peca('pintura_chao'); cx0,cy0=8.55,-2.62
def risca(a,b,w=.036,s=1):
    a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([-d[1],d[0]]); nu=int(L/.018)+1; v=[tuple(a+d*L*i/nu+n*w*(j/3-.5)) for i in range(nu+1) for j in range(4)]; f=[t for i in range(nu) for j in range(3) for t in((i*4+j,(i+1)*4+j,(i+1)*4+j+1),(i*4+j,(i+1)*4+j+1,i*4+j+1))]; v,f=corta(v,f,lambda x,y:.22+.9*dn((x*9,y*9,s))+.6*dn((x*34,y*34,s))); am.add([(x,y,HZ(x,y)+.0022) for x,y in v],f,'casca','#d9d2b8' if s%2 else '#c9a83a',suja=1)
S2=.40; giro=.16; Tm=lambda u,w:(cx0+u*math.cos(giro)-w*math.sin(giro)*1.0-.0,cy0-.0+(u*math.sin(giro)+w*math.cos(giro))) ; Tq=lambda u,w:Tm(-w,u)      # corre para a esquerda
CASA=[(0,0),(1,0),(2,-.5),(2,.5),(3,0),(4,-.5),(4,.5),(5,0)]; ja_=set()
for k,(i,j) in enumerate(CASA):
    q=[(j-.5,i),(j+.5,i),(j+.5,i+1),(j-.5,i+1)]
    for a,b in zip(q,q[1:]+q[:1]):
        ch=tuple(sorted((a,b))); 
        if ch not in ja_: ja_.add(ch); risca(Tq(a[0]*S2,a[1]*S2),Tq(b[0]*S2,b[1]*S2),s=1)
    u0,w0=j*S2,(i+.5)*S2; letra(am,str(k+1),(0,0),.27,lambda a,b,u0=u0,w0=w0:(lambda p:(p[0],p[1],HZ(*p)+.0024))(Tq(u0+a,w0+b)),'casca','#d9d2b8',gasto=.30,s=k+2,passo=.022)
# ===== B: moto coberta, banco que ele fez, capacho, correio
mx,my=xb+1.58,-1.02; mz=HZ(mx,my); mo=Peca('moto',(mx,my,mz)); ob=moto(mo,(mx,my,mz)); nu,nv=104,84; L_,H_=2.62,2.10; ini_=[(mx-L_/2+L_*i/nu,my-H_/2+H_*j/nv,mz+1.24+.02*math.sin(i*.2)*math.sin(j*.3)) for i in range(nu+1) for j in range(nv+1)]; fs_=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
import hashlib; ch='/tmp/pf/lona_'+hashlib.md5(repr((ini_[0],nu,nv,L_,H_)).encode()).hexdigest()[:8]+'.npy'
if os.path.exists(ch): q=np.load(ch)
else: q=simula(ini_,fs_,None,ob,130,.30,.9,25,.010,True,.0,10); np.save(ch,q)
print('lona',q.min(0),q.max(0)); q[:,2]=np.maximum(q[:,2],mz+.012); lo=Peca('moto_capa',(mx,my,mz)); 
Qg=q.reshape(nu+1,nv+1,3).copy()   # tira a dobra em serra que a colisão deixa, sem mudar a queda
for _ in range(7): m_=Qg.copy(); m_[1:-1]=.5*m_[1:-1]+.25*(Qg[2:]+Qg[:-2]); n_=m_.copy(); n_[:,1:-1]=.5*n_[:,1:-1]+.25*(m_[:,2:]+m_[:,:-2]); Qg=n_
q=Qg.reshape(-1,3); q[:,2]=np.maximum(q[:,2],mz+.012); pano(lo,q,nu,nv,'lona','#5d6d78',L_,H_); 
def cinge(z0,xs,cor='#c8641f'):   # elástico por cima da capa
    pts=[]
    for x in xs: s=q[np.abs(q[:,0]-x)<.03]; s=s[s[:,2]>z0]; pts.append(s)
for x in(mx-.18,mx+.52):   # corda elástica: segue o perfil da capa
    s=q[np.abs(q[:,0]-x)<.022]; c0=np.array([my,mz+.45]); an=np.arctan2(s[:,2]-c0[1],s[:,1]-c0[0]); P=[]
    for a in np.linspace(-.55,pi+.55,64): m=np.abs((an-a+pi)%(2*pi)-pi)<.09; rr=np.hypot(s[m][:,1]-c0[0],s[m][:,2]-c0[1]).max() if m.any() else None; rr and P.append((rr,a))
    rs=np.convolve(np.r_[[P[0][0]]*2,[t[0] for t in P],[P[-1][0]]*2],np.ones(5)/5,'valid'); tb(lo,[(x+.012*math.sin(a*3),c0[0]+(rr+.007)*math.cos(a),c0[1]+(rr+.007)*math.sin(a)) for rr,(_,a) in zip(rs,P)],.0050,'pano',['#c8641f','#2d2d30'][int(x>mx)],7)
bc=Peca('banco_b',(xb+4.49,-.27,.0)); hb=HZ(xb+4.5,-.3)
for k in range(3): bx(bc,(xb+4.49,-.17-.118*k,hb+.445+r.gauss(0,.0015)),(.52,.108,.026),'madeira',lin(['#d8c6ab','#b9a78c','#cdb898'][k]),.004,Ry(r.gauss(0,.004)))
for x in(xb+4.29,xb+4.69): bx(bc,(x,-.29,hb+.405),(.045,.33,.055),'madeira','#a8957a',.003); [bx(bc,(x+s*.0,y,hb+.19),(.045,.075,.38),'madeira','#b5a286',.003,Rx(t)) for s,y,t in((1,-.17,-.04),(1,-.40,.05))]; bx(bc,(x,-.28,hb+.15),(.026,.26,.05),'madeira','#a8957a',.003)
[parafuso(bc,(x+dx_,-.17-.118*k,hb+.4585),(0,0,1),.0045) for k in range(3) for x in(xb+4.29,xb+4.69) for dx_ in(-.012,.012)]
px_b=xb+D['B']['porta'][0]+.40; cp=Peca('solto_capacho',(px_b,-.19,.10)); bx(cp,(px_b,-.19,.0985),(.60,.30,.016),'pano','#6f5a40',.004,Rz(.03)); rc=random.Random(4)
for _ in range(1500): x,y=px_b+rc.uniform(-.295,.295),-.19+rc.uniform(-.145,.145); bx(cp,(x,y,.108),(.004,.004,rc.uniform(.008,.016)),'pano',lin('#8a7048')*rc.uniform(.5,1.1),.0004,Rx(rc.uniform(-.5,.5))) if _<700 else None
ct=Peca('correio_b'); qx=xb+3.02; bx(ct,(qx,-.075,1.27),(.28,.13,.22),'madeira','#c9b08a',.003); 
for s in(-1,1): bx(ct,(qx+s*.082,-.080,1.432),(.205,.175,.014),'madeira','#8f3b2c',.002,Ry(s*.62))
gr(ct,lambda u,v:(qx+(-.14+.28*u)*(1-v),-.1395,1.38+.10*v),8,4,'madeira','#c9b08a'); bx(ct,(qx,-.1405,1.315),(.17,.004,.020),'casca','#0b0b0b',.0005); bx(ct,(qx,-.146,1.337),(.19,.014,.010),'madeira','#8f3b2c',.002); tor(ct,[(0,.024),(.003,.024),(.003,0)],(qx,-.1398,1.235),(0,-1,0),'casca','#0b0b0b',20); letra(ct,'CARTAS',(0,0),.030,lambda u,w:(qx+u,-.1408,1.185+w),'casca','#5a2a20','hammersmith-one-400-normal',gasto=.7,s=2,passo=.008)
ba=Peca('solto_balde',(xb+4.49,-.29,HZ(xb+4.49,-.29)+.14)); zb=HZ(xb+4.49,-.29); tor(ba,[(.004,0),(.004,.098),(.0,.105),(.02,.108),(.24,.138),(.245,.147),(.265,.149),(.267,.143),(.24,.133),(.03,.102),(.028,0)],(xb+4.49,-.29,zb),(0,0,1),'casca','#3a5f86',36); tb(ba,curva([(xb+4.49-.146,-.29,zb+.25),(xb+4.49-.10,-.41,zb+.19),(xb+4.49,-.445,zb+.165),(xb+4.49+.10,-.41,zb+.19),(xb+4.49+.146,-.29,zb+.25)],6),.0026,'zinco','#ffffff',6)
vr=Peca('solto_vassoura',(xb+.22,-.12,.75)); a_=np.array([xb+.30,-.20,HZ(xb+.3,-.2)+.15]); b_=np.array([xb+.26,-.035,1.42]); tb(vr,[a_,b_],.011,'madeira','#c8a878',10); d_=(a_-b_)/np.linalg.norm(a_-b_); bx(vr,a_,(.28,.045,.05),'casca','#9b2f2a',.010); rv=random.Random(2); [tb(vr,[a_+np.array([u,w,-.02]),a_+np.array([u*1.10+rv.gauss(0,.004),w*1.4+rv.gauss(0,.004)-.004,-.145])],.0011,'casca','#b9a04a',3) for u in np.linspace(-.13,.13,34) for w in(-.014,-.005,.005,.014)]
# ===== C: obra parada
ti_=Peca('pilha_blocos'); rb=random.Random(9); px0,py0=xc+4.02,-.42
for k in range(5):
    for i in range(5):
        for j in range(3):
            if(k==4 and(i>2 or j==0))or(k==3 and i==4 and j==0): continue
            x=px0+(-.42+.205*i if k%2==0 else -.42+.205*i+.012); y=py0+.10-.198*j; z=HZ(px0,py0)+.012+.0955*2*k*1.0+.095
            [bloco(ti_,(x+rb.gauss(0,.004),y+e+rb.gauss(0,.003),z),Rz((pi/2 if 1 else 0)+rb.gauss(0,.015)),np.minimum(lin('#ffffff')*rb.uniform(.78,1.05)*np.array([1,rb.uniform(.94,1.04),rb.uniform(.9,1.04)]),1),(j==2 or k==4 or i in(0,4)),l=.19) if 0 else bloco(ti_,(x+(e-.0)*1.0+rb.gauss(0,.002),y+rb.gauss(0,.003),z),Rz(pi/2+rb.gauss(0,.012)),np.minimum(lin('#ffffff')*rb.uniform(.78,1.05)*np.array([1,rb.uniform(.94,1.04),rb.uniform(.9,1.04)]),1),(j==2 or k>=3 or i in(0,4))) for e in(-.0485,.0485)]
for n_,(x,y,a,t) in enumerate(((xc+3.72,-1.42,.5,0),(xc+3.42,-1.60,1.9,1),(xc+2.35,-1.58,.1,0))): z=HZ(x,y); s=Peca(f'solto_bloco_{n_+1}',(x,y,z+(.045 if t else .095))); bloco(s,(x,y,z+(.047 if t else .097)),Rz(a)@(Rx(pi/2) if t else np.eye(3)))
# monte de areia com mato nascendo
ax_,ay_=xc+2.80,-.70; ar=Peca('areia'); 
def hz(x,y): d=math.hypot((x-ax_)/.74,(y-ay_)/.56); return .40*max(0,1-d)**.85*(1+.18*dn((x*5,y*5,1)))+.016*dn((x*16,y*16,2))*max(0,1-d*.8)-.012*(d>.98)+.006
gr(ar,lambda u,v:(lambda a,q:(ax_+.78*q*math.cos(a),min(-.012,ay_+.60*q*math.sin(a)),HZ(ax_+.78*q*math.cos(a),ay_+.6*q*math.sin(a))+hz(ax_+.78*q*math.cos(a),ay_+.60*q*math.sin(a))))(2*pi*u,v),150,46,'cimento','#f6d8a8',suja=.3)
[capim(pla,(ax_+a,ay_+b,HZ(ax_,ay_)+hz(ax_+a,ay_+b)),k,h,int(k*7)) for a,b,k,h in((.32,-.12,26,.20),(-.40,-.05,18,.14),(.10,-.33,15,.11),(-.12,.10,12,.17))]
# saco de cimento que empedrou
sc_=Peca('solto_cimento',(xc+4.30,-1.22,.10)); zq=HZ(xc+4.3,-1.2); gr(sc_,lambda u,v:(lambda a,b:(xc+4.30+.31*np.sign(math.cos(a))*abs(math.cos(a))**.45*math.sin(b)**.42,-1.22+.19*np.sign(math.sin(a))*abs(math.sin(a))**.45*math.sin(b)**.42,zq+.088-.082*np.sign(math.cos(b))*abs(math.cos(b))**.7+.010*dn((math.cos(a)*4,math.sin(a)*4,b*3))))(2*pi*u,.0005+(pi-.001)*v),70,26,'pano','#cdbf9f',suja=1); P=lambda u,w:(xc+4.30+u,-1.22+w,zq+.1775+.006*max(0,1-(u/.3)**2)); letra(sc_,'CIMENTO',(0,.05),.075,P,'casca','#3a5a7c','goldman-700-normal',gasto=.6,s=4,passo=.012,larg=.42); letra(sc_,'50 kg',(0,-.045),.055,P,'casca','#9b2f2a','goldman-700-normal',gasto=.6,s=6,passo=.012)
# carrinho de mão com água de chuva
cm=Peca('solto_carrinho',(xc+3.05,-2.42,.35)); W_=lambda u,v,w:tuple(np.array([xc+3.05,-2.42,HZ(xc+3.05,-2.4)])+Rz(.55)@np.array([u,v,w])); cr='#4a7a54'
prw=[(-.42,.20,.30,.36,.18),(.0,.23,.30,.40,.0),(.48,.13,.36,.44,.0)]
def cacamba(o):
    b0=[(-.30,-.20),(.34,-.13),(.34,.13),(-.30,.20)]; t0=[(-.44,-.30),(.52,-.23),(.52,.23),(-.44,.30)]; ins=.004*o
    def fn(u,v): k=u*4; i=int(k)%4; f=k-int(k); f_=f; a=np.array(b0[i])*(1-f_)+np.array(b0[(i+1)%4])*f_; b=np.array(t0[i])*(1-f_)+np.array(t0[(i+1)%4])*f_; q=(a*(1-v)+b*v)*(1-ins*2); return W_(q[0],q[1],.33+.24*v+(.004 if o else 0))
    gr(cm,fn,48,8,'ferro',cr,suja=1.5); gr(cm,lambda u,v:(lambda a:W_(a[0],a[1],.33+(.004 if o else 0)))((np.array(b0[0])*(1-u)+np.array(b0[1])*u)*(1-v)+(np.array(b0[3])*(1-u)+np.array(b0[2])*u)*v),12,8,'ferro',lin(cr)*.8)
cacamba(0);cacamba(1); wc=Peca('agua_do_carrinho'); tb(cm,[W_(*q,.57) for q in((-.44,-.30),(.52,-.23),(.52,.23),(-.44,.30))],.006,'ferro',cr,6,True); gr(wc,lambda u,v:W_(-.335+.70*u,(-.215+.43*v)*(1-.32*u),.385),6,6,'poca',uv=lambda u,v:(.95,.5),suja=0)
for s in(-1,1): tb(cm,curva([W_(.62,s*.05,.20),W_(.30,s*.17,.30),W_(-.40,s*.24,.34),W_(-.95,s*.28,.46)],6),.014,'ferro','#26282b',10); tb(cm,[W_(-.95,s*.28,.46),W_(-.82,s*.272,.435)],.019,'casca','#17181a',12); tb(cm,curva([W_(-.28,s*.225,.32),W_(-.36,s*.225,.10),W_(-.38,s*.225,.014)],4),.012,'ferro','#26282b',8)
tb(cm,[W_(-.38,-.225,.014),W_(-.38,.225,.014)],.012,'ferro','#26282b',8); cr_=np.array(W_(.62,0,.185)); ex=Rz(.55)@np.array([0,1.,0]); eu=Rz(.55)@np.array([1.,0,0]); gr(cm,lambda u,v:cr_+(eu*math.cos(2*pi*u)+np.array([0,0,1])*math.sin(2*pi*u))*(.145+.040*math.cos(2*pi*v))+ex*.040*math.sin(2*pi*v),50,12,'casca','#1b1b1d',suja=1.5); tor(cm,[(-.03,0),(-.03,.105),(.03,.105),(.03,0)],cr_,V(ex),'ferro','#8a8f90',26)
# lona azul do puxadinho, dobrada por cima da parede e amarrada com tijolo
ob2=[([(xc+4.70,-.20,2.82),(xc+4.81,-.20,2.82),(xc+4.81,3.6,2.82),(xc+4.70,3.6,2.82),(xc+4.70,-.20,4.65),(xc+4.81,-.20,4.65),(xc+4.81,3.6,4.65),(xc+4.70,3.6,4.65)],[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)])]
# escada de madeira encostada na laje
es=Peca('escada'); e0=np.array([xc+1.78,-1.14,HZ(xc+1.78,-1.1)]); e1=np.array([xc+1.73,-.668,3.36]); 
for s in(-.20,.20): t=(e1-e0); L=np.linalg.norm(t); bx(es,(e0+e1)/2+np.array([s,0,0]),(.034,.070,L),'madeira','#c2ab86',.003,np.array(V(t).to_track_quat('Z','Y').to_matrix())@Rz(0))
for k in range(1,11): c=e0+(e1-e0)*(k*.30/L); bx(es,c+np.array([0,-.030,0]),(.46,.022,.055),'madeira',lin('#b8a07a')*r.uniform(.85,1.05),.003,Rx(-.14)@Ry(r.gauss(0,.012))); [parafuso(es,c+np.array([s,-.043,0]),(0,-1,0),.004,'#5a4a40') for s in(-.2,.2)]
# cano de PVC e vergalhão que sobraram
sb=Peca('sobra_obra'); [tb(sb,[(xc+4.57+.05*k,-.080,HZ(xc+4.6,-.1)+.01),(xc+4.56+.055*k,-.060,1.55+.17*k)],q,m,c_,14) for k,(q,m,c_) in enumerate(((.050,'casca','#e2e0d8'),(.025,'casca','#8a5a3a'),(.0055,'ferro','#8a4a2c'),(.0055,'ferro','#8a4a2c')))]
bo=Peca('solto_bola',(xc-1.05,-1.72,HZ(xc-1.05,-1.72)+.108)); tor(bo,[(-.108*math.cos(a),.108*math.sin(a)) for a in np.linspace(0,pi,22)],(xc-1.05,-1.72,HZ(xc-1.05,-1.72)+.109),(.5,.3,.8),'casca','#b0532c',34)
# varal de C embaixo da laje, roupa pequena
va=Peca('varal'); y_=-.40; a_,b_=np.array([xc+1.95,y_,2.42]),np.array([xc+4.62,y_,2.44]); sag=lambda t:a_+(b_-a_)*t+np.array([0,0,-4*.055*t*(1-t)]); tb(va,[sag(t) for t in np.linspace(0,1,50)],.0022,'casca','#3d8a5a',6); [tb(va,[q,q+np.array([0,0,.28])],.004,'zinco','#ffffff',6) for q in(a_,b_)]
def roupa(t0,larg,contorno,cor,seed,listra=None):   # contorno(u,v)>0 é pano; u -.5..5 largura, v 0..1 altura
    L=larg[0]; H=larg[1]; k=np.linalg.norm(b_-a_); nx,nz=int(L/.014),int(H/.014); u0=t0*k; q=[]; 
    for i in range(nx+1):
        for j in range(nz+1): w=sag((u0+L*i/nx)/k); q.append((w[0],w[1]+.0015*math.sin(i*1.7+j),w[2]-.003-H*j/nz))
    f=[(i*(nz+1)+j,(i+1)*(nz+1)+j,(i+1)*(nz+1)+j+1,i*(nz+1)+j+1) for i in range(nx) for j in range(nz)]; dentro=lambda i,j:contorno((i+.5)/nx-.5,(j+.5)/nz)>0; f=[f[i*nz+j] for i in range(nx) for j in range(nz) if dentro(i,j)]; us=sorted({x for t in f for x in t}); mp={x:n for n,x in enumerate(us)}; v=[q[x] for x in us]; f=[tuple(mp[x] for x in t) for t in f]; col=[x for x in us if x%(nz+1)==0]; pin=[mp[col[0]],mp[col[0]]+0,mp[col[-1]]]+([mp[col[len(col)//2]]] if L>.45 else [])
    ar_={}   # barra da roupa: alisa o contorno em degrau
    for t in f:
        for a,b in zip(t,t[1:]+t[:1]): k_=(min(a,b),max(a,b)); ar_[k_]=ar_.get(k_,0)+1
    bv={}
    for (a,b),n_ in ar_.items():
        if n_==1: bv.setdefault(a,[]).append(b); bv.setdefault(b,[]).append(a)
    V_=np.array(v); topo_=V_[:,2]>V_[:,2].max()-.02
    for _ in range(7):
        W2_=V_.copy()
        for a,l_ in bv.items():
            if not topo_[a] and len(l_)==2: W2_[a]=.4*V_[a]+.3*(V_[l_[0]]+V_[l_[1]])
        V_=W2_
    v=[tuple(t) for t in V_]
    ch='/tmp/pf/roupa_'+hashlib.md5(repr((v[0],len(v),seed,L,H,sorted(pin))).encode()).hexdigest()[:8]+'.npy'
    if os.path.exists(ch): w=np.load(ch)
    else:
        v=[(a,b+.010*math.sin(a*40+seed)*(c<2.38),c) for a,b,c in v]; w=simula(v,f,sorted(set(pin)),[],45,.25,.35,5,.003,False); np.save(ch,w)
    c0=np.array([lin(listra) if listra and int((2.45-z)/.045)%2 else lin(cor) for x,y,z in v]); e=ESC['pano']; rest=np.array([q[x] for x in us]); va.add(w,f,'pano',c0,[[(rest[x][0]/e,rest[x][2]/e) for x in t] for t in f],True,.3)
    for x in sorted(set(pin)): bx(va,w[x]+np.array([0,0,.006]),(.010,.016,.062),'casca' if seed%2 else 'madeira',['#d9b063','#3f7ab0','#c9b08a'][seed%3],.002,Ry(r.gauss(0,.12)))
cam=lambda u,v:1 if(abs(u)<.27 and not(v<.12 and abs(u)<.11)) or(v<.36 and abs(u)<.5-.0*v and v>abs(u)*.35-.08) else -1; bod=lambda u,v:1 if(abs(u)<.42-.10*v and v<.72 and not(v<.12 and abs(u)<.16)) or(v>=.72 and abs(u)<.35*(1-(v-.72)/.40)) else -1; cal=lambda u,v:1 if abs(u)<.46 and not(v>.32 and abs(u)<.035+.05*(v-.32)) else -1
roupa(.03,(.34,.36),bod,'#f0ede4',1); roupa(.18,(.36,.34),bod,'#e9c24a',2); roupa(.335,(.30,.42),cal,'#7fb0c4',3); roupa(.475,(.78,.62),lambda u,v:1,'#d9e3da',4,'#7a9fb0'); roupa(.80,(.44,.40),cam,'#c9533f',5)
# ===== atrás do vidro: três salas
mi={c:Peca('miolo_'+c.lower()+('_provisorio' if c=='B' else '')) for c in 'ABC'}; ce=Peca('cortinas'); ceb=Peca('miolo_b_cortina_provisoria')
def cortina(c,lado,u0,u1,m,cor,z0=None,z1=2.28,onda=.030,no=None,y=.30):   # ondas presas num varão
    jx,jl,jp,ja=D[c]['janela']; X=X0[c]; xa,xb_=X+jx+u0*jl,X+jx+u1*jl; z0=z0 or PI+jp-.16; L=xb_-xa; n=max(24,int(L/.010)); lf=max(3,int(L/.085))
    def fn(u,v): t=v; ap=(1-.55*math.exp(-((v-.55)/.20)**2)) if no else 1; w=xa+(L*u if not no else (L*u*ap if lado<0 else L-(L*(1-u))*ap)); return (w,y+onda*math.sin(2*pi*lf*u+.7*math.sin(5*u))*(.35+.65*min(1,v*2.5))*(1+.3*dn((u*5,v*2,1))),z1-(z1-z0)*v)
    e=ESC[m]; gr(ceb if c=='B' else ce,fn,n,30,m,cor,(lambda u,v:(u*L*1.7/e,v*(z1-z0)/e)),suja=.2)
for c in 'ABC': jx,jl,jp,ja=D[c]['janela']; CE=ceb if c=='B' else ce; tb(CE,[(X0[c]+jx-.14,.30,2.30),(X0[c]+jx+jl+.14,.30,2.30)],.010,'zinco' if c!='A' else 'madeira','#ffffff',10); [tb(CE,[(X0[c]+q,.30,2.30),(X0[c]+q,PA,2.32)],.006,'zinco','#ffffff',6) for q in(jx-.10,jx+jl+.10)]
cortina('A',-1,-.04,.52,'renda','#ffffff',no=0); cortina('A',1,.52,1.04,'renda','#ffffff',no=0); cortina('A',-1,-.07,.24,'pano','#a9533f',no=1,y=.36); cortina('A',1,.76,1.07,'pano','#a9533f',no=1,y=.36)
cortina('B',-1,-.06,.36,'pano','#6f8288'); cortina('B',1,.86,1.06,'pano','#6f8288')
lz=PI+D['C']['janela'][2]; cortina('C',-1,-.05,.62,'pano','#d8c7a4',onda=.014); 
def quadro(p,x,z,w,h,y,cor,tela_): bx(p,(x,y-.012,z),(w,.022,h),'madeira',cor,.004); [bx(p,(x,y-.0245,z+dz_),(w*.80,.002,hh*h*.80),'pano',cc,.0003) for dz_,hh,cc in tela_]
yf=PA+FU
# A: cristaleira, mesa com toalha, quadro, relógio de parede
p=mi['A']; X=X0['A']; gx=X+3.25; bx(p,(gx,yf-.21,PI+.45),(1.25,.40,.80),'madeira','#7a5236',.008); bx(p,(gx,yf-.18,PI+1.40),(1.25,.32,1.05),'madeira','#6b452c',.006); bx(p,(gx,yf-.352,PI+1.42),(1.13,.02,.92),'casca','#2a1c13',.002)
for k in range(3):
    bx(p,(gx,yf-.37,PI+1.04+.30*k),(1.12,.06,.014),'madeira','#8a6040',.002); [tor(p,[(0,.018),(.004,.03),(.05,.034),(.052,.03),(.01,0)],(gx-.48+.12*i,yf-.375,PI+1.048+.30*k),(0,0,1),'casca',['#e8e4d8','#7ba3b8','#c98f7c'][(i+k)%3],14) for i in range(9)]
for s in(-1,1): bx(p,(gx+s*.30,yf-.415,PI+.45),(.56,.02,.66),'madeira','#8a5e3e',.010); tor(p,[(0,.012),(.02,.014),(.022,0)],(gx+s*.06,yf-.425,PI+.5),(0,-1,0),'cromo','#ffffff',12)
bx(p,(X+2.45,PA+1.75,PI+.74),(1.10,.75,.025),'madeira','#8a6040',.004); gr(p,lambda u,v:(X+2.45+(u-.5)*1.22,PA+1.75+(v-.5)*.87,PI+.757-(.16+.02*math.sin(u*40)+.02*math.sin(v*40))*(max(0,abs(u-.5)-.452)/.048>0 or max(0,abs(v-.5)-.432)/.068>0)),60,44,'pano','#e9e0c9',suja=0); [bx(p,(X+2.45+a*.48,PA+1.75+b*.31,PI+.36),(.05,.05,.72),'madeira','#7a5236',.004) for a in(-1,1) for b in(-1,1)]; vaso(p,(X+2.45,PA+1.75,PI+.76),.07,.12,'#e9d6c6'); geranio(p,(X+2.45,PA+1.75),PI+.86,44,'#e58aa0',18)
quadro(p,X+1.7,PI+1.65,.50,.38,yf,'#6b452c',((.09,.45,'#a9c4c8'),(-.05,.35,'#7f9a55'),(-.13,.15,'#c9b48a'))); quadro(p,X+1.15,PI+1.55,.26,.32,yf,'#c9a24a',((0,1.,'#d9cbb0'),))
la_=Peca('aceso_sala_a'); tb(p,[(X+2.45,PA+1.75,PI+PD),(X+2.45,PA+1.75,PI+2.02)],.004,'casca','#e3dfd3',6); tor(p,[(0,.03),(.02,.05),(.15,.18),(.155,.178),(.03,.045)],(X+2.45,PA+1.75,PI+2.02),(0,0,-1),'casca','#d8a94c',30); tor(la_,[(.06,.02),(.09,.032),(.125,.030),(.14,.012),(.142,0)],(X+2.45,PA+1.75,PI+2.02),(0,0,-1),'aceso_a','#ffffff',16,suja=0)
# B: provisório, para sair quando a sala do Interiores 2 chegar
p=mi['B']; X=X0['B']; 
def fofa(c,s,cor,q=.05): bx(p,c,s,'pano',cor,q)
sx_=X+1.75; fofa((sx_,yf-.45,PI+.22),(1.75,.80,.32),'#6d5a48'); fofa((sx_,yf-.14,PI+.58),(1.75,.24,.52),'#6d5a48',.08); [fofa((sx_+a*.80,yf-.45,PI+.42),(.20,.82,.36),'#66543f',.07) for a in(-1,1)]; [fofa((sx_+a*.36,yf-.52,PI+.44),(.70,.62,.15),'#76624f',.06) for a in(-1,1)]
gr(p,lambda u,v:(sx_-.10+.75*u+.02*math.sin(v*9),yf-.05-.80*max(0,v-.32)/.68-.02,PI+.855-.0*v+(-.32*max(0,min(1,(v-.10)/.22)) if v<.32 else -.32)+.012*math.sin(u*24)),30,30,'pano','#a9583c',suja=0); bx(p,(X+1.95,yf-.13,PI+1.55),(.95,.24,.028),'madeira','#b9a078',.003); [bx(p,(X+1.95+a,yf-.10,PI+1.47),(.03,.18,.14),'zinco','#ffffff',.002) for a in(-.38,.38)]
[bx(p,(X+1.60+.055*k,yf-.13,PI+1.564+h/2),(.042,.16,h),'casca',c_,.002) for k,(h,c_) in enumerate(((.22,'#8c3a2a'),(.25,'#33484d'),(.20,'#d9b063'),(.24,'#e8e4d8'),(.23,'#4a6a4a')))]; tor(p,[(-.12*math.cos(a),.13*math.sin(a)**.8) for a in np.linspace(.35,pi-.02,16)],(X+2.22,yf-.15,PI+1.68),(0,0,1),'casca','#1c1d20',26)
tv=Peca('aceso_tv_b_provisorio'); bx(p,(X+LX-PA/2-.05,PA+1.95,PI+1.15),(.06,1.12,.66),'casca','#141416',.006); bx(tv,(X+LX-PA/2-.082,PA+1.95,PI+1.15),(.003,1.07,.60),'tela','#ffffff',.0005,suja=0); bx(p,(X+LX-PA/2-.22,PA+1.95,PI+.40),(.40,1.3,.05),'madeira','#a08c70',.004); [bx(p,(X+LX-PA/2-.22,PA+1.95+a,PI+.19),(.38,.05,.38),'madeira','#a08c70',.004) for a in(-.6,.6)]
ls_=Peca('aceso_sala_b_provisorio'); tb(p,[(X+2.2,PA+1.7,PI+PD),(X+2.2,PA+1.7,PI+2.25)],.004,'casca','#1e1f21',6); tor(ls_,[(0,.014),(.03,.03),(.06,.032),(.085,.012),(.088,0)],(X+2.2,PA+1.7,PI+2.25),(0,0,-1),'aceso_b','#ffffff',18,suja=0)
# C: parede nova, caixa de mudança, berço montado
p=mi['C']; X=X0['C']; bx(p,(X+3.6,yf-.02,PI+1.6),(.02,.02,.02),'casca','#ffffff'); bz=PI
for s in(-1,1):
    for q in np.linspace(-.6,.6,15): bx(p,(X+3.30+q,yf-.42+s*.30,bz+.62),(.022,.022,.62),'madeira','#e9e6da',.003)
    for zz in(.32,.93): bx(p,(X+3.30,yf-.42+s*.30,bz+zz),(1.28,.035,.04),'madeira','#e9e6da',.004)
for s in(-1,1): bx(p,(X+3.30+s*.64,yf-.42,bz+.50),(.03,.64,.98),'madeira','#e9e6da',.01)
bx(p,(X+3.30,yf-.42,bz+.42),(1.24,.58,.12),'pano','#9fc0c9',.03); [bx(p,(X+1.55+a,yf-.30-b,bz+h),(.46,.36,.34),'pano','#b08c5c',.004,Rz(t)) for a,b,h,t in((0,0,.17,.05),(.03,.02,.515,-.12),(.52,.05,.17,.2))]; gr(p,lambda u,v:(X+2.05+2.4*u,yf-.003,PI+PD*v),2,2,'reboco','#c3d6cf')
lc=Peca('aceso_sala_c'); tb(p,[(X+2.6,PA+1.6,PI+PD),(X+2.6,PA+1.6,PI+2.33)],.004,'casca','#e3dfd3',6); tor(lc,[(0,.014),(.03,.034),(.07,.036),(.10,.012),(.102,0)],(X+2.6,PA+1.6,PI+2.33),(0,0,-1),'aceso_p','#ffffff',18,suja=0)
# ===== fundo: dois blocos de quatro andares, só para não acabar o mundo na foto
fu=Peca('fundo_blocos'); vf=Peca('vidro_fundo'); lf=Peca('aceso_fundo'); rf=random.Random(21)
def bloco4(x0,y0,n,cor,ac):   # n janelas de frente, vão de verdade
    w=3.0; H=2.8; J=(.75,1.5,1.0,1.1)
    for a in range(4):
        for i in range(n):
            x,z=x0+w*i,.5+H*a; q=lin(cor)*rf.uniform(.93,1.03)
            for c_,s_ in(((x+J[0]/2,z+H/2),(J[0],H)),((x+w-J[0]/2,z+H/2),(w-J[0]-J[1],H)),((x+w/2,z+J[2]/2),(J[1],J[2])),((x+w/2,z+(H+J[2]+J[3])/2),(J[1],H-J[2]-J[3]))): bx(fu,(c_[0],y0,c_[1]),(s_[0],.16,s_[1]),'reboco',q,.002,suja=0)
            cz=z+J[2]+J[3]/2; bx(vf,(x+w/2,y0+.03,cz),(J[1],.004,J[3]),'vidro','#ffffff',.0005,suja=0); [bx(fu,(x+w/2+o,y0+.03,cz),(.05,.06,J[3]),'casca','#d9d8d2',.003,suja=0) for o in(-J[1]/2+.02,0,J[1]/2-.02)]; [bx(fu,(x+w/2,y0+.03,cz+o),(J[1],.06,.05),'casca','#d9d8d2',.003,suja=0) for o in(-J[3]/2+.02,J[3]/2-.02)]
            luz_=(a,i) in ac; gr(fu,lambda u,v:(x+w/2-J[1]/2*1.1+J[1]*1.1*(.45+.1*rf.random()*0)*u*(1.0 if luz_ else 2.2),y0+.22+.02*math.sin(u*40),cz+J[3]*.58-J[3]*1.16*v),26,2,'pano',['#d9cbb0','#a9b8bc','#c98f7c','#e9e6da'][rf.randrange(4)],suja=0); bx(fu,(x+w/2,y0+2.8,z+H/2),(w,.05,H),'reboco','#d9d2c0',.002,suja=0); bx(fu,(x+w/2,y0+1.4,z+.02),(w,2.8,.10),'reboco','#cfc9ba',.002,suja=0)
            if luz_: bx(lf,(x+w/2+.2,y0+1.5,z+H-.12),(.16,.16,.05),'aceso_a' if (a+i)%3 else 'aceso_p','#ffffff',.01,suja=0)
            if rf.random()<.35: bx(fu,(x+w/2,y0-.20,z+J[2]-.22),(.75,.28,.42),'casca','#c9c8c2',.01,suja=0)
    L=w*n; bx(fu,(x0+L/2,y0+1.4,.5+4*H+.2),(L+.3,3.2,.5),'cimento','#b5aea1',.02,suja=0); [bx(fu,(x0+s,y0+1.4,.5+2*H),(.18,2.9,4*H),'reboco',cor,.004,suja=0) for s in(0,L)]; bx(fu,(x0+L/2,y0+1.4,.2),(L+.1,3.0,.6),'cimento','#a59e92',.01,suja=0); bx(fu,(x0+L*.3,y0+1.6,.5+4*H+1.2),(2.4,2.0,1.6),'reboco',cor,.01,suja=0)
bloco4(-19,15.,8,'#cdbb9b',{(1,1),(2,4),(3,2),(0,6),(2,7)}); bloco4(8,17.,7,'#b9b7a6',{(0,2),(2,1),(3,5),(1,4)}); gr(fu,lambda u,v:(-40+80*u,7.4+40*v,-.04),10,10,'cimento','#7f7a71',suja=0); gr(fu,lambda u,v:(-40+80*u,-7.5-30*v,-.045),20,10,'cimento','#7f7a71',suja=0); [gr(fu,lambda u,v:(a+(b-a)*u,-7.6+15.2*v,-.05),4,4,'cimento','#7f7a71',suja=0) for a,b in((-40,-2.55),(17.5,40))]
def gira(k0,cx_,cy_,a):   # gira o que entrou desde a marca
    for pc,n in k0:
        for i in range(n,len(pc.b)): v,*rst=pc.b[i]; pc.b[i]=((v-np.array([cx_,cy_,0]))@Rz(a).T+np.array([cx_,cy_,0]),*rst)
mk=lambda:[(fu,len(fu.b)),(vf,len(vf.b)),(lf,len(lf.b))]; k0=mk(); bloco4(-10.5,0,7,'#c2a78c',{(0,5),(1,2),(2,4),(3,1),(1,6)}); [pc.b.__setitem__(i,(pc.b[i][0]+np.array([0,0,0]),*pc.b[i][1:])) for pc,n in k0 for i in range(n,len(pc.b))]; gira(k0,0,0,pi/2); [pc.b.__setitem__(i,(pc.b[i][0]+np.array([-24.,-4.,0]),*pc.b[i][1:])) for pc,n in k0 for i in range(n,len(pc.b))]
k0=mk(); bloco4(-9,0,6,'#a9b3ad',{(1,1),(2,3),(0,4),(3,2)}); gira(k0,0,0,-pi/2); [pc.b.__setitem__(i,(pc.b[i][0]+np.array([34.,-3.,0]),*pc.b[i][1:])) for pc,n in k0 for i in range(n,len(pc.b))]
[gr(fu,lambda u,v:(a+(b-a)*u,8*v-.01,-.03+.004*dn((u*9,v*20,1))),30,60,'cimento','#7f7a71',suja=.5) for a,b in((-7.5,-.06),(14.38,20.5))]
[tb(fu,[(-19+7.9*k+.1,14.87,.2),(-19+7.9*k+.1,14.87,12)],.05,'casca','#c9c8c2',8,suja=0) for k in(1,2)]
letra(fu,'BLOCO 3',(0,0),.62,lambda u,w:(-24.12+.0,0,0) if 0 else (-23.985+.10,-3.4+u,9.35+w),'casca','#5a4636','goldman-700-normal'); letra(fu,'BLOCO 1',(0,0),.62,lambda u,w:(33.90,-1.6-u,9.35+w),'casca','#4a5650','goldman-700-normal')
# lâmpada velha no muro do fundo do pátio
fl=Peca('luminaria_muro'); tb(fl,curva([(-7.40,-3.1,2.02),(-7.38,-3.1,2.75),(-7.15,-3.1,3.05),(-6.75,-3.1,3.08)],6),.021,'zinco','#ffffff',12); tor(fl,[(-.01,.03),(.03,.05),(.09,.13),(.10,.135),(.095,.12)],(-6.70,-3.1,3.12),(0,0,-1),'ferro','#4a5a55',26); al_=Peca('aceso_muro'); tor(al_,[(.04,.02),(.09,.05),(.15,.055),(.19,.03),(.20,0)],(-6.70,-3.1,3.12),(0,0,-1),'aceso_a','#ffffff',18,suja=0)
# muro que fecha o pátio dos lados, com chapisco e capa
for x_,c_ in((-7.5,'#b9ad93'),(20.5,'#a9b0a4')):
    for s in(-.08,.08): gr(fu,lambda u,v:(x_+s,-22+30*u,2.0*v),120,16,'reboco',c_,suja=1.6)
    bx(fu,(x_,-7,2.03),(.24,30,.07),'cimento','#a59e92',.01)
