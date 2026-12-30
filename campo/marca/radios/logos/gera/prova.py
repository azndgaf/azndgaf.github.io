"Prova dos escolhidos em quatro lugares: visor a noite, para-choque, camiseta, lambe-lambe. Tudo desenhado aqui, nenhuma foto."
import peca as P, pequeno as Q, finais as Fi; from materia import *; from PIL import Image
w,h=1400,940
def R(s,seed,sy=None,ww=w,hh=h):
    sy=sy or s; r=np.random.RandomState(seed).randn(int(hh/sy)+4,int(ww/s)+4); z=nd.zoom(r,(hh/(r.shape[0]-3),ww/(r.shape[1]-3)),order=3)[:hh,:ww]; return (z/z.std()).astype(np.float32)
def F(o,seed): z=sum(R(s,seed+i)*(s/o[0])**.45 for i,s in enumerate(o)); return z/z.std()
Y,X=np.mgrid[0:h,0:w].astype(np.float32)
def mk(g): return masc(g,w,h,2)
def rr(x,y,a,b,r): return box(x+r,y+r,x+a-r,y+b-r).buffer(r)
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
def sete(t,x,y,H_,ac=True):
    W_=H_*.52; e=H_*.115; o=[]; ap=[]
    def hs(x0,y0,l): return Polygon([(x0+e*.6,y0),(x0+l-e*.6,y0),(x0+l-e*.1,y0+e/2),(x0+l-e*.6,y0+e),(x0+e*.6,y0+e),(x0+e*.1,y0+e/2)])
    def vs(x0,y0,l): return Polygon([(x0,y0+e*.6),(x0+e/2,y0+e*.1),(x0+e,y0+e*.6),(x0+e,y0+l-e*.6),(x0+e/2,y0+l-e*.1),(x0,y0+l-e*.6)])
    for ch in t:
        if ch=='.': o.append(box(x-e*.2,y+H_-e*1.1,x+e*.9,y+H_)); x+=e*1.5; continue
        m=dict(a=hs(x,y,W_),g=hs(x,y+(H_-e)/2,W_),d=hs(x,y+H_-e,W_),f=vs(x,y+e*.3,H_/2-e*.3),b=vs(x+W_-e,y+e*.3,H_/2-e*.3),e=vs(x,y+H_/2,H_/2-e*.3),c=vs(x+W_-e,y+H_/2,H_/2-e*.3))
        o+= [m[s] for s in SEG.get(ch,'')]; ap+=list(m.values()); x+=W_+e*1.1
    sk=lambda g: af.skew(U(g),-6,origin=(0,y)); return sk(o),sk(ap)
def visor(n,freq,cor,ic):
    "painel escuro, borracha gasta, cristal com o desenho de 40 px"
    img=np.ones((h,w,3),np.float32)*rgb('#0e0e10')*(1+.10*R(2.2,1)+.05*R(1,2))[...,None]; luz=np.exp(-(((X-700)/760)**2+((Y-330)/330)**2)); img*=(.55+.9*luz)[...,None]
    corpo=rr(70,90,1260,760,34); m=mk(corpo); img=sobre(img,np.clip(G(mk(af.translate(corpo,0,10)),14),0,1)*.8,'#020203'); c=rgb('#1b1b1e')*(1+.07*R(2.4,5))[...,None]*(.72+.38*(1-(Y-90)/760))[...,None]; img=sobre(img,m,c)
    def rel(g,cc,alt=6,b=1.0):
        nonlocal img
        a=mk(g); d=nd.distance_transform_edt(a>.5); s=G(np.minimum(d,alt),1.6); gy,gx=np.gradient(s); img=sobre(img,np.clip(G(mk(af.translate(g,0,5)),5),0,1)*(1-a)*.75,'#040405'); img=sobre(img,a,rgb(cc)*(1+.05*R(2.4,7))[...,None]*np.clip(b+.55*gy+.18*gx,0,2.4)[...,None])
    vid=rr(150,170,1100,300,16); rel(vid.buffer(16),'#0a0a0b',10,.7)
    v=mk(vid); base=rgb(cor); img=sobre(img,v,(base*.045+.006)*(1+.35*np.exp(-((Y-330)/150)**2))[...,None])
    ico=af.scale(U(ic),1,1,origin=(0,0)); b=ico.bounds; k=5.2
    # o desenho de 40 px mostrado com o pixel dele, como o cristal mostra
    Fp=Folha(40,40,None); Fp.poe(ico,'#ffffff'); px=Fp.np()[...,3].astype(np.float32)/255; ce=6; big=np.kron(px,np.ones((ce,ce),np.float32)); gr=np.ones((ce,ce),np.float32); gr[-1:]=.25; gr[:,-1:]=.25; big=big*np.kron(np.ones((40,40),np.float32),gr); on=np.zeros((h,w),np.float32); y0,x0=200,196; on[y0:y0+240,x0:x0+240]=big
    o,ap=sete(freq,530,205,168); ap=mk(ap)*.055; dg=mk(o); fm=mk(U(*[af.translate(g,1130,215) for g in (box(0,0,7,46),box(0,0,28,7),box(0,20,22,27),box(38,0,45,46),box(64,0,71,46),Polygon([(38,0),(45,0),(56,22),(64,0),(71,0),(57,36),(52,36)]))]))
    esc=[box(480+i*16,420,480+i*16+3,420+(20 if i%5==0 else 11)) for i in range(45)]; pos=480+int((float(freq)-87)/21.4*44*16); esc=mk(U(esc))*.55; ag=mk(box(pos-2,404,pos+4,446))
    a=np.clip(on+dg+fm+esc,0,1)*v; img=sobre(img,ap*v,cor); gl=np.clip(G(a,7)*.42+G(a,26)*.42,0,1); img=img+(1-img)*(gl*v)[...,None]*base; img=sobre(img,a*(.93+.05*R(3,9)),np.clip(base*1.05+.10,0,1)); img=sobre(img,ag*v,'#ff5a3c'); img+=G(ag*v,9)[...,None]*rgb('#ff5a3c')*.6
    ref=np.clip(1-np.abs((X*.45+Y-520))/70,0,1)*v*.035+np.clip(1-np.abs((X*.45+Y-640))/22,0,1)*v*.03; img+=ref[...,None]; po=(R(2,21)>3.3)*v*.10; img+=po[...,None]
    for i in range(6): 
        g=rr(318+i*130,545,116,56,9); rel(g,'#242427',7); r=mk(af.translate(num(i+1,5.5),318+i*130+47,554)); img=sobre(img,r*(.95 if i!=3 else .55),np.clip(base*.85,0,1)); img+=(G(r,8)*.20)[...,None]*base
    for cx in (205,1195):
        d=Point(cx,650).buffer(92,48); rel(d.buffer(13),'#101012',9,.7); rel(d,'#26262a',26,.95); rel(Point(cx,650).buffer(62,48),'#1f1f22',7,.95); img=sobre(img,mk(af.rotate(box(cx-3,574,cx+3,604),(-38 if cx<700 else 24),origin=(cx,650))),'#d9d9d4')
        an=mk(d.buffer(19).difference(d.buffer(14))); img=sobre(img,an*.35,cor)
    fe=rr(350,650,700,120,8); rel(fe,'#111113',8,.8); rel(rr(372,672,656,76,4),'#08080a',6,.6); rel(rr(392,690,120,40,4),'#1c1c1f',5)
    f=G(img*v[...,None],(60,60,0)); img+=f*.9*(1-v)[...,None]*m[...,None]; vg=1-.55*np.clip(np.hypot((X-700)/900,(Y-420)/640),0,1)**2; return np.clip(img*vg[...,None]*(1+.03*R(1,33))[...,None],0,1)
# ---- recorte colorido da peca cheia, para adesivo e camiseta
def recorte(n):
    P.cfg(1.0); im=getattr(P,n)(); K=1
    if n=='tabaxixe': d,_=Fi.poe(Fi.tabaxixe(),215,150,1200,P.H-330); t=U(d['letras'],d['fumaca']); m=tomba(t.buffer(11),-24,30)
    elif n=='zeroacem': d,_=Fi.poe(Fi.zero(),235,95,1130,P.H-335); t=U(d['letras']); m=tomba(t.buffer(11,join_style=2,mitre_limit=2.5),9,14)
    else: d,_=Fi.poe(Fi.matadouro(),250,38,1100,P.H-76); m=U([d[k] for k in ('nome','avesso','chifre','espinho','orelha','cara','seis')])
    return im,m
def limpo(n):
    "a mesma arte sem sujeira de papel nem fumaca de aerografo: o que a grafica recebe"
    im,m=recorte(n); b=m.bounds; return im,m
def cola(im,m,tx,ty,s,ang=0,disp=None,extra=0):
    "leva a peca (1600x1067) para a cena; devolve cor e mascara, com deslocamento opcional"
    b=m.bounds; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2; a=math.radians(ang); dx,dy=(X-tx),(Y-ty)
    if disp is not None: dx=dx+disp[0]; dy=dy+disp[1]
    u=(dx*math.cos(a)+dy*math.sin(a))/s+cx; v=(-dx*math.sin(a)+dy*math.cos(a))/s+cy; q=max(0,.42/s-.3); src=G(im,(q,q,0)); ms=masc(m.buffer(extra),im.shape[1],im.shape[0],2); ms=G(ms,q)
    c=np.stack([nd.map_coordinates(src[...,i],[v,u],order=1,mode='nearest') for i in range(3)],-1); return c,nd.map_coordinates(ms,[v,u],order=1,cval=0)
def parachoque(n,im,m,tinta,borda):
    "para-choque de lata pintada, sol de lado, adesivo de vinil com ponta levantada"
    p=(Y-120)/620; nrm=np.clip((p-.42)*1.9,-1,1); cor=rgb(tinta); ceu=np.exp(-((p-.16)/.055)**2)*.75+np.exp(-((p-.27)/.13)**2)*.22; chao=np.clip((p-.55)*1.1,0,1)
    img=cor*(1.06-.55*np.abs(nrm)**1.6-.35*chao)[...,None]*(1+.015*R(1.3,3))[...,None]+(ceu*(1+.10*F((260,90),5)))[...,None]*np.array([.92,.96,1.])*.8
    img+=(np.exp(-((p-.80)/.05)**2)*.10)[...,None]*np.array([.9,.7,.5]); cima=Y<112; img[cima]=(rgb(tinta)*(.55+.45*np.exp(-((Y-60)/60)**2))[...,None]+.10)[cima]; fr_=np.exp(-((Y-116)/6)**2); img=sobre(img,fr_*.95,'#050505'); bx=smooth(738,770,Y); img=sobre(img,bx,rgb('#0b0b0c')*(1+.12*R(2,8))[...,None]); fx=np.exp(-((Y-742)/5)**2); img=sobre(img,fx*.8,'#030303')
    asf=smooth(800,850,Y); img=sobre(img,asf,rgb('#2d2b2b')*(1+.22*R(2,81)+.14*R(1,82))[...,None])
    su=np.clip(smooth(.45,1.15,p)*(.65+.35*F((90,30,8),12))+.30*smooth(1.2,2.2,F((60,20,6),13)),0,1)*(Y<745)
    # adesivo
    e=m.buffer(0) if n!='matadouro' else m.buffer(30).buffer(-16); s=dict(tabaxixe=.50,zeroacem=.60,matadouro=.44)[n]; full=recorta_borda(m,n); c,ma=cola(im,m,700,425,s,-3 if n!='zeroacem' else -1.5); _,mb=cola(im,full,700+(((full.bounds[0]+full.bounds[2])-(m.bounds[0]+m.bounds[2]))/2)*s,425+(((full.bounds[1]+full.bounds[3])-(m.bounds[1]+m.bounds[3]))/2)*s,s,-3 if n!='zeroacem' else -1.5)
    somb=np.clip(G(np.roll(mb,(4,3),(0,1)),3),0,1)*(1-mb); img=sobre(img,somb*.6,'#050403'); fundo=rgb(borda); ad=fundo*(1-ma[...,None])+c*ma[...,None]
    ad=ad*(1.04-.42*np.abs(nrm)**1.6-.22*chao)[...,None]+(ceu*.42)[...,None]; ri=smooth(2.6,3.1,R(70,41,1.3))*.55+smooth(2.0,2.6,F((40,12,4),43))*.7; mb2=mb*(1-np.clip(ri,0,1)*.75); img=sobre(img,mb2,ad); q=np.clip(mb-G(np.roll(mb,(2,2),(0,1)),1.2),0,1); img+=(q*.35)[...,None]
    img=sobre(img,su*.62,'#5b4a38'); ar=smooth(3.0,3.4,R(120,61,1.4))*(Y>125)*(Y<735); img=sobre(img,ar*.5,'#d8d6d0'); return np.clip(img*(1-.30*((X-640)/900)**2)[...,None]*(1+.025*R(1,71))[...,None],0,1)
def recorta_borda(m,n): return m.buffer(15).buffer(0) if n!='matadouro' else m.convex_hull.buffer(-70).buffer(98,48)
def camiseta(n,im,m,pano,parede,s,modo):
    "malha de algodao pendurada; a estampa entra na trama e racha onde dobra"
    img=np.ones((h,w,3),np.float32)*rgb(parede)*(1+.03*F((200,70,20),2)+.02*R(1.5,3))[...,None]*(1.1-.35*np.clip((X-300)/1500,0,1))[...,None]
    cor=forma([(520,40,'c'),(600,86),(700,98),(800,86),(880,40,'c'),(1010,76),(1130,150),(1255,372,'c'),(1190,420),(1108,452,'c'),(1052,360,'c'),(1058,600),(1072,960,'c'),(700,985),(328,960,'c'),(344,600),(348,360,'c'),(292,452,'c'),(210,420),(145,372,'c'),(270,150),(390,76)]); ma=mk(cor)
    al=1.0*nd.gaussian_filter(R(240,11,110),6)*16; 
    for (x0,y0,x1,y1,a,l) in ((420,170,560,520,9,26),(980,170,850,560,10,28),(360,420,520,900,9,30),(1040,430,900,900,8,30),(560,560,600,940,7,34),(820,600,790,940,7,30),(300,240,420,330,8,18),(1100,250,985,330,8,18)):
        dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); t=((X-x0)*dx+(Y-y0)*dy)/L; o=((X-x0)*-dy+(Y-y0)*dx)/L+12*np.sin(t/70); al=al+a*np.exp(-(o/l)**2)*smooth(-20,90,t)*smooth(L+60,L-60,t)-a*.55*np.exp(-((o-l*1.5)/l)**2)*smooth(-20,90,t)*smooth(L+60,L-60,t)
    d=nd.distance_transform_edt(ma>.5); al=al+11*(1-np.exp(-d/26)); gy,gx=np.gradient(al); luz=np.clip(1-(gx*1.0+gy*.9)*.95,.25,1.7); tr=(1+.045*np.sin(X*2.1+.4*np.sin(Y/5))*np.sin(Y*1.55)+.05*R(1.2,21)+.03*R(2.6,22))
    img=sobre(img,np.clip(G(np.pad(ma,((18,0),(22,0)))[:h,:w],20),0,1)*(1-ma)*.62,'#0a0807'); te=rgb(pano)*(luz*tr)[...,None]; c,me=cola(im,m,700,430 if n!='matadouro' else 460,s,0,(gx*9,gy*9)); ra=smooth(1.25,1.9,np.abs(R(3,31,7))*.6+R(14,32)*.35+.7*np.clip(np.abs(gx)+np.abs(gy)-.35,0,1)); me=me*(1-.80*ra)*(.93+.07*tr)
    if modo: lum=c@np.array([.3,.59,.11],np.float32); mm=G(me,.4); c=np.ones_like(c)*rgb(modo)
    te=sobre(te,np.clip(me,0,1)*.96,c*(.18+.82*luz*tr)[...,None]); img=sobre(img,ma,te)
    go=forma([(520,40,'c'),(600,86),(700,98),(800,86),(880,40,'c'),(866,30,'c'),(790,58),(700,66),(610,58),(534,30,'c')]); gb=mk(go); img=sobre(img,gb,rgb(pano)*(1.15*tr*(1+.06*np.sin(X*.9)))[...,None]); de=mk(forma([(534,30,'c'),(610,58),(700,66),(790,58),(866,30,'c'),(780,14),(700,10),(620,14)])); img=sobre(img,de,rgb(pano)*.45); co=mk(U(*[risco([(x,y,1.4) for x,y in q]) for q in ([(520,48),(600,94),(700,106),(800,94),(880,48)],[(400,82),(362,230),(352,356)],[(1000,82),(1038,230),(1048,356)])])); img=sobre(img,co*.55,'#050505'); return np.clip(img*(1+.02*R(1,55))[...,None],0,1)
def lambe(n,im,m,seed,papel=None):
    "cartaz colado com grude em muro velho: bolha, dobra, rasgo, cartaz de baixo aparecendo"
    muro=rgb('#8d8a80')*(1+.09*F((220,80,24,6),seed)+.05*R(1.6,seed+5))[...,None]; tj=np.minimum(np.abs((Y+4*np.sin(X/90))%118-6),np.abs((X+((Y//118)%2)*150)%300-6)); muro*=(1-.10*np.exp(-(tj/4)**2))[...,None]; su=smooth(.6,1.9,F((130,40,9),seed+8)); muro=sobre(muro,su*.5,'#57534a'); img=muro
    def folha(x,y,a,b,ang,arte,sd,velho=False):
        nonlocal img
        ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang)); u=((X-x)*ca+(Y-y)*sa); v=(-(X-x)*sa+(Y-y)*ca); rg=5*F((60,16,5),sd); bd=np.minimum(np.minimum(u+a/2,a/2-u),np.minimum(v+b/2,b/2-v)); ma=smooth(-1,1.5,bd+np.minimum(rg,0)*.35)
        ras=smooth(1.78 if not velho else .1,1.88 if not velho else .2,F((190,60,18,6),sd+4)+(.55*np.exp(-bd/50))); fb=smooth(1.55 if not velho else -.05,1.83 if not velho else .15,F((190,60,18,6),sd+4)+(.55*np.exp(-bd/50)))
        al=R(150,sd+9,60)*2.2+R(38,sd+10,90)*1.0; rq=np.random.RandomState(sd+12); al=al*1.15
        for _ in range(11):
            x0,y0=x+(rq.rand()-.5)*a,y+(rq.rand()-.5)*b; th=rq.choice([1.45,1.62,.35,-.4,1.2])+rq.randn()*.16; Lq=60+190*rq.rand(); t_=((X-x0)*math.cos(th)+(Y-y0)*math.sin(th)); o_=(-(X-x0)*math.sin(th)+(Y-y0)*math.cos(th))+6*np.sin(t_/47+rq.rand()*6)+3*np.sin(t_/17); al=al+(2.6+3*rq.rand())*np.exp(-np.abs(o_/(2.2+2.6*rq.rand()))**1.5)*smooth(-Lq/2,-Lq/2+50,t_)*smooth(Lq/2,Lq/2-50,t_); al=G(al,1.3); gy,gx=np.gradient(al); luz=np.clip(1-(gx*.8+gy*.9)*.75,.45,1.5)
        U_=(u/a+.5)*(arte.shape[1]-1)+gx*2.5; V_=(v/b+.5)*(arte.shape[0]-1)+gy*2.5; q=max(0,.4*arte.shape[1]/a-.3); sr=G(arte,(q,q,0)); c=np.stack([nd.map_coordinates(sr[...,i],[V_,U_],order=1,mode='nearest') for i in range(3)],-1); c=c*(.86+.14*smooth(-2,1,F((260,90),sd+20)))[...,None]; c=c*luz[...,None]; c=c+(np.clip(luz-1.12,0,1)*.5)[...,None]
        img*= (1-.35*np.clip(G(ma,5)-ma,0,1))[...,None]; fib=ma*(1-fb*0)*np.clip(1-ras,0,1); base=ma*np.clip(fb,0,1)*.9; img=sobre(img,ma*(1-np.clip((ras-.0),0,1)),c); fr_=ma*np.clip(fb-ras,0,1); img=sobre(img,fr_*.95,'#ece6d8')
    vz=np.ones((60,40,3),np.float32); g1=vz*rgb('#c9b38d'); g2=vz*rgb('#6f8a93'); g1[8:22,6:34]=rgb('#4a3b30'); g2[30:50,5:35]=rgb('#d8d2c2')
    folha(260,300,430,600,3,g2,seed+30,True); folha(1180,640,420,560,-4,g1,seed+31,True); folha(880,150,500,360,2,g1,seed+32,True)
    if papel: arte=np.ones_like(im)*rgb(papel[0]); mm=masc(m,im.shape[1],im.shape[0],2); arte=sobre(arte,mm*(1-smooth(1.6,2.5,nd.zoom(np.random.RandomState(4).randn(90,135),(im.shape[0]/90,im.shape[1]/135),order=1))*.7),papel[1])
    else: arte=im
    folha(395,480,780,520,-1.6,arte,seed+40); folha(1105,452,760,507,1.3,arte,seed+47); esc_=F((26,240),seed+60); es=smooth(1.6,2.6,R(26,seed+61,320))*smooth(.2,1,Y/h); img=sobre(img,es*.35,'#5d5647')
    return np.clip(img*(1.10-.42*np.clip((X/w+Y/h)/2,0,1))[...,None]*(1+.03*R(1,seed+70))[...,None],0,1)
def prancha(n):
    im,m=recorte(n); im1=im
    O=dict(tabaxixe=dict(f='87.6',c='#7be27a',i=Q.tabaxixe40,tin='#7a1f1c',b='#f6f0dc',pa='#1b1a1c',wa='#b9b2a2',s=.52,mo=None,l=None),
           zeroacem=dict(f='100.0',c='#ff6a3a',i=Q.zero40,tin='#23272e',b='#f2f2f0',pa='#141416',wa='#8f959c',s=.56,mo=None,l=None),
           matadouro=dict(f='106.6',c='#ff3b30',i=Q.matadouro40,tin='#c9c5b8',b='#0d0b0b',pa='#121112',wa='#77726c',s=.56,mo='#d9d0bb',l=('#ddd8ca','#141110')))[n]
    q=[visor(n,O['f'],O['c'],O['i']()),parachoque(n,im1,m,O['tin'],O['b']),camiseta(n,im1,m,O['pa'],O['wa'],O['s'],O['mo']),lambe(n,im1,m,dict(tabaxixe=100,zeroacem=230,matadouro=360)[n],O['l'])]
    S=np.ones((h*2+16,w*2+16,3),np.float32)
    for i,a in enumerate(q): y,x=(i//2)*(h+16),(i%2)*(w+16); S[y:y+h,x:x+w]=a
    salva(S,f'../finais/{n}-provas.jpg',90)
if __name__=='__main__':
    import sys
    for n in (sys.argv[1:] or ('tabaxixe','zeroacem','matadouro')): prancha(n)
