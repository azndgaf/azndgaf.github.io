"""Previa rapida sem render: python3 previa.py fios.npz saida.jpg"""
import numpy as np,sys
from PIL import Image
f=np.load(sys.argv[1]);c=np.load('cabeca.npz');nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
R=np.random.default_rng(1);V,T=c['V'],c['T'];t=R.integers(0,len(T),1500000);u=R.random((len(t),2));k=u.sum(1)>1;u[k]=1-u[k];p=V[T[t]];pp=p[:,0]+(p[:,1]-p[:,0])*u[:,:1]+(p[:,2]-p[:,0])*u[:,1:];pn=nz(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]))
H=[];Tn=[];To=[]
for g in('massa','penugem','solto'):
    P=f[g+'_P'];k=P.shape[1];m=int(k*5.);a=np.linspace(0,k-1.001,m);i=a.astype(int);w=(a-i)[None,:,None];Q=P[:,i]*(1-w)+P[:,i+1]*w;H.append(Q.reshape(-1,3));Tn.append(nz((P[:,i+1]-P[:,i])).reshape(-1,3));To.append(np.repeat(R.normal(0,.25,len(P)),m))
H=np.concatenate(H);Tn=np.concatenate(Tn);To=np.concatenate(To);im=[];W,Hh=560,680
for cam,al,lz in(((-.12,-1.62,0),(0,.05,-.065),(1.3,-1,.9)),((1.55,-.42,.02),(0,.06,-.065),(1,-1.4,.9)),((-.45,1.68,.04),(0,.08,-.075),(-1.4,1,.9)),((-1.2,-1.1,.02),(0,.06,-.07),(-.2,-1.5,1))):
    cam,al=np.array(cam),np.array(al);d=nz(al-cam);r=nz(np.cross(d,[0,0,1]));up=np.cross(r,d);L=nz(np.array(lz));fo=85/24*W;Z=np.full(W*Hh,9.);I=np.zeros((W*Hh,3))+.35
    def por(P,C):
        q=P-cam;z=q@d;x=(W/2+fo*(q@r)/z).astype(int);y=(Hh/2-fo*(q@up)/z).astype(int);k=(x>=0)&(x<W)&(y>=0)&(y<Hh);j=(y*W+x)[k];z=z[k];C=C[k];o=np.argsort(-z);j,z,C=j[o],z[o],C[o];zz=np.full(W*Hh,9.);zz[j]=z;cc=np.zeros((W*Hh,3));cc[j]=C;m=zz<Z;Z[m]=zz[m];I[m]=cc[m]
    por(pp,np.array([.62,.45,.36])*(.25+.75*np.clip(pn@L,0,1))[:,None]);v=-d;hh=nz(L+v);sp=np.clip(1-(Tn@hh)**2,0,1)**40;df=np.sqrt(np.clip(1-(Tn@L)**2,0,1));out=nz(H-[0,.075,-.02]);sh=np.clip(.55+.6*(out@L),.15,1)
    por(H,np.array([.13,.085,.06])*((.35+.8*df)*sh*np.exp(To))[:,None]+(.33*sp*sh*np.exp(To))[:,None]);im.append(I.reshape(Hh,W,3))
Image.fromarray((np.clip(np.hstack(im),0,1)**(1/1.6)*255).astype('u1')).save(sys.argv[2],quality=90)
