# As três casinhas: parede, vão, telhado, laje, relógio, calha, fio. Uma função por coisa, um dono por casa.
from lib import *
PA,FU,PD,BE,PI=[D[k] for k in('parede','sala_fundo','pe_direito','beiral','piso_interno')]; LO=D['lotes']; TW=D['textura']; X0={'A':0.,'B':LO['A'],'C':LO['A']+LO['B']}; COR={'A':'#d9b063','B':'#8fa9a6','C':'#c98f7c'}
def fachada(p,c,topo=None):
    LX=LO[c]; tw=TW[c]; x0=X0[c]; al=np.load(f'/tmp/pf/alt_{c}.npy')*.4; jx,jl,jp,ja=D[c]['janela']; px,pl,ph=D[c]['porta']; ph+=PI; topo=topo or BE; q=.017
    def eixo(a,b,cortes): e=sorted({a,b,*cortes}); o=[]; [o.extend(np.linspace(u,w,max(2,int((w-u)/q)+1))[:-1]) for u,w in zip(e,e[1:])]; return np.array(o+[b])
    X=eixo(0,LX,[jx,jx+jl,px,px+pl]); Z=eixo(0,topo,[jp+PI,jp+ja+PI,ph]); jp+=PI
    A=lambda x,z:float(al[min(511,max(0,int((2.7-z)/2.7*512))),min(1023,max(0,int(x/tw*1024)))]); dent=lambda x,z:(jx+1e-6<x<jx+jl-1e-6 and jp+1e-6<z<jp+ja-1e-6) or(px+1e-6<x<px+pl-1e-6 and z<ph-1e-6)
    vs=[(x0+x,-A(x,z)*1.0-.0,z) for x in X for z in Z]; n=len(Z); f=[];uv=[]; T=lambda x,z:(x/tw,z/2.7)
    for i in range(len(X)-1):
        for j in range(n-1):
            if dent((X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2): continue
            f.append((i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1)); uv.append([T(X[i],Z[j]),T(X[i+1],Z[j]),T(X[i+1],Z[j+1]),T(X[i],Z[j+1])])
    p.add(vs,f,'fachada_'+c.lower(),'#ffffff',uv,True,0)
    # espessura da parede no vão, com a quina comida
    def borda(a,b,cz,cor):   # do ponto a ao ponto b no plano da fachada, para dentro
        a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); k=max(2,int(L/.03)); 
        def fn(u,v): w=a+(b-a)*u; y=[-.0,.006,.02,PA][int(round(v*3))]; e=(.0045+.004*dn((w[0]*20,w[1]*20,3)))*(1 if v<.2 else .3 if v<.5 else 0); q=w-cz; q=q/(np.linalg.norm(q)+1e-9); return (x0+w[0]+q[0]*e*0,y-(A(w[0],w[1]) if v<.2 else 0),w[1])
        gr(p,fn,k,3,'reboco',cor)
    cor=lin(COR[c])*1.25
    if c=='B': borda=lambda *a:None   # o vao dele ja vem com a espessura, o caixilho e o batente da casca do Interiores 2
    for a,b in(((jx,jp),(jx+jl,jp)),((jx+jl,jp),(jx+jl,jp+ja)),((jx+jl,jp+ja),(jx,jp+ja)),((jx,jp+ja),(jx,jp))): borda(a,b,np.array([jx+jl/2,jp+ja/2]),cor)
    for a,b in(((px+pl,0),(px+pl,ph)),((px+pl,ph),(px,ph)),((px,ph),(px,0))): borda(a,b,np.array([px+pl/2,1.]),cor)
    bx(p,(x0+LX/2,PA/2+.006,-.11),(LX,PA,.24),'cimento','#7d786e',.002,suja=1.5)   # baldrame
    # pingadeira da janela
    bx(p,(x0+jx+jl/2,-.022,jp-.018),(jl+.16,.095,.036),'cimento' if c!='A' else 'azulejo',['#fff7ea','#d9d6cf','#c9c4ba'][ord(c)-65],.006)
def casco(p,c):   # paredes que dividem, fundo provisório e forro da sala
    LX=LO[c]; x0=X0[c]; w=LX-PA; cor={'A':'#e9dcc0','B':'#dfe3dc','C':'#e8e4dc'}[c]; a,b=x0+PA/2,x0+LX-PA/2; y0,y1=PA,PA+FU
    for u,v,h in(((a,y0),(a,y1),1),((b,y1),(b,y0),1),((a,y1),(b,y1),1),((b,y0+.001),(a,y0+.001),0)):
        if h: gr(p,lambda s,t:(u[0]+(v[0]-u[0])*s,u[1]+(v[1]-u[1])*s,PI+PD*t),24,14,'reboco',cor,suja=.6)
    gr(p,lambda s,t:(a+(b-a)*s,y0+(y1-y0)*t,PI+PD),12,12,'reboco','#f1efe8',suja=0)
    # por dentro da fachada: moldura em volta dos vãos
    jx,jl,jp,ja=D[c]['janela']; px,pl,ph=D[c]['porta']; jp+=PI; ph+=PI; X=sorted({PA/2,LX-PA/2,jx,jx+jl,px,px+pl}); Z=sorted({PI,PI+PD,jp,jp+ja,ph})
    for i in range(len(X)-1):
        for j in range(len(Z)-1):
            mx,mz=(X[i]+X[i+1])/2,(Z[j]+Z[j+1])/2
            if(jx<mx<jx+jl and jp<mz<jp+ja) or(px<mx<px+pl and mz<ph): continue
            p.add([(x0+X[i],PA,Z[j]),(x0+X[i],PA,Z[j+1]),(x0+X[i+1],PA,Z[j+1]),(x0+X[i+1],PA,Z[j])],[(0,1,2,3)],'reboco',cor,suja=0)
    # cerâmica do piso, peça por peça
    s=.33; nx,ny=int((b-a)/s)+1,int(FU/s)+1; r=random.Random(ord(c)); 
    for i in range(nx):
        for j in range(ny):
            xa,xb=a+i*s,min(b,a+(i+1)*s); ya,yb=y0+j*s,min(y1,y0+(j+1)*s)
            if xb-xa>.02 and yb-ya>.02: bx(p,((xa+xb)/2,(ya+yb)/2,PI-.008),(xb-xa-.005,yb-ya-.005,.016),'casca',lin({'A':'#a5553d','B':'#c9b795','C':'#d9d6cf'}[c] if not(c=='B' and (i,j) in((3,1),(8,2))) else '#a9b0ad')*r.uniform(.88,1.05),.0015)
    bx(p,((a+b)/2,(y0+y1)/2,PI-.03),(b-a,FU,.03),'cimento','#8b867f')
def porta_vao(p,c): px,pl,ph=D[c]['porta']; x0=X0[c]; return x0+px,pl,ph,PI
def soleira(p,c,cor,m='cimento'): x,l,h,z=porta_vao(p,c); bx(p,(x+l/2,PA/2-.01,z-.012),(l+.0,PA+.05,.030),m,cor,.004)
def degrau(p,c,cor,l=1.25,fu=.36): x,w,h,z=porta_vao(p,c); bx(p,(x+w/2,-fu/2,(z-.012)/2),(l,fu,z-.012),'cimento',cor,.014)
def vidro(pv,c,sz,m='vidro',rot=None): bx(pv,c,sz,m,'#ffffff',.0008,rot,suja=0)
def janela_ferro(p,pv,c,cor,aberta=(),y=.055):   # vitrô de ferro: quatro folhas, bandeira que tomba
    jx,jl,jp,ja=D[c]['janela']; jp+=PI; x=X0[c]+jx; e=.032; ba=.26; m='ferro'
    for cx,cz,w,h in((x+jl/2,jp+e/2,jl,e),(x+jl/2,jp+ja-e/2,jl,e),(x+e/2,jp+ja/2,e,ja),(x+jl-e/2,jp+ja/2,e,ja),(x+jl/2,jp+ja-ba,jl,.026)): bx(p,(cx,y,cz),(w,.055 if w>h else .050,h),m,cor,.002)
    w=jl/4
    for i in range(4):
        yy=y+(.012 if i in(1,2) else -.010); 
        for u in(i*w,(i+1)*w): bx(p,(x+min(jl-e,max(e,u))+(.009 if u==i*w else -.009),yy,jp+(ja-ba)/2),(.018,.022,ja-ba-.03),m,cor,.0015)
        for z in(jp+.045,jp+ja-ba-.024): bx(p,(x+(i+.5)*w,yy,z),(w-.01,.0195,.020),m,cor,.0015)
        vidro(pv,(x+(i+.5)*w,yy,jp+(ja-ba)/2+.01),(w-.032,.0035,ja-ba-.085),'vidro_canelado' if(c=='A' and i in(0,3)) else 'vidro')
        zt=jp+ja-ba+.013; hh=ba-e-.013; a=.55 if i in aberta else .0; Rt=Rx(-a); piv=np.array([x+(i+.5)*w,y,zt+hh/2]); 
        for z in(-hh/2+.010,hh/2-.010): bx(p,piv+Rt@np.array([0,0,z]),(w-.02,.018,.018),m,cor,.0015,Rt)
        for u in(-w/2+.018,w/2-.018): bx(p,piv+Rt@np.array([u,0,0]),(.018,.0155,hh-.01),m,cor,.0015,Rt)
        vidro(pv,piv,(w-.05,.0035,hh-.036),rot=Rt)
    for s in(-1,1): bx(p,(x+jl/2+s*.035,y-.016,jp+.36),(.014,.022,.075),'cromo','#ffffff',.003)
    p2=jp
    # massa de vidraceiro ressecada
    for i in range(4): tb(p,[(x+(i+.5)*w+a_*(w/2-.02),y-(.0 if i in(1,2) else .012)-.004,jp+.06+b_*(ja-ba-.095)) for a_,b_ in((-1,0),(-1,1),(1,1),(1,0),(-1,0))],.0032,'casca','#b9b2a2',4)
def grade_reta(p,c,cor,y=-.035):   # ferro chato e redondo, soldado
    jx,jl,jp,ja=D[c]['janela']; jp+=PI; x=X0[c]+jx-.04; l=jl+.08; z0,z1=jp-.03,jp+ja+.05
    for z in(z0+.06,(z0+z1)/2+.02,z1-.06): bx(p,(x+l/2,y,z),(l,.006,.030),'ferro',cor,.001)
    n=13
    for i in range(n): u=x+.012+(l-.024)*i/(n-1); tb(p,[(u,y,z0),(u,y,z1)],.0062,'ferro',cor,10); [tor(p,[(-.004,.0088),(.004,.0092)],(u,y,z),(0,0,1),'ferro',lin(cor)*.8,8) for z in(z0+.06,(z0+z1)/2+.02,z1-.06)]
    for u in(x+.02,x+l-.02):
        for z in(z0+.06,z1-.06): tb(p,[(u,y,z),(u,.004,z)],.006,'ferro',cor,8); tor(p,[(-.001,.026),(.004,.022),(.005,0)],(u,.0,z),(0,-1,0),'cimento','#b9b2a8',14)
def grade_flor(p,c,cor,y=-.06):   # grade antiga: arco, voluta e lança, dos anos 70
    jx,jl,jp,ja=D[c]['janela']; jp+=PI; x=X0[c]+jx-.05; l=jl+.10; z0,z1=jp-.04,jp+ja+.06; B=lambda a,b:bx(p,((a[0]+b[0])/2,y,(a[1]+b[1])/2),(abs(b[0]-a[0])+.016,.005,abs(b[1]-a[1])+.016),'ferro',cor,.001)
    for a,b in(((x,z0),(x+l,z0)),((x,z1),(x+l,z1)),((x,z0),(x,z1)),((x+l,z0),(x+l,z1)),((x,z0+.16),(x+l,z0+.16)),((x,z1-.16),(x+l,z1-.16))): B(a,b)
    n=10; w=l/n; r=.0052
    for i in range(n+1): u=x+w*i; tb(p,[(u,y,z0+.16),(u,y,z1-.16)],r,'ferro',cor,8)
    zm=(z0+z1)/2; esp=lambda cx,cz,R0,s,g,k=20:[(cx+s*R0*(1-.72*t/k)*math.cos(g+t/k*pi*2.6),y,cz+R0*(1-.72*t/k)*math.sin(g+t/k*pi*2.6)) for t in range(k+1)]
    for i in range(n):
        u=x+w*(i+.5)
        for zz in(z0+.08,z1-.08): tb(p,[(u+.052*math.cos(2*pi*k/20),y,zz+.052*math.sin(2*pi*k/20)) for k in range(20)],r*.85,'ferro',cor,6,True); tor(p,[(-.006,.013),(0,.016),(.006,.013)],(u,y,zz),(0,1,0),'ferro',cor,10)
        for s in(-1,1): tb(p,esp(u+s*0,zm+s*.115,w*.46,s,pi*.5 if s>0 else -pi*.5),r*.8,'ferro',cor,6)
    for u in(x,x+l):
        for z in(z0+.1,z1-.1): tb(p,[(u,y,z),(u,.004,z)],.007,'ferro',cor,8)
def folha_porta(c,cor,tipo,pv):   # folha com pivô na dobradiça
    x,l,h,z=porta_vao(None,c); esq=True; piv=(x+(.03 if esq else l-.03),.075,z); p=Peca(f'mexe_porta_{c.lower()}',piv); pv=Peca(f'mexe_vidro_porta_{c.lower()}',piv); w=l-.066; hh=h-.045; cx=x+l/2; y=.075; m='ferro' if tipo!='madeira' else 'madeira'
    for s in(-1,1): bx(p,(cx+s*(w/2-.03),y,z+.012+hh/2),(.06,.034,hh),m,cor,.003)
    if tipo=='ferro':   # B: chapa com almofada, postigo de vidro com barra, veneziana embaixo
        for zz,a in((.05,.10),(.62,.06),(1.30,.06),(hh-.05,.10)): bx(p,(cx,y,z+.012+zz),(w-.10,.034,a),m,cor,.003)
        zz=.10; 
        while zz<.585: bx(p,(cx,y,z+.012+zz+.015),(w-.115,.004,.040),m,cor,.001,Rx(-.75)); zz+=.030
        bx(p,(cx,y+.004,z+.012+.96),(w-.11,.004,.64),m,cor,.001); bx(p,(cx,y-.004,z+.012+.96),(w-.24,.010,.50),m,cor,.006); vidro(pv,(cx,y+.006,z+.012+1.665),(w-.115,.004,.69),'vidro_canelado'); [tb(p,[(cx+k*.11,y-.010,z+.012+1.32),(cx+k*.11,y-.010,z+.012+2.01)],.006,m,cor,8) for k in(-2,-1,0,1,2)]
    if tipo=='madeira':   # A: madeira pintada, seis almofadas
        for zz,a in((.08,.16),(.80,.10),(1.42,.09),(hh-.06,.12)): bx(p,(cx,y,z+.012+zz),(w-.10,.034,a),m,cor,.004)
        bx(p,(cx,y,z+.012+hh/2),(.075,.034,hh-.1),m,cor,.004)
        for s in(-1,1):
            for a,b in((.16,.75),(.85,1.375),(1.465,hh-.12)): bx(p,(cx+s*w*.235,y,z+.012+(a+b)/2),(w*.36,.014,b-a),m,cor,.002); bx(p,(cx+s*w*.235,y-.004,z+.012+(a+b)/2),(w*.36-.07,.020,b-a-.07),m,cor,.010)
    if tipo=='lambri':   # C: alumínio branco em régua, ainda com o plástico azul da loja
        bx(p,(cx,y,z+.012+.05),(w-.1,.030,.10),'casca',cor,.002); bx(p,(cx,y,z+.012+hh-.05),(w-.1,.030,.10),'casca',cor,.002); n=8; ww=(w-.12)/n
        for i in range(n): bx(p,(cx-(w-.12)/2+ww*(i+.5),y,z+.012+hh/2),(ww-.003,.018,hh-.2),'casca',cor,.003)
        q=[(cx-.18,z+.45),(cx+.24,z+1.62)]; gr(p,lambda u,v:(q[0][0]+(q[1][0]-q[0][0])*u,y-.0105-.0016*abs(dn((u*9,v*13,1)))-(.05*max(0,v-.86)/.14*max(0,.6-u) if v>.86 else 0),q[0][1]+(q[1][1]-q[0][1])*v-(.05*max(0,v-.86)/.14*max(0,.6-u))),22,46,'casca','#4f86bd',suja=.2)
    s=1 if esq else -1; mx=x+(l-.075 if esq else .075)      # maçaneta e fechadura do outro lado da dobradiça
    bx(p,(mx,y-.019,z+1.02),(.040,.006,.20),'cromo','#ffffff',.003); tb(p,curva([(mx,y-.02,z+1.05),(mx,y-.058,z+1.05),(mx-s*.02,y-.066,z+1.05),(mx-s*.11,y-.064,z+1.048)],5),.0085,'cromo','#ffffff',10); tor(p,[(0,.009),(.003,.009),(.003,0)],(mx,y-.0215,z+.965),(0,-1,0),'cromo','#ffffff',14); bx(p,(mx,y-.0245,z+.963),(.002,.002,.010),'casca','#050505',.0002)
    if c!='C': tor(p,[(0,.014),(.004,.014),(.006,.010),(.006,0)],(mx,y-.017,z+1.36),(0,-1,0),'cromo','#ffffff',16)
    for zz in(.22,1.05,1.85): tb(p,[(piv[0],y-.022,z+zz-.045),(piv[0],y-.022,z+zz+.045)],.007,'ferro',lin(cor)*.7,10)
    return p
def batente(p,c,cor,m='ferro'):
    x,l,h,z=porta_vao(None,c); [bx(p,(x+l/2+s*(l/2-.015),.075,z+h/2),(.030,.085,h),m,cor,.003) for s in(-1,1)]; bx(p,(x+l/2,.075,z+h-.015),(l,.085,.030),m,cor,.003)
def telha(p,x0,x1,ini,fim,tint,seed,troca=()):   # capa e canal numa peça só, torta de leve; ini=(y,z) do beiral, fim da cumeeira
    r=random.Random(seed); e=.335; w=.205; d=np.array(fim)-np.array(ini); L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]]); nl=int(L/e)+1; nc=int(round((x1-x0)/w)); w=(x1-x0)/nc; U=[0,.03,.06,.10,.15,.20,.26,.33,.40,.46,.50,.56,.70,.86,.95,1.02]
    def perf(u): return .012+.050*math.sin(pi*min(1,u/.50))**.8 if u<=.5 else .012-.010*math.sin(pi*min(1,(u-.5)/.5))**.6+(.010*max(0,u-.93)/.09)
    for i in range(nl):
        for j in range(nc):
            a=r.gauss(0,.007); dx=r.gauss(0,.0025); dy=r.gauss(0,.006); up=abs(r.gauss(0,.0022)); c=lin(tint)*r.uniform(.72,1.12)*np.array([1,r.uniform(.94,1.04),r.uniform(.90,1.05)]); 
            if (i,j) in troca: c=lin('#b98a70')
            c=np.minimum(c*(1-.25*max(0,noise.noise(V((j*.31,i*.42,seed))))),1); vs=[];k=len(U); T=(-.0,.10,.40) 
            for q,(t,ex) in enumerate(((-.0,-.013),(0,0),(.14,0),(.405,0))):
                for u in U: g=(u-.5)*w; s=i*e+t+dy+g*a; o=perf(u)+ex+.026*(1-t/.40)+up; y,z=np.array(ini)+d*s+n*o; vs.append((x0+(j+u)*w+dx-a*t,y,z))
            f=[(q*k+m,q*k+m+1,(q+1)*k+m+1,(q+1)*k+m) for q in range(3) for m in range(k-1)]; p.add(vs,f,'barro',c,suja=0)
def ripas(p,x0,x1,ini,fim,cor='#b7a58c'):
    d=np.array(fim)-np.array(ini); L=np.linalg.norm(d); d/=L; n=np.array([-d[1],d[0]]); a=math.atan2(d[1],d[0]); Rt=Rx(a)
    for k in range(int((x1-x0)/.52)+1): x=x0+.05+.52*k; c=np.array(ini)+d*(L/2+.02)-n*.060; bx(p,(min(x,x1-.04),c[0],c[1]),(.050,L,.065),'madeira',cor,.003,Rt)
    for k in range(int(L/.335)+1): c=np.array(ini)+d*(k*.335+.05)-n*.018; bx(p,((x0+x1)/2,c[0],c[1]),(x1-x0,.045,.018),'madeira',lin(cor)*.9,.002,Rt)
def cumeeira(p,x0,x1,y,z,tint,seed):
    r=random.Random(seed); n=int((x1-x0)/.34); w=(x1-x0)/n
    for i in range(n): dz=r.gauss(0,.004); c=lin(tint)*r.uniform(.75,1.1); gr(p,lambda u,v:(x0+(i+u*1.12)*w,y+.105*math.cos(pi*v)*(1+.12*u),z+dz+.075*math.sin(pi*v)*(1+.10*u)),3,10,'barro',c); gr(p,lambda u,v:(x0+(i+u)*w,y+(.10+.045*v)*math.cos(pi*1.0) ,z-.005-.05*v),4,2,'cimento','#b7b0a4')
def calha(p,pd,x0,x1,y,z,m,cor,descida,seed=1,torta=0.):
    r=.058; ca=lambda x:z-.010*(x-x0)*(1 if descida>x0+1 else -1)*.6-torta*math.exp(-((x-(x0+x1)/2)/.6)**2)
    for q,e in((r,1),(r-.003,-1)): gr(p,lambda u,v:(x0+(x1-x0)*u,y-q*math.cos(pi*v),ca(x0+(x1-x0)*u)-q*math.sin(pi*v)),60,10,m,cor)
    for s in(0,1): tb(p,[(x0+(x1-x0)*k/40,y+(-1 if s else 1)*r,ca(x0+(x1-x0)*k/40)) for k in range(41)],.0045,m,cor,6)
    for k in range(int((x1-x0)/.8)+1): x=x0+.12+.8*k; x<x1 and tb(p,[(x,y+r+.02,ca(x)+.03),(x,y+r,ca(x)-.01),(x,y+.03,ca(x)-r-.004),(x,y-.03,ca(x)-r-.004),(x,y-r-.004,ca(x)-.005)],.004,'ferro','#8a8f90',5)
    P=curva([(descida,y,z-r),(descida,y,z-.13),(descida,-.09,z-.36),(descida,-.055,z-.50)],5)+[(descida,-.055,h) for h in np.linspace(z-.7,.16,9)]+[(descida,-.075,.10),(descida,-.13,.06)]; tb(pd,P,.037,m,cor,18); [tor(pd,[(-.03,.0405),(.03,.0405)],(descida,-.055,h),(0,0,1),m,lin(cor)*.95,18) for h in(1.25,)]
    for h in(.55,1.75): tb(pd,[(descida-.05,.0,h),(descida-.042,-.055,h),(descida-.0,-.097,h),(descida+.042,-.055,h),(descida+.05,0,h)],.0035,'zinco','#ffffff',5)
def parafuso(p,c,d=(0,-1,0),r=.006,cor='#9a9a98'): tor(p,[(0,r),(r*.5,r*.9),(r*.8,r*.4),(r*.8,0)],c,d,'zinco',cor,8)
def relogio(p,pv,x,z,num,cor='#c9c7bd'):   # caixa do relógio de luz, com o medidor de verdade atrás do visor
    w,h,d=.26,.37,.155; y=-d/2-.004
    for c,s in(((x,-.006,z),(w,.010,h)),((x-w/2+.004,y,z),(.008,d,h)),((x+w/2-.004,y,z),(.008,d,h)),((x,y,z+h/2-.004),(w,d,.008)),((x,y,z-h/2+.004),(w,d,.008))): bx(p,c,s,'casca',cor,.002)
    yf=-d-.004
    for c,s in(((x,yf,z+h/2-.045),(w,.010,.09)),((x,yf,z-h/2+.06),(w,.010,.12)),((x-w/2+.018,yf,z+.02),(.036,.010,h-.2)),((x+w/2-.018,yf,z+.02),(.036,.010,h-.2))): bx(p,c,s,'casca',cor,.003)
    vidro(pv,(x,yf+.002,z+.015),(w-.07,.003,h-.205)); tor(p,[(0,.078),(.05,.078),(.055,.072),(.056,0)],(x,-.016,z+.02),(0,-1,0),'casca','#1a1b1c',28); tor(p,[(0,.066),(.004,.066),(.004,0)],(x,-.072,z+.02),(0,-1,0),'casca','#e9e6da',28)
    P=lambda u,w_:(x+u,-.0775,z+.02+w_); bx(p,(x,-.0765,z+.038),(.074,.002,.019),'casca','#15110f',.0005); letra(p,num,(0,.018),.018,P,'casca','#f3f0e6','encode-sans-expanded-700-normal',larg=.066); letra(p,'kWh',(0,-.008),.012,P,'casca','#222222'); letra(p,'medidor',(0,-.030),.010,P,'casca','#444444'); bx(p,(x,-.0765,z-.022),(.05,.0015,.004),'casca','#9b1c16',.0004)
    parafuso(p,(x+w/2-.018,yf-.005,z-.09)); tb(p,[(x+w/2-.018,yf-.007,z-.10),(x+w/2-.02,yf-.012,z-.115),(x+w/2-.014,yf-.010,z-.13)],.0008,'cromo','#ffffff',4); tor(p,[(0,.007),(.004,.007),(.004,0)],(x+w/2-.014,yf-.006,z-.135),(0,-1,0),'casca','#b0242a',10)
    # eletroduto que sobe e o disjuntor embaixo
    tb(p,[(x,-.040,z+h/2-.01),(x,-.040,BE-.02 if z else 0)],.0165,'casca','#9da1a0',14); [tb(p,[(x-.03,-.002,q),(x-.02,-.050,q),(x,-.060,q),(x+.02,-.050,q),(x+.03,-.002,q)],.003,'zinco','#ffffff',5) for q in(z+.32,z+.78)]
def pontalete(p,x,y,z0,z1):   # cano de aço no telhado que recebe o fio
    tb(p,[(x,y,z0),(x,y,z1)],.030,'zinco','#ffffff',18); tor(p,[(0,.031),(.02,.032),(.045,.020),(.050,0)],(x,y,z1),(0,0,1),'casca','#2b2c2d',18); tb(p,curva([(x,y-.03,z1-.06),(x,y-.075,z1-.05),(x,y-.09,z1-.10),(x,y-.075,z1-.14)],4),.014,'casca','#202122',10)
    for q in(.18,.36): tb(p,[(x+.034*math.cos(a),y+.034*math.sin(a),z1-q) for a in np.linspace(0,2*pi,18)[:-1]],.004,'zinco','#ffffff',5,True); bx(p,(x,y-.052,z1-q),(.030,.035,.050),'zinco','#ffffff',.002); tor(p,[(-.032,.012),(-.030,.030),(-.012,.030),(-.006,.018),(.006,.018),(.012,.030),(.030,.030),(.032,.012)],(x,y-.085,z1-q),(0,0,1),'casca','#6d2a1c',20)
    return np.array([x,y-.085,z1-.18])
def multiplex(p,a,b,flecha,n=60,cor=('#17181a','#1d1e20','#8d9092')):   # três fios torcidos, com barriga
    a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); d=(b-a)/L; s=np.cross(d,(0,0,1)); s/=np.linalg.norm(s); t_=np.cross(s,d); k=int(L/.05)
    for q,c in enumerate(cor): tb(p,[a+(b-a)*i/k+np.array([0,0,-4*flecha*(i/k)*(1-i/k)])+(s*math.cos(i*.42+q*2.094)+t_*math.sin(i*.42+q*2.094))*.0058 for i in range(k+1)],.0050,'casca',c,5,suja=.4)
def fio(p,P,r=.003,cor='#15161a',k=8,n=6): tb(p,curva(P,k),r,'casca',cor,n,suja=.5)
