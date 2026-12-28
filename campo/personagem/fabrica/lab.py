import numpy as np,json,ctypes,os
from PIL import Image,ImageDraw
F_='/home/claude/fontes/'; ICT=F_+'ICT-VGL_ICT-FaceKit/FaceXModel/'; MH=F_+'makehumancommunity_makehuman/makehuman/data/'
def obj(p,so_v=False):
    V=[];VT=[];F=[];FT=[];G=[];g=''
    for l in open(p):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif so_v: continue
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l[:2]=='g ' or l.startswith('usemtl'): g=l.split()[1]
        elif l.startswith('f '):
            t=[x.split('/') for x in l.split()[1:]];F.append([int(x[0])-1 for x in t]);FT.append([int(x[1])-1 if len(x)>1 and x[1] else -1 for x in t]);G.append(g)
    return np.array(V) if so_v else (np.array(V),np.array(VT),F,FT,G)
def tris(F): return np.array([[f[0],f[i],f[i+1]] for f in F for i in range(1,len(f)-1)])
def normais(P,T):
    n=np.zeros_like(P);fn=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for j in range(3):np.add.at(n,T[:,j],fn)
    return n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-12)
L=ctypes.CDLL('/home/claude/tmp/ras.so')
def foto(P,T,az=0,el=0,W=800,H=800,centro=None,escala=None,cor=None,N=None,ids=False):
    P=np.asarray(P,float);a,e=np.radians(az),np.radians(el)
    R=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])@np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]])
    u=np.unique(T);c=(P[u].min(0)+P[u].max(0))/2 if centro is None else np.array(centro)
    Q=(P-c)@R.T;s=escala or .92*min(W/np.ptp(Q[u,0]),H/np.ptp(Q[u,1]))
    q=np.stack([W/2+Q[:,0]*s,H/2-Q[:,1]*s,Q[:,2]*s],1).astype('f4').copy();N=normais(P,T) if N is None else N;n=(N@R.T).astype('f4').copy()
    c=np.full((len(P),3),.8,'f4') if cor is None else np.broadcast_to(np.asarray(cor,'f4'),(len(P),3)).copy()
    im=np.full((H,W,3),.12,'f4');z=np.full((H,W),-1e9,'f4');I=np.full((H,W),-1,'i4');T=np.ascontiguousarray(T,'i4')
    f=lambda a:a.ctypes.data_as(ctypes.c_void_p);L.ras(W,H,len(T),f(T),f(q),f(n),f(c),f(im),f(z),f(I))
    I2=Image.fromarray((np.clip(im,0,1)**(1/2.2)*255).astype('u1'))
    return (I2,q,z,I) if ids else I2
def lado(*ims):
    W=sum(i.width for i in ims);o=Image.new('RGB',(W,max(i.height for i in ims)));x=0
    for i in ims:o.paste(i,(x,0));x+=i.width
    return o
def alvo(n,N0):
    d=np.zeros((N0,3))
    for l in open(MH+'targets/'+n+'.target'):
        if l.strip() and l[0]!='#': a=l.split(); d[int(a[0])]=[float(x) for x in a[1:4]]
    return d
