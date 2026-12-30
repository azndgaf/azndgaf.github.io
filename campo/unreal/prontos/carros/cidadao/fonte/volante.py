"""Volante de três raios (365 mm), couro costurado e gasto, comandos nos raios, coluna e hastes."""
from painel import *
Q0=Quadro((X0,-.535,.920),(0,.9135,.4067)); RM=.1660
def faz(o=None):
    o=o or Obra(); o.no='volante'; o.piv['volante']=dict(pivo=Q0.o,eixo=Q0.w,de=-450,ate=450,unidade='graus'); Q=Q0
    # ----- aro: a seção engorda onde o polegar apoia (10 e 2) e afina embaixo
    n=132; a=np.arange(n)/n*TAU; g=np.degrees(a); peg=sum(np.exp(-(((g-k+180)%360-180)/9.)**2) for k in (33,147)); emb=np.exp(-(((g-270+180)%360-180)/30.)**2); m=20; t=np.arange(m)/m*TAU; P=[]
    for ct,st in zip(np.cos(t),np.sin(t)):
        r=.0150*(1+.13*peg-.05*emb); d=.0172*(1+.07*peg-.04*emb); dent=np.maximum(-ct,0)**2*.0024*np.exp(-(((g-90+180)%360-180)/140.)**8); e=2.25; k=(abs(ct)**e+abs(st)**e)**(-1/e); R=RM+ct*r*k+dent*0; P.append(Q(R*np.cos(a),R*np.sin(a),st*d*k))
    P=np.array(P); c=Q(RM*np.cos(a),RM*np.sin(a)); uv=np.stack(np.broadcast_arrays(a/TAU*1.04,(t/TAU*.10)[:,None]),-1); P=np.vstack([P,P[:1]]); o.pele(P,'couro',fecha=True,fora=P-c)
    # emendas do couro: quatro vincos em volta do aro
    for k in (0,180,232,308):
        k=math.radians(k); q=Q.em(RM*math.cos(k),RM*math.sin(k),0,gira=k); s=np.linspace(0,TAU,29)[:-1]; e=2.25; f=(abs(np.cos(s))**e+abs(np.sin(s))**e)**(-1/e); L=[q(np.cos(s)*(.0150+h)*f,np.full(28,z),np.sin(s)*(.0172+h)*f) for z,h in ((-.0011,-.0002),(-.0006,.00035),(0,-.0006),(.0006,.00035),(.0011,-.0002))]; L=np.array(L); o.pele(L,'couro',fecha=True,fora=L-q(0,0))
    # costura por dentro: ponto em V, linha prata
    g_=np.random.default_rng(3); N=176; o_=[]
    for i in range(N):
        k=TAU*(i+.5)/N; gk=math.degrees(k)
        if min(abs((gk-z+180)%360-180) for z in (0,180))<9.5 or abs(gk-270)<10: continue
        for s in (-1,1): r=RM-.0150-.00015; dz=.0019*s; A=Q((r+.0004)*math.cos(k-.004*0),(r+.0004)*math.sin(k),dz*1.35); B=Q((r+.0000)*math.cos(k+.0105),(r+.0000)*math.sin(k+.0105),dz*.10); mm=(A+B)/2+norm(Q(0,0,0)-(A+B)/2)*.0005; o.varre([A,mm,B],oval(.00042,.00042,5)*g_.uniform(.9,1.1),'linha',cima=Q.w,tampas=False)
    # ----- raios
    def raio(ang,h0,h1,mat,r0=.050,r1=RM-.008,e0=.0085,e1=.0075,c0=.004,c1=.001):
        q=Q.em(0,0,0,gira=ang); x=np.linspace(r0,r1,14); u=(x-r0)/(r1-r0); h=h0+(h1-h0)*u-.006*np.sin(PI*u); s=oval(1,1,26,3.4); L=np.array([q(np.full(26,a_),s[:,0]*b_/2,s[:,1]*(e0+(e1-e0)*u_)+c0+(c1-c0)*u_) for a_,b_,u_ in zip(x,h,u)]); o.pele(L,mat,fecha=True,fora=L-L.mean(1,keepdims=True)); return q
    qd=raio(0,.062,.044,'baixo'); qe=raio(PI,.062,.044,'baixo'); qb=raio(1.5*PI,.060,.036,'baixo')
    o.placa(qb.em(.1115,0,.0112,lado=-.03),quina(Polygon([(-.036,-.0205),(.036,-.0125),(.036,.0125),(-.036,.0205)]),.005),'cromo_fosco',alto=.0012,lado=.006,dobra=.0014,borda=.004,passo=.012)
    # comandos: base brilhante e quatro teclas de cada lado
    for q,s,ks in ((qe,-1,('vol_mais','vol_menos','volta','avanca','modo','voz')),(qd,1,('res','set','atende','recusa','cruzeiro','mais'))):
        b=Q.em(s*.1015,.0,.0098,lado=s*.05); o.placa(b,quina(Polygon([(-.030*s,-.0225),(.030*s,-.0165),(.030*s,.0165),(-.030*s,.0225)]),.006),'piano',alto=.0018,lado=.006,dobra=.0016,borda=.004,passo=.015)
        for i,k in enumerate(ks): cx_,cy=((-.0165*s,0),(-.0165*s,0),(.0045,0),(.0045,0),(.0195*s,.0072),(.0195*s,-.0072))[i][0],(.0092,-.0092,.0092,-.0092,.0072,-.0072)[i]; w,h=((.0165,.0160),(.0165,.0160),(.0165,.0160),(.0165,.0160),(.0112,.0125),(.0112,.0125))[i]; cx_=(-.0165*s if i<2 else .0025*s if i<4 else .0195*s); botao(o,b.em(0,0,.0018),ret(w,h,.0028,cx_,cy),k,.0088 if i<4 else .0070,alto=.0018,conc=.0003,vao=.0005)
    # ----- tampa do airbag: escudo abaulado, com a fresta de rasgar
    cap=quina(Polygon([(-.066,.044),(-.040,.056),(.040,.056),(.066,.044),(.063,-.020),(.034,-.062),(-.034,-.062),(-.063,-.020)]),.027,9); H=lambda a,b:.0245-.0235*((np.abs(a)/.105)**2.4+(np.abs(b+.003)/.092)**2.4); o.placa(Q,cap,'volante_tampa',alto=.0100,lado=.020,dobra=.0030,borda=.004,passo=.0075,h=H,nd=5)
    for ln in ([(-.058,-.006),(-.030,-.012),(0,-.0135),(.030,-.012),(.058,-.006)],[(0,-.0135),(0,-.056)]):
        p=passo(suave(ln,8),.003); z=.0100+H(p[:,0],p[:,1]); o.varre(Q(p[:,0],p[:,1],z-.00012),oval(.00055,.0003,6),'preto',cima=Q.w,tampas=False)
    o.placa(Q,cap.buffer(.0035),'capela',alto=.0035,lado=.010,dobra=.001,borda=.006,passo=.03)
    # emblema da Kazan: a cratera de três picos dentro do aro
    q=Q.em(0,.018,.0100+float(H(0.,.018))-.0006,inc=.10); el=affinity.scale(circ(1.,n=16),.0205,.0145); o.placa(q,el,'preto',alto=.0012,lado=.004,dobra=.0006,borda=.003,passo=.01); o.placa(q,el.difference(affinity.scale(circ(1.,n=16),.0180,.0120)),'cromo_fosco',alto=.0026,lado=.004,dobra=.0008,borda=.0022,passo=.01,nd=4)
    pic=[(-.0148,-.0052),(.0148,-.0052),(.0098,.0036),(.0066,.0004),(0,.0082),(-.0066,.0004),(-.0098,.0036)]; k_=Polygon(pic).difference(Polygon([(-.0104,-.0030),(-.0091,-.0005),(-.0064,-.0024),(0,.0044),(.0064,-.0024),(.0091,-.0005),(.0104,-.0030)])); o.placa(q,k_,'cromo_fosco',alto=.0028,lado=.003,dobra=.0005,borda=.0018,passo=.01,nd=3)
    # costas: panela
    o.torno(Q,[(.052,-.006),(.058,-.004),(.060,-.010),(.054,-.030),(.040,-.040),(.034,-.044)],'baixo',n=40)
    # ----- coluna e hastes (não giram)
    o.no='coluna'; cz=[-.042,-.046,-.075,-.115,-.170,-.205]; es=[.92,1,1.05,1.06,1.05,1.04]; s=oval(.046,.040,40,2.8); L=np.array([Q(s[:,0]*k,s[:,1]*k-.010+.0*z,np.full(40,z)) for z,k in zip(cz,es)]); o.pele(L,'baixo',fecha=True,fora=L-L.mean(1,keepdims=True)); o.tampa(L[0],'baixo',Q.w)
    f=np.array([Q(s[:,0]*1.052,s[:,1]*1.052-.010,np.full(40,z)) for z in (-.1,-.1006)]); 
    o.torno(Q.em(.0445,-.030,-.080,lado=-1.35),[(.0125,-.004),(.0125,.0020),(.0116,.0030),(.0098,.0030),(.0094,.0010),(.0040,.0010),(1e-5,.0010)],'cromo_fosco',n=36)
    for sd,nome,ks in ((-1,'haste_seta',('luz_alta','lanterna','neblina')),(1,'haste_limpador',('limpa_int','limpa_1','limpa_2','esguicho'))):
        o.no=nome; o.piv[nome]=dict(pivo=Q(sd*.044,.004,-.072),eixo=Q.w,de=-8,ate=8,unidade='graus'); p=suave([Q(sd*.040,.004,-.072),Q(sd*.075,.007,-.070),Q(sd*.115,.012,-.062),Q(sd*.158,.016,-.050)],7); u=np.linspace(0,1,len(p)); o.varre(p,oval(1,1,20,2.4),'baixo',cima=Q.v,esc=np.stack([.0066+.0045*ss(.35,.75,u),.0058+.0012*ss(.35,.75,u)],-1))
        d=norm(p[-1]-p[-2]); q=Quadro(p[-1],d,cima=Q.v); e=oval(.0118,.0076,24,2.6); L=np.array([q(e[:,0]*k,e[:,1]*k,np.full(24,z)) for z,k in ((-.001,.98),(0,1.03),(.0015,1.05),(.0125,1.04),(.0148,.98),(.0158,.84),(.0161,.4))]); o.pele(L,'botao',fecha=True,fora=L-q(0,0,.006)); o.tampa(L[-1],'botao',d)
        w=norm(Q.w-d*(Q.w@d)); cv=np.cross(w,d)*sd
        for i,k in enumerate(ks): j=.70+.0*i; c=p[int(len(p)*.50)+0]+(p[-1]-p[int(len(p)*.50)])*((i+.6)/len(ks)); q=Quadro(c,w,cima=Q.v); simbolo(o,q,k,.0088,c=.0073)
    return o
if __name__=='__main__': o=faz(faz_painel()) if 0 else faz(); print(sum(len(p['F']) for p in o.p))
