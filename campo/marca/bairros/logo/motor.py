# motor de arte-final dos logos: letra recortada, materia de verdade, relevo por distancia, um detalhe. Sem fundo, sem cena.
import sys,math,random,io,numpy as np; sys.path.insert(0,'/home/claude/letra3')
from PIL import Image,ImageDraw,ImageFilter; from scipy import ndimage as nd
from fontTools.ttLib import TTFont
import rua7 as R7, rua5 as R5; M=R5.M
from shapely.geometry import Polygon,LineString,Point,box; from shapely.ops import unary_union,transform; from shapely import affinity as AF
F='/home/claude/letra3/f/node_modules/@fontsource/'
for n,a in dict(Alfa='alfa-slab-one',Ultra='ultra',Bevan='bevan',Yeseva='yeseva-one').items(): M._F[n]=TTFont(f'{F}{a}/files/{a}-latin-400-normal.woff2')
S=4; W,H=620*S,260*S; Y,X=np.mgrid[0:H,0:W].astype('f4')
def ras(g):
    im=Image.new('L',(W*2,H*2)); dr=ImageDraw.Draw(im)
    for p in ([g] if g.geom_type=='Polygon' else [q for q in g.geoms if q.geom_type=='Polygon']):
        dr.polygon([(x*S*2,y*S*2) for x,y in p.exterior.coords],fill=255); [dr.polygon([(x*S*2,y*S*2) for x,y in i.coords],fill=0) for i in p.interiors]
    return np.asarray(im.resize((W,H),Image.LANCZOS),'f4')/255
def cairo(svg):
    import cairosvg; return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 620 260" width="{W}" height="{H}">{svg}</svg>'.encode()))).convert('RGBA'),'f4')/255
def rui(sem,*esc,ax=1,ay=1):   # ruido em oitavas, 0..1
    g=np.random.default_rng(sem); o=0; t=0
    for k,(e,p) in enumerate(esc):
        a=g.random((max(3,int(H/(e*ay))+3),max(3,int(W/(e*ax))+3))).astype('f4'); o=o+p*np.asarray(Image.fromarray(a).resize((W,H),Image.BICUBIC)); t+=p
    return o/t
def forca(v,a,b): return np.clip((v-a)/(b-a),0,1)
def suave(v,s): return nd.gaussian_filter(v,s)
def mov(m,dx,dy): return nd.shift(m,(dy*S,dx*S),order=1)
def dil(m,r): return np.clip(r*S+.5-nd.distance_transform_edt(m<.5),0,1)
def relevo(m,larg,perfil=1.0,extra=None,forte=1.0):   # normal a partir da distancia ate a borda
    d=nd.distance_transform_edt(m>.5); h=np.clip(d/(larg*S),0,1); h=np.sin(h*math.pi/2)**perfil*larg*S*.8; h=suave(h,1.3)
    if extra is not None: h=h+extra
    gy,gx=np.gradient(h); n=np.stack([-gx*forte,-gy*forte,np.ones_like(gx)]); return n/np.linalg.norm(n,axis=0)
def luz(n,dirc=(-.45,-.72,.62),esp=24):
    l=np.array(dirc)/np.linalg.norm(dirc); df=np.clip(np.tensordot(l,n,1),0,1); hv=l+np.array([0,0,1]); hv/=np.linalg.norm(hv); return df,np.clip(np.tensordot(hv,n,1),0,1)**esp
def cor(*c): return np.array(c,'f4')[:,None,None]/255
def lerp(a,b,t): return a*(1-t)+b*t
class Tela:
    def __init__(s): s.c=np.zeros((3,H,W),'f4'); s.a=np.zeros((H,W),'f4')
    def poe(s,c,a):
        a=np.clip(a,0,1); na=a+s.a*(1-a); s.c=np.where(na>1e-4,(c*a+s.c*s.a*(1-a))/np.maximum(na,1e-4),s.c); s.a=na
    def soma(s,c,a): s.poe(np.clip(c,0,1),a)
    def img(s): return Image.fromarray((np.clip(np.concatenate([s.c,s.a[None]]),0,1)*255).astype('u1').transpose(1,2,0),'RGBA')
def corpo(m,dx,dy):   # bloco recortado atras da letra
    o=m.copy(); n=int(max(abs(dx),abs(dy))*S)
    for k in range(1,n+1,2): o=np.maximum(o,nd.shift(m,(dy*S*k/n,dx*S*k/n),order=0))
    return o
def sombra(t,m,dx=2,dy=4,b=5,a=.55): t.poe(cor(0,0,0)*np.ones((3,1,1)),suave(mov(m,dx,dy),b*S/2)*a)
