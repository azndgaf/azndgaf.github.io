# Um registro por trecho: extensão, quem é dono da calçada, e o que aconteceu no chão
import os,sys; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../interiores/blender/rua'); from pinta import *
def pecas(c,x0,s0,tx,ts,sem,sobe=.0035,tomba=.008):   # cada peça com altura, inclinação, tom e sorte
    X,S=c['X'],c['Y']; i,j=np.floor((X-x0)/tx).astype(np.int32),np.floor((S-s0)/ts).astype(np.int32); u,v=(X-x0)/tx-i,(S-s0)/ts-j; k=((i+40)*131+(j+40)*17)%4096; q=np.random.default_rng(sem).random((6,4096)).astype(f4); e=np.minimum(np.minimum(u,1-u)*tx,np.minimum(v,1-v)*ts); h=(q[0][k]-.5)*sobe*2+((u-.5)*(q[1][k]-.5)+(v-.5)*(q[2][k]-.5))*tomba; return dict(i=i,j=j,u=u,v=v,k=k,e=e,h=h,q=q,tom=q[3][k],sorte=q[4][k])
def ramo():   # maço de lavanda amarrado, desenho nosso
    n=512; im=Image.new('L',(n,n)); d=ImageDraw.Draw(im)
    for a,L in((0,.84),(-.30,.72),(.30,.72),(-.62,.56),(.62,.56)):
        f=lambda t:(n*(.5+np.sin(a)*t**1.5*.62),n*(.93-t*L)); d.line([f(t) for t in np.linspace(0,1,30)],fill=255,width=7)
        for i in range(7):
            t=.52+.48*i/6; x,y=f(t); r=n*.021*(1.2-.6*(t-.52)/.48); [d.ellipse([x+s_*r*1.15-r*.95,y-r*1.25,x+s_*r*1.15+r*.95,y+r*.85],fill=255) for s_ in(-1,1)]; i==6 and d.ellipse([x-r*.8,y-r*2.6,x+r*.8,y-r*.4],fill=255)
    d.line([(n*.455,n*.735),(n*.545,n*.735)],fill=0,width=9); return np.asarray(im).astype(f4)/255
RAMO=ramo()
def alfazema(c):   # ladrilho hidráulico creme de 20, com o ramo lilás numa peça a cada tantas; gasto na porta
    X,Y,v1,v2,v3,v4,r=[c[k] for k in('X','Y','v1','v2','v3','v4','r')]; A=pecas(c,.02,.01,.20,.20,31); jA=ss(.0032,.0010,A['e']-.0015*(v4-.5)); pm=((A['i']*2+A['j']*3)%7==0); g=A['k']%4; u,v=A['u']-.5,A['v']-.5; a=g*np.pi/2; uu=u*np.cos(a)-v*np.sin(a)+.5; vv=u*np.sin(a)+v*np.cos(a)+.5; m=cv2.remap(RAMO,(uu*511).astype(f4),(vv*511).astype(f4),cv2.INTER_LINEAR)*pm; de=np.maximum(np.abs(u),np.abs(v)); fi=ss(.455,.445,de)*ss(.415,.425,de)*pm; cam=np.exp(-((X-4.28)/.75)**2)*.55+.45*np.exp(-((Y-1.05)/.45)**2); gas=ss(.40,.72,.55*v2+.35*v3+.35*cam); m=np.maximum(m,fi)*(1-.72*gas)
    co=lin('b9ae98')*(.74+.36*A['tom'][...,None])*(.86+.2*v2[...,None]); co=mx(co,lin('655478')*(.8+.4*v3[...,None]),m*.9); co=mx(co,lin('8f887b')*c['lum'],gas*.35); co=mx(co,lin('2a241d'),jA*.85); H=A['h']-jA*.0045+(v4-.5)*.0010+(v1-.5)*.010+(v2-.5)*.003
    qb=(A['q'][2][A['k']]>.94); an=A['q'][1][A['k']]*6.28; dq=u*np.cos(an)+v*np.sin(an)+(v3-.5)*.10; tq=np.where(qb,ss(.014,.003,np.abs(dq)),0); H-=tq*.004; co=co*(1-.65*tq)[...,None]; solta=(A['sorte']>.965); H+=solta*(u*.018+.003); fal=(A['sorte']<.018); H=np.where(fal,-.014+(v4-.5)*.008,H); co=np.where(fal[...,None],lin('4d3d2c')*(.5+.9*v4[...,None]),co); return dict(h=H,c=co,r=.60+.12*gas)
def vala(x0,x1,s0,s1,sem,cor_='8e8a80',fundo=.006):   # a companhia de água quebrou e remendou de cimento
    def f(c,H,co,ru,me):
        X,Y,v2,v3,r=c['X'],c['Y'],c['v2'],c['v3'],c['r']; d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-s0,s1-Y))+.016*(r(.17,sem,4)-.5)*2; m=ss(-.002,.003,d); ris=(r(.02,sem+1,3,.6,7.,.6)-.5)*.0028; h=.002-fundo*np.exp(-((d-.30)/.18)**2)+(v3-.5)*.004+ris+(c['v1']-.5)*.010; H=H*(1-m)+h*m; co=mx(co,lin(cor_)*c['lum']*(.62+.34*v2[...,None]),m); return H,co,ru*(1-m)+.80*m,me
    return f
def tampa(x,s,w,h,txt,sem=0):   # tampa de ferro retangular com letra em relevo, moldura e canto gasto
    def f(c,H,co,ru,me):
        X,Y,v3,v4,T=c['X'],c['Y'],c['v3'],c['v4'],c['T']; q=np.maximum(np.abs(X-x)-w,np.abs(Y-s)-h); d=ss(.002,-.002,q); fr=ss(-.018,-.015,q)*ss(-.009,-.012,q); im=Image.new('L',(T.w,T.h)); from trechos import FT; ImageDraw.Draw(im).text(((x+.5-T.ox)*T.px,s*T.py),txt,font=ImageFont.truetype(FT,int(min(h*.55,w*2.6/len(txt))*T.py)),fill=255,anchor='mm'); lt=np.asarray(im).astype(f4)/255; xa=ss(.32,.22,np.abs(((X+Y)*26)%1-.5))*.0+ss(.30,.18,np.maximum(np.abs((X*34)%1-.5),np.abs((Y*34)%1-.5)))*ss(-.030,-.034,q)*(1-ss(0,.3,cv2.GaussianBlur(lt,(0,0),9)*4)); h_=-.003+xa*.0022+lt*.003-fr*.012; cf=mx(np.broadcast_to(lin('2c2521'),co.shape),lin('4a4744'),np.clip((xa+lt)*.8,0,1)); cf=mx(cf,lin('3d2212'),ss(.42,.75,v3)*.6)*(1-.7*fr)[...,None]; return H*(1-d)+h_*d,mx(co,cf,d),ru*(1-d)+(.55+.2*v3)*d,np.maximum(me,d*.8)
    return f
FT='/home/claude/azndgaf.github.io/campo/marca/letras/archivo-800-normal.ttf'
def hidrometro(x,s): return tampa(x,s,.16,.12,'ÁGUA')
def faixa(x0,x1,y,larg=.12,sem=51):   # tracejado comido pelo pneu
    def f(c,H,co,ru,me,gr):
        X,Y,v3,r=c['X'],c['Y'],c['v3'],c['r']; q=ss(0,.004,np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y,y+larg-Y))+.004*(v3-.5)); come=ss(.34,.60,.45*c['h']+.30*v3+.25*r(.35,sem,4)); t=q*(1-.92*come); return H+t*.0011,mx(co,lin('aaa695')*(.75+.3*v3[...,None]),t),ru*(1-t)+t*2.6,me,gr*(1-.5*t)
    return f
def bueiro(x,y,R=.32,txt='AE'):   # tampa redonda de ferro
    def f(c,H,co,ru,me,gr):
        X,Y,v3,b=c['X'],c['Y'],c['v3'],c['b']; d=np.hypot(X-x,Y-y); col=ss(R+.30,R+.28,d+.03*(v3-.5)); H=H*(1-col)+col*(H*.4-.004); co=mx(co,lin('55524c')*(.6+.6*b[...,None]),col*.85); fe=ss(R+.05,R+.045,d); cel=.036; gu,gv=(X-x)*np.cos(.7)+(Y-y)*np.sin(.7),-(X-x)*np.sin(.7)+(Y-y)*np.cos(.7); iu,iv=np.floor(gu/cel),np.floor(gv/cel); fu,fv=gu/cel-iu-.5,gv/cel-iv-.5; p=(iu+iv)%2==0; da=ss(.40,.30,np.maximum(np.abs(np.where(p,fu,fv)),np.abs(np.where(p,fv,fu))*1.7))*ss(R-.05,R-.06,d); da=np.maximum(da,ss(R-.035,R-.030,d)*ss(R-.008,R-.012,d)); vo=ss(R,R+.003,d)*ss(R+.016,R+.012,d); gst=np.exp(-((gv-.05)/.16)**2)*.55+.25*v3; h=-.010+da*.0055*(1-.5*gst)-vo*.022; cf=mx(np.broadcast_to(lin('2c2521'),co.shape),lin('4a4744'),np.clip(da*gst*1.7,0,1)); cf=mx(cf,lin('2e1a0f'),ss(.35,.85,v3)*.6*(1-da*gst))*(1-.75*vo)[...,None]; return H*(1-fe)+h*fe,mx(co,cf,fe),ru*(1-fe)+.5*fe*3.2,np.maximum(me,fe*.85),gr*(1-fe)+.3*fe
    return f
TR_={1:dict(nome='alfazema',x=(0.,8.15),donos=[(0.,8.15,alfazema)],extra=[vala(5.55,6.20,.0,2.02,61),hidrometro(5.88,.42),tampa(1.35,1.62,.24,.17,'LINHA CRUZADA')],remendos=[(5.35,6.45,-.1,3.1,.02,.60,31,-.006),(1.2,2.6,3.4,4.5,-.03,.5,32,.005)],pista=[faixa(2.2,4.2,3.35),bueiro(7.0,4.9)])}
