# Referencial do lado de lá da Augusta: x ao longo da fachada, subindo para a Paulista; y negativo para a rua; z para cima. Lê os glTF da obra e mede o chão velho.
import json,os,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); UN=os.path.normpath(AQ+'/../../unreal')+'/'; EX=UN+'exporta/obra/'
A=np.array([560.98-570,0,115.05-20]); B=np.array([561.51-570,0,92.55-20]); u=(B-A)/np.linalg.norm(B-A); n=np.array([-u[2],0,u[0]]); n=n if n[0]>0 else -n      # u: sobe; n: para a rua (+X do glTF)
def local(P): P=np.asarray(P,float)-A; return np.stack([P@u,-(P@n),P[...,1]],-1)
def mundo(p): p=np.asarray(p,float); return A+p[...,:1]*u-p[...,1:2]*n+p[...,2:3]*np.array([0,1,0])
T_={5126:np.float32,5125:np.uint32,5123:np.uint16,5121:np.uint8}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
class G:
    def __init__(s,arq): s.arq=arq; s.j=json.load(open(arq)); s.b=open(os.path.join(os.path.dirname(arq),s.j['buffers'][0]['uri']),'rb').read()
    def acc(s,i): q=s.j['accessors'][i]; v=s.j['bufferViews'][q['bufferView']]; t=T_[q['componentType']]; k=NC[q['type']]; f=np.frombuffer(s.b,t,k*q['count'],v.get('byteOffset',0)+q.get('byteOffset',0)).reshape(-1,k); return f.astype(float)/(np.iinfo(t).max if q.get('normalized') else 1)
    def nos(s):
        for nd in s.j['nodes']:
            if 'mesh' in nd: yield nd,s.j['meshes'][nd['mesh']]['primitives'],np.array(nd.get('translation',[0,0,0]),float)
