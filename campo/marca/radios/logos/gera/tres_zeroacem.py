from materia import *; import zeroacem as Z
W,H=1600,1050
CEU=[(0,'#0b1d4a'),(.16,'#2458a8'),(.33,'#8fd0ee'),(.455,'#ffffff'),(.485,'#fdf6e6'),(.505,'#1a0b06'),(.56,'#4a1c0c'),(.70,'#b2551d'),(.84,'#f0b35c'),(.95,'#fff3cf'),(1,'#ffffff')]
FRIO=[(0,'#10131f'),(.17,'#4b5570'),(.34,'#c3cedd'),(.46,'#ffffff'),(.49,'#f3f4f8'),(.508,'#08080d'),(.60,'#33213f'),(.73,'#8d4a86'),(.86,'#f0a3b4'),(.96,'#ffe9dc'),(1,'#ffffff')]
BRASA=[(0,'#180406'),(.18,'#7a0f12'),(.34,'#f0571d'),(.46,'#ffe9a8'),(.49,'#fffbe8'),(.508,'#0a0508'),(.60,'#1f2338'),(.73,'#54638c'),(.86,'#b9c9e4'),(.96,'#ffffff'),(1,'#ffffff')]
def cromo(L,ramp,bis=15,seed=2):
    "cada letra reflete o ceu e o chao dela: horizonte torto, chanfro que inverte, fio de luz na quina"
    img=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); on=fract(H,W,seed,(180,70))
    for i,g in enumerate(L):
        m=masc(g,W,H); hu=masc(g.convex_hull if len(L)>1 else g.buffer(40).buffer(-40),W,H)>.5; top=np.where(hu.any(0),hu.argmax(0),0); bot=np.where(hu.any(0),H-1-hu[::-1].argmax(0),1)
        cols=np.flatnonzero(hu.any(0)); xs=np.arange(W); sg=24 if len(L)==1 else 1; top=nd.gaussian_filter1d(np.interp(xs,cols,top[cols]),sg); bot=nd.gaussian_filter1d(np.interp(xs,cols,bot[cols]),sg)
        t=(yy-top[None])/np.maximum(bot-top,1)[None]
        hl=g.bounds[3]-g.bounds[1]; bi=min(bis,max(4.0,hl*.052)) if len(L)>1 else bis; F2=Folha(W*2,H*2,'#000000'); F2.c.scale(2,2); F2.poe(g,'#ffffff'); e2=nd.distance_transform_edt(F2.np()[...,0]>127).astype(np.float32)/2; d=G(G(e2,1.4).reshape(H,2,W,2).mean((1,3)),1.3); alt=np.minimum(d,bi); s=G(alt,2.6); gy,gx=np.gradient(s); 
        cur=G(d,6); cy,cx=np.gradient(cur) 
        tt=.5+(t-.5)*.92+.028*np.sin(xx/83+i*1.3)+.018*on+.10*cy-.06*cx
        face=rampa(np.clip(tt,0,1),ramp)
        lum=np.clip(.5+.62*(-gy*.85-gx*.55),0,1) # luz de cima a esquerda no chanfro... gy>0 no topo
        lum=np.clip(.5+.60*(gy*.85+gx*.55),0,1)
        cha=rampa(np.clip(1-lum*.98+.02*on,0,1),[(0,'#ffffff'),(.16,'#eef5ff'),(.32,'#9fb4cf'),(.47,'#39435c'),(.62,'#0c0d16'),(.80,'#2a2233'),(.92,'#8b6a62'),(1,'#d8b9a0')])
        k=smooth(bi*.86,bi*.66,d)[...,None]; c=face*(1-k)+cha*k
        fio=np.exp(-((d-bi*.9)/1.3)**2)*smooth(.35,.75,lum); c=c+(1-c)*fio[...,None]*.95
        fi2=np.exp(-((d-bi*.9)/1.5)**2)*smooth(.55,.25,lum); c=c*(1-.8*fi2[...,None])
        img=sobre(img,m,c); A=np.maximum(A,m)
    return img,A
def estrela(img,x,y,r,rot=.12):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=xx-x,yy-y; a,b=dx*math.cos(rot)+dy*math.sin(rot),-dx*math.sin(rot)+dy*math.cos(rot)
    def ray(u,v,R,w): return np.exp(-(np.abs(v)/(w*np.clip(1-np.abs(u)/R,0.02,1)))**1.4)*(np.abs(u)<R)*np.clip(1-np.abs(u)/R,0,1)**.6
    h=ray(b,a,r,3.4)+ray(a,b,r*.72,3.0)+.7*np.exp(-(np.hypot(dx,dy)/(r*.10))**2)+.34*np.exp(-(np.hypot(dx,dy)/(r*.34))); h=np.clip(h,0,1)
    return img+(1-img)*h[...,None]
def nevoa(m,s,seed): "aerografo: spray macio com o grao da tinta"; g=G(m,s); return np.clip(g*(1+.16*ruido(H,W,1,seed)+.10*ruido(H,W,2,seed+1)),0,1)
def borracha(img,faixas,cor='#07060a',seed=3):
    "marca de pneu: risco seco com sulco, grao arrastado no sentido da corrida"
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for i,(x0,x1,y0,y1,w0,w1) in enumerate(faixas):
        k=np.clip((xx-x0)/(x1-x0),0,1); c=y0+(y1-y0)*k; w=(w0+(w1-w0)*k)/2; v=(yy-c)/w
        gr=nd.zoom(np.random.RandomState(seed+i).randn(60,14),(1,1)); vv=np.clip((v+1)/2*59,0,59); uu=np.clip(k*13,0,13); s=nd.map_coordinates(G(gr,(.7,1.2)),[vv,uu],order=1); s/=s.std()
        sulco=np.minimum.reduce([smooth(.05,.12,np.abs(v-q)) for q in (-.42,.02,.45)])
        blo=smooth(-.75,-.45,np.sin((xx+np.abs(v)*w*1.2)/(w*.30+3)))
        m=smooth(1.0,.90,np.abs(v))*(.35+.65*sulco)*(.86+.14*blo)*smooth(-1.2,.9,s+2.2*k-.9+.35*ruido(H,W,2,40+i))*(xx>x0)*(xx<x1); m*=(.35+.65*k)*smooth(x1,x1-130+60*np.sin(yy/9),xx); img=sobre(img,np.clip(m,0,1),cor)
    return img
def monta(L,ramp,fundo,halo,seed,faixas=(),bis=15,est=(),aro='#07070c',fio=None,bl=(10,16)):
    pal=U(L); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); img=fundo.copy()
    img=borracha(img,faixas,seed=seed) if faixas else img
    if halo: 
        h=nevoa(masc(pal.buffer(26),W,H),44,seed); img=sobre(img,np.clip(h*1.15,0,1)*.92,halo)
    sm=nevoa(masc(af.translate(pal,16,30).buffer(10),W,H),13,seed+5); img=sobre(img,sm*.85,'#050308')
    if fio: img=sobre(img,masc(tomba(pal.buffer(19,join_style=2,mitre_limit=2.5),*bl),W,H),fio)
    img=sobre(img,masc(tomba(pal.buffer(11,join_style=2,mitre_limit=2.5),*bl),W,H),aro)
    c,A=cromo(L,ramp,bis,seed); img=sobre(img*1.0,A,c); img=np.clip(img,0,1)
    br=np.clip(img.min(-1)-.86,0,1)/.14*A; img=img+(1-img)*np.clip(G(br,9)*.55+G(br,28)*.35,0,1)[...,None]
    for e in est: img=estrela(img,*e)
    return np.clip(img*(1+.030*ruido(H,W,1,seed+7)+.012*ruido(H,W,2,seed+8))[...,None],0,1)
def fundo(c0,c1,c2,cx,cy,r,seed):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-cx)/r,(yy-cy)/(r*.62))+.012*fract(H,W,seed,(320,150)); return rampa(np.clip(d,0,1),[(0,c0),(.45,c1),(1,c2)])
def a():
    L=encaixa(Z.r1(),95,230,W-200,H-480); f=fundo('#e6e5e2','#c3c3c4','#7f828a',900,430,1250,3); b=U(L).bounds; m=L[-1].bounds
    pe=[(-80,m[0]+150,b[3]+118,m[3]+26,16,58),(-80,m[2]-20,b[3]+175,m[3]+64,20,70)]
    return monta(L,CEU,f,None,3,pe,15,[(L[-1].bounds[2]-30,L[-1].bounds[1]+20,170),(L[5].bounds[0]+150,L[5].bounds[1]+16,80)],fio='#c8162c')
def b():
    L=encaixa(Z.r2(),90,130,W-190,H-260); f=fundo('#5a1b6e','#2a0f45','#0a0614',820,480,950,5); return monta(L,FRIO,f,'#ff3f8e',5,(),7,[(1118,268,140),(405,615,85)],bl=(7,11))
def c():
    L=encaixa(Z.r4(),190,110,W-380,H-230); f=fundo('#33323a','#1a1a1f','#09090b',900,620,1000,8); return monta(L,BRASA,f,'#ff4a12',8,(),14,[(L[-1].bounds[2]-22,L[-1].bounds[1]+22,170)])
if __name__=='__main__':
    for n,f in (('01',a), ('02',b), ('04',c)): salva(f(),f'../rascunhos/zeroacem-{n}.jpg')
