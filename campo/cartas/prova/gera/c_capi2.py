from cartas import *
from craque import reticula
import sys
pt='/tmp/g/'
def le_(): 
    a=cv2.imread('/home/claude/repo/campo/cartas/prova/capivarao-pintura.png')[...,2::-1].astype(np.float32)/255;f=cv2.imread(pt+'figura.png',0).astype(np.float32)/255
    f[:,1021:]=0
    # garça inteira: branco e bico, na mão
    z=np.zeros(f.shape,np.uint8);cv2.fillPoly(z,[(np.array(p)*16).astype(np.int32) for p in([(338,48),(343,34),(353,28.5),(364,30),(372,37),(398,44),(397,46.5),(371,43.5),(368,50),(367,72),(354,98),(338,117),(325,120),(312,118),(296,116),(280,127),(271.5,124),(282,106),(290,88),(305,71),(325,57),(342,57)],)],1,cv2.LINE_AA,4)
    f[:112]=0;br=(a.min(-1)>.50)|(z>0);f[25:130,268:402]=np.maximum(f[25:130,268:402]*0,(z[25:130,268:402]>0)*1.)
    for x in((312.5,117,314.5,160),(324.5,117,330,158)): 
        q=np.zeros(f.shape,np.uint8);cv2.line(q,(int(x[0]*16),int(x[1]*16)),(int(x[2]*16),int(x[3]*16)),1,4,cv2.LINE_AA,4);f=np.maximum(f,q)
    return a,f
def imprime4(img,papel='f2e8d2',p=6.6,forca=.36,desl=((3,-2),(-3,2),(1,3)),sd=3):
    """quatro chapas de ofsete: cada cor na sua inclinação e um fio fora do lugar"""
    c=1-np.clip(img,0,1);k=np.clip((c.min(-1)-.25)/.75,0,1)*.92;cmy=(c-k[...,None])/(1-k[...,None]+1e-4);pl=[]
    for i,(ang,d) in enumerate(((15,desl[0]),(75,desl[1]),(0,desl[2]))):
        t=np.roll(cmy[...,i],(d[1],d[0]),(0,1));pl.append(mi(t,reticula(t,p,ang,X,Y),forca))
    kk=mi(k,reticula(k,p,45,X,Y),forca*.8);r=np.ones((CH,CW,3),np.float32)*hx(papel);tin=[hx('10a3c9'),hx('d8307c'),hx('f7d613')]
    ent=1-.07*np.clip(ruido(CH,CW,3,sd),0,3)-.05*np.clip(ruido(CH,CW,50,sd+1),0,3)
    ideal=np.clip(1-c,0,1);r2=ideal*hx(papel)
    for i in range(3): r=r*(1-(np.clip(pl[i],0,1)*ent)[...,None]*(1-tin[i]))
    r=r*(1-(np.clip(kk,0,1)*ent*.94)[...,None]*(1-hx('16151a')))
    r=mi(r2*(1+(bl(r,.1)-bl(r,6))),r,.36);return np.clip(bl(r,.55)*(1+.018*ruido(CH,CW,1.6,sd+5))[...,None],0,1)
def ret(x0,y0,x1,y1,r): qx,qy=np.abs(X-(x0+x1)/2)-(x1-x0)/2+r,np.abs(Y-(y0+y1)/2)-(y1-y0)/2+r;return -(np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-r)
def rua(sd):
    a=np.ones((CH,CW,3),np.float32)*hx('26292a');g=ruido(CH,CW,3.4,sd);a=sup(a,hx('5e6059'),np.clip((g-1.25)*3,0,1)*.8);a=sup(a,hx('0f1112'),np.clip((-ruido(CH,CW,5,sd+1)-1.2)*3,0,1)*.7);a=sup(a,hx('a79f8a'),np.clip((ruido(CH,CW,2.6,sd+2)-2.35)*4,0,1));r=np.random.default_rng(sd)
    def tr(c):
        c.set_source_rgba(1,1,1,1)
        for q in range(6):
            x,y,an=r.uniform(0,CW),r.uniform(0,CH),r.uniform(0,6.3);c.move_to(x,y)
            for k in range(30): an+=r.normal(0,.5);x+=np.cos(an)*22;y+=np.sin(an)*22;c.line_to(x,y)
            c.set_line_width(3);c.stroke()
    return sup(a,hx('0b0c0d'),desenha(tr))
def faixa(img,d,m0=26,m1=40):
    per=np.where(np.abs((X-756)/680)>np.abs((Y-1056)/980),Y,X);f=np.clip(d-m0+.5,0,1)*np.clip(m1-d+.5,0,1)*(((per+37)%150)<104);return sup(img,hx('f0b323'),gasta(f,11,.7))
def bueiro(img,cx,cy,R,num=None):
    D=np.hypot(X-cx,Y-cy);an=np.arctan2(Y-cy,X-cx);g=lambda q,w:np.clip(w-np.abs(q)+.5,0,1);img=sup(img,hx('0f1112'),np.clip(R+7-D,0,1));img=sup(img,hx('e9dfc6'),np.clip(R-D,0,1));t=np.maximum.reduce([g(D-.93*R,.022*R),g(D-.68*R,.022*R),np.clip((np.sin(an*30)-.05)*8,0,1)*np.clip(D-.74*R,0,1)*np.clip(.87*R-D,0,1)])
    t=np.maximum(t,texto(num,cx,cy+2,'staatliches-400-normal',R*1.02) if num else desenha(lambda c:(c.set_source_rgba(1,1,1,1),guarda(c,cx-.02*R,cy+.03*R,R/132.,.35))));return sup(img,hx('1a1c1d'),t)
def frente():
    a,f=le_();e=1.375;x0,y0=122,142;ox=122 # a pintura na carta
    M=np.array([[e,0,x0-ox*e],[0,e,y0]],np.float32);A=cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);A=A+.55*(A-bl(A,1.6));A=A*(1+.022*ruido(CH,CW,2.2,8)+.016*ruido(CH,CW,5,9))[...,None];FI=bl(cv2.warpAffine(f,M,(CW,CH),flags=cv2.INTER_LINEAR),.8)
    # cor da casa: sombra mais funda, laranja do poste mais quente
    lm=A.mean(-1,keepdims=True);A=np.clip(lm+(A-lm)*1.22,0,1);A=np.clip(A*1.20-.015,0,1)**.84
    pd=ret(46,46,CW-46,CH-46,58);img=np.ones((CH,CW,3),np.float32);rr=rua(1);rr=faixa(rr,pd)
    # buraco na rua, impresso em três degraus
    yt=y0+128*e;j=ret(118,yt,CW-118,1222,150)+15*ruido(CH,CW,85,41)+8*ruido(CH,CW,26,42)+4*ruido(CH,CW,8,43)
    q=j+9*ruido(CH,CW,12,44);rr=sup(rr,hx('7d7c72'),np.clip(q+34,0,1));rr=sup(rr,hx('b9b19b'),np.clip(q+34,0,1)*np.clip((ruido(CH,CW,4,45)-.7)*3,0,1));rr=sup(rr,hx('3d3e3b'),np.clip(q+15,0,1));rr=sup(rr,hx('0d0e0f'),np.clip(j+5,0,1))
    dn=np.clip(j,0,1);som=.62*np.exp(-np.clip(j+6*0,0,None)/20)*np.clip(1.15-(Y-yt)/900,.3,1);c=rr*(1-dn[...,None])+A*(1-som[...,None])*dn[...,None]
    pop=FI*(Y<yt+150)*(X>140)*(X<740);sm=bl(np.roll(pop,(10,9),(0,1)),5)*(1-dn)*.75;c=c*(1-sm[...,None]);co=contorno((pop>.5).astype(np.float32),4)*(1-dn);c=sup(c,hx('121314'),co*.9);c=sup(c,A,np.maximum(pop,0))
    # nome
    n1=texto('CAPIVARÃO',756,1478,'staatliches-400-normal',400,larg=1230);c=sup(c,hx('0c0d0e'),np.roll(n1,(9,9),(0,1)));c=sup(c,hx('f1e7cf'),gasta(n1,21,.62))
    n2=texto('da Marginal',1012,1733,'shrikhand-400-normal',122,ang=3);c=sup(c,hx('0c0d0e'),contorno(n2,10));c=sup(c,hx('0c0d0e'),np.roll(contorno(n2,10),(7,6),(0,1)));c=sup(c,hx('f5b324'),n2)
    g1=desenha(lambda k:[(k.set_source_rgba(1,1,1,1),guarda(k,166+i*92,1762,.80,.30+.1*((i*7)%3-1),i<4)) for i in range(5)]);c=sup(c,hx('f1e7cf'),g1)
    fi=(np.abs(Y-1868)<3)&(X>124)&(X<CW-124);c=np.where(fi[...,None],hx('f0b323'),c)
    c=sup(c,hx('f1e7cf'),texto('mora no rio · pesa três caçambas · tem preferência',756,1932,'saira-condensed-700-normal',62,larg=1240))
    c=bueiro(c,1326,206,108,'23');pi=np.clip(pd+3*ruido(CH,CW,5,60)*.3,0,1);img=c*pi[...,None]+img*(1-pi[...,None])
    holo=dn*(1-FI);ag=np.clip((Y-(y0+600*e))/60,0,1);holo=holo*(1-.35*ag)*(np.hypot(X-1326,Y-206)>118)
    return img,bl(holo.astype(np.float32),1.),dn*(1-FI)
def verso():
    a,f=le_();pd=ret(46,46,CW-46,CH-46,58);c=faixa(rua(23),pd);T=lambda t,x,y,fn,z,cor,**k:sup(c,hx(cor),texto(t,x,y,fn,z,**k));cr,am='f1e7cf','f5b324'
    t1=texto('BICHOS DA GAROA',756,232,'staatliches-400-normal',230,larg=1190);c=sup(c,hx('0c0d0e'),np.roll(t1,(7,7),(0,1)));c=sup(c,hx(am),gasta(t1,51,.55))
    # quem vira quem: a escada cresce na letra
    c=T('quem vira quem',140,398,'shrikhand-400-normal',72,cr,anc='lm',ang=0)
    for y,n,s,z,zs in((500,'Capivarinha do Canal','cabe na mochila',70,60),(690,'Capivara de Respeito','não cabe no elevador',104,72),(905,'Capivarão da Marginal','não cabe na notícia',146,86)):
        c=T(n,140,y,'saira-condensed-800-normal',z,cr,anc='lm',**(dict(larg=1230) if z==146 else {}));c=T(s,140,y+z*.46+zs*.62,'caveat-700-normal',zs,am,anc='lm')
    # faixa pintada: a água do rio e o que ele deixou passar
    e=1.30;y0,y1=1128,1268;M=np.array([[e,0,40],[0,e,y0-672*e]],np.float32);A=cv2.warpAffine(a,M,(CW,CH),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE);A=np.clip(A*1.12,0,1)**.9;j=ret(118,y0,CW-118,y1,40)+10*ruido(CH,CW,60,71)+5*ruido(CH,CW,14,72);q=j+7*ruido(CH,CW,10,73);c=sup(c,hx('7d7c72'),np.clip(q+24,0,1));c=sup(c,hx('0d0e0f'),np.clip(j+5,0,1));c=sup(c,A*(1-.5*np.exp(-np.clip(j,0,None)/16))[...,None],np.clip(j,0,1))
    y=1372
    for h,l in(('SE ENCONTRAR','Desligue o farol, baixe o vidro e peça desculpa.'),('O PNEU','É de caminhão. O caminhão não foi buscar.'),('A GARÇA','Está em horário de trabalho.')):
        c=T(h,140,y,'staatliches-400-normal',86,am,anc='lm');c=T(l,140,y+74,'saira-condensed-600-normal',68,cr,anc='lm');y+=186
    c=bueiro(c,1290,1862,98);c=T('Editora Garoa · 23 de 60',140,1965,'saira-condensed-600-normal',46,'b9b19b',anc='lm');pi=np.clip(pd+ruido(CH,CW,5,60),0,1);return c*pi[...,None]+(1-pi[...,None])
if __name__=='__main__':
    i,h,_=frente();v=verso();grava(pt+'frente_limpa.png',i);grava(pt+'frente.png',imprime4(i));grava(pt+'verso.png',imprime4(v,sd=13));cv2.imwrite(pt+'holo.png',(h*255).astype(np.uint8))
    r=lambda n:cv2.resize(cv2.imread(pt+n+'.png'),(1000,1397),interpolation=cv2.INTER_AREA);cv2.imwrite(pt+'v.png',np.hstack([r('frente'),r('verso')]))
