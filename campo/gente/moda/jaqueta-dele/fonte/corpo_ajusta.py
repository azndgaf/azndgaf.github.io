# leva o corpo de base para um arquivo de medidas: python3 corpo_ajusta.py medidas.json saida.npz
import numpy as np,json,sys
from scipy.spatial import ConvexHull
m=json.load(open(sys.argv[1]));d=dict(np.load('corpo_ele.npz' if len(sys.argv)<4 else sys.argv[3],allow_pickle=True));v=d['v'].copy();W=d['W'];nm=list(d['nomes']);om,co,pu=[d[k].copy() for k in('om','co','pu')]
k=m['Height']/100/v[:,2].max();v*=k;om*=k;co*=k;pu*=k;H=v[:,2].max();col=lambda *t:W[:,[i for i,n in enumerate(nm) if any(x in n for x in t)]].sum(1);arm=col('upperarm','lowerarm','hand','thumb','index','middle','ring','pinky');t=v[arm<.5]
def volta(z):
    p=t[abs(t[:,2]-z)<.005][:,:2];h=p[ConvexHull(p).vertices];return np.linalg.norm(h-np.roll(h,1,0),axis=1).sum(),(h[:,1].max()+h[:,1].min())/2
A=float(d['ax'][1])*k;zs=np.linspace(.70*H,A-.004,25);zp=zs[np.argmax([volta(z)[0] for z in zs])];zs=np.linspace(.58*H,.66*H,25);zc=zs[np.argmin([volta(z)[0] for z in zs])];zs=np.linspace(.47*H,.55*H,25);zq=zs[np.argmax([volta(z)[0] for z in zs])]
Z=[.40*H,zq,zc,zp,.82*H,.87*H];f=[1]+[m[c]/100/volta(z)[0] for c,z in(('Hip',zq),('Waist',zc),('Chest',zp))];f+=[1+(f[3]-1)*.6,1];cy=np.interp(v[:,2],[zq,zc,zp],[volta(z)[1] for z in(zq,zc,zp)]);g=np.interp(v[:,2],Z,f);dx=np.c_[v[:,0]*(g-1),(v[:,1]-cy)*(g-1),0*g]*(1-arm)[:,None]
sd=np.sign(v[:,0]);so=om[0]*(np.interp(om[2],Z,f)-1)*.5;L=np.linalg.norm(co-om)+np.linalg.norm(pu-co);e=m['Ombro ao punho']/100/L;u,w=(co-om)/np.linalg.norm(co-om),(pu-co)/np.linalg.norm(pu-co);Lu,Lw=np.linalg.norm(co-om),np.linalg.norm(pu-co);x=v*np.c_[sd,1+0*sd,1+0*sd];a=(np.clip((x-om)@u,0,Lu)*(e-1))[:,None]*u+(np.clip((x-co)@w,0,Lw)*(e-1))[:,None]*w+[so,0,0];dx+=a*np.c_[sd,1+0*sd,1+0*sd]*arm[:,None];v+=dx;off=np.array([so,0,0]);om=om+off;co=om+u*Lu*e;pu=co+w*Lw*e;t=v[arm<.5]
print({'peito':round(100*volta(zp)[0],1),'cintura':round(100*volta(zc)[0],1),'quadril':round(100*volta(zq)[0],1),'ombro ao punho':round(100*(np.linalg.norm(co-om)+np.linalg.norm(pu-co)),1),'altura':round(100*v[:,2].max(),1)});d.update(v=v,om=om,co=co,pu=pu,z=np.array([zp,zc,zq]),ax=np.array(d['ax'])*k);np.savez(sys.argv[2],**d)
