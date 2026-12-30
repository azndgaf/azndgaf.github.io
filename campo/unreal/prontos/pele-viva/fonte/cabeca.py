import numpy as np,cv2,sys; sys.path.insert(0,'/home/claude/azndgaf.github.io/campo/unreal/prontos/pele-viva/fonte')
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
z=np.load('/tmp/pv/corpo.npz'); X=z['X'].astype(float)*100; F=z['F']; uv=z['uv']; cx=-226.43769; X[:,0]-=cx
k=(X[:,2]>121)&(abs(X[:,0])<21)&~((abs(X[:,0])>15.5)&(X[:,2]<131)); f=k[F].all(1); Fk=F[f]; us=np.unique(Fk); nv=-np.ones(len(X),int); nv[us]=np.arange(len(us)); Y=X[us]; Fk=nv[Fk]; U=uv[f]
e=np.r_[Fk[:,[0,1]],Fk[:,[1,2]],Fk[:,[2,3]]]; n,l=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(Y),)*2)); q,c=np.unique(l,return_counts=True); print('peças',n,sorted(c)[-6:])
for i in q[np.argsort(-c)][:6]: P=Y[l==i]; print(i,len(P),P.min(0).round(1),P.max(0).round(1))
t=np.floor(U.mean(1)).astype(int); a,b=np.unique(t,axis=0,return_counts=True); print(np.c_[a,b]); N=np.zeros_like(Y); m=np.cross(Y[Fk[:,2]]-Y[Fk[:,0]],Y[Fk[:,3]]-Y[Fk[:,1]]); [np.add.at(N,Fk[:,i],m) for i in range(4)]; N/=np.linalg.norm(N,axis=1,keepdims=True)
np.savez('/tmp/pv/cabeca0.npz',X=Y,F=Fk,uv=U,N=N,l=l)
import vista; vista.X,vista.F,vista.N=Y,Fk,N; out=[]
for D in((0,-1,0),(1,0,0)):
    B=vista.base(D,(0,0,1)); Zb,I,Q=vista.zbuf(B,np.array([0,-3,156.]),36,900,1150); s=np.clip(I@(np.array([.5,-.6,.6])/.985 if D[1] else np.array([.6,-.6,.5])/.985),0,1); im=(40+200*s); im[Zb<-1e8]=30; im=cv2.cvtColor(im.astype('u1'),8)
    for x in range(0,900,100): cv2.line(im,(x,0),(x,1150),(120,90,30),1); cv2.putText(im,str(x),(x+2,12),0,.4,(0,255,255),1)
    for y in range(0,1150,50): cv2.line(im,(0,y),(900,y),(120,90,30) if y%100==0 else (70,55,25),1); cv2.putText(im,str(y),(2,y+12),0,.4,(0,255,255),1)
    out.append(im)
cv2.imwrite('/tmp/r/a.jpg',np.hstack(out),[1,90])
