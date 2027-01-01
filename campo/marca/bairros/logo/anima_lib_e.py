# Liberdade animada em cima do som (som_lib4: gongo 1 + tigre). 9 notas = 9 letras; gongo acende; dragao sai de tras da tabua, agarra e ruge
import sys,os,io,math,numpy as np,cairosvg
from PIL import Image,ImageFilter,ImageChops
import dragao3 as DR
from dragao3 import curva,j
E=2; OX,OY,VW,VH=-50,-34,800,474; PW,PH=VW*E,VH*E; FPS=60; T0=.42; DUR=6.35
NT=[T0+x for x in(.04,.19,.34,.49,.64,.94,1.24,1.54,1.84)]; GO=NT[-1]; RO=T0+3.60; FIM=DUR-.45   # RO = boca abre junto da explosao (3,68)
cl=lambda x,a=0,b=1:max(a,min(b,x)); lin=lambda t,a,b:cl((t-a)/(b-a)); sm=lambda u:u*u*(3-2*u); mola=lambda t,t0,amp,f,k:0 if t<t0 else amp*math.sin(2*math.pi*f*(t-t0))*math.exp(-k*(t-t0))
# ---------- caminho: o corpo escorrega por ele. a ponta de baixo a esquerda comeca entrando atras da tabua e termina no caracol do rabo
CP=[(486,112),(520,88),(566,78),(612,96),(637,146),(630,206),(584,238),(490,206),(400,166),(322,128),(254,97),(180,88),(112,108),(68,156),(52,216)]
FI=curva(CP+[(60,268),(92,298),(124,284),(122,258),(104,254)],1400); EN=curva(CP+[(60,256),(96,272),(150,246),(215,205),(300,190),(400,190),(500,190)],1800)
def arco(c): return np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))])
LF,LE=arco(FI),arco(EN); LT=LF[-1]; SE=LE[-1]; SV=.40*LT; DR.LT=LT
class Est: off=0.;w=1.;t=0.;amp=0.
def caminho(s):
    s=np.asarray(s,float); a=np.stack([np.interp(s,LF,FI[:,k]) for k in(0,1)],-1); d=(FI[-1]-FI[-12])/np.linalg.norm(FI[-1]-FI[-12]); a=a+np.maximum(s-LT,0)[...,None]*(d+np.array([.5,-.6])); b=np.stack([np.interp(s,LE,EN[:,k]) for k in(0,1)],-1)
    return b*(1-Est.w)+a*Est.w
def monta_cam():
    g=np.linspace(-6,SE,1500); p=caminho(np.maximum(g,0)); d=np.gradient(p,axis=0); d[:8]=d[8]; d/=np.linalg.norm(d,axis=1)[:,None]+1e-9; k=np.ones(15)/15; d=np.stack([np.convolve(np.pad(d[:,i],7,'edge'),k,'valid') for i in(0,1)],1); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([d[:,1],-d[:,0]],1)
    on=Est.amp*np.sin(g/62+Est.t*7.5)*np.clip(g/90,0,1)+1.5*np.sin(g/120+Est.t*2.2)*np.clip(g/120,0,1)*np.clip(1-abs(g-LT*.62)/160,0,1); Est.g,Est.p,Est.d,Est.n=g,p+n*on[:,None],d,n
def loc(s): f=lambda A:np.array([np.interp(s,Est.g,A[:,k]) for k in(0,1)]); return f(Est.p),f(Est.d),f(Est.n)
def pt(b,v):
    s=max(b,0)+Est.off; p,_,n=loc(s); return p+n*DR.meia(max(min(b,LT),0))*v*(1 if s<SV else -1)
DR.pt=pt; cauda=DR.cauda; cabeca=DR.cabeca
def corpo():
    lt=min(LT,SE-Est.off-4); return '' if lt<12 else DR.corpo(lt)
PM,PP=DR.papel_(PH,PW); 
# ---------- tabua, letras, lanternas (camadas prontas uma vez)
def camadas():
    import placa_lib as P
    f='cam_lib.npz'
    if os.path.exists(f): z=np.load(f); return {k:z[k] for k in z.files}
    P.lanternas=lambda *a:None; geo=[]; dob=P.R5.dobra
    class RR:
        def __getattr__(s,n): return getattr(R0,n)
    R0=P.R5; r=RR(); r.dobra=lambda q,f:(geo.append(dob(q,f)),geo[-1])[1]; P.R5=r
    red=lambda im:np.asarray(im.resize((620*E,260*E),Image.LANCZOS)); o={}
    on=P.kanban(3,'Reg',[1,1,1]); o['on']=red(on.img()); L=list(geo)[:9]; print('letras',len(geo)); o['off']=red(P.kanban(3,'Reg',[1e-6]*3).img()); o['on2']=red(P.kanban(3,'Reg',[1,1,1e-6]).img())
    nm=P.nome; from shapely.geometry import box as B; P.nome=lambda *a,**k:[B(-900,0,-880,60)]; o['offs']=red(P.kanban(3,'Reg',[1e-6]*3).img())
    M=[]
    for g in L: m=P.ras(g); M.append(np.stack([red(Image.fromarray((np.clip(q,0,1)*255).astype('u1'))) for q in(m,P.suave(P.dil(m,2.2),2.2))]))
    o['mas']=np.stack(M); c=lambda l:P.LG.lanterna(l).img().crop([int(v*4) for v in(270,46,350,120)]).resize((int(80*1.34*E*2),int(74*1.34*E*2)),Image.LANCZOS); o['l1']=np.asarray(c(1)); o['l0']=np.asarray(c(0)); np.savez(f,**o); return o
def luzes(t):
    a=[0,0,0]
    for i,d in enumerate((.06,0,.06)):
        u=t-GO-d
        if u>0: a[i]=cl(u/.05)*(1+.55*math.exp(-u*5))
    if t>RO+.10:   # a da direita falha no rugido, e fica com mau contato
        for x,y in((.10,.22),(.28,.33),(.42,.52),(1.32,1.36),(1.41,1.44)):
            if RO+x<t<RO+y: a[2]=.06
    return a
def tremor(t):
    y=r=0
    for i,n in enumerate(NT[:-1]): y+=mola(t,n,1.1,9,16); r+=mola(t,n,.22*(i-4)/4,8,14)
    y+=mola(t,GO,4.2,6.5,6.5); r+=mola(t,GO,.35,5,6)+mola(t,RO-.27,-.75,3.6,5); y+=mola(t,RO-.27,3.4,5,8)+mola(t,RO+.08,3.2,9,5.5); x=mola(t,RO+.08,3.4,11,5.5)
    return x,y,r
def balanco(t,i): return mola(t,GO,[5,-2.5,-5][i],1.5+.12*i,1.7)+mola(t,RO+.06,[17,13,15][i],1.25+.1*i,1.05)+(mola(t,.12,[4,-3,4][i],1.6+.1*i,2))
def ras(svg): return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{OX} {OY} {VW} {VH}" width="{PW}" height="{PH}">{svg}</svg>'.encode()))).convert('RGBA')
g_=np.random.default_rng(3); r1,r2=[np.asarray(Image.fromarray(g_.random(q).astype('f4')).resize((PW,PH),Image.BICUBIC)) for q in((237,400),(68,114))]; yy=((np.arange(PH)/E+OY)/420)[:,None]
INI,PARA=GO+.10,RO-.30
def dragao(t):
    if t<INI: return None,None
    u=lin(t,INI,PARA); e=1-(1-u)**2.0; e=.35*sm(u)+.65*e; S0=SE-60; Est.off=S0*(1-e); Est.t=t; Est.w=sm(cl(1-Est.off/230)); vel=(1-u)*1.0; Est.amp=5.5*min(1,vel*1.6); monta_cam()
    ab_fecha=.17; rug=sm(lin(t,RO-.02,RO+.10))*(1-sm(lin(t,RO+.62,RO+1.05))); arma=sm(lin(t,RO-.30,RO-.08))*(1-sm(lin(t,RO-.04,RO+.06)))
    ros=.05*math.sin(t*46)*lin(t,INI+.4,INI+.7)*(1-lin(t,RO-.1,RO)); ab=ab_fecha*(1-rug)-.36*rug+ros*.35+(.018*math.sin(t*70)*rug); ab=ab-.27*sm(lin(t,RO+.7,RO+1.1)) if t>RO+.62 else ab   # fecha rosnando, abre, volta para a pose do desenho parado
    p,d,n=loc(Est.off); lado=1 if Est.off<SV else -1; F=-d; B=n*lado; k=sm(cl(1-Est.off/120)); esc=.76*(.45+.55*lin(S0-Est.off,20,230))
    ang=math.atan2(-F[1],-F[0]); alvo=math.radians(3); 
    if lado==1: dif=(alvo-ang+math.pi)%(2*math.pi)-math.pi; ang2=ang+dif*k; X=np.array([math.cos(ang2),math.sin(ang2)]); Y=np.array([-X[1],X[0]])
    else: X=-F; Y=-B
    pf=p*(1-k)+np.array([508.,102.+1.3*math.sin(t*2.4)])*k
    av=rug; pf=pf+np.array([26*arma-20*av+1.6*math.sin(t*61)*av,8*arma-6*av+1.6*math.sin(t*53)*av]); g=math.radians(-9*arma+10*av*(1-.0)); 
    if t>=PARA-.05: c_,s_=math.cos(g),math.sin(g); X=np.array([c_*X[0]-s_*X[1],s_*X[0]+c_*X[1]]); Y=np.array([-X[1],X[0]])
    esc*=1+.07*av; vj=34*vel*min(1,(t-INI)*4)+26*av; mj=5+7*vel+7*av; pis=1 if RO+1.72<t<RO+1.83 else 0
    cab=f'<g transform="matrix({X[0]*esc:.4f} {X[1]*esc:.4f} {Y[0]*esc:.4f} {Y[1]*esc:.4f} {pf[0]:.2f} {pf[1]:.2f})">{cabeca(t,ab,mj,vj,pis)}</g>'
    # braco: desce e agarra a tabua
    a=lin(t,RO-.44,RO-.28); br=mo=''
    if a>0: q=sm(a); alt=1-q; pe=np.array([262-10*alt,140-34*alt-16*math.sin(math.pi*q)]); o0=loc(np.interp(0,[0],[0])+0)[0]; ob=np.array([252,100]); br=DR.braco([tuple(ob),tuple((ob+pe)/2+[5,-2]),tuple(pe)],11*min(1,.5+q),8*min(1,.5+q)); br=DR.ombro(t,26*av,2+5*av)+br if q>.35 else br; mo=f'<g transform="translate({pe[0]} {pe[1]+7}) scale({.78*(.6+.4*q)}) translate(-262 -150)">{DR.garra(262,150)}</g>'
    cd=cauda() if SE-Est.off>LT+2 else ''
    dr=ras(corpo()+cd+br+cab); A=np.asarray(dr,'f4')/255; A=A.copy(); cz=A[...,:3].mean(-1,keepdims=True); tex=.35+.65*k; cl_=.76+.16*max(0,1-abs(t-RO-.2)/.5)
    fo=.25+.75*k; lum=A[...,:3].mean(-1); m=1+(PM-1)*fo; fal=(np.clip((PP-.86)/.08,0,1)*np.clip((.40-lum)/.25,0,1)*.30*k)[...,None]; c=A[...,:3]*m[...,None]*(.96+.10*max(0,1-abs(t-RO-.2)/.5)); c=c*(1-fal)+np.array([.94,.89,.76])*fal; A[...,:3]=c*np.array([1.02,.995,.93]); return Image.fromarray((np.clip(A,0,1)*255).astype('u1'),'RGBA'),(ras(mo) if mo else None)
def gira(im,ang,pv,des=(0,0)):   # rotaciona em volta de pv e desloca, sem borrar demais
    c,s=math.cos(math.radians(ang)),math.sin(math.radians(ang)); x0,y0=pv; dx,dy=des; return im.transform(im.size,Image.AFFINE,(c,s,x0-c*(x0+dx)-s*(y0+dy),-s,c,y0+s*(x0+dx)-c*(y0+dy)),Image.BICUBIC)
K=None
def tabua(t):
    global K
    if K is None: K=camadas()
    lz=luzes(t); g=cl(max(lz[0],lz[1])); base=K['offs'].astype('f4'); al=base[...,3:].copy()
    com=K['off'].astype('f4')
    for i,n in enumerate(NT):
        if t>=n: m=K['mas'][i,1][...,None]/255.; base=base*(1-m)+com*m
    if g>0: cheio=K['on'].astype('f4')*cl(lz[2])+K['on2'].astype('f4')*(1-cl(lz[2])); cheio=cheio*(1+.10*max(0,lz[1]-1)); cheio[...,3]=al[...,0]; base=base*(1-g)+cheio*g
    base[...,3]=al[...,0]; im=Image.fromarray(np.clip(base,0,255).astype('u1'),'RGBA'); out=Image.new('RGBA',(PW,PH)); ox,oy=(40-OX)*E,(104-OY)*E; out.alpha_composite(im,(ox,oy))
    for i,n in enumerate(NT):   # letra vindo de frente e carimbando
        u=(t-(n-.085))/.085
        if 0<=u<1:
            m=K['mas'][i,0]; ys,xs=np.nonzero(m>20); b=[xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4]; src=K['off'].copy(); src[...,3]=m; sp=Image.fromarray(src,'RGBA').crop(b); k=1+.95*(1-u)**1.3; w,h=int(sp.width*k),int(sp.height*k); sp=sp.resize((w,h),Image.BICUBIC); sp.putalpha(sp.getchannel('A').point(lambda v:int(v*cl(.25+u)))); cx,cy=ox+(b[0]+b[2])/2,oy+(b[1]+b[3])/2; sh=Image.new('RGBA',(w+40,h+40)); sh.paste((10,2,4,255),(20,20),sp.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(2+9*(1-u))); sh.putalpha(sh.getchannel('A').point(lambda v:int(v*.5))); out.alpha_composite(sh,(max(0,int(cx-w/2)-20),max(0,int(cy-h/2)-20+int(14*(1-u))))); out.alpha_composite(sp,(max(0,int(cx-w/2)),max(0,int(cy-h/2))))
    return out,lz
def lant(t,lz,tr):
    o=Image.new('RGBA',(PW,PH))
    for i,x in enumerate((160,310,460)):
        y=134-17*abs((x-310)/268)**3+9; px,py=(x+40-OX+tr[0])*E,(y+104-OY+tr[1]+(x-310)*math.radians(tr[2]))*E; l=lz[i]; a,b=K['l0'].astype('f4'),K['l1'].astype('f4'); q=a*(1-cl(l))+b*cl(l)
        if l>1: q[...,:3]*=1+.12*(l-1)
        s=Image.fromarray(np.clip(q,0,255).astype('u1'),'RGBA'); w,h=int(80*1.34*E),int(74*1.34*E); s=s.resize((w,h),Image.LANCZOS); c=Image.new('RGBA',(w*3,h*3)); vx,vy=w+int(40*1.34*E),h+int(12*1.34*E); 
        if l>.02: hal=Image.new('RGBA',c.size,(255,150,70,0)); m=Image.new('L',c.size); m.paste(s.getchannel('A'),(w,h)); al=np.asarray(m.filter(ImageFilter.GaussianBlur(9*E)),'f4')*.55+np.asarray(m.filter(ImageFilter.GaussianBlur(20*E)),'f4')*.55; hal.putalpha(Image.fromarray(np.clip(al*min(l,1.5)*.8,0,255).astype('u1'))); c.alpha_composite(hal)
        c.alpha_composite(s,(w,h)); c=gira(c,balanco(t,i),(vx,vy)); X,Y=int(round(px-vx)),int(round(py-vy)); t_=Image.new('RGBA',(PW,PH)); t_.paste(c,(X,Y)); o.alpha_composite(t_)
    return o
def quadro(t):
    tr=tremor(t); pl,lz=tabua(t); pv=((350-OX)*E,(195-OY)*E); ent=lin(t,0,.34); de=(tr[0]*E,(tr[1]-46*(1-ent)**2.4+mola(t,.30,2.2,6,9))*E); pl=gira(pl,tr[2],pv,de); la=lant(t,lz,(tr[0],de[1]/E,tr[2])); im=Image.new('RGBA',(PW,PH)); dr,mo=dragao(t)
    if dr is not None:
        aa=dr.getchannel('A'); so=Image.new('RGBA',im.size); so.putalpha(ImageChops.multiply(pl.getchannel('A').filter(ImageFilter.GaussianBlur(8*E)).point(lambda v:int(v*.75)),aa)); s1=Image.new('RGBA',im.size); s1.putalpha(aa.filter(ImageFilter.GaussianBlur(3*E)).point(lambda v:int(v*.45))); im.alpha_composite(s1,(int(1.3*E),4*E)); im.alpha_composite(dr); im.alpha_composite(so)
    im.alpha_composite(la); im.alpha_composite(pl)
    if mo is not None: mo=gira(mo,tr[2],pv,de); s2=Image.new('RGBA',im.size); s2.putalpha(mo.getchannel('A').filter(ImageFilter.GaussianBlur(2*E)).point(lambda v:int(v*.6))); im.alpha_composite(s2,(E,3*E)); im.alpha_composite(mo)
    f=sm(ent)*(1-sm(lin(t,FIM,DUR-.03)))
    if f<1: im.putalpha(im.getchannel('A').point(lambda v:int(v*f)))
    return im
def fundo(im): g=np.linspace(0,1,im.height)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(im.height,im.width,3)).astype('u1').copy()); n.paste(im,(0,0),im); return n
if __name__=='__main__':
    if sys.argv[1]=='ver':   # folha de contato
        ts=[float(x) for x in sys.argv[2:]]; w,h=PW//2,PH//2; c=3; S=Image.new('RGB',(w*c,h*math.ceil(len(ts)/c)))
        for i,t in enumerate(ts): S.paste(fundo(quadro(t)).resize((w,h),Image.LANCZOS),((i%c)*w,(i//c)*h))
        S.save('folha.jpg',quality=88)
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('libe_q',exist_ok=True)
        for f in range(a,int(DUR*FPS),b): quadro(f/FPS).save(f'libe_q/{f:03d}.png',compress_level=1)
