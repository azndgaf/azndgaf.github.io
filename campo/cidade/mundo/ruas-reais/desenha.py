import numpy as np,pickle,json,cv2,math
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as edt,label as rot,binary_fill_holes as fill
b=json.load(open('base.json')); z=np.load('base.npz'); lab,urb=z['lab'],z['urb']; W,H,p,x0,y1=b['W'],b['H'],b['p'],b['x0'],b['y1']; ids=b['ids']; J=b['jogo']; R=np.random.default_rng(9)
X,Y=np.meshgrid(x0+(np.arange(W)+.5)*p,y1-(np.arange(H)+.5)*p)
def ru(s,m=4): q=gf(R.normal(0,1,(H//m+1,W//m+1)),s/m/p,mode='wrap'); q/=q.std(); return gf(np.kron(q,np.ones((m,m)))[:H,:W],m*.7)
r1,r2,r3=ru(700,8),ru(230),ru(60)
S=pickle.load(open('jogo.pkl','rb'))
# rio na costura entre os lados
lado=np.array([dict(morumbi=1,paraisopolis=1,capao=1,santana=2).get(k,0) for k in ids])[lab]; ls=np.stack([gf((lado==i).astype(np.float32),14) for i in range(3)]).argmax(0)
bo=np.zeros((H,W),bool); bo[1:]|=ls[1:]!=ls[:-1]; bo[:,1:]|=ls[:,1:]!=ls[:,:-1]; drio=edt(~bo)*p
bl=np.stack([gf((lab==i).astype(np.float32),5) for i in range(len(ids))]).argmax(0); bs=np.zeros((H,W),bool); bs[1:]|=bl[1:]!=bl[:-1]; bs[:,1:]|=bl[:,1:]!=bl[:,:-1]; dcost=edt(~bs)*p
# terra
sy=np.where(urb.any(1))[0]; ysul=y1-sy.max()*p; dcid=edt(~urb)*p; G=J['grajau']; print('fim da cidade ao sul',ysul)
el=lambda cx,cy,rx,ry:np.hypot((X-cx)/rx,(Y-cy)/ry)+r2*.05+r1*.05
tor=lambda x,y,rx,ry,k=.09:np.hypot((X-x)/rx,(Y-y)/ry)+r1*k+r2*.035
gx,gy=G; sx,syy=J['santana']; cxs=gx+500
serra_s=(tor(cxs,ysul-150,4300,1750,.07)<1)|(tor(cxs+2300,ysul-300,2300,1300)<1)|(tor(cxs-2400,ysul-250,2100,1200)<1)
baix=((tor(cxs-200,ysul-2050,3700,1050,.06)<1)|(tor(cxs-2300,ysul-2250,1500,900)<1)|(tor(cxs+2500,ysul-1900,1500,800)<1))&(Y<ysul-1350+r2*70)
serra_s&=~baix; serra_n=(tor(sx-1500,syy+1500,2500,1150)<1)|(tor(sx+900,syy+1850,2200,1300)<1)
rep=(tor(gx+2150,gy+150,1050,1000)<1)|(tor(gx+2500,gy+1050,900,700)<1)|(tor(gx+1900,gy-600,640,420)<1)|(tor(gx-1650,gy+100,480,820)<1)
terra=urb|(dcid<130)|serra_s|baix|serra_n|(tor(gx+2300,gy+300,1950,2050)<1)|(tor(gx-1500,gy-100,1100,1500)<1); terra=gf(terra.astype(float),9)>.5; L_,_=rot(terra); terra=L_==np.bincount(L_[L_>0]).argmax(); terra=fill(terra)
for a in((cxs-300,ysul-3700,420),(cxs+1900,ysul-3400,170),(5900,-6600,230),(6700,300,150),(-6300,2100,190)): terra|=np.hypot(X-a[0],Y-a[1])*(1+r2*.1+r1*.08)<a[2]
rep&=terra&(edt(terra)*p>130)&(~urb|(dcid<1)&(dcost>1e9)); rep=rep&~urb; rep=gf(rep.astype(float),6)>.5
rio=(drio<np.where(ls==9,0,46))&terra&(Y>ysul+1500)&~rep; urbR=urb&(drio>78)
print('terra km2',terra.sum()*p*p/1e6,'cidade',urb.sum()*p*p/1e6)
np.savez_compressed('terra.npz',terra=terra,rio=rio,rep=rep,urb=urbR,baix=baix&terra,serra=(terra&~urb&~baix&~rep),drio=drio.astype(np.float32),dcost=dcost.astype(np.float32),lab=bl.astype(np.int8))
# ----- desenho, 2 m por ponto
q=2; F=np.float32; im=np.zeros((H*q,W*q,3),np.uint8); N=300
def up(a,r0,r1): e0,e1=max(0,r0-2),min(H,r1+2); return cv2.resize(a[e0:e1].astype(F),(W*q,(e1-e0)*q),interpolation=cv2.INTER_LINEAR)[(r0-e0)*q:(r1-e0)*q]
cor=lambda h:np.array([int(h[i:i+2],16) for i in(5,3,1)],F)
# ruas -> mascara para achar o vazio (parque)
C={'LOCAL':(7.5,'#f4f1ea'),'COLETORA':(11,'#ffffff'),'ARTERIAL':(19,'#ffd98a'),'VTR':(24,'#ffb65c'),'RODOVIA':(24,'#ffb65c'),'VIA DE PEDESTRES':(4,'#e2d8c6')}
def pt(l): return np.round(np.c_[(l[:,0]-x0)/p*q,(y1-l[:,1])/p*q]*16).astype(np.int32)
ms=np.full((H,W),255,np.uint8)
for i,k,l,s in S: cv2.polylines(ms,[np.round(np.c_[(l[:,0]-x0)/p,(y1-l[:,1])/p]).astype(np.int32)],False,0,1)
drua=edt(ms>0)*p; np.save('drua.npy',drua.astype(np.float32))
vz=gf((drua>70).astype(float),4)>.35; vz=edt(~vz)*p<28
hs=(np.sin(np.floor(X/9)*12.9898+np.floor(Y/9)*78.233)*43758.5453)%1
tom={k:c for k,c in zip(ids,['#c9c2b8','#cfcab8','#bfbab4','#c8bfb6','#cbc6ba','#c7c1b6','#c9ccb6','#c3cbae','#c49a7c','#c9a98f','#c59d82','#cdc5b6','#cbc2b4','#cbc4b8','#c6c6b2','#cbb09a','#cdc6ba'])}
pal=np.stack([cor(tom[k]) for k in ids]); cid=pal[bl]*(.93+.1*hs[...,None]); cid[vz]=cor('#7fa06a')*1.0
alt=np.clip(edt(terra&~urb&~baix)*p/900,0,1)*(1.1+.5*r2-.45*np.abs(r3)-.3*np.abs(ru(130))); gy,gx=np.gradient(gf(alt,2.5)); luz=np.clip(1+(gx+gy)*14,.55,1.5); mt=cor('#54794f')[None,None]*luz[...,None]*(.94+.1*hs[...,None])
g=np.where(urb[...,None],cid,mt); g=np.where((baix&~urb)[...,None],cor('#cfc4ae')*(.93+.1*hs[...,None]),g); ar=baix&(edt(terra)*p<70)&(Y<ysul-2100); g=np.where(ar[...,None],cor('#f2e2b4'),g)
g=g.astype(F); Ts,Do,Rs=gf(terra.astype(F),1.2),(edt(~terra)*p).astype(F),gf(rep.astype(F),1.2); del mt,cid,pal,luz,alt,gx,gy
for r0 in range(0,H,N):
    r1=min(H,r0+N); T=up(Ts,r0,r1)[...,None]; do=up(Do,r0,r1)[...,None]; f=cor('#16384c')+(cor('#3f8c96')-cor('#16384c'))*np.exp(-do/260); f=f*(1-T)+up(g,r0,r1)*T; ag=np.clip(up(Rs,r0,r1)*1.6-.3,0,1)[...,None]; im[r0*q:r1*q]=np.clip(f*(1-ag)+cor('#3f8c96')*ag,0,255)
del g
def risca(cl,w,c): cv2.polylines(im,[pt(l) for i,k,l,s in S if k in cl],False,c,max(1,round(w)),cv2.LINE_AA,4)
bgr=lambda h:tuple(int(v) for v in cor(h))
# costura vira avenida; rio com as duas marginais
def faixa(d,a,b_,c,m=None):
    m=m if m is not None else urb
    for r0 in range(0,H,N):
        r1=min(H,r0+N); u=up(d,r0,r1); t=np.clip((b_-u)/2+.5,0,1)*np.clip((u-a)/2+.5,0,1)*up(m,r0,r1); im[r0*q:r1*q]=im[r0*q:r1*q]*(1-t[...,None])+cor(c)*t[...,None]
dc=np.where(drio<200,1e3,dcost)
for cl,w in((('LOCAL','VIA DE PEDESTRES'),6),(('COLETORA',),8)): risca(cl,w,bgr('#9b9488'))
risca(('LOCAL',),4,bgr('#fbf9f4')); risca(('COLETORA',),6,bgr('#ffffff')); faixa(dc,-9,13,'#8d7a50'); faixa(dc,-9,10,'#ffe3a0'); risca(('ARTERIAL',),11,bgr('#a5823f')); risca(('ARTERIAL',),8,bgr('#ffd98a')); risca(('VTR','RODOVIA'),13,bgr('#9a5f22')); risca(('VTR','RODOVIA'),10,bgr('#ffb65c'))
faixa(drio,-9,78,'#a9b893',terra&(Y>ysul+1500)&~rep&(dcid<300)); faixa(drio,-9,46,'#5d8f94',terra&(Y>ysul+1500)&~rep&(dcid<200)); faixa(drio,60,78,'#9a5f22',urb); faixa(drio,62,76,'#ffb65c',urb)
cv2.imwrite('/tmp/mapa.png',im); json.dump(dict(ysul=ysul,cxs=cxs),open('extra.json','w')); print(im.shape)

from PIL import Image,ImageDraw,ImageFont
esc=.2; m=Image.fromarray(cv2.cvtColor(cv2.resize(im,None,fx=esc,fy=esc,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)); dr=ImageDraw.Draw(m)
import glob; fo=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'DejaVuSans-Bold' in f or 'Poppins-SemiBold' in f or 'Inter' in f]; fnt=lambda n:ImageFont.truetype(sorted(fo,key=lambda f:'DejaVu' in f)[0],n)
NO=dict(paulista_augusta='Paulista\ne Augusta',jardins='Jardins',centro='Centro',liberdade='Liberdade',perdizes='Perdizes',pinheiros='Pinheiros',ibirapuera='Ibirapuera',morumbi='Morumbi',paraisopolis='Paraisópolis',capao='Capão e\nCampo Limpo',heliopolis='Heliópolis',ipiranga='Ipiranga',mooca_tatuape='Mooca\ne Tatuapé',santo_amaro='Santo Amaro',interlagos='Interlagos',grajau='Grajaú',santana='Santana')
def tx(x,y,t,n,c,b='#1a2228'): dr.multiline_text(((x-x0)/p*q*esc,(y1-y)/p*q*esc),t,font=fnt(n),fill=c,anchor='mm',align='center',stroke_width=max(2,n//8),stroke_fill=b)
for k_ in ids:
    w=(lab==ids.index(k_))&urb; tx(X[w].mean(),Y[w].mean(),NO[k_],25,'#ffffff')
tx(cxs-100,ysul-2050,'Baixada (ruas a desenhar)',23,'#ffffff'); tx(cxs-300,ysul-800,'Serra do Mar',24,'#dff0d2','#1f3a20'); tx(sx-300,syy+2150,'Serra da Cantareira',24,'#dff0d2','#1f3a20'); tx(cxs+2300,-4300,'Diadema\nentra aqui',23,'#bfe6ee','#123040'); tx(G[0]+2350,G[1]+600,'Represa',22,'#dff6ff','#1d5560')
ox,oy=60,m.size[1]-60; L=2000/p*q*esc; dr.line((ox,oy,ox+L,oy),fill='#ffffff',width=5); dr.text((ox,oy-34),'2 km',font=fnt(22),fill='#ffffff')
m.save('/home/claude/osm/mapa-ruas-reais.jpg',quality=90); print(m.size)
m.resize((m.size[0]*3//4,m.size[1]*3//4)).save('/tmp/ve.jpg',quality=88)
u,v=int((-200-x0)/p*q),int((y1-300)/p*q); c_=cv2.cvtColor(im[v-1150:v+1150,u-1600:u+1600],cv2.COLOR_BGR2RGB); Image.fromarray(c_).resize((1600,1150),Image.LANCZOS).save('/home/claude/osm/paulista-de-perto.jpg',quality=88)
