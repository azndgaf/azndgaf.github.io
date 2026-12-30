# Chapa de portão com três tintas, bolada e giz. Uma textura para as duas folhas: 1,80 x 1,86 m. python3 materia.py
import sys,os; AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ+'/../../../interiores/blender/rua'); from pinta import *; import pinta
from PIL import ImageFont as IF
S='/tmp/pf/fi/'; pinta.TMP=S; L_,A=1.80,1.86; T=Tela(3600,3720,L_,A); X=T.X; Z=A-T.Y; r=lambda t,s,*a:T.ru(t,s+4100,*a); v1,v2,v3,v4=r(.9,1,4),r(.30,2,5),r(.07,3,5),r(.016,4,4); g=lambda x,z,rx,rz:np.exp(-((X-x)/rx)**2-((Z-z)/rz)**2); rg=np.random.default_rng(41)
U=X%.90; bd=np.minimum(U,.90-U)
cor=lin('8e2b22')*(.84+.26*v1[...,None])*(.94+.12*v3[...,None]); cor=mx(cor,lin('a5483a'),ss(.42,.80,.55*v1+.45*r(.5,9,3,.5,1,3.))*ss(.3,1.4,Z)*.62)   # sol desbota em cima
pin=r(.010,8,3,.6,1.,7.); H=(v2-.5)*.0011+(pin-.5)*.00005+(r(.003,7,2)-.5)*.00002; rug=.40+.16*v2+.10*(pin-.5)
# onde apanha: pé, borda, ferrolho, para-choque da bicicleta, bola
bola=[(.36,.62,.11),(.58,1.05,.11),(1.28,.48,.11),(1.46,.86,.11),(1.18,1.22,.11),(.24,.95,.11)]
mot=1.0*ss(.26,.0,Z+.14*(v3-.5))+.55*ss(.035,.0,bd)+.75*g(.84,1.0,.07,.16)+.75*g(.98,1.0,.08,.2)+.45*ss(1.80,1.86,Z)+.45*g(1.5,.34,.30,.05)+sum(.22*g(x,z,.05,.05) for x,z,_ in bola)
q=.26*v1+.30*v2+.24*v3+.10*v4+.40*np.clip(mot,0,1.3)
def cam(t,c,b,ru):
    global cor,H,rug
    e=q+.014*(r(.020,int(t*900),3)-.5)+.006*(r(.005,int(t*901),2)-.5); m=ss(t,t+.0016,e).astype(f4); so=np.clip(np.roll(1-m,3,0)-(1-m),0,1)*m; lab=np.exp(-(np.clip(t-e,0,1)/.004)**2)*(1-m)*ss(.35,.7,r(.045,int(t*907),3)); cor=mx(cor,c,m)*(1-.5*so)[...,None]; cor=mx(cor,np.clip(cor*1.2,0,1),lab*.25); H=H-m*b+lab*.00010; rug=rug*(1-m)+ru*m; return m
cam(.612,lin('5f7f86')*(.8+.35*v3[...,None]),.00016,.55); cam(.632,lin('a39a86')*(.8+.3*v3[...,None]),.00014,.68)
fr=lin('5a2f1a')*(.55+.9*v4[...,None])*(.75+.5*v3[...,None]); fr=mx(fr,lin('8a4a22'),ss(.5,.75,r(.010,12,4))*.6); fe=cam(.655,fr,.0,.90); H-=fe*(.0001+.00035*r(.0035,13,3)); H+=fe*ss(.6,.8,r(.02,14,3))*.0005
# passagem: a ferrugem anda por baixo da tinta antes de ela cair. Tinta estufada em bolha, rachada, tingida; e o fio que desce de cada ferida
hal=T.borra(fe,.030)*(1-fe); hal2=T.borra(fe,.011)*(1-fe); bo=r(.0075,51,3); bo2=r(.0030,52,2); est=ss(.10,.42,hal)*ss(.52,.66,bo)*(1-fe); est2=ss(.18,.5,hal2)*ss(.55,.68,bo2)*(1-fe); H+=est*.00085+est2*.00035
rac=np.exp(-((bo-.60)/.010)**2)*ss(.16,.45,hal)*(1-fe); cor=mx(cor,lin('4a2414'),rac*.75); H-=rac*.00020; cor=mx(cor,cor*np.array([.70,.50,.36],f4),np.clip(hal*1.9*(.45+.8*v4),0,.8)); cor=mx(cor,lin('6d351c'),np.clip(hal2*1.7*ss(.40,.62,r(.0055,53,3)),0,.75)); rug+=.22*np.clip(hal*2,0,1)
esc=np.zeros_like(fe); a=np.zeros(fe.shape[1],f4); col=ss(.60,.74,r(.0030,54,2,.5,1.,40.))
for y in range(1,fe.shape[0]): a=np.maximum(fe[y]*(1-fe[min(y+3,fe.shape[0]-1)])*col[y],a*.99905); esc[y]=a
esc=T.borra(esc,.0006)*(1-fe)*(.35+.9*r(.012,55,3,.6,.5,6.)); cor=mx(cor,lin('6a3219'),np.clip(esc*.95,0,.78)); rug+=.18*esc
# ferrugem que desce de cada ponto de solda e da borda de cima
def desce(x,z,L,w,f,s):
    global cor,rug
    c=x+.004*(r(.3,s,2)-.5); w_=w*(1+.8*np.clip((z-Z)/L,0,1)); m=np.exp(-((X-c)/w_)**2)*ss(0,.006,z-Z)*(1-ss(.3,1.,(z-Z)/L))*(.4+.9*r(.02,s+1,3,.6,.4,8.)); m=np.clip(m*f,0,.85); cor=mx(cor,cor*np.array([.62,.36,.22],f4),m); rug+=.2*m
for k in range(22): desce(rg.uniform(.03,1.77),rg.choice([1.855,1.0,1.0]),rg.uniform(.12,.65),rg.uniform(.004,.014),rg.uniform(.5,1.),200+3*k)
for k in range(9): x,z=rg.uniform(.1,1.7),rg.uniform(.4,1.6); d=np.hypot(X-x,Z-z)+.006*(v4-.5); m=ss(.010,.006,d); cor=mx(cor,fr,m); rug=np.maximum(rug,m*.9); desce(x,z,rg.uniform(.08,.3),.005,.9,300+3*k)
# a bola seca deixa o desenho dela no pó; o gol é de giz e já apagaram uma vez
for x,z,R in bola: d=np.hypot(X-x,(Z-z)*1.04); a=np.arctan2(Z-z,X-x); m=ss(R,R*.90,d)*(.30+.7*ss(R*.45,R*.95,d))*ss(.35,.62,v3+.25*(v4-.5))*(np.abs(np.sin(a*2.5+d*9))>.13); cor=mx(cor,lin('ab9478')*(.8+.4*v4[...,None]),m*.52); rug+=m*.3
im=Image.new('L',(T.w,T.h)); D=ImageDraw.Draw(im); P=lambda x,z:(x*T.px,(A-z)*T.py); lw=int(.013*T.px); [D.line([P(*a),P(*b)],fill=255,width=lw) for a,b in(((.16,.06),(.155,1.43)),((.155,1.43),(.90,1.455)),((.90,1.455),(1.635,1.42)),((1.635,1.42),(1.65,.06)))]; ft=lambda n,h:IF.truetype(UN+'../marca/letras/'+n,int(h*T.py)); D.text(P(.47,1.62),'GOL',font=ft('caveat-brush-400-normal.ttf',.17),fill=230,anchor='mm'); D.text(P(1.36,1.63),'7 x 7',font=ft('caveat-brush-400-normal.ttf',.13),fill=200,anchor='mm')
giz=T.borra(np.asarray(im).astype(f4)/255,.0012)*ss(.38,.60,r(.0030,15,3)*.6+v3*.4)*(.35+.65*ss(.35,.6,v2)); cor=mx(cor,lin('d5d0c2'),giz*.80); rug=rug*(1-giz)+.95*giz
im=Image.new('L',(T.w,T.h)); D=ImageDraw.Draw(im); D.text(P(1.58,1.66),'31',font=ft('caveat-brush-400-normal.ttf',.19),fill=255,anchor='mm'); n_=T.borra(np.asarray(im).astype(f4)/255,.0008)*(.75+.35*r(.02,16,3,.6,3.,.4)); cor=mx(cor,lin('d8cfb4'),np.clip(n_,0,1)*(1-fe)); H+=n_*.00012
ba=np.clip(ss(.24,.0,Z+.10*(v3-.5))*.8+ss(.46,.62,v2)*.14,0,1)*(.5+.6*v4); cor=mx(cor,lin('7a664c'),np.clip(ba,0,.8)); rug=np.clip(rug*(1-ba)+.93*ba,.22,.96)
salva_n(T.normal(H,1.),'T_pf_chapa_gol_normal.jpg',None,91); salva(l2s(np.clip(cor,0,1)),'T_pf_chapa_gol_cor.jpg',None,91); salva(np.stack([1-.4*ss(.0,.0006,T.borra(H,.004)-H),rug,fe*.15],-1),'T_pf_chapa_gol_orm.jpg',(1800,1860),89); salva(l2s(np.clip(cor*1.2,0,1)),'olha_gol.jpg',(900,930)); print('ok gol')
