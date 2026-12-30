# O mundo de Cr1me Hed1ondo: desenho nosso, esquematico. Unidade u; x leste, y norte.
# Gera base.jpg (terreno) e geo.json (contornos, linhas). Textos e lojas entram pela pagina.
import os, math, json, random, numpy as np
from scipy.interpolate import splprep, splev
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt, label, binary_fill_holes
from matplotlib.path import Path
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely.geometry import Polygon, LineString
AQ=os.path.dirname(os.path.abspath(__file__)); R=np.random.default_rng(11); random.seed(5)
EX=(-1.4,12.2,-0.4,16.0); W=1800; H=int(W*(EX[3]-EX[2])/(EX[1]-EX[0])); PX=W/(EX[1]-EX[0])
yy,xx=np.mgrid[0:H,0:W]; X=EX[0]+(xx+.5)/PX; Y=EX[3]-(yy+.5)/PX
def ru(*ss):
    n=sum(gf(R.normal(0,1,(H,W)),s,mode='wrap')*s*(s**.35) for s in ss); return n/n.std()
def liso(p,n=400,fecha=True):
    p=np.array(list(p)+([p[0]] if fecha else []),float); k,_=splprep(p.T,s=0,per=fecha,k=min(3,len(p)-1)); return np.array(splev(np.linspace(0,1,n),k)).T
dx,dy=ru(5,11,24,50)*.085,ru(5,11,24,50)*.085
def dentro(p): return Path(liso(p,700)).contains_points(np.c_[(X+dx).ravel(),(Y+dy).ravel()]).reshape(H,W)
def bola(cx,cy,r): return (X+dx*1.4-cx)**2+(Y+dy*1.4-cy)**2<r*r
costa=[(1.5,12.4),(1.9,13.7),(3.5,14.6),(5.0,14.25),(6.5,15.1),(8.3,14.4),(9.0,13.2),(10.5,12.7),(10.8,11.2),(9.95,10.2),(10.3,8.9),(11.0,7.6),(10.1,6.5),(10.4,5.2),(9.6,4.3),(10.0,3.1),(9.0,2.1),(8.0,2.55),(7.35,1.65),(6.0,1.45),(5.2,1.95),(4.2,1.55),(3.3,.75),(2.35,1.2),(2.55,2.4),(1.3,3.2),(1.5,4.8),(.35,5.9),(.85,7.4),(-.2,8.6),(.5,10.0),(.05,11.2)]
m=dentro(costa); L,_=label(m); m=L==np.bincount(L[L>0]).argmax(); m=binary_fill_holes(m); grande=m.copy()
for a in((5.0,.55,.42),(5.75,.3,.17),(1.1,1.7,.2),(10.9,3.9,.22),(11.35,9.3,.15),(1.0,14.6,.2),(8.6,.95,.13)): m|=bola(*a)
K=math.sqrt(60/(grande.sum()/PX**2))
lagoa=None
rep=(dentro([(7.0,6.3),(7.5,6.0),(8.3,6.35),(8.6,5.8),(9.3,5.6),(8.6,5.2),(8.9,4.6),(8.1,4.75),(7.7,4.35),(7.3,4.75),(6.6,4.35),(6.5,4.8),(5.7,4.65),(6.3,5.1),(6.9,5.4)])|dentro([(2.35,5.75),(2.75,5.6),(2.6,5.1),(2.75,4.6),(2.35,4.45),(2.1,4.9),(2.3,5.3)]))&grande
def se(cx,cy,rx,ry): return np.exp(-(((X-cx)/rx)**2+((Y-cy)/ry)**2))
f0=1.3*se(5.2,14.7,4.6,.95)+.9*se(8.6,14.0,1.5,1.0)+.75*se(2.0,13.4,.9,.9)+1.3*se(5.2,3.45,5.4,.78)+.8*se(1.4,4.9,1.1,1.6)+1.0*se(9.8,4.9,1.1,1.6)+.45*se(.3,9.6,.6,1.6)+.5*se(10.6,8.2,.6,1.3)+.7*se(2.8,1.35,.5,.45)
h=ru(4,9,20,42); rug=1-np.abs(ru(9,20,45))/1.6; mata=(f0+.09*h>.47)&m&~rep
alt=np.clip(f0-.25,0,1.4)*(.55+.62*np.clip(rug,-.4,1))*1.0; gy,gx=np.gradient(gf(alt,2.0)); luz=np.clip(1+(-gx-gy)*20,.5,1.55)
d_out=edt(~m); d_in=edt(m); perto=np.exp(-d_out/70); beira=np.exp(-d_out/11)
n=ru(3,8,20); C=lambda h_: np.array([int(h_[i:i+2],16) for i in(1,3,5)],float)
img=C('#081a2b')*(1-perto[...,None])+C('#1b5872')*perto[...,None]; img=img*(1-beira[...,None]*.6)+C('#4aa0ad')*beira[...,None]*.6+(n*1.4)[...,None]
urb=m&~mata&~rep
S={ # id:(nome, tipo, [sementes])
 'santana':('Santana','media',[(2.2,12.25),(3.4,12.8),(5,12.9),(6.6,13.0),(8.0,12.8),(9.4,12.3)]),'centro':('Centro','alta',[(5.6,11.4),(6.5,11.4)]),'liberdade':('Liberdade','alta',[(6.95,10.35)]),
 'paulista_augusta':('Paulista e Augusta','alta',[(4.9,10.3),(5.8,10.0)]),'jardins':('Jardins','media',[(4.4,9.1),(5.1,8.95)]),'pinheiros':('Pinheiros','alta',[(3.05,10.45),(3.3,9.9),(3.1,9.4)]),
 'ibirapuera':('Ibirapuera','baixa',[(5.5,7.95),(6.3,8.4)]),'morumbi':('Morumbi','baixa',[(1.2,9.0),(1.7,8.2),(1.1,10.4),(1.75,11.0)]),'paraisopolis':('Paraisópolis','favela',[(1.75,7.55)]),'heliopolis':('Heliópolis','favela',[(8.45,8.35)]),'capao':('Capão e Campo Limpo','mista',[(1.6,6.75),(1.3,6.0),(2.3,6.0),(.9,7.6),(2.3,6.9)]),'ipiranga':('Ipiranga','media',[(7.45,8.9),(8.3,9.15),(9.35,8.4),(8.6,7.7),(7.6,8.2)]),
 'mooca_tatuape':('Mooca e Tatuapé','media',[(8.1,11.0),(9.4,11.2),(8.7,9.9),(9.9,9.6)]),'santo_amaro_interlagos':('Santo Amaro e Interlagos','media',[(3.5,8.1),(3.6,7.2),(4.6,7.1)]),'diadema':('Diadema','media',[(7.3,7.3),(8.9,7.2)]),
 'grajau':('Grajaú','mista',[(3.7,6.0),(4.9,5.9),(4.4,5.1),(5.7,5.6),(3.3,5.2)]),'baixada':('Baixada','media',[(3.7,2.2),(5.2,2.4),(6.6,2.2),(8.0,2.8),(5.0,.6),(9.2,2.7)]),'perdizes':('Perdizes','media',[(3.5,11.25),(4.0,11.2),(4.6,11.1)])}
wx,wy=ru(8,20,45)*.11,ru(8,20,45)*.11; ids=list(S); best=np.full((H,W),1e9); lab=np.zeros((H,W),int)
for i,k in enumerate(ids):
    for sx,sy in S[k][2]:
        d=(X+wx-sx)**2+(Y+wy-sy)**2; u=d<best; best[u]=d[u]; lab[u]=i
fav=[i for i,k in enumerate(ids) if S[k][1]=='favela']
chao={'mista':'#46474c','alta':'#4b505a','media':'#3f434c','baixa':'#3b4741','favela':'#59483f'}; q={'mista':.066,'alta':.066,'media':.078,'baixa':.12,'favela':.05}; ang=dict(zip(ids,[.1,-.2,.35,-.42,-.42,.2,.05,.5,0,.2,.3,-.3,-.1,.25,.1,-.12,.05,.27]))
ru_fav=ru(16,30)-.75; sol=np.zeros((H,W,3)); rnd=R.random((H,W))
for i,k in enumerate(ids):
    z=lab==i; tp=S[k][1]; c,s=math.cos(ang[k]),math.sin(ang[k]); u,v=((X+wx*.16)*c+(Y+wy*.16)*s)/q[tp],(-(X+wx*.16)*s+(Y+wy*.16)*c)/(q[tp]*(1.45 if tp!='favela' else 1.1))
    if tp=='favela': u,v=u+wx*5,v+wy*5
    iu,iv=np.floor(u).astype(int),np.floor(v).astype(int); hs=(np.sin(iu*127.1+iv*311.7+i*17)*43758.5453)%1
    fu,fv=u-iu,v-iv; g=.12 if tp!='favela' else .07; rua=(fu<g)|(fv<g*.8); cor=C(chao[tp])[None,None]*(.8+.42*hs)[...,None]
    if tp=='favela':
        a,b=C('#a3654b'),C('#77706a'); t=((hs*7)%1)[...,None]; cor=(a*(1-t)+b*t)*(.7+.4*hs)[...,None]
    if tp=='mista':
        man=np.clip((ru_fav+.35)*3,0,1)>.5; t=((hs*7)%1)[...,None]; cor=np.where(man[...,None],(C('#9c634a')*(1-t)+C('#77706a')*t)*(.72+.4*hs)[...,None],np.where((((hs*13)%1)<.1)[...,None],C('#35573f')*(.8+.4*hs)[...,None],cor))
    if tp in('baixa','media'):
        ver=((hs*13)%1)<(.42 if tp=='baixa' else .07); cor=np.where(ver[...,None],C('#35573f')*(.8+.4*hs)[...,None],cor)
    pt=np.where((fu+fv*.6<.55)[...,None],1.13,.93); cor=np.where(rua[...,None],C('#23262d'),cor*pt); sol=np.where(z[...,None],cor,sol)
    lig=z&~rua&(rnd>{'mista':.98,'alta':.965,'media':.982,'baixa':.993,'favela':.978}[tp]); sol[lig]=C('#ffd694')*(.7+.3*R.random(lig.sum())[:,None]) if lig.any() else sol[lig]
sol+=(n*1.2)[...,None]; img=np.where(urb[...,None],sol,img)
verde=C('#2c5a3f')[None,None]*(1-.0*n[...,None])+ (h*7)[...,None]*np.array([.6,1,.7]); img=np.where(mata[...,None],verde*luz[...,None]*(.9+.12*R.random((H,W)))[...,None],img)
areia=m&(d_in<7)&(Y<2.9)&(X>2.6)&(X<8.6); img=np.where((m&(d_in<2.4))[...,None],C('#b7a678'),img); img=np.where(areia[...,None],C('#ecd9a4'),img)
db=edt(rep); img=np.where(rep[...,None],C('#1f6a83')+(n*2)[...,None],img); img=np.where((rep&(db<2.2))[...,None],C('#9cc9d2'),img)
f=plt.figure(figsize=(W/200,H/200),dpi=200); ax=f.add_axes([0,0,1,1]); ax.set_xlim(EX[:2]); ax.set_ylim(EX[2:]); ax.axis('off'); ax.imshow(np.clip(img,0,255).astype(np.uint8),extent=EX,aspect='auto')
def ln(p,c,w,z,n=420): t=liso(p,n,False); ax.plot(*t.T,color='#14161b',lw=w+1.1,zorder=z,solid_capstyle='round',alpha=.75); ax.plot(*t.T,color=c,lw=w,zorder=z+.1,solid_capstyle='round'); return t
def rio(p,w): t=liso(p,300,False); ax.plot(*t.T,color='#9cc9d2',lw=w+.9,zorder=3); ax.plot(*t.T,color='#1f6a83',lw=w,zorder=3.1)
rio([(10.85,11.75),(9.6,12.05),(8.0,11.95),(6.4,12.2),(4.6,12.05),(3.0,12.0),(1.8,11.6),(.75,11.9)],3.6); rio([(2.55,11.85),(2.45,10.8),(2.6,9.7),(2.45,8.7),(2.85,7.8),(2.65,6.9),(2.85,6.25),(2.6,5.75)],3.0)
ruas={'Marginais':[(10.4,11.55),(9.4,11.85),(8.0,11.75),(6.4,12.0),(4.6,11.86),(3.0,11.78),(2.72,10.8),(2.86,9.7),(2.72,8.75),(3.1,7.8),(2.95,7.0)],'Rebouças e Consolação':[(5.75,11.3),(5.0,10.75),(4.3,10.35),(3.5,9.85),(2.8,9.5),(1.6,8.9)],'Avenida Paulista':[(4.35,10.5),(5.3,10.15),(6.35,9.8)],
 'Rua Augusta':[(5.55,11.1),(5.05,10.4),(4.75,9.75),(4.5,9.0)],'Corredor norte e sul':[(6.0,13.4),(6.1,12.1),(6.3,11.0),(6.45,9.7),(6.05,8.6),(5.3,7.5),(4.7,6.9)],'Avenida Teotônio':[(4.7,6.9),(4.35,6.3),(4.3,5.6),(4.45,4.9)],
 'Avenida Sumaré':[(4.35,10.4),(3.95,10.72),(3.68,11.1),(3.66,11.5),(3.8,11.78)],'Radial':[(6.4,11.2),(7.6,10.95),(8.8,10.75),(10.2,10.9)],'Saída para Diadema':[(6.2,8.8),(6.9,8.0),(7.3,7.2),(8.8,7.0)],'Anel leste':[(8.8,10.75),(8.9,9.6),(8.5,8.3),(7.6,7.5)],'Estrada da serra':[(4.45,4.9),(4.62,4.52),(5.1,4.26),(5.75,4.2),(6.45,4.12),(6.95,4.0),(7.05,3.82),(6.7,3.74),(6.15,3.82),(5.6,3.9),(5.2,3.86),(5.05,3.72),(5.25,3.6),(5.7,3.6),(6.1,3.52),(6.12,3.36),(5.8,3.3),(5.35,3.38),(4.8,3.44),(4.2,3.5),(3.75,3.42),(3.68,3.24),(3.95,3.14),(4.4,3.2),(4.8,3.16),(4.92,3.0),(4.7,2.88),(4.4,2.84),(4.35,2.68),(4.6,2.55),(4.85,2.4)],'Subida da Cantareira':[(6.0,13.38),(5.75,13.62),(5.2,13.66),(4.6,13.72),(4.35,13.9),(4.7,14.0),(5.3,13.92),(6.0,13.96),(6.5,14.16),(7.0,14.24),(7.35,14.1)],'Avenida da praia':[(3.2,1.95),(4.2,1.85),(5.2,2.25),(6.1,1.8),(7.2,2.0),(8.1,2.85),(9.2,2.6)]}
RU={k:ln(p,'#d8bd84' if 'serra' in k or 'Cantareira' in k else '#b9bdc6',1.35,5)[::6].round(3).tolist() for k,p in ruas.items()}
# estadios desenhados de cima: arquibancada, cobertura e gramado listrado. Forma nossa, sem copiar arena de verdade.
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle
import matplotlib.transforms as mt
def estadio(x,y,rx,ry,gr,casca,cadeira,redondo):
    T=mt.Affine2D().rotate_deg_around(x,y,gr)+ax.transData
    def forma(k,c,z,a=1): 
        q=Ellipse((x,y),2*rx*k,2*ry*k) if redondo else FancyBboxPatch((x-rx*k+.05,y-ry*k+.05),2*rx*k-.1,2*ry*k-.1,boxstyle='round,pad=.05'); q.set(facecolor=c,edgecolor='none',alpha=a,transform=T,zorder=z); ax.add_patch(q); return q
    forma(1.28,'#2a3036',6); forma(1.06,'#0a0e12',6.1,.6); forma(1,casca,6.2); forma(.86,'#20262b',6.3); forma(.82,cadeira,6.4); 
    for i in range(24):
        a=i/24*2*math.pi; ax.plot([x+rx*.6*math.cos(a),x+rx*.98*math.cos(a)],[y+ry*.6*math.sin(a),y+ry*.98*math.sin(a)],color='#10161a',lw=.35,zorder=6.5,transform=T,alpha=.6)
    w,h=rx*1.06,ry*.98; ax.add_patch(Rectangle((x-w/2-.012,y-h/2-.012),w+.024,h+.024,color='#2c6b35',transform=T,zorder=6.6))
    for i in range(8): ax.add_patch(Rectangle((x-w/2+i*w/8,y-h/2),w/8,h,color=('#4d9b4a','#5cae55')[i%2],lw=0,transform=T,zorder=6.7))
    b=dict(fill=False,ec='#f2f6ee',lw=.5,transform=T,zorder=6.8); ax.add_patch(Rectangle((x-w*.47,y-h*.45),w*.94,h*.9,**b)); ax.add_patch(Ellipse((x,y),h*.3,h*.3,**b)); ax.plot([x,x],[y-h*.45,y+h*.45],color='#f2f6ee',lw=.5,transform=T,zorder=6.8)
    for s in(-1,1): ax.add_patch(Rectangle((x+s*w*.47-(w*.13 if s>0 else 0),y-h*.24),w*.13,h*.48,**b))
estadio(4.28,11.42,.2,.155,14,'#e9eee6','#2f8a55',True); estadio(9.62,11.42,.205,.15,-12,'#d9dcdf','#3a3f45',False); estadio(1.62,9.62,.2,.17,20,'#cbbfa8','#7a2436',True)
f.savefig(AQ+'/base.jpg',dpi=200,pil_kwargs={'quality':88}); plt.close(f)
G={}
for i,k in enumerate(ids):
    z=(gf(((lab==i)&urb&grande).astype(float),3)); cs=plt.contour(X[0],Y[:,0],z,[.5]); seg=max((s for s in cs.allsegs[0]),key=lambda s:Polygon(s).area if len(s)>3 else 0); g=Polygon(seg).buffer(0); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area); plt.close()
    c=g.buffer(-math.sqrt(g.area)*.18); c=(max(getattr(c,'geoms',[c]),key=lambda q:q.area) if not c.is_empty else g).representative_point(); G[k]={'nome':S[k][0],'tipo':S[k][1],'contorno':[[round(a,3),round(b,3)] for a,b in list(g.simplify(.02).exterior.coords)[:-1]],'centro':[round(c.x,2),round(c.y,2)],'km2':round(((lab==i)&urb).sum()/PX**2*K*K,2)}
RO={'perdizes':(3.33,11.32),'grajau':(3.75,5.45),'paulista_augusta':(5.45,9.72),'ibirapuera':(5.95,8.5),'ipiranga':(9.25,8.55),'heliopolis':(8.4,8.3),'baixada':(4.0,2.3)}
for k,c in RO.items(): G[k]['centro']=list(c)
# mar que se navega: faixa em volta da costa que soma 20 km2
ds=np.sort(d_out[(d_out>0)]); rlim=ds[min(len(ds)-1,int(20/K**2*PX**2))]; cs=plt.contour(X[0],Y[:,0],gf(np.where(m,0,d_out),6),[rlim]); LIM=[[[round(a,2),round(b,2)] for a,b in np.array(LineString(q).simplify(.02).coords)] for q in cs.allsegs[0] if len(q)>40]; plt.close(); print('mar navegavel ate',round(rlim/PX*K,2),'km')
trem=liso([(4.62,5.4),(4.05,6.1),(3.6,6.9),(3.25,7.7),(2.95,8.7),(3.05,9.6),(3.0,10.4)],80,False); metro=liso([(3.0,10.4),(3.8,10.55),(4.6,10.42),(5.25,10.18)],50,False)
json.dump({'extent':EX,'km_por_u':round(K,4),'area_km2':60,'mar_km2':20,'limite':LIM,'bairros':G,'ruas':RU,'trem':trem.round(3).tolist(),'metro':metro.round(3).tolist()},open(AQ+'/geo.json','w'),ensure_ascii=False)
print('km/u',round(K,3),{k:g['km2'] for k,g in G.items()},'mata',round(mata.sum()/PX**2*K*K,1))
