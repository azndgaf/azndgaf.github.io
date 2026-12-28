"""Cenário do verso, pintado em tom e depois gravado. Cada função devolve tom, direção da linha e máscara, no tamanho da nota."""
import numpy as np,cv2,math
from talho import *
S=24;W,H=156*S,66*S
class Tela:
    def __init__(s): s.T=np.ones((H,W),np.float32)*.9; s.D=np.zeros((H,W),np.float32)
    def pol(s,P,tom,ang=None,tom2=None,eixo=1):
        q=np.int32(np.array(P,np.float32)*S*16); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[q],255,cv2.LINE_AA,4); m=m.astype(np.float32)/255.
        if tom2 is None: v=tom
        else: a=np.array(P)[:,eixo]; g=(np.arange(H,dtype=np.float32)[:,None] if eixo else np.arange(W,dtype=np.float32)[None])/S; v=tom+(tom2-tom)*np.clip((g-a.min())/(a.max()-a.min()+1e-6),0,1)
        s.T=s.T*(1-m)+v*m
        if ang is not None: s.D=np.where(m>.5,math.radians(ang),s.D)
    def ret(s,x,y,w,h,*a,**k): s.pol([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],*a,**k)
    def lin(s,P,l,tom): cv2.polylines(s.T,[np.int32(np.array(P,np.float32)*S*16)],False,float(tom),max(1,int(l*S)),cv2.LINE_AA,4)
    def elip(s,x,y,a,b,tom,ang=None):
        m=np.zeros((H,W),np.uint8); cv2.ellipse(m,(int(x*S),int(y*S)),(int(a*S),int(b*S)),0,0,360,255,-1,cv2.LINE_AA); m=m/255.; s.T=(s.T*(1-m)+tom*m).astype(np.float32)
        if ang is not None: s.D=np.where(m>.5,math.radians(ang),s.D)
    def sombra(s,x,y,a,b,f):
        m=np.zeros((H,W),np.float32); cv2.ellipse(m,(int(x*S),int(y*S)),(int(a*S),int(b*S)),0,0,360,1.,-1); s.T=s.T*(1-f*cv2.GaussianBlur(m,(0,0),b*S*.45))
def some(x0,x1,y0,y1,fx,fy):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/S; s=lambda t:np.clip(t,0,1)**1.3; return s((xx-x0)/fx)*s((x1-xx)/fx*1.6)*s((yy-y0)/fy)*s((y1-yy)/fy)
def do3d(nome,x0=60,y0=3.4,fx=14,fy=6,sem=5,grao=.05,luz=1.,x1=None):
    """cena modelada em 3D por nós (cena.html): tom e direção da linha saem da própria geometria"""
    a=cv2.imread(f'cena-{nome}-t.png',0).astype(np.float32)/255.; d=cv2.imread(f'cena-{nome}-d.png').astype(np.float32)/255.; th=.5*np.arctan2(d[...,1]*2-1,d[...,2]*2-1); chao=d[...,0]>.6
    r=np.random.RandomState(sem); g=sum(cv2.resize(r.randn(int(a.shape[0]/e)+2,int(a.shape[1]/e)+2).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC) for e in(150,60,22))/1.7
    a=np.clip(a*luz*(1+grao*g),0,1); a=np.clip(a+.6*(a-cv2.GaussianBlur(a,(0,0),9)),0,1); T=np.ones((H,W),np.float32);D=np.zeros((H,W),np.float32); X,Y=int(x0*S),int(y0*S); h,w=a.shape; w=min(w,W-X); T[Y:Y+h,X:X+w]=a[:,:w]; D[Y:Y+h,X:X+w]=-th[:,:w]
    return T,D,some(x0,x1 or min(x0+94,155.5),y0,y0+58,fx,fy)
def bar(): return do3d('bar')

def agua(nome):
    T,D,V=do3d(nome,fx=16,fy=7); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)/S; ceu=T>.985; ceu=cv2.GaussianBlur(ceu.astype(np.float32),(0,0),1.2)
    raio=.5+.5*np.sin((xx+yy*.45)*.62+np.sin((xx+yy*.45)*.21)*3); a=.60+.26*np.clip(1-yy/40,0,1)+.13*raio*np.clip(1-yy/46,0,1)
    return T*(1-ceu)+np.minimum(T,a)*ceu,np.where(ceu>.5,.05*np.sin(xx*.7+yy*.4),D).astype(np.float32),V
def rio(): return agua('rio')
def aquario(): return agua('aquario')
def praca(): return do3d('praca',fx=16)
def quintal(): return do3d('quintal',fx=16)
def mata(): return do3d('mata',fx=16)
def muro(): return do3d('muro',fx=16)
