"""Trecho do MASP: leitura das folhas do GeoSampa alinhadas à Paulista (ângulo 138, centro 330968,7 7393337,5) nos eixos do jogo."""
import cv2,math,numpy as np
from lib import B,tb,VAL,qd
CX,CY,AN,M1=330968.7,7393337.5,math.radians(138),.18861
def utm(px,py,k=1): dx,dy=(px-763.5)*M1*k,(py-394.5)*M1*k; return CX+dx*math.cos(AN)+dy*math.sin(AN),CY+dx*math.sin(AN)-dy*math.cos(AN)
def jg(E,N): return np.array([E,N])@B+tb
def jp(px,py,k=1): return jg(*utm(px,py,k))
Bi=np.linalg.inv(B)
def pj(x,z,k=1):
    E,N=(np.array([x,z])-tb)@Bi; X,Y=E-CX,N-CY; return 763.5+(X*math.cos(AN)+Y*math.sin(AN))/(M1*k),394.5+(X*math.sin(AN)-Y*math.cos(AN))/(M1*k)
# ---- calibração local: no jogo a Paulista é reta em z = 0; no mapa ela gira 1,5 grau. Ajuste pelas guias (z) e pelas travessas (x)
_im=cv2.cvtColor(cv2.imread('entrada/viam.jpg'),cv2.COLOR_BGR2RGB).astype(int)
def _g(px,py): return _im[int(round(py)),int(round(px))]
def _cinza(c): return abs(c-224).max()<14
def _guias():
    G=[]
    for px in range(20,1510,6):
        a=[y for y in range(320,180,-1) if _cinza(_g(px,y)) and _cinza(_g(px,y-3))]; b=[y for y in range(330,470) if _cinza(_g(px,y)) and _cinza(_g(px,y+3))]
        if a and b and 180<a[0]<270 and 380<b[0]<420: G.append((px,a[0],b[0]))
    return np.array(G,float)
GU=_guias(); _w=np.median(GU[:,2]-GU[:,1]); GU=GU[abs(GU[:,2]-GU[:,1]-_w)<7]
_c=np.array([jp(p,(a+b)/2) for p,a,b in GU]); _k,_b=np.polyfit(_c[:,0],_c[:,1],1); TH=math.atan(_k); _R=np.array([[math.cos(TH),math.sin(TH)],[-math.sin(TH),math.cos(TH)]]); _o=np.array([0,_b]); DX=-3.  # as travessas e os lotes da frente do masp.json estão 3 m para o lado; museu e fundos estão no lugar (use x-3 para eles)
def obra(E,N): return (jg(E,N)-_o)@_R.T+[DX,0]          # UTM -> eixos do masp.json
def op(px,py,k=1): return obra(*utm(px,py,k))
def po(x,z,k=1):
    p=(np.array([x-DX,z]))@_R+_o; E,N=(p-tb)@Bi; X,Y=E-CX,N-CY; return 763.5+(X*math.cos(AN)+Y*math.sin(AN))/(M1*k),394.5+(X*math.sin(AN)-Y*math.cos(AN))/(M1*k)
