import sys,pickle; from coisas import *
bpy.ops.wm.read_factory_settings(use_empty=True); r=random.Random(3); ALT={}
fix={c:Peca('casa_'+c.lower()) for c in 'ABC'}; vid={c:Peca('vidro_casa_'+c.lower()) for c in 'ABC'}; tel=Peca('telhado'); fios=Peca('fios'); pat=Peca('patio'); pla=Peca('plantas'); 
for c in 'ABC': fachada(fix[c],c); casco(fix[c] if c!='B' else Peca('miolo_b_casca_provisoria'),c)
A,B,C=fix['A'],fix['B'],fix['C']; xb,xc=X0['B'],X0['C']
# ===== A: dona da casa há quarenta anos. Azulejo, planta, grade de flor, tudo no lugar
soleira(A,'A','#a5523c'); degrau(A,'A','#9a4a36',1.35,.40); batente(A,'A','#b07a52','madeira'); folha_porta('A','#e0a878','madeira',vid['A']); janela_ferro(A,vid['A'],'A','#f0ead9',(1,)); grade_flor(A,'A','#2f5a45')
def azul(x0,x1,z0,z1,pula=()):   # azulejo assentado um a um, 15 x 15, dois caídos
    i=0; n=int(round((x1-x0)/.15)); m=int(round((z1-z0)/.15)); w=(x1-x0)/n; h=(z1-z0)/m
    for i in range(n):
        for j in range(m):
            if (i,j) in pula: continue
            cx,cz=x0+w*(i+.5),z0+h*(j+.5); uv=((i%4)*.25,1-((m-1-j)%4+1)*.25); rot=Ry(r.gauss(0,.006))@Rx(r.gauss(0,.006)); k=.94+.12*r.random(); y=-.011-r.uniform(0,.0012); vs=np.array([(-w/2+.001,0,-h/2+.001),(w/2-.001,0,-h/2+.001),(w/2-.001,0,h/2-.001),(-w/2+.001,0,h/2-.001)])@rot.T; A.add(np.r_[vs+[cx,y,cz],vs+[cx,.012,cz]],[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],'azulejo',lin('#ffffff')*k,[[(uv[0],uv[1]),(uv[0]+.25,uv[1]),(uv[0]+.25,uv[1]+.25),(uv[0],uv[1]+.25)]]+[[(uv[0]+.002,uv[1]+.002)]*4]*4,False,.35)
azul(.0,.60,.0,1.20,((2,1),)); azul(1.45,4.80,.0,1.05,((9,0),(10,0),(17,3)))
for a,b in((.0,.60),(1.45,4.80)): bx(A,((a+b)/2,-.013,(1.215 if a<1 else 1.065)),(b-a,.030,.026),'cimento','#2f5674',.006)
letra(A,'12',(0,0),.085,lambda u,w:(1.72+u,-.0135,1.62+w),'casca','#234a66','cinzel-600-normal'); bx(A,(1.72,-.008,1.62),(.17,.010,.15),'casca','#ece6d6',.003)
# ===== B: ele. Pintou sozinho, conserta, não enfeita
soleira(B,'B','#b9b4aa'); degrau(B,'B','#b5b0a6',.96,.36); batente(B,'B','#2f3d42'); folha_porta('B','#3f525a','ferro',vid['B']); janela_ferro(B,vid['B'],'B','#d9dcd8',(0,2)); grade_reta(B,'B','#34434a')
letra(B,'14',(0,0),.13,lambda u,w:(xb+2.88+u,-.0012-.0,1.60+w),'casca','#26343a','goldman-700-normal',gasto=.75,s=3,passo=.012)
# ===== C: casal novo, obra parada. Alumínio com o plástico, laje, bloco aparente
soleira(C,'C','#a8a196'); bx(C,(xc+D['C']['porta'][0]+.40,-.17,.035),(1.0,.30,.07),'cimento','#a39c90',.012); bx(C,(xc+D['C']['porta'][0]+.42,-.30,.018),(.6,.10,.036),'madeira','#b9a78c',.004,Rz(.05)); batente(C,'C','#e8e9e8','casca'); folha_porta('C','#eceeec','lambri',vid['C'])
def janela_alu(p,pv,c,y=.06):
    jx,jl,jp,ja=D[c]['janela']; jp+=PI; x=X0[c]+jx; k='#e9ebea'
    for cx,cz,w,h in((x+jl/2,jp+.02,jl,.04),(x+jl/2,jp+ja-.02,jl,.04),(x+.02,jp+ja/2,.04,ja),(x+jl-.02,jp+ja/2,.04,ja)): bx(p,(cx,y,cz),(w,.09,h),'casca',k,.002)
    for i,(a,yy) in enumerate(((x+.03,y-.018),(x+jl*.52-.29,y+.018))):   # uma folha meio aberta
        w=jl/2+.01; 
        for u in(a+.022,a+w-.022): bx(p,(u,yy,jp+ja/2),(.044,.026,ja-.085),'casca',k,.002)
        for z in(jp+.066,jp+ja-.066): bx(p,(a+w/2,yy,z),(w-.02,.026,.048),'casca',k,.002)
        vidro(pv,(a+w/2,yy,jp+ja/2),(w-.080,.004,ja-.17)); bx(p,(a+(w-.022 if i==0 else .022),yy-.016,jp+ja/2),(.018,.010,.11),'casca','#c9cccb',.003)
    # etiqueta da loja que ninguém tirou e fita azul no trilho
    P=lambda u,w:(x+.34+u,y-.0215,jp+.50+w); gr(p,lambda u,v:(x+.27+.14*u,y-.0206-.0,jp+.45+.10*v),2,2,'pano','#e6e2d4',suja=.2); letra(p,'8 mm',(0,.02),.030,P,'casca','#b0242a'); letra(p,'TEMPERADO',(0,-.018),.018,P,'casca','#333333',larg=.12)
    for z in(jp+.0195,jp+ja-.0195): gr(p,lambda u,v:(x+.10+(jl-.35)*u,y-.0462-.0012*abs(dn((u*30,1,z*9))),z-.017+.034*v),50,2,'casca','#4f86bd',suja=.2)
janela_alu(C,vid['C'],'C'); [bx(C,(xc+D['C']['janela'][0]+a,.02,D['C']['janela'][2]+PI+b),(.10+.05*k,.05,.035),'casca','#d8b96a',.014) for k,(a,b) in enumerate(((-.0,.3),(1.60,.62),(.9,1.05)))]
gr(C,lambda u,v:(xc+.16+.34*u,-.0035-.0012*dn((u*9,v*9,2)),1.34+.24*v),14,10,'cimento','#8a8479'); letra(C,'16',(0,0),.15,lambda u,w:(xc+.33+u,-.0075,1.455+w),'casca','#f2efe6','caveat-brush-400-normal' if os.path.exists(LET+'caveat-brush-400-normal.ttf') else 'hammersmith-one-400-normal',gasto=.55,s=5,passo=.012)
# ===== telhado de A e B, laje de C
y0,z0=-.47,2.625; ti=22*pi/180; y1=3.72; z1=z0+(y1-y0)*math.tan(ti)
telha(tel,-.10,4.80,(y0,z0),(y1,z1),'#c9b2a2',1,((2,7),(3,15),(6,20))); telha(tel,4.80,9.52,(y0,z0),(y1,z1),'#f0d8c8',2,()); telha(tel,-.10,9.52,(2*y1-y0,z0),(y1,z1),'#c9b2a2',3); cumeeira(tel,-.10,9.52,y1,z1+.02,'#c9b2a2',4); ripas(tel,-.08,9.52,(y0+.02,z0-.005),(y1,z1-.005))
for a,b,c in((-.075,4.80,'A'),(4.80,9.60,'B')): bx(tel,((a+b)/2,PA/2+.0,BE+.035),(b-a,PA-.004,.075),'reboco',lin(COR[c])*1.1,.004); bx(tel,((a+b)/2,y0+.045,z0-.055),(b-a-.01,.022,.12),'madeira','#8c6a4c' if c=='A' else '#d9d9d2',.003)
gr(tel,lambda u,v:(-.0755,8.0*u,(0+ (z0+.02+ (min(8*u,2*y1-8*u)+.47)*math.tan(ti))*v)),60,30,'reboco','#b8a67c'); gr(tel,lambda u,v:(-.075+9.67*u,7.45,2.75*v),10,4,'reboco','#a9a294')
gutA=Peca('calhas'); calha(gutA,gutA,-.06,4.74,y0-.075,z0-.055,'zinco','#ffffff',.10,1,.012); calha(gutA,gutA,4.86,9.50,y0-.075,z0-.055,'casca','#e4e2da',9.42,2,.03)
[tb(gutA,[(x,y0-.075+.0625*math.cos(a),z0-.0615+.0625*math.sin(a)) for a in np.linspace(pi*.98,2*pi*1.01,16)],.0035,'casca','#20242a',6) for x in(7.10,7.13)]
la=Peca('laje'); 
def beira(u,v): x=xc-.02+4.84*u; q=[(0,2.70),(-.0,2.705),(-.0,2.815),(.03,2.82)][int(round(v*3))]; return (x,-.62+q[0]-.006*dn((x*7,q[1]*30,1))-.004*(abs(((x*3.3)%1)-.5)>.47),q[1]+.004*dn((x*3,1,1)))
gr(la,beira,160,3,'cimento','#aaa396'); gr(la,lambda u,v:(xc-.02+4.84*u,-.62+4.9*v,2.70),40,40,'cimento','#c2bcb0'); gr(la,lambda u,v:(xc-.02+4.84*u,-.59+4.9*v,2.82+.006*dn((u*20,v*20,3))),60,60,'cimento','#8f897d'); [gr(la,lambda u,v:(x_,-.62+4.9*u,2.70+.12*v),40,2,'cimento','#a39c8f') for x_ in(xc-.02,xc+4.82)]
for k in range(9): gr(la,lambda u,v:(xc+.02+4.76*u,-.61+.005*v+k*.0,2.7),1,1,'cimento','#999')if 0 else None
zl=2.835; esc=lambda u:.62 if u<.9 else 1.03 if u<1.5 else 1.24 if u<3.4 else 1.45 if u<4.1 else 1.85
parede_bloco(la,(xc+.24,-.33),(xc+4.58,-.33),zl,esc,5,lambda u,z:1.75<u<3.05 and z>zl+.80); parede_bloco(la,(xc+.045,3.6),(xc+.045,-.20),zl,lambda u:1.45 if u<1.4 else 1.04 if u<2.8 else .62,6); parede_bloco(la,(xc+4.755,-.20),(xc+4.755,3.6),zl,lambda u:1.85,7)
bx(la,(xc+.24+2.40,-.33,zl+.80-.012),(1.50,.10,.05),'cimento','#b5aea1',.004)
def pilar(x,y,z,h,s=.19,ferro=.62,seed=0):
    gr(la,lambda u,v:(lambda a,q:(x+q*np.sign(math.cos(a))*min(1,abs(math.cos(a))*1.42)*s/2,y+q*np.sign(math.sin(a))*min(1,abs(math.sin(a))*1.42)*s/2,z+h*v))(2*pi*u,1+.03*dn((u*9,v*9*h,seed))),40,34,'cimento','#a59e92'); bx(la,(x,y,z+h-.01),(s*.97,s*.97,.03),'cimento','#9b9488',.012)
    for a in(-1,1):
        for b in(-1,1): P=[(x+a*.062,y+b*.062,z+h-.02),(x+a*.062,y+b*.062,z+h+ferro*.6),(x+a*.062+r.gauss(0,.05),y+b*.062+r.gauss(0,.05),z+h+ferro*r.uniform(.85,1.15))]; Q=curva(P,9); tb(la,Q,[.0052*(1+.10*(i%2)) for i in range(len(Q))],'ferro','#8a4a2c',7)
    for k in(.12,.30): tb(la,[(x+a*.070,y+b*.070,z+h+k+.006*a) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],.0026,'ferro','#8a4a2c',5,True)
pilar(xc+.125,-.33,2.82,.95,seed=1); pilar(xc+4.69,-.33,2.82,1.95,seed=2,ferro=.75); pilar(xc+4.69,3.7,2.82,2.0,seed=3); pilar(xc+.125,3.7,2.82,1.5,seed=4)
# caixa d'água azul em cima de dois blocos
cx,cy=xc+3.35,1.55; [bloco(la,(cx+a,cy+b,2.92),Rz(r.uniform(-.1,.1)),'#d9d0c8',False) for a in(-.35,0,.35) for b in(-.3,.3)]; bx(la,(cx,cy,3.03),(1.15,1.0,.03),'madeira','#a08c70',.003); prf=[(0,0),(0,.44),(.03,.46)]+[(.06+.58*k/24,.47+.10*k/24+.008*(math.sin(k/24*pi*8)>.3)) for k in range(25)]+[(.66,.60),(.69,.60),(.70,.585)]; tor(la,prf,(cx,cy,3.045),(0,0,1),'casca','#2f6fae',56); tor(la,[(0,.61),(.035,.612),(.045,.59),(.10,.35),(.125,.13),(.15,.12),(.155,0)],(cx,cy,3.735),(0,0,1),'casca','#2a639c',56); tb(la,curva([(cx-.45,cy-.10,3.12),(cx-.62,cy-.12,3.12),(cx-.64,cy-.13,3.0),(cx-.64,cy-.14,2.84)],5),.0165,'casca','#8a5a3a',12)
# parabólica e antena
dx,dy,dz=xc+1.05,.55,2.82; tb(la,[(dx,dy,dz),(dx,dy,dz+.62)],.021,'zinco','#ffffff',12); bx(la,(dx,dy,dz+.01),(.22,.22,.012),'zinco','#ffffff',.002); az=np.array([-.45,-.62,.62]); az/=np.linalg.norm(az); u=np.cross(az,(0,0,1)); u/=np.linalg.norm(u); w=np.cross(u,az); O_=np.array([dx,dy-.05,dz+.70]); R0=.31
for e in(0,.004): gr(la,lambda a,b:O_+u*R0*b*math.cos(2*pi*a)+w*R0*1.08*b*math.sin(2*pi*a)+az*(.085*b*b-e),40,9,'casca','#c9cac6')
tb(la,curva([O_-w*.33+az*.08,O_-w*.25+az*.28,O_+az*.36-w*.03],5),.008,'zinco','#ffffff',8); tor(la,[(0,.022),(.07,.022),(.075,.03),(.10,.03),(.102,0)],O_+az*.36,-V(az),'casca','#d9d8d2',18); bx(la,O_+az*.375-w*.045,(.05,.05,.08),'casca','#d0cfc9',.006)
ax,ay=xb+2.35,2.55; az_=z0+(ay-y0)*math.tan(ti); tb(tel,[(ax,ay,az_-.1),(ax,ay,az_+2.15)],.0135,'zinco','#ffffff',12); Pz=az_+2.05; tb(tel,[(ax-.62,ay,Pz),(ax+.52,ay,Pz)],.0095,'zinco','#ffffff',8); [tb(tel,[(ax-.60+.105*k,ay-l/2,Pz+.012),(ax-.60+.105*k,ay+l/2,Pz+.012+(.03 if k==7 else 0))],.0042,'zinco','#ffffff',6) for k,l in enumerate((.74,.62,.56,.52,.48,.45,.42,.40,.38,.36,.34))]; bx(tel,(ax-.49,ay,Pz-.03),(.07,.05,.05),'casca','#24262a',.006); fio(tel,[(ax-.49,ay,Pz-.055),(ax-.2,ay-.02,Pz-.13),(ax-.016,ay-.016,Pz-.35),(ax-.016,ay-.016,az_+.30),(ax-.10,ay-.5,az_-.04),(ax-.3,y0-.02,z0+.09),(ax-.33,y0-.145,z0-.06),(ax-.35,y0-.05,z0-.13),(ax-.38,-.03,2.47),(ax-.40,-.014,2.42),(ax-.72,-.014,2.38)],.0034,'#d9d7cf',10)
# ===== relógio, pontalete e fio
relogio(A,vid['A'],1.72+2.62,1.50,'41873'); relogio(B,vid['B'],xb+4.42,1.46,'07316'); relogio(C,vid['C'],xc+1.96,1.50,'00452','#d9d9d6'); T=[pontalete(tel,4.34,.42,2.86,4.02),pontalete(tel,xb+4.42,.42,2.86,4.10),pontalete(la,xc+1.96,-.18,2.82,4.35)]
poste_=np.array([17.2,-3.4,5.6]); multiplex(fios,T[2],poste_,.22); multiplex(fios,T[1],T[2],.14); multiplex(fios,T[0],T[1],.16); multiplex(fios,(-7.5,.6,4.2),T[0],.30)
for k,(z,c_) in enumerate(((2.555,'#15161a'),(2.535,'#1b1c20'),(2.515,'#2a2b30'))): fio(fios,[(-.05,-.012,z-.02)]+[(x,-.012-.003*k,z-.022*abs(math.sin(x*1.9+k))+.004*r.gauss(0,1)) for x in np.arange(.4,14.4,.45)],.0032,c_,5)
C0=np.array([xc-.38,-.045,2.30]); 
for s_ in range(2): tb(fios,[C0+np.array([(.105+.010*math.sin(k*.7+s_)+.004*(k//24))*math.cos(2*pi*k/24+s_),-.006*(k//24)-.012*s_+.006*math.sin(k*1.1),(.125+.010*math.cos(k*.9))*math.sin(2*pi*k/24+s_)]) for k in range(24*5+1)],.0033,'casca','#17181c',5)
tb(fios,[C0+np.array([.012*math.cos(a),-.02+.030*math.sin(a),.125]) for a in np.linspace(0,6.28,14)[:-1]],.0025,'casca','#c9c9c4',5,True); fio(fios,[C0+np.array([.02,-.02,.13]),(xc-.36,-.03,2.46),(xc-.34,-.014,2.54)],.0033,'#17181c')
# ===== luzes: soquete de B, globo de A, pendente de obra em C, refletor do pátio
lx=xb+D['B']['porta'][0]+.40; bx(B,(lx,-.012,2.46),(.09,.022,.09),'casca','#e3dfd3',.004); tb(B,curva([(lx,-.02,2.46),(lx,-.075,2.465),(lx,-.10,2.445)],5),.009,'casca','#1e1f21',10); tor(B,[(0,.019),(.045,.022),(.047,.017)],(lx,-.10,2.448),(0,0,-1),'casca','#1a1a1c',20); lb=Peca('aceso_lampada_b'); tor(lb,[(0,.013),(.012,.015),(.030,.027),(.052,.031),(.072,.026),(.084,.012),(.087,0)],(lx,-.10,2.400),(0,0,-1),'aceso_b','#ffffff',22,suja=0)
# cobertura de fibra da Dona, sobre a porta e o banco
cob=Peca('cobertura_a'); fb=Peca('vidro_fibra_a'); xa0,xa1=.10,2.18; ca=lambda x,y:2.40+.16*y+.0+.017*math.sin(x*2*pi/.076)
gr(fb,lambda u,v:(xa0+(xa1-xa0)*u,-.02-1.30*v,ca(xa0+(xa1-xa0)*u,-.02-1.30*v)),270,8,'fibra','#ffffff',suja=0)
for x in(xa0+.10,1.12,xa1-.10): tb(cob,[(x,-.0,2.36),(x,-1.30,2.152)],.011,'ferro','#2f5a45',8); tb(cob,curva([(x,-.004,1.92),(x,-.30,2.02),(x,-.85,2.21)],6),.009,'ferro','#2f5a45',8); bx(cob,(x,-.006,2.14),(.035,.010,.50),'ferro','#2f5a45',.002)
for y in(-.35,-.80,-1.26): bx(cob,((xa0+xa1)/2,y,2.40+.16*y-.030),(xa1-xa0,.028,.018),'ferro','#2f5a45',.002)
ga=Peca('aceso_globo_a'); tor(cob,[(0,.06),(.018,.06),(.024,.05),(.024,0)],(1.98,-.0,2.02),(0,-1,0),'casca','#e6e0d0',24); tor(ga,[(.022,.045),(.05,.068),(.085,.075),(.12,.066),(.145,.038),(.152,0)],(1.98,-.0,2.02),(0,-1,0),'aceso_a','#ffffff',28,suja=0)
for k in range(46): x,y=r.uniform(xa0,xa1),-.05-1.2*r.random()**.5; folha(cob,(x,y,ca(x,y)+.012),(r.uniform(-1,1),r.uniform(-1,1),.05),r.uniform(.03,.07),r.uniform(.015,.03),.1,['#8a6a34','#6d4a28','#a08a3c'][k%3],r.uniform(-.6,.6),4,'oval')
fio(cob,[(1.98,-.02,2.05),(1.98,-.012,2.3),(1.95,-.010,2.52)],.003,'#d9d5c8')
# refletor do pátio, no canto da laje de C
px_,pz_=xc+4.45,2.60; rp=Peca('refletor_patio'); bx(rp,(px_,-.66,2.66),(.05,.09,.07),'zinco','#ffffff',.003); tb(rp,[(px_-.09,-.74,2.60),(px_-.09,-.69,2.66),(px_+.09,-.69,2.66),(px_+.09,-.74,2.60)],.006,'ferro','#1d1e20',6); q=Rx(.62); bx(rp,(px_,-.76,2.585),(.20,.05,.16),'casca','#1f2123',.008,q); [bx(rp,np.array([px_+.022*k-.088,-.76,2.585])+q@np.array([0,.032,0]),(.004,.018,.13),'casca','#1f2123',.001,q) for k in range(9)]; lp=Peca('aceso_refletor'); bx(lp,np.array([px_,-.76,2.585])+q@np.array([0,-.0262,0]),(.17,.003,.13),'aceso_p','#ffffff',.0005,q,suja=0); fio(rp,[(px_,-.73,2.60),(px_-.05,-.66,2.60),(px_-.08,-.60,2.69),(px_-.10,-.05,2.68)],.004,'#17181c')
exec(open(AQ+'/patio.py').read())
# assenta: encosta cada peça na malha do chão, 1 mm para dentro
PN={p.nome:p for p in TODAS}
def folga(p,f=lambda v:v[:,2]<1e9):
    v=np.concatenate([b[0] for b in p.b]); v=v[f(v)]; v=v[v[:,2]<v[:,2].min()+.06]; return min(q[2]-max(chao(q[0],q[1])[0],-9) for q in v[::max(1,len(v)//1500)])
def desce(p,dz): p.b=[(b[0]+(dz(b[0]) if callable(dz) else np.array([0,0,dz])),*b[1:]) for b in p.b]
for n in('solto_bola','solto_cimento','solto_balde','solto_bloco_1','solto_bloco_2','solto_bloco_3','banco_b','escada','moto'): g_=folga(PN[n]); desce(PN[n],-g_-.001); print('assenta',n,round(g_*1000,1),'mm')
c_=PN['solto_carrinho']; e_=np.array([math.cos(.55),math.sin(.55)]); o_=np.array([xc+3.05,-2.42]); U=lambda v:(v[:,:2]-o_)@e_; gw=folga(c_,lambda v:U(v)>.40); gl=folga(c_,lambda v:(U(v)<0)); print('assenta carrinho roda',round(gw*1000,1),'pes',round(gl*1000,1)); fz_=lambda v:np.c_[np.zeros((len(v),2)),-(gl+(gw-gl)*(U(v)+.38)/1.0)-.001]; desce(c_,fz_); desce(PN['agua_do_carrinho'],fz_)
print('sobrou: bola',round(folga(PN['solto_bola'])*1000,1),'roda',round(folga(c_,lambda v:U(v)>.40)*1000,1),'pes',round(folga(c_,lambda v:U(v)<0)*1000,1))
bpy.context.scene.frame_set(1); OB=[fecha(p) for p in TODAS if p.b]
en=bpy.data.objects.new('encaixe_sala_b',None); en.location=(xb+PA/2,PA,PI); bpy.context.scene.collection.objects.link(en); tri={}; dep=bpy.context.evaluated_depsgraph_get()
for o in OB: o.data.calc_loop_triangles(); tri[o.name]=len(o.data.loop_triangles)
print({k:v for k,v in sorted(tri.items(),key=lambda q:-q[1])}); print('TOTAL',sum(tri.values())); bpy.ops.wm.save_as_mainfile(filepath='/tmp/pf/cena.blend')
