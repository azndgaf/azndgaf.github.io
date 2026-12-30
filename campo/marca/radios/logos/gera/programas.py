"""Paredao (radio), Acrescimos (programa da Boato FM) e Bola na Pista (programa da Teto Baixo). Letra toda marcada a mao, sem fonte.
paredao(): a palavra e a parede de caixa. acrescimos(): pincel que nao quer parar. bola(): o O esta vazio porque a bola do Kaue ainda nao chegou."""
import sys,os
from traco import *
C='c'
def cx(x0,y0,x1,y1,r=(0,0,0,0)):   # caixa com quina redonda por canto: ce, cd, bd, be
    g=box(x0,y0,x1,y1)
    for (px,py,sx,sy),q in zip(((x0,y0,1,1),(x1,y0,-1,1),(x1,y1,-1,-1),(x0,y1,1,-1)),r):
        if q: g=g.difference(box(min(px,px+sx*q),min(py,py+sy*q),max(px,px+sx*q),max(py,py+sy*q)).difference(Point(px+sx*q,py+sy*q).buffer(q,32)))
    return g
def paredao():
    """duas fileiras: PARE em cima (agudo), DAO embaixo (grave). O miolo de cada letra e um alto-falante"""
    g=5; L=[]; F=[]; w=(420-3*g)/4; h=104
    def P(x,y): b=cx(x,y,x+w,y+h,(4,34,0,4)).difference(cx(x+w*.60,y+h*.70,x+w+1,y+h+1,(10,0,0,0))); return b,(x+w*.50,y+h*.355,21)
    def A(x,y,w,h,ch,no): b=Polygon([(x+w*ch,y),(x+w*(1-ch),y),(x+w,y+h*.42),(x+w,y+h),(x,y+h),(x,y+h*.42)]).buffer(-5).buffer(5,16); return b.difference(Polygon([(x+w*(.5-no*.72),y+h*.80),(x+w*(.5+no*.72),y+h*.80),(x+w*(.5+no),y+h+1),(x+w*(.5-no),y+h+1)]))
    def R(x,y): b=cx(x,y,x+w,y+h,(4,30,0,4)).difference(Polygon([(x+w+1,y+h*.52),(x+w*.90,y+h*.605),(x+w+1,y+h*.69)])).difference(Polygon([(x+w*.40,y+h+1),(x+w*.40,y+h*.80),(x+w*.52,y+h*.80),(x+w*.64,y+h+1)])); return b,(x+w*.50,y+h*.355,21)
    def E(x,y): b=cx(x,y,x+w,y+h,(4,4,4,4)); return b.difference(U(cx(x+w*.42,y+h*.255,x+w+1,y+h*.385,(7,0,0,7)),cx(x+w*.42,y+h*.615,x+w+1,y+h*.745,(7,0,0,7))))
    b,f=P(0,0); L.append(b); F.append(f); a=A(w+g,0,w,h,.20,.15); L.append(a); F.append((w+g+w/2,h*.44,17)); b,f=R(2*(w+g),0); L.append(b); F.append(f); L.append(E(3*(w+g),0))
    y=h+g; W=(420-2*g)/3; H=168; x=0; L.append(cx(x,y,x+W,y+H,(4,58,58,4))); F.append((x+W*.49,y+H*.5,47))
    x=W+g; a=A(x,y,W,H,.15,.17); ti=risco([(x+W*.27,y+27,7),(x+W*.37,y+15,9),(x+W*.50,y+21,9),(x+W*.63,y+28,9),(x+W*.73,y+15,7)]); L.append(a.difference(ti)); F.append((x+W/2,y+H*.51,36))
    x=2*(W+g); L.append(cx(x,y,x+W,y+H,(52,52,52,52))); F.append((x+W/2,y+H*.5,47))
    return dict(letras=L,cones=F,larg=420,alt=y+H)
def _pal(gl,seq,gap=0):
    x=0;o=[]
    for k in seq: st,ad=gl[k]; o.append(mv(U([risco(s) if not hasattr(s,'geoms') and isinstance(s,list) else s for s in st]),x)); x+=ad+gap
    return o,x
def acrescimos():
    """letra ligada de pincel chato. cada um dos dois c e dos dois s sai diferente"""
    e=4.2; GL=dict(
     A=([[(-26,80,13),(-24,96,11),(-8,101,8),(10,86,7),(36,36,9),(60,-14,14)],[(59,-16,13),(62,30,21),(63,74,22),(70,97,13),(80,96,6),(88,84,e)],[(0,62,4),(22,49,9),(46,57,10),(62,54,6)]],88),
     c=([[(47,63,13),(44,51,8),(28,49,10),(11,66,19),(12,89,18),(27,100,10),(43,95,5),(53,84,e)]],53),
     r=([[(0,84,e),(9,66,5),(17,44,8)],[(17,44,10),(24,55,9),(41,51,11)],[(42,51,13),(36,70,18),(34,90,16),(41,99,8),(54,84,e)]],54),
     e=([[(14,80,6),(34,66,9),(39,54,9),(28,48,9),(11,64,19),(12,89,18),(27,100,10),(43,95,5),(53,84,e)],[(26,32,5),(38,18,12),(54,1,17)]],53),
     s=([[(0,84,e),(13,65,5),(27,41,9)],[(27,42,10),(31,59,16),(42,77,20),(34,95,16),(16,101,10),(5,92,10)],[(32,98,9),(44,95,5),(54,84,e)]],54),
     C=([[(45,61,12),(41,50,8),(26,49,10),(10,67,20),(13,91,18),(28,100,10),(42,95,5),(51,84,e)]],51),
     i=([[(0,84,e),(9,66,5),(17,48,9)],[(18,49,15),(12,72,18),(12,92,16),(21,99,8),(36,84,e)],forma([(19,29),(28,17),(39,21),(34,34),(23,37)])],36),
     m=([[(0,84,e),(8,66,5),(16,48,9)],[(17,49,14),(11,74,18),(7,101,15)],[(11,78,5),(25,57,7),(38,49,12),(42,60,17),(36,82,18),(33,101,15)],[(37,78,5),(51,57,7),(64,49,12),(69,60,17),(62,84,18),(64,98,11),(73,98,6),(86,84,e)]],86),
     o=([[(33,49,10),(18,53,14),(8,74,19),(15,95,16),(31,100,10),(46,84,16),(46,62,14),(33,49,10)],[(44,58,7),(52,64,5),(62,62,e)]],62),
     S=([[(0,62,e),(13,56,5),(29,39,10)],[(29,40,11),(32,58,18),(44,77,23),(35,97,18),(16,103,12),(3,92,12)]],50))
    L,x=_pal(GL,'AcresCimoS'); s=dict(sk=-17); L=[mv(g,**s) for g in L]; b=U(L).bounds
    # o rabo: sai do ultimo s, volta por baixo da palavra inteira, vira, e segue para fora do papel ate acabar a tinta
    X=b[2]; rab=[(X-52,95,10),(X-22,104,10),(X-14,120,9),(X-60,133,13),(X-190,137,21),(X-330,134,20),(X-428,139,11),(X-452,153,7),(X-420,169,10),(X-300,176,19),(X-120,170,25),(X+20,155,22),(X+110,138,16),(X+186,118,8)]
    return dict(letras=L,rabo=rab,b=b)
def _q(x,y,w,h,t,r=9): return cx(x,y,x+w,y+h,(r,)*4),cx(x+t,y+t*.62,x+w-t,y+h-t*.62,(max(1,r-3),)*4)
def bola():
    """letra larga e amassada pelo teto. o teto desce da esquerda para a direita"""
    H=74; t=27; ta=16   # perna grossa, barra fina
    def B(x): return cx(x,0,x+100,H,(3,20,22,3)).difference(U(cx(x+t,ta,x+100-t-3,H/2-ta*.36,(2,8,8,2)),cx(x+t,H/2+ta*.42,x+100-t,H-ta,(2,8,8,2)))).difference(Polygon([(x+101,H/2-6),(x+92,H/2+1),(x+101,H/2+8)]))
    def Lc(x): return U(box(x,0,x+t,H),box(x,H-ta-2,x+84,H))
    def A(x): return cx(x,0,x+104,H,(24,24,0,0)).difference(U(cx(x+t,ta,x+104-t,H*.50,(12,12,2,2)),box(x+t,H*.50+ta,x+104-t,H+1)))
    def N(x): return cx(x,0,x+102,H,(3,24,0,0)).difference(cx(x+t,ta,x+102-t,H+1,(3,12,0,0)))
    def Pp(x): return cx(x,0,x+100,H,(3,24,0,0)).difference(U(cx(x+t,ta,x+100-t,H*.44,(2,10,10,2)),cx(x+t,H*.44+ta,x+101,H+1,(3,0,0,0))))
    def I(x): return box(x,0,x+t,H)
    def S(x): return cx(x,0,x+100,H,(22,4,22,4)).difference(U(cx(x+t,ta,x+101,H/2-ta*.40,(8,0,0,8)),cx(x-1,H/2+ta*.40,x+100-t,H-ta,(0,8,8,0))))
    def T(x): return U(box(x,0,x+96,ta+2),box(x+48-t/2,0,x+48+t/2,H))
    g=9; L1=[B(0),Lc(100+g+84+g),A(100+g+84+g+80+g)]; f2=H+g; x=0; L2=[N(0),A(102+g)]; x=102+g+104+30; L2+=[Pp(x),I(x+100+g),S(x+100+g+t+g),T(x+100+g+t+g+100+g),A(x+100+g+t+g+100+g+96+4)]; L2=[mv(q,0,f2) for q in L2]; b=U(L2).bounds
    return dict(l1=L1,l2=L2,vaga=(100+g+42,37,37),larg=b[2],alt=b[3],topo2=f2)
def arco(d,n=9):   # o caminho da bola: sai da vaga do O, bate no alto e chega atrasada no fim da linha de baixo
    r2=60; p0,p2=np.array(d['vaga'][:2],float),np.array((d['larg']-118.,d['topo2']-r2-3)); p1=np.array(((p0[0]+p2[0])/2+30,-205.)); return [((1-t)**2*p0+2*t*(1-t)*p1+t*t*p2,37+(r2-37)*t) for t in np.linspace(0,1,n)]

# ================================================================ peca cheia, 1600 x 1067 vezes K
import peca as PC; from materia import *
from PIL import Image
def poe(gs,x,y,w,h):
    b=U(gs).bounds; k=min(w/(b[2]-b[0]),h/(b[3]-b[1])); ox=x+(w-k*(b[2]-b[0]))/2-b[0]*k; oy=y+(h-k*(b[3]-b[1]))/2-b[1]*k; return k,ox,oy
def ap(g,t): return af.affine_transform(g,[t[0],0,0,t[0],t[1],t[2]])
def dt_(m): return nd.distance_transform_edt(m>.5).astype(np.float32)/PC.K
def cena_paredao():
    d=paredao(); ym=d['alt']; f=lambda x,y:(210+(x-210)*(1+.00062*(y-ym)),y+0*x)   # visto de baixo: a parede fecha em cima
    L=[warp(g,f) for g in d['letras']]; co=[]
    for x,y,r in d['cones']: q=1+.00062*(y-ym); co.append((210+(x-210)*q,y,r*(1+q)/2))
    t=poe(L,270,70,1010,880); K=PC.K; t=tuple(v*K for v in t); return [ap(g,t) for g in L],[(x*t[0]+t[1],y*t[0]+t[2],r*t[0]) for x,y,r in co]
def peca_paredao():
    K,W,H=PC.K,PC.W,PC.H; rd,fr,g_,m_,tb,bf=PC.rd,PC.fr,PC.g_,PC.m_,PC.tb,PC.bf; L,co=cena_paredao(); pal=U(L); yy,xx=PC.grade(); b=[v/K for v in pal.bounds]; chao=b[3]+30
    a=np.arctan2(yy-560,xx-790); raio=np.interp((a+math.pi)/(2*math.pi)*220,np.arange(222),G(np.random.RandomState(8).randn(222),1.3)*1.6); q=np.hypot((xx-790)/900,(yy-520)/650)
    img=rampa(np.clip(q*(1-.05*raio)+.02*fr((160,60),2),0,1),[(0,'#ff4f9a'),(.30,'#a81f86'),(.62,'#2b0f4d'),(1,'#0b0620')]); img=img*(1+.10*raio*np.exp(-((q-.75)/.4)**2))[...,None]
    pi=smooth(chao-3,chao+3,yy); img=sobre(img,pi,rgb('#120a22')*(1+.20*rd(2,3)+.14*rd(1,5))[...,None]*(1.5-.9*np.clip((yy-chao)/140,0,1))[...,None]); lu=np.exp(-((xx-790)/520)**2)*np.exp(-np.maximum(yy-chao,0)/34)*pi; img+=lu[...,None]*rgb('#ff3f95')*.55
    ext=U([tb(g,30,20) for g in L]); img=sobre(img,np.clip(g_(m_(desl_(ext,14,26)),16),0,1)*.75*(1-pi*.3),'#05020d'); e=m_(ext); img=sobre(img,e,rgb('#34158c')*(1.35-.75*np.clip((xx-b[0])/(b[2]-b[0]),0,1))[...,None]*(1+.06*rd(1.4,9))[...,None])
    # quina da caixa: ferro na aresta
    fa=m_(pal); dt=dt_(fa); al=g_(np.minimum(dt,9),1.5); gy,gx=np.gradient(al); gy*=K; gx*=K; v=np.clip((yy-b[1])/(b[3]-b[1]),0,1)
    cor=rampa(v,[(0,'#8d55ff'),(.38,'#5a22dc'),(.40,'#6d33ee'),(1,'#33109a')]); esp=np.exp(-(((xx-b[0])*.55+(yy-b[1])-250+18*rd(90,4))/70)**2)*.30+np.exp(-(((xx-b[0])*.55+(yy-b[1])-620)/40)**2)*.13; cor=cor*(1+.035*rd(1.2,7)+.25*smooth(2.3,3.0,rd(1.3,17)))[...,None]+esp[...,None]*np.array([.75,.62,1.]); cor=cor*np.clip(1+.62*(gy*.8+gx*.6),.3,2)[...,None]; cor=sobre(cor,smooth(2.6,1.2,dt)*.0,'#000000'); img=sobre(img,fa,cor)
    # fita de led por dentro da borda
    fi=np.exp(-((dt-6.2)/1.25)**2)*fa; br=np.clip(g_(fi,7)*1.3+g_(fi,22)*1.0,0,1); img=img+(1-img)*br[...,None]*rgb('#1fd6ff')*.85; img=sobre(img,np.clip(fi*1.25,0,1),'#d9fbff')
    # parafuso nos cantos das caixas
    for i,(x,y,r) in enumerate(co):
        x,y,r=x/K,y/K,r/K; ro=np.hypot(xx-x,yy-y); an=np.arctan2(yy-y,xx-x); luz=np.cos(an+2.2); gr=i>=3; ro=ro/r
        img=sobre(img,smooth(1.34,1.0,ro)*.55,'#0b0326'); aro=smooth(1.13,1.12,ro); img=sobre(img,aro,rgb('#1b1a22')*(1+.55*luz*smooth(1.0,1.12,ro))[...,None])
        for k in range(8 if gr else 4): p=k*math.pi/(4 if gr else 2)+.39; u=np.hypot(xx-x-math.cos(p)*r*1.065,yy-y-math.sin(p)*r*1.065); w=max(1.5,r*.032); img=sobre(img,smooth(w,w*.7,u),rgb('#c9c6d6')*np.clip(.75+.5*(-(yy-y-math.sin(p)*r*1.065)/w),.2,1.4)[...,None])
        bo=np.exp(-((ro-.90)/.062)**2); img=sobre(img,smooth(1.0,.985,ro),rgb('#17161d')*(1+1.6*bo*np.clip(.35+luz,0,1))[...,None])
        cone=smooth(.80,.785,ro); pr=.38+.62*np.clip(ro/.80,0,1)**1.1; ner=1+.05*np.sin(ro*r*.62); fo=np.clip(1-.42*luz*(1-.2*ro),.3,1.5); c=rampa(np.clip(pr*fo*ner*(1+.03*rd(2,20+i)),0,1.15)/1.15,[(0,'#5a2400'),(.35,'#d07a00'),(.70,'#ffcb1f'),(1,'#fff2a0')]); img=sobre(img,cone,c)
        tremor=sum(np.exp(-((ro-q)/.010)**2) for q in (.46,.56,.66,.74)); img=sobre(img,tremor*cone*.35,'#7a3a00')
        cap=smooth(.34,.325,ro); z=np.sqrt(np.clip(1-(ro/.34)**2,0,1)); nx,ny=(xx-x)/r/.34,(yy-y)/r/.34; s=np.clip(-nx*.45-ny*.65+z*.62,0,1); c=rampa(np.clip(s,0,1),[(0,'#12062e'),(.5,'#4a1db8'),(.86,'#9a6bff'),(1,'#ffffff')])+(np.exp(-((ro-.30)/.02)**2)*np.clip(ny,0,1))[...,None]*rgb('#ff4f9a')*.8; img=sobre(img,cap,c); img=sobre(img,np.exp(-((ro-.345)/.012)**2)*.8,'#1a0b00')
    po=smooth(2.5,3.3,rd(1.6,61))*.35+np.clip(fr((90,30),62)-.6,0,2)*.05; img=img+(1-img)*po[...,None]*rgb('#ff9fd0'); return np.clip(img*(1+.022*rd(1,4))[...,None],0,1)
def desl_(g,x,y): return af.translate(g,x*PC.K,y*PC.K)
def mais(x,y,r): e=r*.34; return U(cx(x-e,y-r,x+e,y+r,(2,)*4),cx(x-r,y-e,x+r,y+e,(2,)*4))
def cena_acres():
    """adesivo de radio de 1971: oval preto, um + pequeno em cima, e a palavra que nao cabe dentro dele"""
    d=acrescimos(); K=PC.K; ra=risco(d['rabo'],n=40).buffer(1); L=[g.buffer(1.7) for g in d['letras']]; t=poe(L+[ra],60,262,1500,640); t=tuple(v*K for v in t); L=[ap(g,t) for g in L]; g=af.rotate(af.scale(Point(0,0).buffer(1,96),612*K,352*K,origin=(0,0)),-4,origin=(0,0)); ov=af.translate(g,745*K,555*K)
    return L,ap(ra,t),[(x*t[0]+t[1],y*t[0]+t[2],w*t[0]) for x,y,w in d['rabo']],ov
def oval_(ov):
    K=PC.K; f=ov.buffer(-20*K,96).difference(ov.buffer(-27*K,96)); x,y=712*K,288*K; m=af.rotate(mais(x,y,40*K),-4,origin=(x,y)); la=[af.rotate(cx(x+s*K-q*K,y-4*K,x+s*K+q*K,y+4*K,(2,)*4),-4,origin=(x,y)) for s,q in ((-150,74),(150,74))]; return ov.difference(U(f,m,la))
def peca_acres():
    K,W,H=PC.K,PC.W,PC.H; rd,fr,g_,m_,tb,bf,tr,ret=PC.rd,PC.fr,PC.g_,PC.m_,PC.tb,PC.bf,PC.tr,PC.ret; L,ra,cur,ov=cena_acres(); ma=oval_(ov); yy,xx=PC.grade(); pal=tr(U(L),1.1,46,3); ra=tr(ra,1.3,70,5); A,P_,V='#e9dfc6','#1a1715','#cf2a1c'
    img=np.ones((H,W,3),np.float32)*rgb(A)*(1+.018*fr((90,30,9,3),1)+.020*rd(1.3,9))[...,None]; fib=smooth(2.0,2.8,fr((3,),14)); img=sobre(img,fib*.25,'#8b7a5c')
    # o verso do jornal passando: colunas de texto ao contrario
    r=np.random.RandomState(4); col=np.zeros((H,W),np.float32); 
    for c in range(7):
        x0=40+c*222
        for l in range(64):
            y0=26+l*16.2
            if y0>H/K-16: break
            x=x0
            if r.rand()<.08: continue
            while x<x0+196: w=r.uniform(9,38); col[int(y0*K):int((y0+6.4)*K),int(x*K):int(min(x+w,x0+198)*K)]=r.uniform(.6,1); x+=w+6
    img=sobre(img,g_(col*(.6+.4*np.clip(rd(3,6)+.6,0,1)),1.7)*.105,'#4a4132')
    # preto: o sinal de mais, em chapa cansada
    b=[v/K for v in ma.bounds]; mm=m_(tr(ma,.9,60,8)); ch=np.clip(1.10-.36*smooth(.35,1,(yy-b[1])/(b[3]-b[1]))+.05*fr((120,40),12),0,1); pt=np.maximum(ret(8.5,45,ch),(ch>.86)*1.)*mm; falha=1-smooth(1.95,2.7,fr((42,14,6,3),24))*.70; img=sobre(img,pt*falha*.93,P_)
    nome=U(pal,ra); vaz=m_(bf(nome,8.5)); img=sobre(img,vaz*mm*.96,rgb(A)*(1+.018*rd(1.3,9))[...,None])
    # sombra preta da letra, fora de registro, em risquinho
    so=m_(desl_(tb(pal,11,13),1,1))*(1-m_(bf(pal,.4))); img=sobre(img,so*falha,P_)
    # vermelho: segunda passada, 4 pontos para o lado
    dx,dy=3.4,-2.6; cor=rgb(V)*(1+.05*fr((40,12,4),31))[...,None]; pv=m_(desl_(pal,dx,dy)); f2=1-smooth(1.7,2.6,fr((34,12,5,2.4),33))*.8; gr=1-.10*np.clip(rd(1.5,35),0,2)
    # o rabo vai secando: cerda por cerda
    from scipy.spatial import cKDTree
    from traco import _cr
    c=_cr(np.array(cur),50); T=cKDTree(c[:,:2]); s=np.r_[0,np.cumsum(np.hypot(*np.diff(c[:,:2],axis=0).T))]; mr=m_(desl_(bf(ra,.6),dx,dy)); Yc,Xc=np.nonzero(mr>.01); dd,ii=T.query(np.c_[Xc-dx*K,Yc-dy*K]); tg=np.gradient(c[:,:2],axis=0); tg/=np.hypot(*tg.T)[:,None]+1e-9; of=((Xc-dx*K-c[ii,0])*-tg[ii,1]+(Yc-dy*K-c[ii,1])*tg[ii,0])/np.maximum(c[ii,2]/2,1); u=s[ii]/s[-1]
    rr=np.random.RandomState(6); nf=34; te=G(rr.randn(nf,260),(.6,5)); te/=te.std(); lin=rr.rand(nf); a=nd.map_coordinates(te,[np.clip((of+1)/2*(nf-1),0,nf-1),u*259],order=1); li=np.interp(np.clip((of+1)/2*(nf-1),0,nf-1),np.arange(nf),lin); seca=smooth(.50,1.0,u); k=np.clip(smooth(-.25,.25,1.25-seca*2.35+.42*a*(.3+seca)+(li-.5)*1.5*seca),0,1); mk=np.zeros((H,W),np.float32); mk[Yc,Xc]=k; mr=mr*mk
    v=np.maximum(pv*f2,mr*(1-smooth(2.0,2.8,fr((34,12,5,2.4),33))*.7)); mult=img*0+cor; img=sobre(img,v*gr*.97,mult*(.60+.40*np.clip(img/rgb(A),0,1)))
    # respingo no fim, dobra no meio e canto gasto
    e=cur[-1]; 
    for i in range(26): q=rr.rand()**1.6; x=e[0]/K-30+100*q; y=e[1]/K+2-38*q+rr.normal(0,9); z=rr.uniform(.8,3.6)*(1-.6*q); img=sobre(img,smooth(z,z-.9,np.hypot((xx-x)*.8,(yy-y)*1.1)),V)
    n=fr((90,30,9,3),7)
    for ky in (.497,): y=H/K*ky+3*np.sin(xx/210); m=np.exp(-((yy-y)/1.2)**2)*smooth(-.6,1.3,n); img=sobre(img,m*.7,'#f4ecda'); img*=(1-.08*np.exp(-((yy-y-8)/10)**2))[...,None]
    bd=np.minimum(np.minimum(xx,1600-xx),np.minimum(yy,H/K-yy)); img*=(1-.10*np.exp(-bd/46))[...,None]; return np.clip(img*(1+.014*rd(1,4))[...,None],0,1)
ICO=np.array([(0,s1,s2*1.618) for s1 in(-1,1) for s2 in(-1,1)]+[(s1,s2*1.618,0) for s1 in(-1,1) for s2 in(-1,1)]+[(s2*1.618,0,s1) for s1 in(-1,1) for s2 in(-1,1)])/math.sqrt(1+1.618**2)
def espelho(xx,yy,x,y,r,seed=2):
    """bola de futebol feita de espelhinho: os doze gomos escuros caem onde cairiam na bola de couro"""
    u,v=(xx-x)/r,(yy-y)/r; q=u*u+v*v; z=np.sqrt(np.clip(1-q,0,1)); a,b=.42,-.36; X=u; Y=v*math.cos(a)-z*math.sin(a); Z=v*math.sin(a)+z*math.cos(a); X,Z=X*math.cos(b)+Z*math.sin(b),-X*math.sin(b)+Z*math.cos(b)
    n=17; la=np.arcsin(np.clip(Y,-1,1)); j=np.floor((la/math.pi+.5)*n); lc=(j+.5)/n*math.pi-math.pi/2; m=np.maximum(3,np.round(2*n*np.cos(lc))); lo=np.arctan2(X,Z); i=np.floor((lo/(2*math.pi)+.5)*m); oc=((i+.5)/m-.5)*2*math.pi; C_=np.stack([np.cos(lc)*np.sin(oc),np.sin(lc),np.cos(lc)*np.cos(oc)],-1)
    pt=(C_@ICO.T).max(-1)>math.cos(.335); fa=np.minimum(np.abs((la/math.pi+.5)*n-j-.5),np.abs((lo/(2*math.pi)+.5)*m-i-.5)); jn=smooth(.40,.455,np.maximum(np.abs((la/math.pi+.5)*n-j-.5),np.abs((lo/(2*math.pi)+.5)*m-i-.5)))
    h=np.modf(np.abs(np.sin(i*12.9898+j*78.233+seed)*43758.5453))[0]; Cx=C_[...,0]*math.cos(-b)+C_[...,2]*math.sin(-b); Cz=-C_[...,0]*math.sin(-b)+C_[...,2]*math.cos(-b); Cy=C_[...,1]*math.cos(a)+Cz*math.sin(a); Cz=-C_[...,1]*math.sin(a)+Cz*math.cos(a)
    luz=np.clip(-.50*Cx-.62*Cy+.60*Cz,0,1); return u,v,q,z,pt,jn,h,luz
def cena_bola():
    d=bola(); K=PC.K; ar=arco(d); t=poe(d['l1']+d['l2']+[Point(*p).buffer(r) for p,r in ar],95,120,1410,830); t=tuple(v*K for v in t); return [ap(g,t) for g in d['l1']],[ap(g,t) for g in d['l2']],[(p[0]*t[0]+t[1],p[1]*t[0]+t[2],r*t[0]) for p,r in ar],t[0]/K
def anel(p,i,e): q=Point(p[0],p[1]).buffer(p[2],64); q2=q.difference(q.buffer(-((3.6 if i==0 else 1.6+i*.95))*e*PC.K,64)); return q2 if i else q2.difference(U([af.rotate(box(p[0]-p[2]*.055,p[1]-p[2]*1.2,p[0]+p[2]*.055,p[1]),a,origin=(p[0],p[1])) for a in range(0,360,20)]))
def peca_bola():
    K,W,H=PC.K,PC.W,PC.H; rd,fr,g_,m_,tb,bf=PC.rd,PC.fr,PC.g_,PC.m_,PC.tb,PC.bf; l1,l2,ar,e=cena_bola(); yy,xx=PC.grade(); pal=U(l1+l2); x,y,r=[v/K for v in ar[-1]]; b=[v/K for v in pal.bounds]
    q=np.hypot((xx-x)/1250,(yy-y)/900); img=rampa(np.clip(q+.012*fr((200,70),3),0,1),[(0,'#ffffff'),(.10,'#ffe3f1'),(.34,'#ff9fcf'),(.72,'#ff6fb6'),(1,'#f04b9c')])
    # luz do espelho batendo na parede: quadradinhos que esticam longe da bola
    R=np.random.RandomState(9); P_=[]
    for i in range(150):
        a=R.uniform(0,6.283); d=R.uniform(r*1.5,1150); px,py=x+math.cos(a)*d,y+math.sin(a)*d*.8
        if -40<px<1640 and -40<py<1110: s=6+d*.016; P_.append(((1-d/1400)*R.uniform(.45,1),af.rotate(box(px-s*1.5,py-s*.75,px+s*1.5,py+s*.75),math.degrees(a),origin='center')))
    F2=np.zeros((H,W),np.float32)
    for al,g in P_: F2=np.maximum(F2,0)+0
    lz=np.zeros((H,W),np.float32)
    for f in (.3,.55,.8,1.01):
        s=[af.scale(g,K,K,origin=(0,0)) for al,g in P_ if f-.27<al<=f]
        if s: lz=np.maximum(lz,m_(U(s))*f)
    img=img+(1-img)*(np.clip(g_(lz,1.2)*.75+g_(lz,9)*.35,0,1))[...,None]
    # eco da letra: tres atrasos para a direita, cada um mais claro
    for i,(dx,al,c) in enumerate(((66,.16,'#e0308a'),(44,.28,'#d81f7f'),(22,.46,'#c01270'))): img=sobre(img,m_(desl_(pal,dx,0))*al,c)
    # a bola que ainda nao chegou: a vaga, e oito ecos
    for i,p in enumerate(ar[:-1]): a=m_(anel(p,i,e*.86)); img=sobre(img,a*(.95 if i==0 else .42+.07*i),'#1c1730' if i==0 else '#a3126b')
    va=Point(ar[0][0],ar[0][1]).buffer(ar[0][2]); 
    img=sobre(img,np.clip(g_(m_(desl_(pal,5,9)),7),0,1)*.35,'#7a0f52'); tin=rgb('#1c1730')*(1+.05*rd(1.4,8))[...,None]*(1+.75*np.exp(-np.hypot((xx-x)/230,(yy-y-r)/120)**2))[...,None]+np.exp(-np.hypot((xx-x)/260,(yy-y-r)/90)**2)[...,None]*rgb('#ff5fae')*.55; me=m_(pal)
    # a luz estroboscopica corta a letra em fatias finas na altura
    fat=np.zeros_like(yy); 
    for y0,h in ((b[1]+44,3.2),(b[1]+52,1.6),(b[3]-46,3.2),(b[3]-54,1.6)): fat=np.maximum(fat,smooth(h/2+.5,h/2-.3,np.abs(yy-y0)))
    img=sobre(img,me*(1-fat*.92),tin); br=np.clip(me-m_(desl_(pal,0,1.8)),0,1); img=img+(1-img)*(br*.55)[...,None]*rgb('#ff9fcf')
    # sombra de contato e a bola
    img=sobre(img,np.exp(-(((xx-x)/(r*.55))**2+((yy-y-r-3)/7)**2))*.75,'#0b0716'); u,v,qq,z,pt,jn,h,luz=espelho(xx,yy,x,y,r); al=smooth(1,.985,np.sqrt(qq))
    cl=rampa(np.clip(.18+.62*luz+.50*(h-.5),0,1),[(0,'#5a1b4c'),(.30,'#c04b92'),(.55,'#ffc2df'),(.78,'#fff3f9'),(1,'#ffffff')]); es=rampa(np.clip(.10+.55*luz+.45*(h-.5),0,1),[(0,'#07050f'),(.5,'#221b3d'),(.85,'#4b3d7a'),(1,'#b79cff')]); c=np.where(pt[...,None],es,cl); c=sobre(c,jn*.85,'#2a1030'); c=c*(.55+.45*np.clip(z*1.6,0,1))[...,None]
    bk=(h>.93)&~pt&(luz>.35); c=c+(bk*(1-jn))[...,None]*.8; img=sobre(img,al,np.clip(c,0,1)); hl=al*bk*(1-jn); img=img+(1-img)*np.clip(g_(hl.astype(np.float32),5)*1.0+g_(hl.astype(np.float32),20)*1.2,0,1)[...,None]
    img=PC.estrela(img,x-r*.40,y-r*.46,r*1.75,.2); return np.clip(img*(1+.030*rd(1,7)+.012*rd(2,8))[...,None],0,1)
# ================================================================ uma cor, 40 px e provas
def bola_vetor(x,y,r):   # os espelhinhos em contorno
    a,b=.42,-.36; n=11; o=[]; d=Point(x,y).buffer(r,64)
    def pr(la,lo): X,Y,Z=np.cos(la)*np.sin(lo),np.sin(la),np.cos(la)*np.cos(lo); X0=X*math.cos(b)-Z*math.sin(b); Z0=X*math.sin(b)+Z*math.cos(b); return X0,Y*math.cos(a)+Z0*math.sin(a),-Y*math.sin(a)+Z0*math.cos(a)
    for j in range(n):
        l0,l1=((j+k)/n*math.pi-math.pi/2 for k in(.09,.91)); lc=(l0+l1)/2; m=max(3,round(2*n*math.cos(lc)))
        for i in range(m):
            o0,o1=(((i+k)/m-.5)*2*math.pi for k in(.09,.91)); oc=(o0+o1)/2; c=np.array([math.cos(lc)*math.sin(oc),math.sin(lc),math.cos(lc)*math.cos(oc)])
            if (ICO@c).max()>math.cos(.34): continue
            u=np.linspace(0,1,6); la=np.r_[l0+0*u,l0+(l1-l0)*u,l1+0*u,l1+(l0-l1)*u]; lo=np.r_[o0+(o1-o0)*u,o1+0*u,o1+(o0-o1)*u,o0+0*u]; X,Y,Z=pr(la,lo)
            if Z.min()>.02: o.append(Polygon(np.c_[x+X*r,y+Y*r]).buffer(0))
    return d.difference(U(o))
def uma_cor():
    PC.cfg(1.0); L,co=cena_paredao(); P1=U(L)
    for x,y,r in co: c=Point(x,y); P1=P1.difference(c.buffer(r,64)).union(c.buffer(r*.84,64).difference(c.buffer(r*.40,64)))
    L,ra,cur,ov=cena_acres(); from traco import _cr
    c=_cr(np.array(cur),30); no=U(L); r=np.random.RandomState(5); tg=np.gradient(c[:,:2],axis=0); tg/=np.hypot(*tg.T)[:,None]; nn=np.c_[-tg[:,1],tg[:,0]]; N=len(c); ri=[]
    for k in np.linspace(-.82,.82,9): i0=int(N*(.80+.10*r.rand())); q=c[i0:N,:2]+nn[i0:N]*(k*c[i0:N,2:3]/2); w=np.linspace(.4,5.2,len(q)); ri.append(risco(np.c_[q,w][::4],liso=False))
    ra=ra.difference(U(ri)); A1=oval_(ov).difference(U(no,ra).buffer(9)).union(no).union(ra)
    l1,l2,ar,e=cena_bola(); le=U(l1+l2); B1=U([anel(p,i,e*.86) for i,p in enumerate(ar[:-1])]); q=Point(ar[-1][0],ar[-1][1]).buffer(ar[-1][2]+5); B1=B1.difference(U(q,le.buffer(5)))
    B1=U(B1,le.difference(q),bola_vetor(*ar[-1])); return dict(paredao=P1,acrescimos=A1,bolanapista=B1)
def paredao40():
    "a parede: tres agudos em cima, dois graves embaixo. 40 x 36"
    b=U(cx(0,0,40,12.4,(1.5,)*4),cx(0,13.6,19.4,36,(1.5,)*4),cx(20.6,13.6,40,36,(1.5,)*4)); o=[]
    for x,y,r in ((7.4,6.2,4.4),(20,6.2,4.4),(32.6,6.2,4.4),(9.7,24.8,8),(30.3,24.8,8)): c=Point(x,y); b=b.difference(c.buffer(r,32)); o.append(c.buffer(r*.74,32).difference(c.buffer(r*.32,24)) if r>6 else c.buffer(r*.46,24))
    return U(b,o),40,36
def acres40():
    "so o A de pincel, o + e o rabo que passa da conta e seca. 40 x 36"
    a=U(risco([(1.6,20.4,2.6),(2.6,24.8,3),(7.4,24.4,2.8),(14,13,3.2),(20.6,2.2,4.2)]),risco([(20.6,2.2,4.4),(21.6,12,6.4),(21.4,21,6.2),(24.4,25.4,3)]),risco([(6.4,14.6,1.8),(13,13.6,2.8),(21,14.4,2.6)]))
    r=risco([(24.4,25.4,3),(23,29,3),(13,29.8,3.6),(5,31.4,2.4),(10,33.8,3.4),(24,33,4.4),(33,29.6,3.6),(39.6,25.4,1.8)]); r=r.difference(U(risco([(29,31.6,.9),(35,29,1),(41,25.4,1)]))); return U(a,r,box(30.4,3,33.6,14.2),box(26.4,7,37.6,10.2)),40,36
def bola40():
    "a bola de gomo em cima da pista, com dois ecos para tras. 40 x 34"
    x,y,r=26.4,13.4,13.2; b=Point(x,y).buffer(r,40); w=b.difference(b.buffer(-1.7,40)); go=lambda q,rr,g0:Polygon([(q[0]+rr*math.sin(g0+k*1.2566),q[1]-rr*math.cos(g0+k*1.2566)) for k in range(5)]); p=[go((x,y),5,0)]+[go((x+13.4*math.sin(k*1.2566),y-13.4*math.cos(k*1.2566)),5.4,k*1.2566+math.pi).intersection(b) for k in range(5)]
    l=[risco([(x+4.4*math.sin(k*1.2566),y-4.4*math.cos(k*1.2566),1.3),(x+9.4*math.sin(k*1.2566),y-9.4*math.cos(k*1.2566),1.3)]) for k in range(5)]; g=[]
    for (cxx,cy,rr,ww) in ((6.6,19,6.2,1.8),(12.6,14.6,8.8,2.2)): c=Point(cxx,cy).buffer(rr,32); g.append(c.difference(c.buffer(-ww,32)))
    e=g[0].difference(Point(12.6,14.6).buffer(10)).union(g[1]).difference(b.buffer(1.4)); return U(w,p,l,e,box(0,29.6,40,34)),40,34
Q40=dict(paredao=paredao40,acrescimos=acres40,bolanapista=bola40)
def adesivo(n):
    PC.cfg(1.0); im=PEC[n]()
    if n=='paredao': L,_=cena_paredao(); m=U([PC.tb(g,30,20) for g in L]).buffer(3)
    elif n=='acrescimos': L,ra,c,ov=cena_acres(); m=U(ov,U(L).buffer(8),tomba(U(L),11,13),ra.buffer(7))
    else: l1,l2,ar,e=cena_bola(); m=U(U(l1+l2).buffer(12),U([Point(p[0],p[1]).buffer(p[2]+10) for p in ar]),box(0,0,0,0)).buffer(14).buffer(-14)
    return im,m
def provas(n):
    import prova as PV
    im,m=adesivo(n); O=dict(paredao=dict(f='96.0',c='#b07bff',tin='#d8d3c6',b='#f4f0ff',pa='#141217',wa='#8b8794',l=None),acrescimos=dict(f='99.4',c='#ffb347',tin='#1f3d5a',b='#efe6d0',pa='#c9b48a',wa='#6f6a60',l=None),bolanapista=dict(f='104.8',c='#ff77c0',tin='#24202e',b='#ffffff',pa='#17151d',wa='#a89aa4',l=None))[n]
    q=[PV.visor(n,O['f'],O['c'],[Q40[n]()[0]]),PV.parachoque('tabaxixe',im,m,O['tin'],O['b']),PV.camiseta('tabaxixe',im,m,O['pa'],O['wa'],.46,None),PV.lambe('tabaxixe',im,m,dict(paredao=100,acrescimos=230,bolanapista=360)[n],O['l'])]; h,w=PV.h,PV.w; S=np.ones((h*2+16,w*2+16,3),np.float32)
    for i,a in enumerate(q): y,x=(i//2)*(h+16),(i%2)*(w+16); S[y:y+h,x:x+w]=a
    salva(S,f'../finais/{n}-provas.jpg',90)
PEC=dict(paredao=peca_paredao,acrescimos=peca_acres,bolanapista=peca_bola)
if __name__=='__main__':
    n=sys.argv[1]
    if n=='pequeno':
        import pequeno as PQ
        for k,g in uma_cor().items(): PQ.svg(g,f'../finais/{k}-uma-cor.svg'); q=encaixa([g],100,100,3800,2400)[0]; b=q.bounds; PQ.png(af.translate(q,60-b[0],60-b[1]),b[2]-b[0]+120,b[3]-b[1]+120,f'../finais/{k}-uma-cor.png',1)
        for k,f in Q40.items(): g,w,h=f(); PQ.svg(g,f'../finais/{k}-40px.svg',folga=0); PQ.png(g,w,h,f'../finais/{k}-40px.png',1,'#ffffff'); PQ.png(g,w,h,f'../finais/{k}-80px.png',2,'#ffffff')
    elif n=='provas': [provas(k) for k in (sys.argv[2:] or PEC)]
    else: PC.cfg(float(sys.argv[2])); salva(PEC[n](),sys.argv[3],94)
