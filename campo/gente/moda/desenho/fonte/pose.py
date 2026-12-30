import numpy as np,json,ctypes,os
D='./'
L=ctypes.CDLL(D+'cr/ras.so')
def R(ax,g):
    a=np.radians(g);ax=np.array(ax,float);ax/=np.linalg.norm(ax);x,y,z=ax;c,s=np.cos(a),np.sin(a);C=1-c
    return np.array([[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]])
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
_c={}
def carrega(w):
    if w not in _c:
        d=np.load(D+f'corpo_{w}.npz',allow_pickle=True);j=json.load(open(D+f'osso_{w}.json'))
        _c[w]=(d['v'].astype(float),d['f'].astype(np.int32),d['W'].astype(float),[str(n) for n in d['nomes']],{k:np.array(v) for k,v in j['J'].items()},j['pais'])
    return _c[w]
def posa(w,rot,giro=0,desloca=(0,0,0)):
    """rot: {osso: [(eixo,graus),...]} em eixos do mundo aplicados no osso, antes dos pais"""
    v,f,W,nm,J,pa=carrega(w)
    M={}
    def mat(b):
        if b in M:return M[b]
        r=np.eye(3)
        for ax,g in rot.get(b,[]): r=R(ax,g)@r
        T=np.eye(4);T[:3,:3]=r;T[:3,3]=J[b]-r@J[b]
        p=pa.get(b)
        M[b]=T if p is None or p not in J else mat(p)@T
        return M[b]
    ms=np.stack([mat(b) for b in nm])
    vh=np.c_[v,np.ones(len(v))]
    o=np.einsum('vb,bij,vj->vi',W/W.sum(1,keepdims=True),ms[:,:3],vh)
    jj={b:(mat(b)@np.r_[J[b],1])[:3] for b in J if b in nm}
    g=R(Z,giro);o=o@g.T;jj={b:g@p for b,p in jj.items()}
    dz=o[:,2].min();o[:,2]-=dz
    for b in jj:jj[b]=jj[b]-[0,0,dz]
    return o,f,np.argmax(W,1),jj,nm
def normais(o,f):
    n=np.cross(o[f[:,1]]-o[f[:,0]],o[f[:,2]]-o[f[:,0]]);N=np.zeros_like(o)
    for k in range(3):np.add.at(N,f[:,k],n)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def rende(o,f,bone,S=10,W=1200,H=2100,cx=600,chao=2000,elev=0):
    """devolve z,normal(cam),osso. px: x=cx+100*S*x  y=chao-100*S*z"""
    N=normais(o,f);e=R(X,elev)
    p=o@e.T;n=N@e.T
    V=np.c_[cx+100*S*p[:,0],chao-100*S*p[:,2],100*p[:,1]].astype(np.float32).copy()
    nn=n.astype(np.float32).copy();b=bone.astype(np.int32).copy();ff=f.astype(np.int32).copy()
    z=np.zeros((H,W),np.float32);O=np.zeros((H,W,3),np.float32);I=np.zeros((H,W),np.int32)
    q=lambda a:a.ctypes.data_as(ctypes.c_void_p)
    L.ras(len(V),q(V),q(nn),q(b),len(ff),q(ff),W,H,q(z),q(O),q(I))
    return z,O,I
