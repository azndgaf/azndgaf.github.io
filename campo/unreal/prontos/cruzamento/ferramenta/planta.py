# A planta do cruzamento sai da base da Cidade (prontos/base/cruzamento): borda, cota e pintura. Metros, eixos da rua, origem (570, 0, 20). python3 planta.py recalcula
import numpy as np, cv2, math, os, json
f4=np.float32; AQ=os.path.dirname(os.path.abspath(__file__)); BASE=os.path.abspath(AQ+'/../../base/cruzamento'); GUARDA=os.environ.get('GUARDA','/tmp/cruz'); os.makedirs(GUARDA,exist_ok=True)
LADO=51.2; QX=(-46.2,5.0); Z0=-47.2; XF=56.2; ZF=4.0; PPM=40; NG=(2048,4096)      # dois quadrados de 51,2 m; a grade geral tem 2,5 cm
eixo=lambda x:-23.18+.0147*x; COS=math.cos(.0147); d_=lambda x,z:(z-eixo(x))*COS      # d = distância do eixo da Paulista, positivo para o centro
CENTROS=[3.70,7.0,10.0,12.9]; RET=dict(leste1=-12.65,oeste1=17.0,leste0=-41.6,oeste0=51.4)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def le_base(arq):
    j=json.load(open(f'{BASE}/{arq}.gltf')); B=[open(f"{BASE}/{b['uri']}",'rb').read() for b in j['buffers']]; T={5126:'<f4',5123:'<u2',5125:'<u4'}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
    def ac(i): a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); k=K[a['type']]; assert v.get('byteStride',np.dtype(T[a['componentType']]).itemsize*k)==np.dtype(T[a['componentType']]).itemsize*k; return np.frombuffer(B[v['buffer']],T[a['componentType']],a['count']*k,o).reshape(-1,k)
    for n in j['nodes']:
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']: yield n,p,j,ac
def triangulos(arq,mats):
    O=[]
    for n,p,j,ac in le_base(arq):
        if j['materials'][p['material']]['name'] in mats: O.append((ac(p['attributes']['POSITION'])+np.array(n.get('translation',[0,0,0])))[ac(p['indices']).reshape(-1,3).astype(int)])
    return np.concatenate(O)
def deitado(t): n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); return t[np.abs(n[:,1])>.5*np.linalg.norm(n,axis=1)]
def enche(t,campo,x0=QX[0],z0=Z0,e=PPM):      # altura dos triângulos numa grade
    H,W=campo.shape
    for a in t:
        q=np.stack([(a[:,0]-x0)*e-.5,(a[:,2]-z0)*e-.5],1); lo=np.maximum(np.floor(q.min(0)),0).astype(int); hi=np.minimum(np.ceil(q.max(0)),[W-1,H-1]).astype(int)
        if (hi<lo).any(): continue
        X,Y=np.meshgrid(np.arange(lo[0],hi[0]+1),np.arange(lo[1],hi[1]+1)); D=(q[1,1]-q[2,1])*(q[0,0]-q[2,0])+(q[2,0]-q[1,0])*(q[0,1]-q[2,1])
        if abs(D)<1e-9: continue
        u=((q[1,1]-q[2,1])*(X-q[2,0])+(q[2,0]-q[1,0])*(Y-q[2,1]))/D; v=((q[2,1]-q[0,1])*(X-q[2,0])+(q[0,0]-q[2,0])*(Y-q[2,1]))/D; m=(u>=-1e-3)&(v>=-1e-3)&(u+v<=1.001); campo[Y[m],X[m]]=(u*a[0,1]+v*a[1,1]+(1-u-v)*a[2,1])[m]
def recalcula():
    from scipy.ndimage import distance_transform_edt
    P=deitado(triangulos('chao',('M_pista',))); C=deitado(triangulos('chao',('M_calcada','M_asfalto'))); e=100; W,H=int((XF-QX[0])*e),int((ZF-Z0)*e); M=200; m=np.zeros((H+2*M,W+2*M),np.uint8)
    for t in P: cv2.fillPoly(m,[np.round(((t[:,[0,2]]-[QX[0],Z0])*e+M-.5)*16).astype(np.int32)],255,cv2.LINE_8,4)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); sd=(cv2.distanceTransform((m==0).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((m>0).astype(np.uint8),cv2.DIST_L2,5))/e; sd=cv2.GaussianBlur(sd,(0,0),2.)[M:-M,M:-M]; sd=cv2.resize(sd,NG[::-1],interpolation=cv2.INTER_AREA)
    R=[]
    for T in(P,C): h=np.full(NG,np.nan,f4); enche(T,h); i=distance_transform_edt(np.isnan(h),return_distances=False,return_indices=True); h=h[i[0],i[1]]; R.append(cv2.GaussianBlur(h,(0,0),3))
    np.savez(f'{GUARDA}/campo.npz',sd=sd.astype(f4),yp=R[0],yc=R[1]); print('pista',round(float((sd<0).sum())/PPM**2),'m2, cota',R[0][sd<0].min().round(2),R[0][sd<0].max().round(2))
_C={}
def campo(k,x,z,cub=False):
    if not _C: q=np.load(f'{GUARDA}/campo.npz'); _C.update({a:q[a] for a in q.files})
    x,z=np.broadcast_arrays(np.asarray(x,f4),np.asarray(z,f4)); s=x.shape; n=x.size; w=min(n,8192); m=int(math.ceil(n/w))*w; X=np.zeros(m,f4); Y=np.zeros(m,f4); X[:n]=((x-QX[0])*PPM-.5).ravel(); Y[:n]=((z-Z0)*PPM-.5).ravel(); return cv2.remap(_C[k],X.reshape(-1,w),Y.reshape(-1,w),cv2.INTER_CUBIC if cub else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).ravel()[:n].reshape(s)
sd_pista=lambda x,z:campo('sd',x,z)
class Mapa:      # tela em metros; a borda da vizinha entra por fora
    def __init__(s,n,x0,sobra=0,lar=LADO): s.e=n/LADO; s.n=n; s.b=sobra; s.x0=x0; w=int(round(lar*s.e)); s.X=((np.arange(w,dtype=f4)+.5)/s.e+x0)[None,:]; s.Z=((np.arange(n,dtype=f4)+.5)/s.e+Z0)[:,None]; s.m=np.zeros((n+2*sobra,w+2*sobra),np.uint8)
    def px(s,P): return np.round(((np.asarray(P,float)-[s.x0,Z0])*s.e-.5+s.b)*16).astype(np.int32)
    def poli(s,P,v=255): cv2.fillPoly(s.m,[s.px(P)],v,cv2.LINE_8,4)
    def caixa(s,x0,x1,z0,z1,v=255,ang=0): c=np.array([(x0+x1)/2,(z0+z1)/2]); a=math.radians(ang); R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); s.poli([(R@(np.array(p)-c))+c for p in((x0,z0),(x1,z0),(x1,z1),(x0,z1))],v)
    def linha(s,P,v=255,w=1): cv2.polylines(s.m,[s.px(P)],False,v,w,cv2.LINE_8,4)
    def corta(s,a): return a[s.b:-s.b,s.b:-s.b] if s.b else a
    def sinal(s): a=s.m>127; return s.corta(cv2.distanceTransform(a.astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((~a).astype(np.uint8),cv2.DIST_L2,5))/s.e
    def dist(s): return s.corta(cv2.distanceTransform((s.m<128).astype(np.uint8),cv2.DIST_L2,5))/s.e
def nuvem(X,Z,esc,sem,oit=4,g=.55,ax=1.,az=1.):      # ruído liso no mundo, 0 a 1: o mesmo nos dois quadrados
    if np.ndim(X+Z)<2: X,Z=np.broadcast_arrays(np.asarray(X,f4),np.asarray(Z,f4)); s=X.shape; n=X.size; m=-(-n//4096)*4096; q=lambda a:np.pad(a.ravel(),(0,m-n)).reshape(-1,4096); return nuvem(q(X),q(Z),esc,sem,oit,g,ax,az).ravel()[:n].reshape(s)
    o=0.; t=0.; w=1.
    for k in range(oit):
        ex,ez=esc*ax/2**k,esc*az/2**k; q=np.random.default_rng([sem,k]).random((256,256)).astype(f4); U=((X+100)/ex)%250+2; V=((Z+100)/ez)%250+2; U,V=[a.astype(f4) for a in np.broadcast_arrays(U,V)]; q[:,250:]=q[:,:6]; q[250:]=q[:6]; o=o+w*cv2.remap(q,U.copy(),V.copy(),cv2.INTER_CUBIC); t+=w; w*=g
    return np.clip(.5+(o/t-.5)*2.1,0,1)
def anda(a,b,sem,torto=.12,n=60,ramos=0):      # trinca: caminho torto, com galhos
    r=np.random.default_rng(sem); a,b=np.array(a,float),np.array(b,float); t=np.linspace(0,1,n); L=np.linalg.norm(b-a); d=(b-a)/L; p=np.array([-d[1],d[0]]); o=np.cumsum(r.normal(0,1,n)); o-=np.linspace(o[0],o[-1],n); o=o/(abs(o).max()+1e-6)*torto*L*.35+r.normal(0,min(.012,L*.02),n); P=a+t[:,None]*(b-a)+o[:,None]*p; O=[P]
    for _ in range(ramos): i=r.integers(4,n-4); g=r.choice([-1,1])*r.uniform(.5,1.2); v=np.array([d[0]*math.cos(g)-d[1]*math.sin(g),d[0]*math.sin(g)+d[1]*math.cos(g)]); O+=anda(P[i],P[i]+v*r.uniform(.25,1.3),int(r.integers(1e9)),torto,18,0)
    return O
TAMPAS=[dict(tipo='redonda',x=-6.1,z=-15.2,giro=.4),dict(tipo='redonda',x=5.6,z=-33.6,giro=2.1),dict(tipo='redonda',x=3.6,z=2.75,giro=1.2),dict(tipo='dupla',x=.6,z=-29.9,giro=-.0147),dict(tipo='redonda',x=22.4,z=-12.7,giro=.9),dict(tipo='redonda',x=-26.3,z=-30.1,giro=2.6),dict(tipo='dupla',x=-24.9,z=-14.1,giro=-.0147),dict(tipo='redonda',x=39.6,z=-28.4,giro=1.7),dict(tipo='redonda',x=5.9,z=-45.9,giro=.3)]
# remendos: x0,x1,z0,z1,giro (graus),tom (0 = piche novo, 1 = já quase igual),degrau mm
REMENDOS=[(-4.9,-4.05,-36.2,-9.8,2.2,.42,-5),(.2,6.3,-15.4,-12.6,.8,.18,5),(12.2,15.1,-28.9,-26.6,1.8,.62,-3),(-7.2,-5.0,-16.4,-14.0,-1.,.30,3),(2.5,4.7,1.6,3.75,2.,.35,4),(-19.4,-16.1,-32.9,-31.4,1.2,.70,2),(19.4,33.2,-11.95,-9.55,.84,.50,4),(1.1,2.1,-41.0,-35.0,-3.,.55,-4),(21.3,23.6,-13.9,-11.5,0,.25,3),(-31.,-27.2,-20.9,-19.6,.8,.80,-2),(-36.4,-22.2,-37.0,-34.5,.84,.46,4),(-41.4,-39.6,-15.9,-13.4,2,.30,3),(33.1,34.0,-35.7,-24.6,-2,.60,-4),(46.0,49.4,-31.6,-29.9,.8,.22,4),(38.4,41.1,-18.0,-16.1,1.,.75,-3),(-1.3,1.1,-44.9,-43.0,1.5,.40,3),(52.3,55.,-14.4,-11.9,.8,.35,4)]
JACARE=[(-15.3,-10.35,3.0,1.0),(19.8,-35.9,2.7,1.0),(-27.6,-14.0,1.3,.7),(3.4,2.3,1.4,.8),(9.2,-28.9,1.3,.75),(-43.9,-10.0,2.0,.95),(53.6,-35.2,2.0,.9),(30.5,-15.3,1.2,.7)]
if __name__=='__main__': recalcula()
