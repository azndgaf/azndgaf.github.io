"""Plaquinhas da traseira: letra em relevo, tarja preta com filete, sigla em esmalte. Posição em metros (y para a esquerda do carro, z do chão), medida na chapa.
item: dict(txt, y, z, alt, mat='cromado', tarja=False, inclina=0, larg=1, junto='e'|'d'|'c', fonte=None, esp=0, pol=None[polígonos prontos, do SVG, em metros])"""
import numpy as np, os
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
from shapely.affinity import translate, affine_transform
from pecas import *
from pecas import base, relevo
FONTE=os.environ.get('FONTE_CARRO','/home/claude/atelie/fonte.ttf')
def contorno(txt,alt,fonte=None,inclina=0,larg=1.,esp=0.):
    from matplotlib.textpath import TextPath; from matplotlib.font_manager import FontProperties
    fp=FontProperties(fname=fonte or FONTE); r=TextPath((0,0),'H',size=100,prop=fp).get_extents(); tam=100*alt/r.height; x=0; g=[]
    for ch in txt:                               # letra por letra, para abrir o espaço entre elas
        if ch==' ': x+=alt*.42*larg; continue
        an=[Polygon(p).buffer(0) for p in TextPath((0,0),ch,size=tam,prop=fp).to_polygons() if len(p)>3]; an.sort(key=lambda a:-a.area); l=[]
        for a in an:
            for k,b in enumerate(l):
                if b.contains(a.representative_point()): l[k]=b.difference(a); break
            else: l.append(a)
        l=unary_union(l); a,_,b,_=l.bounds; g.append(affine_transform(l,[larg,inclina,0,1,x-a*larg,0])); x+=(b-a)*larg+alt*(.15+esp)
    g=unary_union(g); return g.buffer(alt*.010)
def _na_chapa(C,y,z):
    a,b=0.,75.; s=1 if y>=0 else -1
    for _ in range(40):
        m=(a+b)/2
        if abs(C.volta_em('t',[[m,z]])[0][1])<abs(y): a=m
        else: b=m
    p=C.volta_em('t',[[m,z]])[0]*[1,s,1]; return p
def poe(M,C,i):
    g=i.get('pol') or contorno(i['txt'],i['alt'],i.get('fonte'),i.get('inclina',0),i.get('larg',1.),i.get('esp',0)); x0,z0,x1,z1=g.bounds; L=x1-x0; alt=z1-z0
    j=i.get('junto','c'); yc=i['y']+{'e':-L/2,'d':L/2,'c':0}[j]           # de trás, a esquerda do carro (+y) fica à esquerda de quem olha
    e,d=_na_chapa(C,yc+L*.42,i['z']),_na_chapa(C,yc-L*.42,i['z']); b_,t_=_na_chapa(C,yc,i['z']-alt/2),_na_chapa(C,yc,i['z']+alt/2); m=_na_chapa(C,yc,i['z'])
    u=(d-e)/np.linalg.norm(d-e); v=t_-b_; v=v-u*(u@v); v/=np.linalg.norm(v); n=np.cross(u,v); B=np.stack([u,v,n])
    if n[0]>0: raise SystemExit('plaquinha virada para dentro')
    o=m; flecha=max(0,float((m-(e+d)/2)@n)); g=translate(g,-(x0+x1)/2,-(z0+z1)/2); h0=.0004
    if i.get('tarja'):
        px,pz=alt*.55,alt*.42; t=box(-L/2-px,-alt/2-pz,L/2+px,alt/2+pz); t=t.buffer(-alt*.22).buffer(alt*.22); relevo(M,t,lambda a,b:0*a+.0022,o,B,'preto',passo=.012,lado=.006+flecha,bisel=.0005,borda=.0016)
        f=t.buffer(-alt*.07).difference(t.buffer(-alt*.13)); relevo(M,f,lambda a,b:0*a+.0027,o,B,'cromado',passo=.012,lado=.001,bisel=.0002,borda=.0016); h0=.0020
    relevo(M,g,lambda a,b:0*a+h0+max(.0018,min(.0034,alt*.11)),o,B,i.get('mat','cromado'),passo=.010,lado=.004+flecha,bisel=.0005,borda=.0009)
