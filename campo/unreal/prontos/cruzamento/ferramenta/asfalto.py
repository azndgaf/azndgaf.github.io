# Mapas do asfalto e da tinta, dois quadrados (oeste e leste). Distância em vez de desenho: 12,5 mm por ponto e borda nítida a 60 cm. python3 asfalto.py
from planta import *; from PIL import Image,ImageDraw,ImageFont; from scipy.spatial import Voronoi
S=os.path.join(AQ,'..'); N=8192; u8=lambda a:(np.clip(a,0,1)*255+.5).astype(np.uint8); red=lambda a,n=4096:cv2.resize(a.astype(f4),(n,n),interpolation=cv2.INTER_AREA); sg=lambda d:u8(.5+d/.16); png=lambda n,a:cv2.imwrite(f'{S}/{n}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,9])
BR,AM,CI=[deitado(triangulos('pintura',(m,)))[:,:,[0,2]] for m in('M_pintura_branca','M_pintura_amarela','M_pintura_ciclovia')]
deg=lambda a,k:(np.round(u8(a)/k)*k).astype(np.uint8); L=[]; pich=[]; r=np.random.default_rng(5)
for k,(a,b,t,g) in enumerate([((-46,-13.9),(-9.5,-15.6),.09,8),((-9.6,-10.4),(9.8,-13.2),.07,7),((10.5,-16.2),(56,-14.2),.07,10),((-46,-30.6),(-3,-30.7),.07,9),((-2.5,-27.6),(16,-28.9),.08,7),((17,-33.9),(56,-33.6),.06,9),((-4.6,4),(-3.7,-9.4),.09,4),((6.9,4),(6.1,-11.8),.08,5),((-.2,-47.3),(-1.6,-36.6),.10,4),((5.6,-47.3),(5.4,-37.4),.10,4),((-.3,-20.4),(-1.6,-35.6),.08,6),((12.5,-10.0),(11.2,-20.4),.14,4),((-19.6,-9.9),(-18.4,-21.0),.15,4),((13.4,-25.4),(14.8,-36.4),.14,5),((-34.2,-10.2),(-33.1,-21.3),.13,4),((-29.6,-26.),(-28.8,-37.2),.12,4),((28.6,-9.),(29.9,-20.4),.14,4),((36.9,-24.4),(36.1,-35.9),.13,4),((44.3,-9),(44.9,-20.),.12,3),((-8.8,-24.9),(8.8,-19.8),.12,6)]):
    q=anda(a,b,1+k,t,int(40+np.hypot(b[0]-a[0],b[1]-a[1])*3),g); L+=q
    if k in(0,3,8,11,16): pich.append(q[0])
for cx,cz,a,b in JACARE:      # couro de jacaré: onde o ônibus freia e onde a base cedeu
    q=r.random((int(a*b*4*85),2))*2-1; vo=Voronoi(q*[a*1.4,b*1.4]+[cx,cz])
    for i,j in vo.ridge_vertices:
        if i>=0 and j>=0:
            p,w=vo.vertices[i],vo.vertices[j]; m=(p+w)/2; e=((m[0]-cx)/a)**2+((m[1]-cz)/b)**2
            if e<1.15 and r.random()>.75*ss(.45,1.15,e): L.append(np.array([p,w]))
z=lambda x,d:eixo(x)+d/COS
for k,(x0,x1,d,t) in enumerate([(-46,56,11.45,.0022),(-46,-7.,5.5,.0018),(9.,56,8.6,.0018),(-46,56,-11.3,.0022),(-46,-6,-5.5,.0018),(8,56,-8.5,.0018),(-7.1,8.1,13.9,.004),(-3.2,8.7,-13.95,.004)]):      # emenda entre faixas recapeadas: algumas seladas, todas abrem
    q=anda((x0,z(x0,d)),(x1,z(x1,d)),100+k,t,int((x1-x0)*4),0)[0]; L.append(q); pich+=[q] if k in(0,3,6,7) else []
L.append(anda((.35,4),(.7,-9.2),110,.01,60,0)[0])
def legenda(W,txt,cx,cz,comp,larg,giro):      # letra alongada, para ler do volante
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',400); b=f.getbbox(txt); im=Image.new('L',(b[2]-b[0]+40,b[3]-b[1]+40)); ImageDraw.Draw(im).text((20-b[0],20-b[1]),txt,font=f,fill=255); a=np.rot90(np.asarray(im.resize((int(larg*W.e),int(comp*W.e)),Image.LANCZOS)),giro); h,w=a.shape; x=int((cx-W.x0)*W.e-w/2)+W.b; y=int((cz-Z0)*W.e-h/2)+W.b
    if x>=0 and x+w<=W.m.shape[1]: W.m[y:y+h,x:x+w]=np.maximum(W.m[y:y+h,x:x+w],a)
for nome,x0 in zip(('oeste','leste'),QX):
    T={k:Mapa(N,x0,24) for k in('W','Y','V','T','P','R')}; B=T['W'].b; zn=red(nuvem(T['W'].X[:,::4],T['W'].Z[::4],.5,21,5).repeat(4,0).repeat(4,1)); torto=lambda d,a:d+a*(zn-.5)
    for t in BR: T['W'].poli(t)
    for t in AM: T['Y'].poli(t)
    for t in CI: T['V'].poli(t)
    for cx,d,g in((-17.6,12.95,3),(23.2,-12.95,1),(37.4,12.95,3),(-38.4+9,-12.95,1)): legenda(T['W'],'ÔNIBUS',cx,z(cx,d),1.9,2.1,g)
    for s in(-1,1):      # amarela do lado do canteiro
        for a,b in((-46.3,-40.6),(-34.2,-10.6),(14.4,43.9),(50.6,56.3)): T['Y'].poli([(a,z(a,s*2.12-.05)),(b,z(b,s*2.12-.05)),(b,z(b,s*2.12+.05)),(a,z(a,s*2.12+.05))])
    [T['T'].linha(q) for q in L]; [T['P'].linha(q) for q in pich]; [T['R'].caixa(a,b,c,d,255,g) for a,b,c,d,g,_,_ in REMENDOS]
    dW,dY,dV,dR=[red(T[k].sinal()) for k in('W','Y','V','R')]; dT,dP=[red(T[k].dist()) for k in('T','P')]; del T
    png(f'M_cruz_{nome}_tinta',np.dstack([sg(dV),sg(dY),sg(dW)])); png(f'M_cruz_{nome}_dano',np.dstack([sg(torto(dR,.030)),u8(1-np.clip(torto(dP,.05)/.10,0,1)),u8(1-np.clip(dT/.06,0,1))]))
# ------------------------------------------------ trato, relevo e água, na grade geral
M=Mapa(2048,QX[0],0,LADO*2); X,Z=M.X,M.Z; D=d_(X,Z); a1,a2=nuvem(X,Z,2.4,31),nuvem(X,Z,.7,32); g=lambda d,w:np.exp(-(d/w)**2); tr=np.zeros(NG,f4); ol=np.zeros(NG,f4); ond=.10*(a1-.5); sdp=np.load(f'{GUARDA}/campo.npz')['sd']; yp=np.load(f'{GUARDA}/campo.npz')['yp']
for s in(-1,1):
    for c in CENTROS:
        for o in(-.80,.80): tr=np.maximum(tr,g(D-s*c-o-ond,.24 if c<12.5 else .30))
        ol=np.maximum(ol,g(D-s*c-ond*1.4,.26 if c<12.5 else .42)*(.45 if c<12.5 else 1.))
N_=ss(-40,-36,Z); xa=lambda c:c*(1-.12*(1-ss(-40,-8,Z)))+2.6*(1-ss(-44,-8,Z)); dA=np.maximum(ss(-10.,-8.5,Z),1-ss(-38,-36.5,Z)); meio=1-ss(9.,12.,np.abs(X-1.5))
for c in(-4.7,-1.6,2.9,6.2):
    for o in(-.75,.75): tr=np.maximum(tr,g(X-xa(c)-o-ond,.24)*.8*meio)
for cx,cz,rr in((12.2,-5.6,6.6),(-11.4,-6.2,6.6),(12.6,-40.4,6.6),(-7.8,-40.6,6.6)):      # quem vira a esquina
    for o in(-.75,.75): tr=np.maximum(tr,g(np.hypot(X-cx,Z-cz)-rr-o,.26)*.75)
fila=lambda x,p,s:ss(p-26,p-3,x)*(x<p) if s>0 else ss(p+26,p+3,x)*(x>p); F=np.where(D>0,np.maximum(fila(X,RET['leste1'],1),fila(X,RET['leste0'],1)),np.maximum(fila(X,RET['oeste1'],-1),fila(X,RET['oeste0'],-1))); F=np.maximum(F,(D>0)*fila(X,43.2,1)); F=np.maximum(F,(D<0)*fila(X,-33.6,-1)); ol=ol*(.10+.90*F)*ss(.25,.62,.5*a1+.5*a2+.18*(ol>.6)); ol=np.maximum(ol,g(X-4.4,.35)*ss(2.,4.,Z)*ss(.3,.6,a2)*.7); ol=np.maximum(ol,g(X-.4,.35)*ss(-46.4,-47.2,Z)*ss(.3,.6,a2)*.7)
pin=np.random.default_rng(8); ol=ol.astype(f4)
for k in range(620):      # pingo solto de óleo
    c=CENTROS[3] if pin.random()<.6 else CENTROS[pin.integers(3)]; s=pin.choice([-1,1]); p=pin.choice([RET['leste1'],RET['leste0'],43.2] if s>0 else [RET['oeste1'],RET['oeste0'],-33.6]); x=p-s*abs(pin.normal(0,8)); q=(np.array([x,z(x,s*c)+pin.normal(0,.35)])-[QX[0],Z0])*M.e*16; cv2.circle(ol,tuple(q.astype(int).tolist()),int(pin.uniform(.012,.07)*M.e*16),float(pin.uniform(.4,1)),-1,cv2.LINE_AA,4)
velho=.5+.35*(a1-.5)+.10*(D>0)-.12*((D>8.6)&(D<11.45)&(X>9))+.10*((D<-8.5)&(D>-11.3)&(X>8))-.10*((D>1.9)&(D<5.5)&(X<-7)); hh=-7.*tr*(.6+.8*a1)+10.*(nuvem(X,Z,5.,33,3)-.5)*2-22*ss(-.60,-.10,sdp)
for a,b,c,e,gi,t,h in REMENDOS: m=Mapa(2048,QX[0],0,LADO*2); m.caixa(a,b,c,e,255,gi); q=m.m>0; velho=np.where(q,t,velho); hh+=cv2.GaussianBlur(q.astype(f4),(0,0),1.)*h
for cx,cz,a,b in(JACARE[0],JACARE[1],JACARE[5],JACARE[6]): e=np.exp(-((X-cx)/(a*1.25))**2-((Z-cz)/1.0)**2); hh+=e*(9*np.sin((X-cx)*2*np.pi/.95+1.5*(a2-.5)))      # asfalto empurrado pelo ônibus
for t in TAMPAS: hh*=1-.85*np.exp(-(np.hypot(X-t['x'],Z-t['z'])/.75)**4)
bo=np.minimum.reduce([X-QX[0]-.2+0*Z,XF-.2-X+0*Z,Z-Z0-.0+0*X,ZF-Z+0*X]); hh*=ss(0,.8,bo); np.save(f'{GUARDA}/relevo.npy',hh.astype(f4)); liso=cv2.GaussianBlur(hh,(0,0),.9*M.e); raso=cv2.GaussianBlur(hh,(0,0),.06*M.e); fundo=np.clip((liso-raso-1.0)/14.,0,1)*(sdp<.05); sarj=ss(-.42,-.02,sdp+.10*(a2-.5))*(sdp<.05)
for i,nome in enumerate(('oeste','leste')): c=slice(i*2048,(i+1)*2048); png(f'M_cruz_{nome}_trato',np.dstack([deg(velho,2),deg(ol,3),deg(tr,3)])[:,c]); png(f'M_cruz_{nome}_agua',np.dstack([deg(.5+hh/60.,1),deg(sarj,4),deg(np.maximum(fundo,sarj*.9),4)])[:,c])
