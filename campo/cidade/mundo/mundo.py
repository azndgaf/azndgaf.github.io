# Mapa do mundo de Cr1me Hed1ondo, desenho nosso e esquematico. km; x leste, y norte.
import os, random, math, numpy as np
from scipy.interpolate import splprep, splev
from scipy.ndimage import gaussian_filter
from shapely.geometry import Polygon, Point, LineString
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P
AQ=os.path.dirname(os.path.abspath(__file__)); random.seed(3); R=np.random.default_rng(3)
def liso(p,n=500,rug=0.0,fecha=True):
    p=np.array(p+([p[0]] if fecha else []),float); k,_=splprep(p.T,s=0,per=fecha); u=np.linspace(0,1,n); q=np.array(splev(u,k)).T
    if rug:
        r=R.normal(0,1,(n,2)); r=np.array([np.convolve(np.r_[c,c,c],np.ones(5)/5,'same')[n:2*n] for c in r.T]).T; q=q+r*rug
    return q
f,ax=plt.subplots(figsize=(13,17),dpi=120); f.patch.set_facecolor('#0b1a26')
costa=liso([(1.0,12.6),(2.6,14.2),(5,14.9),(7.4,14.5),(9.2,13.2),(9.8,11),(9.5,8.8),(9.9,6.8),(9.3,4.6),(8.6,3.0),(7.4,1.7),(6.0,1.35),(5.0,1.75),(4.1,1.25),(2.7,1.6),(1.7,2.9),(1.1,4.8),(0.7,7),(1.0,9.2),(0.6,11)],900,.035)
ilha=Polygon(costa).buffer(0)
H,W=960,760; yy,xx=np.mgrid[0:H,0:W]; ex=(-1.2,11.8,-0.6,16.2)
X=ex[0]+(xx+.5)/W*(ex[1]-ex[0]); Y=ex[3]-(yy+.5)/H*(ex[3]-ex[2])
from matplotlib.path import Path
m=Path(costa).contains_points(np.c_[X.ravel(),Y.ravel()]).reshape(H,W)
n=sum(gaussian_filter(R.normal(0,1,(H,W)),s)*s for s in(3,7,16,40)); n/=n.std()
perto=np.clip(gaussian_filter(m.astype(float),22)*2,0,1)
mar=np.stack([a+(b-a)*perto for a,b in((9,24),(30,78),(46,96))],-1)+n[...,None]*1.6
def serra(cx,cy,rx,ry): return np.exp(-(((X-cx)/rx)**2+((Y-cy)/ry)**2))
alt=1.25*serra(5,14.2,4.6,1.15)+1.0*serra(5.1,3.35,4.6,.62)+.5*serra(2.3,5.2,1.1,1.0)+.45*serra(8.4,5.4,1.1,1.1)+.16*(n+1.2)*(serra(5,14.2,5,1.6)+serra(5.1,3.4,5,1.0)+.6*serra(2.3,5.2,1.4,1.4)+.6*serra(8.4,5.4,1.4,1.4))
gy,gx=np.gradient(gaussian_filter(alt,1.5)); luz=np.clip(1+(-gx-gy)*34,.45,1.75)
v=np.clip(alt*1.5,0,1)[...,None]
t_=np.array([46,50,58])+n[...,None]*2; verde=np.array([34,66,46]); terra=(t_*(1-v)+verde*v)*luz[...,None]
img=np.where(m[...,None],terra,mar); ax.imshow(np.clip(img,0,255).astype(np.uint8),extent=ex,zorder=0,interpolation='bilinear')
ax.plot(*np.r_[costa,costa[:1]].T,color='#e3cf9a',lw=2.2,zorder=2)
praia=[p for p in costa if p[1]<2.4 and 2<p[0]<8.2]; ax.plot(*np.array(sorted(praia,key=lambda q:q[0])).T,color='#f0dca6',lw=8,zorder=2,solid_capstyle='round')
def lin(p,c,w,z=4,**k): q=liso(p,200,0,False); ax.plot(*q.T,color=c,lw=w,zorder=z,solid_capstyle='round',**k); return q
# bairros: malha de rua dentro de cada um
bairros={ # nome:(contorno, cor, fase)
 'CENTRO':([(5.2,11.7),(6.8,11.8),(7.0,10.7),(6.3,10.3),(5.2,10.6)],'#6f7888',1),
 'PAULISTA\ne AUGUSTA':([(4.2,10.4),(5.1,10.55),(6.2,10.2),(6.0,9.5),(4.6,9.5)],'#e0684b',0),
 'JARDINS':([(3.6,9.6),(4.5,9.4),(5.4,9.35),(5.1,8.5),(3.7,8.6)],'#6f7888',1),
 'ZONA LESTE':([(7.2,11.7),(9.2,11.6),(9.1,9.0),(7.5,8.9),(6.9,10.2)],'#565e6c',2),
 'ZONA NORTE':([(2.6,13.1),(7.4,13.2),(8.2,12.3),(5,12.35),(2.6,12.2)],'#565e6c',2),
 'PINHEIROS':([(2.7,11.2),(4.0,10.9),(3.9,9.9),(3.3,9.3),(2.6,9.9)],'#6f7888',1),
 'MORUMBI':([(1.3,9.0),(2.3,9.2),(2.6,8.0),(2.3,7.0),(1.3,7.2)],'#565e6c',2),
 'IBIRAPUERA':([(5.5,9.2),(6.9,9.1),(6.8,8.0),(5.4,8.1)],'#4d7a52',1),
 'INTERLAGOS':([(3.3,7.6),(5.6,7.7),(5.8,6.6),(3.4,6.5)],'#565e6c',2),
 'GRAJAÚ':([(4.0,6.2),(6.3,6.3),(6.6,5.2),(5.6,4.75),(4.2,5.1)],'#e0684b',0),
 'BAIXADA':([(3.3,2.55),(5.0,2.6),(7.2,2.7),(7.0,1.95),(5.6,1.7),(4.0,1.75),(3.0,2.0)],'#c89a4e',3)}
cor0={0:'#ffd9cc',1:'#e9edf3',2:'#aeb7c4',3:'#ffe9bf'}
for nome,(c,cor,fase) in bairros.items():
    g=Polygon(liso(c,120)); g=g.intersection(ilha.buffer(-.12)); a=random.uniform(-25,25)
    ax.add_patch(P(list(g.exterior.coords),fc=cor,ec='none',alpha=.62 if fase else .85,zorder=3))
    x0,y0,x1,y1=g.bounds; cx,cy=g.centroid.x,g.centroid.y
    for k in np.arange(-2,2,.115):
        for d in(0,90):
            th=math.radians(a+d); L=LineString([(cx-3*math.cos(th)-k*math.sin(th),cy-3*math.sin(th)+k*math.cos(th)),(cx+3*math.cos(th)-k*math.sin(th),cy+3*math.sin(th)+k*math.cos(th))]).intersection(g)
            for q in getattr(L,'geoms',[L]):
                if not q.is_empty: ax.plot(*q.xy,color='#12151b',lw=.55,alpha=.6,zorder=3.2)
    ax.text(cx,cy,nome,color=cor0[fase],fontsize=15 if fase in(0,3) else 12,weight='bold',ha='center',va='center',zorder=12,linespacing=.95,bbox=dict(boxstyle='round,pad=.25',fc='#0f141bcc',ec='none'))
# represa, rios
rep=Polygon(liso([(6.7,6.5),(7.3,6.9),(7.6,6.1),(8.1,5.7),(7.4,5.3),(7.5,4.5),(6.8,4.7),(6.2,4.25),(5.4,4.45),(5.9,4.75),(6.8,5.3)],300,.03)).buffer(0)
rep=max(getattr(rep,'geoms',[rep]),key=lambda q:q.area); ax.add_patch(P(list(rep.exterior.coords),fc='#1d5e74',ec='#7fb6c4',lw=1.2,zorder=5)); ax.text(7.35,5.75,'REPRESA',color='#d5f0f6',fontsize=11,weight='bold',ha='center',zorder=12)
lin([(9.7,11.95),(7.6,12.0),(5,12.1),(3.0,11.7),(1.9,11.9),(.8,11.6)],'#3b7f92',6,4.4); lin([(3.0,11.7),(2.45,10.6),(2.5,9.3),(2.95,8.2),(3.2,7.2),(3.4,6.4)],'#3b7f92',5,4.4)
# trilho e estrada
tr=lin([(4.55,5.35),(3.75,6.3),(3.45,7.3),(3.15,8.3),(2.8,9.4),(3.1,10.3)],'#52d1b8',4,7); mt=lin([(3.1,10.3),(3.8,10.45),(4.6,10.05),(5.3,10.0)],'#ffd35a',4,7)
lin([(5.9,8.1),(6.0,7.2),(6.4,6.45),(6.5,5.6)],'#c4ccd8',2.2,4.6)
es=lin([(4.5,4.95),(4.75,4.3),(4.2,3.85),(4.95,3.5),(4.35,3.15),(4.9,2.75),(4.8,2.4)],'#f1f3f6',3,7)
for x,y in((4.55,5.35),(3.1,10.3),(5.3,10.0)): ax.add_patch(plt.Circle((x,y),.1,fc='#fff',ec='#12151b',lw=1.5,zorder=13))
bx=dict(boxstyle='round,pad=.3',fc='#0f141bcc',ec='none')
def t(x,y,s,c='#e9edf3',fs=12,**k): ax.text(x,y,s,color=c,fontsize=fs,ha=k.pop('ha','center'),va='center',zorder=14,**k)
t(5,14.05,'SERRA DA CANTAREIRA',c='#cfe8d2',fs=14,weight='bold',bbox=bx); t(6.75,3.45,'SERRA DO MAR',c='#cfe8d2',fs=14,weight='bold',bbox=bx)
t(2.45,3.62,'estrada da serra:\ncurva, neblina, caminhão',fs=10.5,bbox=bx); t(1.75,6.15,'trem até\nPinheiros',c='#8fe9d6',fs=11,bbox=bx); t(4.35,11.2,'metrô até\na Paulista',c='#ffe08a',fs=11,bbox=bx)
t(8.2,2.0,'porto',c='#ffe9bf',fs=11,bbox=bx); t(2.35,1.15,'praia, calçadão,\nmorro e ferry',c='#ffe9bf',fs=11,bbox=bx)
t(10.75,8.2,'M A R',c='#7fb0c4',fs=24,rotation=90); t(5.2,.15,'M A R',c='#7fb0c4',fs=24); t(-.35,7.4,'M A R',c='#7fb0c4',fs=24,rotation=90)
t(-.95,15.75,'O MUNDO DE CR1ME HED1ONDO',fs=21,weight='bold',ha='left')
for i,(c,s) in enumerate((('#e0684b','em construção agora'),('#8b95a6','depois, bairro a bairro'),('#c89a4e','o final do mapa: a praia'))):
    ax.add_patch(plt.Rectangle((8.35,15.62-i*.42),.3,.24,fc=c,ec='none',zorder=14)); t(8.8,15.74-i*.42,s,fs=11.5,ha='left')
ax.set_xlim(ex[0],ex[1]); ax.set_ylim(ex[2],ex[3]); ax.set_aspect('equal'); ax.axis('off')
f.savefig(AQ+'/mundo.png',bbox_inches='tight',pad_inches=0,facecolor=f.get_facecolor())
