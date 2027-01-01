# o nome escrito pelo brilho do vidro: cada letra segue a curva do domo, projetada com a mesma camera da maquete
import sys,math,numpy as np; sys.path.insert(0,'/home/claude/logo'); sys.path.insert(0,'/home/claude/letra3')
import warnings; warnings.filterwarnings('ignore')
from PIL import Image,ImageDraw; from scipy import ndimage as nd
from fontTools.ttLib import TTFont; import rua5 as R5; M=R5.M
from shapely.ops import transform,unary_union; from shapely import affinity as AF
F='/home/claude/letra3/f/node_modules/@fontsource/'; A,B,Hh=3.0,1.95,2.22; CAM=np.array([0,-16.6,3.75]); ALV=np.array([0,0,.78]); LENS=80
def proj(P,w,h):
    f=ALV-CAM; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); d=P-CAM; z=d@f; k=LENS/36*w; return np.stack([w/2+(d@r)/z*k,h/2-(d@u)/z*k],-1)
def letras(w,h,fonte='josefin-sans/files/josefin-sans-latin-700-normal',txt='IBIRAPUERA',r0=.655,r1=.895,teto=55,ls=12,so=None):
    M._F['nm']=TTFont(f'{F}{fonte}.woff2'); L=[];x=0
    for i,ch in enumerate(txt): g=M.palavra('nm',ch,100,0,0)[0]; b=g.bounds; g=AF.scale(AF.translate(g,-b[0],-b[3]),1,100/(b[3]-b[1]),origin=(0,0)); wd=b[2]-b[0]; L.append((g,x)); x+=wd+ls+{'RA':-7,'AP':-3,'PU':0}.get(txt[i:i+2],0)
    tot=x-ls; th=np.linspace(-math.radians(teto),math.radians(teto),600); rm=(r0+r1)/2; cx,cz=rm*A*np.sin(th),rm*Hh*np.cos(th); s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(cx),np.diff(cz)))]); s/=s[-1]; o=[]
    for g,x0 in L:
        def f(px,py,z=None): px=np.asarray(px,float); py=np.asarray(py,float); t=np.interp((px+x0)/tot,s,th); r=r0+(r1-r0)*(-py/100); P=np.stack([r*A*np.sin(t),-B*np.sqrt(np.clip(1-r*r,0,1))*1.002,r*Hh*np.cos(t)],-1); q=proj(P,w,h); return q[:,0],q[:,1]
        o.append(transform(f,g.segmentize(1.5)).buffer(0))
    return o
def ras(g,w,h,Q=3):
    im=Image.new('L',(w*Q,h*Q)); d=ImageDraw.Draw(im)
    for p in ([g] if g.geom_type=='Polygon' else g.geoms): d.polygon([(x*Q,y*Q) for x,y in p.exterior.coords],fill=255); [d.polygon([(x*Q,y*Q) for x,y in i.coords],fill=0) for i in p.interiors]
    return np.asarray(im.resize((w,h),Image.LANCZOS),'f4')/255
def domo(w,h):   # silhueta do vidro na tela
    th=np.linspace(0,2*math.pi,200); P=[]
    for e in np.linspace(0,math.pi/2,40): P.append(np.stack([A*np.cos(e)*np.cos(th),B*np.cos(e)*np.sin(th),np.full_like(th,Hh*np.sin(e)**.97-.008)],-1))
    from shapely.geometry import MultiPoint; return MultiPoint([tuple(q) for q in proj(np.concatenate(P),w,h)]).convex_hull
def monta(foto,mask=None):
    a=np.asarray(foto.convert('RGBA'),'f4')/255; h,w=a.shape[:2]; k=w/1600; Y,X=np.mgrid[0:h,0:w].astype('f4'); D=domo(w,h); md=ras(D,w,h); x0,y0,x1,y1=D.bounds; v=np.clip((Y-y0)/(y1-y0),0,1)
    # ceu de fim de tarde la dentro
    c=np.array([[.16,.30,.50],[.42,.58,.70],[.98,.74,.50]]); u=np.clip(v/.62,0,1)[...,None]; ceu=np.where(u<.55,c[0]*(1-u/.55)+c[1]*u/.55,c[1]*(1-(u-.55)/.45)+c[2]*(u-.55)/.45); cl=np.random.default_rng(4).random((9,14)); nu=np.asarray(Image.fromarray(cl.astype('f4')).resize((w,h),Image.BICUBIC)); ceu=ceu+(np.clip(nu-.55,0,1)*np.clip(1-np.abs(v-.42)/.25,0,1))[...,None]*np.array([.55,.42,.36]); ac=md*.90
    al=a[...,3]+ac*(1-a[...,3]); cor=(a[...,:3]*a[...,3:]+ceu*(ac*(1-a[...,3]))[...,None])/np.maximum(al,1e-4)[...,None]
    def poe(c_,m): nonlocal cor,al; m=np.clip(m,0,1); na=m+al*(1-m); cor=(np.array(c_)*m[...,None]+cor*(al*(1-m))[...,None])/np.maximum(na,1e-4)[...,None]; al=na
    # o brilho: um reflexo comprido acompanha o domo, e no meio dele a luz vira letra
    from shapely.geometry import Polygon
    def faixa(r0,r1,t0,t1,pico=.45,n_=160):
        th=np.radians(np.linspace(t0,t1,n_)); q=np.linspace(0,1,n_); gr_=np.where(q<pico,np.sin(q/pico*math.pi/2),np.cos(np.clip((q-pico)/(1-pico),0,1)*math.pi/2)); gr_=np.clip(gr_,0,1)**.8; rm=(r0+r1)/2; e=(r1-r0)/2; f=lambda r:proj(np.stack([r*A*np.sin(th),-B*np.sqrt(np.clip(1-r*r,0,1)),r*Hh*np.cos(th)],-1),w,h); g=Polygon(np.concatenate([f(rm+e*gr_),f(rm-e*gr_)[::-1]])).buffer(.01); return ras(g,w,h)
    gb=lambda m,s:nd.gaussian_filter(m,s*k); L=letras(w,h); mm=np.zeros((h,w),'f4')
    for g in L: mm=np.maximum(mm,ras(g,w,h))
    poe((1,1,1),gb(faixa(.955,.975,-78,58,.35),.9)*.85); poe((1,.97,.90),gb(faixa(.935,.945,-60,20,.4),.7)*.5); poe((1,.95,.86),gb(faixa(.93,.965,64,84,.5),1.2)*.55)
    poe((.03,.09,.17),gb(nd.shift(mm,(2.5*k,1*k),order=1),3.0)*.50)
    poe((1,.93,.78),gb(mm,16)*.50); poe((1,.97,.90),gb(mm,5)*.40)
    di=nd.distance_transform_edt(mm>.5)/k; ro=np.clip(1-di/3.2,0,1); u=(X-x0)/(x1-x0); cla=np.clip(1.05-.7*np.abs(u-.36)**1.1,0,1)*np.clip(1.06-.6*v,0,1)   # miolo leitoso, borda acesa
    poe((.97,.985,1),mm*(.80+.14*cla)); poe((1,1,1),mm*ro*.95); lo_=np.clip(mm-nd.shift(mm,(-1.8*k,-1.4*k),order=1),0,1); poe((1,.80,.52),lo_*.75)
    def est(x,y,r,f):
        dx,dy=np.abs(X-x)/k,np.abs(Y-y)/k; poe((1,1,.97),(np.exp(-dx/r-dy*.9)+np.exp(-dy/r-dx*.9)+np.exp(-(dx**2+dy**2)/30))*f)
    q=proj(np.array([[.965*A*math.sin(-.55),-B*.26,.965*Hh*math.cos(.55)]]),w,h)[0]; est(q[0],q[1],17,.95)
    bo=np.clip(ras(D,w,h)-ras(D.buffer(-2.2*k),w,h),0,1)*np.clip(1.15-v*.8,0,1); poe((.93,.97,1),gb(bo,.8)*.8)
    return Image.fromarray((np.clip(np.dstack([cor,al]),0,1)*255).astype('u1'),'RGBA')
def fundo(im): g=np.linspace(0,1,im.height)[:,None,None]; g=np.array([30,36,52])*(1-g)+np.array([112,84,78])*g; n=Image.fromarray(np.broadcast_to(g,(im.height,im.width,3)).astype('u1').copy()); n.paste(im,(0,0),im); return n
if __name__=='__main__': fundo(monta(Image.open(sys.argv[1]))).save(sys.argv[2],quality=93)
