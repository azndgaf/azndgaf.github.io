from materia import *; import matadouro as M
W,H=1600,1250
def nanquim(g,seed,amp=1.0):
    "bico de pena: borda que come o papel, traco com falha"
    m=masc(g,W,H); n=ruido(H,W,3,seed)*.6+ruido(H,W,7,seed+1)*.5; return smooth(.40,.60,G(m,1.1)+n*.055*amp)
def xerox(m,seed): 
    "copia da copia: poeira, faixa do tambor, preto que nao fecha"
    yy,xx=np.mgrid[0:H,0:W]; n=fract(H,W,seed,(120,40,12,4)); buraco=smooth(1.7,2.5,n)*.8; po=smooth(3.55,3.9,ruido(H,W,2,seed+2))*.7; fx=.04*np.sin(yy/3.1+np.sin(yy/47)*3)+.05*ruido(H,W,1,seed+3); return np.clip(m*(1-buraco)+po*(1-m)+fx*.6,0,1)
def a():
    g=encaixa(M.r1(),110,60,W-220,H-120); m=nanquim(U(g),3); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    n=fract(H,W,4,(6,3))*.25; base=rampa(np.clip(.5+.17*n+.35*(np.hypot(xx-W/2,(yy-H/2)*1.2)/900-.5),0,1),[(0,'#1a1412'),(.5,'#0f0b0b'),(1,'#050404')])
    osso=rampa(np.clip(.5+.22*fract(H,W,9,(90,30,8,3))-.25*(yy/H-.5),0,1),[(0,'#8d7a5c'),(.45,'#cfc0a0'),(1,'#f1e8d2')])
    d=nd.distance_transform_edt(m>.5); s=G(np.minimum(d,9),1.2); gy,gx=np.gradient(s); luz=1+.42*(gy*.8+gx*.5); fend=1-.45*smooth(1.9,2.3,G(nd.zoom(np.random.RandomState(6).randn(H//3+1,W//40+1),(3,40),order=1)[:H,:W],(.8,2))/.62)*(d>2)
    img=sobre(base,G(m,16)*.35,'#3a0d0a'); img=sobre(img,m,osso*(luz*fend)[...,None]); return np.clip(img*(1+.03*ruido(H,W,1,2))[...,None],0,1)
def b():
    g=encaixa(M.r2(),70,120,W-140,H-250); m=xerox(nanquim(U(g),5,1.5),7); c=rgb('#0a0a0b'); k=rgb('#e9e7e1'); return np.clip(c+(k-c)*m[...,None],0,1)
def c():
    g=encaixa(M.r3(),110,90,W-220,H-180); L,tr,s6,ga=g; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); n=fract(H,W,12)
    img=np.ones((H,W,3),np.float32)*rgb('#d9d3c4'); img*=(1+.008*fract(H,W,12,(14,5,2))+.015*ruido(H,W,1,3))[...,None]
    ml=nanquim(U(L,tr,ga),8,1.2)*(1-smooth(1.9,2.6,fract(H,W,14,(50,16,5)))*.7); m6=nanquim(s6,9,1.2)*(1-smooth(1.5,2.4,fract(H,W,21,(40,12,4)))*.75)
    # o vermelho escorreu e foi enxugado com pano
    pano=np.zeros((H,W),np.float32); r=np.random.RandomState(6)
    st=nd.zoom(r.randn(90,9),(H/90,W/9),order=1)[:H,:W]; b=s6.bounds; e=smooth(b[1]-40,b[1]+60,yy)*smooth(b[3]+60,b[3]-60,yy)*smooth(b[0]-240,b[0]+60,xx)*smooth(b[2]+260,b[2]-20,xx); pano=smooth(.1,1.5,st+.5*n)*e*.42
    img=sobre(img,m6*(.93+.05*n.clip(-1,1)),'#9d1512'); img=sobre(img,ml,'#12100f'); v=1-.22*(np.hypot(xx-W/2,yy-H/2)/1000)**2; return np.clip(img*v[...,None],0,1)
if __name__=='__main__':
    for n,f in (('01',a), ('02',b), ('03',c)): salva(f(),f'../rascunhos/matadouro-{n}.jpg')
