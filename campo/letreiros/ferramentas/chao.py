# Conjunto de pisos da cidade. python3 chao.py PASTA_DAS_FOTOS(letreiros/fonte) TEX_DO_JOGO(paulista/assets/tex) SAIDA [so,estes]
# Cada piso: <nome>_cor.webp (cor) e <nome>_dad.webp (R G relevo, B aspereza). Alfa da cor = altura (0 fundo da junta, 255 topo): a água junta no fundo e a mistura entre dois pisos segue a altura.
# Fotos: ambientCG e Poly Haven (CC0). Desenho de ladrilho e mosaico: nosso, geométrico; nenhum desenho registrado.
import sys,os,json,numpy as np,cv2
from scipy.spatial import cKDTree
F,J,S=sys.argv[1:4]; SO=sys.argv[4].split(',') if len(sys.argv)>4 else None; N=2048; R=np.random.default_rng(12)
yy,xx=np.mgrid[0:N,0:N].astype(np.float32)/N
def lin(p): im=cv2.imread(p).astype(np.float32)[...,::-1]/255; im=cv2.resize(im,(N,N),interpolation=cv2.INTER_CUBIC); return np.clip(im,0,1)**2.2
def foto(n,rep=1,gira=0):
    a=lin(f'{F}/{n}_cor.webp' if os.path.exists(f'{F}/{n}_cor.webp') else f'{J}/{n}/cor.webp'); 
    if rep>1: a=np.tile(cv2.resize(a,(N//rep,N//rep),interpolation=cv2.INTER_AREA),(rep,rep,1))
    a=np.rot90(a,gira); return a/ a.reshape(-1,3).mean(0)          # variação em volta de 1
def ru(lo,hi,s=0):      # ruído que emenda, com ondas entre lo e hi por lado
    r=np.random.default_rng(100+s); f=np.fft.rfft2(r.standard_normal((N,N)).astype(np.float32)); k=np.hypot(np.fft.fftfreq(N)[:,None]*N,np.fft.rfftfreq(N)[None]*N); k[0,0]=1e9; g=np.exp(-(np.log(k/np.sqrt(lo*hi))/ (np.log(hi/lo)/2+.35))**2)/k; o=np.fft.irfft2(f*g,s=(N,N)); return (o/o.std()).astype(np.float32)
sm=lambda a,b,x: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def vor(P,p=2,k=2,wx=0,wy=0):   # pontos em 0..1 repetidos em volta; devolve d1,d2,id
    Q=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]); m=(Q>-.12).all(1)&(Q<1.12).all(1); ix=np.where(m)[0]%len(P); T=cKDTree(Q[m]); q=np.stack([xx+wx,yy+wy],-1).reshape(-1,2); d,i=T.query(q,k=k,p=p,workers=-1)
    if p==2:      # distância de verdade até a linha entre as duas pedras, com largura constante
        l=np.linalg.norm(Q[m][i[:,0]]-Q[m][i[:,1]],axis=1); d[:,1]=d[:,0]+np.minimum((d[:,1]**2-d[:,0]**2)/np.maximum(l,1e-6),1)
    return d[:,0].reshape(N,N).astype(np.float32),d[:,1].reshape(N,N).astype(np.float32),ix[i[:,0]].reshape(N,N),Q[m][i[:,0]].reshape(N,N,2)
mist=lambda a,b,t: a*(1-t[...,None])+b*t[...,None]
cz=lambda v: np.array([v,v,v],np.float32) if np.isscalar(v) else np.array(v,np.float32)
cheio=lambda c: np.ones((N,N,3),np.float32)*cz(c)
PISOS={}
def piso(nome,m): 
    def d(f): PISOS[nome]=(m,f); return f
    return d
def seixos(n,jit,seed):   # brita no asfalto
    r=np.random.default_rng(seed); g=int(np.sqrt(n)); P=(np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*jit)/g; d1,d2,i,_=vor(P); return d1*g,d2*g,i,r
@piso('asfalto_novo',1.5)
def _():
    d1,d2,i,r=seixos(150**2,1.,1); h=(r.random(150**2)[i]); g=sm(.02,.30,d2-d1); c=cheio([.030,.030,.032])*(.75+.5*h[...,None]*g[...,None]); c*=(1+.10*ru(1,4,1))[...,None]; return c,.0011*g*h+.0004*ru(4,20,2),.78-.10*g+.05*ru(2,8,3)*.5,.0035
@piso('asfalto_velho',1.3)
def _():
    d1,d2,i,r=seixos(92**2,1.,2); n=92**2; h=r.random(n)[i]; t=r.random((n,3))[i]; ex=sm(.10,.34,d2-d1)*sm(.25,.45,h); f=foto('asfalto_h'); lig=cheio([.075,.073,.070])*f*(1+.12*ru(1,5,4))[...,None]; pe=mist(cheio([.17,.165,.155]),cheio([.25,.225,.19]),(t[...,0]>.72).astype(np.float32)); pe=mist(pe,cheio([.10,.10,.105]),(t[...,1]>.7).astype(np.float32)); pe=pe*(.8+.4*t[...,2:3]); bur=(h<.05)*sm(.1,.3,d2-d1); c=mist(lig,pe,ex*.85)*(1-.6*bur[...,None]); return c,.0022*ex-.0030*bur+.0007*ru(3,14,5),.86-.14*ex,.006
@piso('asfalto_jacare',2.6)
def _():
    w=.012*ru(3,9,6); w2=.012*ru(3,9,7); r=np.random.default_rng(8); g=13; P=(np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*.95)/g; a1,a2,i,_=vor(P,wx=w,wy=w2); g2=31; Q=(np.stack(np.meshgrid(np.arange(g2),np.arange(g2)),-1).reshape(-1,2)+.5+(r.random((g2*g2,2))-.5))/g2; b1,b2,j,_=vor(Q,wx=w*.6,wy=w2*.6)
    e=(a2-a1)*2.6*.5; e2=(b2-b1)*2.6*.5; zona=sm(-.1,.7,ru(1,4,9)); larg=.0022+.0022*np.clip(ru(4,16,10),-1,2); cr=1-sm(larg*.5,larg*1.5,e); cr2=(1-sm(.0008,.0022,e2))*zona; cr=np.maximum(cr,cr2*.85); borda=np.exp(-e/.011); f=foto('asfalto_h',2); c=cheio([.082,.080,.077])*f*(.88+.24*r.random(g*g)[i])[...,None]*(1+.10*ru(1,5,11))[...,None]; po=cheio([.16,.14,.115]); c=mist(c,c*1.35,borda*.5); c=mist(c,cheio([.016,.015,.014]),cr); c=mist(c,po,sm(.3,1.6,ru(5,18,12))*np.exp(-e/.02)*.5*(1-cr*.4)); inc=(r.random(g*g)[i]-.5)*.0035; return c,inc*sm(0,.02,e)-.0055*cr-.0014*borda+.0006*ru(20,80,13),.84+0*e,.009
@piso('concreto_onibus',2.4)
def _():
    f=foto('grao_c'); k=np.round(126); on=np.sin(2*np.pi*(yy*k+.12*ru(2,6,14))); ra=sm(.55,.95,on)*(.5+.5*sm(-1,.4,ru(4,18,15))); c=cheio([.235,.228,.215])*f*(1+.10*ru(1,4,16))[...,None]; pn=sm(-.2,1.4,ru(1,5,17)); c*=(1-.16*pn)[...,None]; c=mist(c,c*.55,ra); return c,-.0026*ra+.0004*ru(6,40,18),.80+.05*ra,.004
def pedras(g,jit,seed,p=4,junta=.0045,m=2.):
    r=np.random.default_rng(seed); P=(np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*jit)/g; w=.0016*ru(20,60,seed+50); d1,d2,i,C=vor(P,p=p,wx=w,wy=w*.7); e=(d2-d1)*m*.5; return e,i,C,P,r,sm(junta*.45,junta*1.25,e)
def mosaico(des,seed,m=2.,g=40,preto=(.055,.055,.058),claro=(.47,.455,.42)):
    e,i,C,P,r,top=pedras(g,.62,seed,m=m); esc=des(P[:,0],P[:,1]).astype(np.float32); err=r.random(len(P))<.012; esc=np.where(err,1-esc,esc)[i]; t=r.random((len(P),3)); gr=foto('grao_c',2); a=cheio(claro)*(.80+.34*t[i][...,:1]); a[...,2]*=(1-.10*t[i][...,1]); b=cheio(preto)*(.7+.8*t[i][...,:1]); c=mist(a,b,esc)*(.35+.65*gr); fal=(r.random(len(P))<.006)[i]; gst=sm(.0,.018,e); terra=cheio([.17,.145,.115])*(1+.18*ru(30,120,seed+3))[...,None]; c=mist(terra,c*(1-.10*np.exp(-e/.004))[...,None],top*(1-fal)); h=top*(1-fal)*(.0042+.0016*gst+.0022*(t[i][...,2]-.5)); return c,h+.00035*ru(40,160,seed+4),np.where(top*(1-fal)>.5,.46+.16*t[i][...,1]-.08*esc,.93),.0075
@piso('mosaico_onda',2.)
def _(): return mosaico(lambda x,y: ((y*2+.18*np.sin(2*np.pi*x*2))%1)<.46,21)
@piso('mosaico_losango',2.)
def _(): return mosaico(lambda x,y: (np.abs((x*2)%1-.5)+np.abs((y*2)%1-.5)<.30)^(np.abs((x*2)%1-.5)+np.abs((y*2)%1-.5)<.13),22)
@piso('mosaico_faixa',2.)
def _(): return mosaico(lambda x,y: ((np.abs(y-.5)<.055)|(np.abs(np.abs(y-.5)-.115)<.016)),23)
def grade(nx,ny,junta,m,desl=0):
    u=xx*nx+(np.floor(yy*ny)%2)*desl; v=yy*ny; iu=np.floor(u)%nx; iv=np.floor(v); fu=(u%1)*m/nx; fv=(v%1)*m/ny; e=np.minimum(np.minimum(fu,m/nx-fu),np.minimum(fv,m/ny-fv)); return (iu+iv*nx).astype(int),fu*nx/m,fv*ny/m,e
@piso('ladrilho_geo',1.6)
def _():       # ladrilho hidráulico de 20 cm, desenho nosso: degraus que se encaixam quando a peça gira
    i,u,v,e=grade(8,8,.003,1.6); r=np.random.default_rng(31); gi=((i%8)+(i//8))%2; u2=np.where(gi==1,1-u,u); d=np.floor(u2*4)/4; esc=(v<d+.125).astype(np.float32); bo=np.minimum(np.abs((u2*4)%1),0+np.abs(v-d-.125)*4); cin=((np.abs(u2-.5)<.125)&(np.abs(v-.5)<.125)).astype(np.float32); t=r.random((64,3))[i]; g=foto('grao_c',2); c=mist(cheio([.42,.405,.375]),cheio([.060,.060,.064]),esc); c=mist(c,cheio([.20,.195,.19]),cin); uso=sm(-.2,1.5,ru(2,9,32)); c=mist(c,cheio([.25,.24,.22]),uso*.35)*(.45+.55*g)*(.90+.18*t[...,:1]); top=sm(.0008,.0024,e); qb=((t[...,1]>.93)*sm(.9,1.1,u+v+.15*ru(3,9,33)))*1.; c=mist(c,cheio([.27,.245,.21])*g,qb); c=mist(cheio([.13,.12,.105]),c,top); return c,.0016*top+(t[...,2]-.5)*.0009*top-.0022*qb+.0002*ru(20,90,34),.52+.22*uso+.2*(1-top),.003
@piso('cimento_liso',2.4)
def _():        # cimento desempenado, com junta riscada a cada 1,2 m, trinca fina e remendo
    i,u,v,e=grade(2,2,.01,2.4); r=np.random.default_rng(41); arc=np.zeros((N,N),np.float32)
    for k in range(260):
        cx,cy=r.random(2); R0=.05+.10*r.random(); a0=r.random()*6.28; dx=(xx-cx+.5)%1-.5; dy=(yy-cy+.5)%1-.5; rr=np.hypot(dx,dy); s=np.exp(-((rr-R0)/.0012)**2)*(np.cos(np.arctan2(dy,dx)-a0)>.35); arc=np.maximum(arc,s*(.3+.7*r.random()))
    f=foto('grao_c'); t=r.random(4)[i]; w=.02*ru(2,7,42); d1,d2,_i,_c=vor(r.random((5,2)),wx=w,wy=.02*ru(2,7,43)); tr=(1-sm(.0004,.0014,(d2-d1)*1.2))*sm(-.6,.2,ru(1,4,44)); jt=1-sm(.003,.0062,e); c=cheio([.275,.265,.245])*(.45+.55*f)*(.86+.26*t)[...,None]*(1+.09*ru(1,5,45))[...,None]; c*=(1-.10*arc)[...,None]; c=mist(c,cheio([.045,.041,.036]),np.maximum(tr*.9,jt*.8)); return c,-.0050*jt-.0022*tr+.00035*arc+.0005*ru(3,14,46),.74+.08*ru(2,9,47)*.5,.006
@piso('intertravado',1.6)
def _():         # bloco de 10 x 20 em espinha de peixe
    k=16; X=np.floor(xx*k).astype(int); Y=np.floor(yy*k).astype(int); s=(X-Y)%4; fu=(xx*k)%1; fv=(yy*k)%1
    hor=(s<2); bx=np.where(hor,X-s%2,X); by=np.where(hor,Y,Y-(3-s)); lu=np.where(hor,(fu+s%2),fu); lv=np.where(hor,fv,fv+(3-s)); W=np.where(hor,2.,1.); H=np.where(hor,1.,2.); e=np.minimum(np.minimum(lu,W-lu),np.minimum(lv,H-lv))*.1; i=(bx%k)*k+(by%k); r=np.random.default_rng(51); t=r.random((k*k,3))[i]; g=foto('grao_c',2); d1,d2,ii,rr=seixos(170**2,1.,52); pe=sm(.05,.3,d2-d1)*(rr.random(170**2)[ii]>.6); c=cheio([.185,.182,.178])*(.72+.52*t[...,:1])*(.45+.55*g); c=mist(c,c*1.45,pe*.5); top=sm(.0022,.0050,e); are=cheio([.20,.175,.14])*(1+.2*ru(60,200,53))[...,None]; ver=sm(-.4,2.2,ru(2,8,54)+.5*ru(20,70,55)); are=mist(are,cheio([.055,.075,.03]),ver*.8); c=mist(are,c,top); cha=np.minimum(e/.008,1); return c,.0062*top*(.45+.55*cha)+(t[...,1]-.5)*.0022*top+.0004*pe,.80+.12*(1-top),.008
@piso('placa_concreto',2.)
def _():       # placa de 50 x 50 lavada, pedrisco à mostra
    i,u,v,e=grade(4,4,.006,2.); r=np.random.default_rng(61); t=r.random((16,3))[i]; d1,d2,ii,rr=seixos(200**2,1.,62); q=rr.random((200**2,2))[ii]; pe=sm(.05,.28,d2-d1); g=foto('grao_c'); ped=mist(cheio([.30,.285,.26]),cheio([.14,.135,.13]),(q[...,0]>.6).astype(np.float32))*(.7+.6*q[...,1:]); c=mist(cheio([.225,.215,.20]),ped,pe*.75)*(.6+.4*g)*(.80+.36*t[...,:1]); top=sm(.0025,.0060,e); c=mist(cheio([.085,.075,.06]),c,top); return c,.0045*top+.0011*pe*q[...,1]*top+(t[...,1]-.5)*.0030*top,.78+.14*(1-top),.007
@piso('granito',1.8)
def _():       # granito flameado 60 x 60, prédio caro
    i,u,v,e=grade(3,3,.003,1.8); r=np.random.default_rng(71); t=r.random((9,3))[i]; a=foto('granito',2); b=np.roll(np.rot90(a,1),(311,97),(0,1)); a=np.where((t[...,2:]>.5),a,b); d1,d2,ii,rr=seixos(330**2,1.,72); q=rr.random(330**2)[ii]; c=cheio([.255,.250,.245])*(.55+.45*a)*(.72+.50*q[...,None])*(.92+.14*t[...,:1]); c=mist(c,cheio([.03,.03,.032]),(q>.86)*.8*1.); top=sm(.0008,.0022,e); c=mist(cheio([.06,.058,.055]),c,top); return c,.0016*top+.0007*q*top+.0003*ru(30,150,73),.50+.16*q,.0024
@piso('caco_ceramica',1.6)
def _():       # caco de cerâmica vermelha, com um ou outro amarelo e preto
    r=np.random.default_rng(81); g=17; P=(np.stack(np.meshgrid(np.arange(g),np.arange(g)),-1).reshape(-1,2)+.5+(r.random((g*g,2))-.5)*1.05)/g; d1,d2,i,_=vor(P); e=(d2-d1)*1.6*.5; t=r.random((g*g,4)); k=t[:,0]; cor=np.where((k<.80)[:,None],np.array([.245,.060,.036])*(.68+.62*t[:,1:2]),np.where((k<.93)[:,None],np.array([.42,.27,.085])*(.8+.4*t[:,1:2]),np.array([.045,.042,.042]))); c=cor[i].astype(np.float32); f=foto('grao_c',2); c=c*(.62+.38*f)*(1+.07*ru(4,20,82))[...,None]; uso=sm(.2,1.8,ru(3,12,83)); c=mist(c,c*.6+.09,uso*.5); top=sm(.0016,.0040,e); rej=cheio([.27,.255,.225])*f*(1-.35*sm(-.5,1.5,ru(2,8,84)))[...,None]; c=mist(rej,c,top); fal=(t[:,3]<.018)[i]; c=mist(c,rej*.8,fal*1.); return c,.0020*top*(1-fal)+(t[i][...,2]-.5)*.0012*top,.40+.25*uso+.30*(1-top),.0036
@piso('miracema',1.6)
def _():       # pedra miracema serrada, 13 cm de largura e comprimento solto
    r=np.random.default_rng(91); ny=12; cor=[]; idm=np.zeros((N,N),int); e=np.zeros((N,N),np.float32); n0=0; L=np.floor(yy*ny).astype(int); fv=((yy*ny)%1)*1.6/ny
    for l in range(ny):
        c=[]; x=r.random()*.2; 
        while x<1: c.append(x); x+=(.17+.17*r.random())/1.6
        if len(c)>1 and 1-c[-1]+c[0]<.07: c.pop()
        c=np.array(c); m=L==l; X=xx[m]; k=np.searchsorted(c,X,'right')-1; a=np.where(k<0,c[-1]-1,c[k]); b=np.where(k<0,c[0],np.append(c[1:],c[0]+1)[k]); k=np.where(k<0,len(c)-1,k); idm[m]=n0+k; e[m]=np.minimum(X-a,b-X)*1.6; n0+=len(c)
    e=np.minimum(e+.0012*ru(12,50,92),np.minimum(fv,1.6/ny-fv)+.0010*ru(12,50,93)); t=r.random((n0,4))[idm]; bs=mist(cheio([.235,.225,.205]),cheio([.30,.235,.155]),(t[...,0]>.62)*t[...,1]); bs=mist(bs,cheio([.15,.152,.158]),(t[...,0]<.22)*1.); vei=ru(3,60,94)*.5+np.sin(yy*N*.05+3*ru(1,6,95)+t[...,2]*20)*.35; f=foto('grao_c',2); c=bs*(.82+.30*t[...,1:2])*(1+.13*vei)[...,None]*(.5+.5*f); top=sm(.0022,.0055,e); c=mist(cheio([.20,.185,.155])*f,c,top); lasca=ru(8,40,96); return c,.0040*top+(t[...,3]-.5)*.0030*top+.0007*lasca*top,.72+.10*(1-top),.0075
@piso('terra',2.4)
def _():
    d1,d2,i,r=seixos(110**2,1.,101); h=r.random((110**2,2))[i]; pe=sm(.12,.4,d2-d1)*(h[...,0]>.86); c=cheio([.205,.135,.080])*(1+.16*ru(1,6,102)+.12*ru(20,120,103))[...,None]; um=sm(.0,1.6,ru(1,4,104)); c*=(1-.35*um)[...,None]; c=mist(c,cheio([.27,.235,.19])*(.7+.6*h[...,1:]),pe); return c,.0045*pe*h[...,1]+.0060*ru(2,9,105)*.35+.0011*ru(30,160,106),.93-.12*um,.012
@piso('grama',2.)
def _():
    a=lin(f'{J}/folhagem/cor.webp'); a=a/a.reshape(-1,3).mean(0); r=np.random.default_rng(111); im=np.zeros((N,N,3),np.float32); hh=np.zeros((N,N),np.float32); base=cheio([.105,.080,.050])*(1+.2*ru(10,80,112))[...,None]; den=sm(-1.1,.5,ru(1,5,113)); im[:]=base
    for k in range(26000):
        x,y=r.random(2)*N; q=den[int(y)%N,int(x)%N]
        if r.random()>q: continue
        an=r.random()*6.28; l=18+34*r.random(); s=r.random(); cor=(np.array([.050,.095,.022]) if s<.72 else np.array([.17,.145,.055]))*(.55+.9*r.random()); al=.3+.7*r.random(); p0=np.array([x,y]); p1=p0+np.array([np.cos(an),np.sin(an)])*l
        for ox in(0,-N,N):
            for oy in(0,-N,N):
                a0=p0+[ox,oy]; b0=p1+[ox,oy]
                if max(a0[0],b0[0])<0 or min(a0[0],b0[0])>N or max(a0[1],b0[1])<0 or min(a0[1],b0[1])>N: continue
                cv2.line(im,tuple(int(v*8) for v in a0),tuple(int(v*8) for v in b0),tuple(float(v) for v in cor),3,cv2.LINE_AA,3); cv2.line(hh,tuple(int(v*8) for v in a0),tuple(int(v*8) for v in b0),float(al),3,cv2.LINE_AA,3)
    return im,hh*.010+.003*ru(2,8,114),.86-.1*hh,.016
def relevo(h,m):
    p=m/N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*p); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*p); return gx,gy
def grava(nome,m,c,h,rug,amp,alfa=None):
    c=np.clip(c,.004,.9).astype(np.float32); h=h.astype(np.float32); gx,gy=relevo(h,m); k=1024; r=lambda a: cv2.resize(a.astype(np.float32),(k,k),interpolation=cv2.INTER_AREA); c=r(c); gx,gy,rug=r(gx),r(gy),r(np.clip(rug,.04,1)*np.ones((N,N),np.float32)); a=r((h-h.min())/(np.ptp(h)+1e-9)) if alfa is None else r(alfa); a=np.clip((a-np.percentile(a,1))/(np.percentile(a,99)-np.percentile(a,1)+1e-9),0,1) if alfa is None else a
    from PIL import Image
    Image.fromarray((c**(1/2.2)*255+.5).astype(np.uint8)).save(f'{S}/{nome}_cor.webp',quality=88,method=5); d=np.stack([.5+.5*np.clip(gx,-1,1),.5+.5*np.clip(-gy,-1,1),rug],-1); Image.fromarray((d*255+.5).astype(np.uint8)).save(f'{S}/{nome}_dad.webp',quality=88,method=5); Image.fromarray((a*255).astype(np.uint8)).resize((512,512)).save(f'{S}/{nome}_alt.webp',quality=80)
    print(nome,'albedo',c.reshape(-1,3).mean(0).round(3),'inclin p95',round(float(np.percentile(np.abs(gx),95)),2),flush=True); return c
def folha():      # 4 x 4 casas de 256: 0 a 5 tampas e grelha, 6 a 15 miudeza. Alfa da cor = recorte
    C=512; cor=np.zeros((N,N,3),np.float32)+.1; al=np.zeros((N,N),np.float32); h=np.zeros((N,N),np.float32); rug=np.full((N,N),.8,np.float32); r=np.random.default_rng(7); g=foto('grao_c',2); y,x=np.mgrid[0:C,0:C].astype(np.float32); u=(x+.5)/C-.5; v=(y+.5)/C-.5
    def poe(k,c,a,hh,rr): j,i=divmod(k,4); s=(slice(j*C,j*C+C),slice(i*C,i*C+C)); cor[s]=c*(.5+.5*g[s]); al[s]=a; h[s]=hh; rug[s]=rr
    fe=np.array([.055,.047,.041],np.float32); d=np.hypot(u,v); n1=ru(4,20,120)[:C,:C]; fer=np.clip(.5+.35*n1,0,1); 
    def ferro(a,rel,junta): c=np.ones((C,C,3),np.float32)*fe; c=mist(c,c*np.array([1.9,1.25,.85]),fer*.55); c=c*(1+1.5*rel[...,None]*.8); return mist(c,np.zeros((C,C,3),np.float32)+.012,junta)
    # 0 redonda xadrez, com aro
    a=(d<.46)*1.; xa=(((np.floor((u+v)*22)+np.floor((u-v)*22))%2)>0)*(d<.36); ar=((d>.375)&(d<.385))*1.; poe(0,ferro(a,xa*1.,ar),a,.004*xa+.002*(d>.39)-.006*ar,.45+.2*(1-xa))
    # 1 redonda de raios
    th=np.arctan2(v,u); ra=(np.abs(((th/(2*np.pi)*16)%1)-.5)<.30)*(d>.10)*(d<.34)*(((d*20)%1)<.72); poe(1,ferro(a,ra*1.,ar),a,.004*ra-.006*ar,.45+.2*(1-ra))
    # 2 retangular dupla, telefonia
    q=np.maximum(np.abs(u)/.47,np.abs(v)/.31); a=(q<1)*1.; b=((np.abs(((u*26)%1)-.5)<.32)&(np.abs(((v*26+np.floor(u*26)*.5)%1)-.5)<.16))*(q<.88); ar=(((q>.90)&(q<.93))|((np.abs(u)<.004)&(q<.9)))*1.; poe(2,ferro(a,b*1.,ar),a,.003*b-.006*ar,.5+.2*(1-b))
    # 3 quadrada de concreto com aro de ferro, água
    q=np.maximum(np.abs(u),np.abs(v))/.46; a=(q<1)*1.; aro=(q>.9)*1.; co=np.ones((C,C,3),np.float32)*np.array([.25,.24,.22]); fu=((np.abs(u)<.05)&(np.abs(np.abs(v)-.28)<.012))*1.; poe(3,mist(mist(co,ferro(a,0*u,0*u),aro),co*.1,fu),a,-.01*fu+.001*aro,.8-.3*aro)
    # 4 grelha de boca de lobo
    q=np.maximum(np.abs(u)/.48,np.abs(v)/.34); a=(q<1)*1.; vao=((((u*15)%1)<.52)&(np.abs(v)<.27)&(np.abs(np.abs(v)-.0)>.02)&(np.abs(u)<.44))*1.; poe(4,mist(ferro(a,.3*(1-vao),0*u),np.zeros((C,C,3),np.float32)+.004,vao),a,-.03*vao,.55+.3*vao)
    # 5 pequena, hidrante
    a=(d<.30)*1.; q=np.maximum(np.abs(u),np.abs(v)); ar=((d>.24)&(d<.25))*1.; am=mist(ferro(a,(q<.09)*1.,ar),np.zeros((C,C,3),np.float32)+np.array([.42,.27,.03]),sm(-.4,.4,n1)*(d<.24)); poe(5,am,a,.003*(q<.09)-.005*ar,.5+0*d)
    def fol(k,seed,cc,L,W):
        rr=np.random.default_rng(seed); c=np.zeros((C,C,3),np.float32); a=np.zeros((C,C),np.float32); hh=np.zeros((C,C),np.float32); uu=u+.10*(v/L)**2*np.sign(rr.random()-.5); s=np.clip(v/L,-1,1); w=W*np.power(np.clip(1-s*s,0,1),.8)*(1-.35*s); ins=(np.abs(uu)<w)&(np.abs(v)<L); ner=np.exp(-(uu/.006)**2)+.5*np.exp(-((((np.abs(uu)*1.1+v)*17)%1-.5)/.06)**2); c[:]=np.array(cc); c=c*(1-.35*np.clip(ner,0,1)[...,None])*(.8+.25*n1[...,None]*.5+.35*(uu>0)[...,None]); ca=(np.abs(uu)<.006)&(v>-L*1.35)&(v<0); a[ins|ca]=1; hh=np.clip(1-np.abs(uu)/np.maximum(w,1e-3),0,1)*.004; poe(k,c,a,hh*a,.7+0*u)
    fol(6,1,[.17,.095,.035],.40,.17); fol(7,2,[.27,.17,.04],.42,.13); fol(8,3,[.085,.050,.026],.36,.20); fol(9,4,[.075,.095,.028],.40,.15)
    # 10 bitucas (três na casa)
    c=np.zeros((C,C,3),np.float32)+.3; a=np.zeros((C,C),np.float32)
    for (cx,cy,an) in((-.22,-.2,.5),(.2,.05,2.1),(-.1,.28,1.2)): p=(u-cx)*np.cos(an)+(v-cy)*np.sin(an); q=-(u-cx)*np.sin(an)+(v-cy)*np.cos(an); m=(np.abs(p)<.15)&(np.abs(q)<.040); a[m]=1; c[m]=np.where((p<-.02)[m][:,None],np.array([.42,.22,.07]),np.where((p>.12)[m][:,None],np.array([.03,.03,.03]),np.array([.62,.60,.55])))*(1.15-7*np.abs(q)[m][:,None]*1.5)
    poe(10,c,a,.004*a,.8+0*u)
    # 11 panfleto pisado, 12 papel amassado
    for k,cc in((11,(.60,.47,.08)),(12,(.58,.57,.53))):
        do=ru(3,9,130+k)[:C,:C]; m=(np.abs(u+.006*n1)<.30)&(np.abs(v+.006*do)<.40); c=(np.zeros((C,C,3),np.float32)+np.array(cc))*(1+.10*do[...,None])
        if k==11: li=((((v*18)%1)<.42)&(np.abs(u)<.24-.05*((np.floor(v*18)%3)))&(v>-.05)); c=mist(c,c*0+np.array([.10,.06,.05]),li*.8); ti=(v<-.12)&(v>-.32)&(np.abs(u)<.25); c=mist(c,c*0+np.array([.40,.04,.03]),ti*.9)
        c=c*(1-.30*sm(.2,1.5,n1))[...,None]; poe(k,c,m*1.,.004*do*m,.75+0*u)
    # 13 e 14 cocô de pombo, 15 cimento respingado
    for k,sd in((13,141),(14,142)): do=ru(3,12,sd)[:C,:C]; m=sm(.0,.05,.22+.05*do-d); m=np.maximum(m,sm(.55,.7,ru(14,30,sd+9)[:C,:C]*.35+.32-d)*(d<.42)); c=mist(np.zeros((C,C,3),np.float32)+np.array([.62,.61,.57]),np.zeros((C,C,3),np.float32)+np.array([.10,.09,.05]),sm(.10,.03,d+.02*do)); poe(k,c,m,.001*m,.7+0*u)
    do=ru(10,30,151)[:C,:C]; m=sm(.0,.12,do*.16+.30-d); poe(15,np.zeros((C,C,3),np.float32)+.34,m,.003*m*(1+.3*do),.85+0*u)
    return cor,al,h,rug
if __name__=='__main__':
    os.makedirs(S,exist_ok=True); mapa={}
    for n,(m,f) in PISOS.items():
        mapa[n]=m
        if SO and n not in SO: continue
        c,h,rug,amp=f(); grava(n,m,c,h,rug,amp)
    if not SO or 'folha' in SO: c,al,h,rug=folha(); grava('folha',1.6,c,h,rug,1,al)
    json.dump({'metros':mapa},open(S+'/chao.json','w'),indent=0)
