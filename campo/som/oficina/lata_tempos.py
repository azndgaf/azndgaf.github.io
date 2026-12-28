# Tempos da lata no filme da abertura, pela mesma conta de campo/filme/cena.py. Rode de campo/: python3 som/oficina/lata_tempos.py
import json,math,numpy as np,re
RO=json.load(open('filme/rola.json'));QR=np.array(RO['q']);bat=RO['bat'];U0=bat[0][0];PR=QR[:,:3]
U1=np.where(np.linalg.norm(PR-PR[-1],axis=1)>.0015)[0][-1]/240
src=open('filme/cena.py').read()
CAI=16.45;CB,CR,CD=17.05,18.20,23.10;T0=14.4
from math import *
cl=lambda x,p=0,q=1:min(q,max(p,x));mx=lambda p,q,k:p+(q-p)*k
def suave(x,X,Y):
    n=len(X); D=[(Y[i+1]-Y[i])/(X[i+1]-X[i]) for i in range(n-1)]; M=[D[0]]+[2*D[i-1]*D[i]/(D[i-1]+D[i]) for i in range(1,n-1)]+[D[-1]]; x=cl(x,X[0],X[-1]); i=max(j for j in range(n-1) if X[j]<=x); h=X[i+1]-X[i]; k=(x-X[i])/h; return Y[i]*(1+2*k)*(1-k)**2+M[i]*h*k*(1-k)**2+Y[i+1]*k*k*(3-2*k)+M[i+1]*h*k*k*(k-1)
def conj(q):return np.array([-q[0],-q[1],-q[2],q[3]])
def rot(q,v):
    x,y,z,w=q;u=np.array([x,y,z]);return v+2*np.cross(u,np.cross(u,v)+w*v)
def rolo(u):
    i=cl(u*240,0,len(QR)-1.001);k=int(i);g=i-k;A,B=QR[k],QR[min(k+1,len(QR)-1)];qa,qb=A[3:],B[3:];qb=qb if qa@qb>0 else -qb;q=qa*(1-g)+qb*g;return A[:3]*(1-g)+B[:3]*g,q/np.linalg.norm(q)
EL_C,EL_D=radians(17),radians(47);UC=.6101
def volta(u,el):
    _,q=rolo(u);d=rot(conj(q),np.array([0,-cos(el),sin(el)]));return atan2(d[0],-d[1])/2/pi
OFF=(UC+1.0-volta(9,EL_D))%1
us=np.arange(U0+.02,U1,1/960);FA=np.unwrap(np.array([volta(u,EL_C) for u in us])*2*np.pi)/2/np.pi;FA=(FA+OFF-UC)*4;sg=np.sign(FA[-1]-FA[0]);FA=np.maximum.accumulate(FA*sg)
def quando(face,dep):
    f0=np.interp(dep,us,FA);alvo=(face*sg)%4;return alvo+4*math.ceil((f0-alvo)/4)
emu=lambda x:float(np.interp(x,FA,us));h=.40;f1=quando(1,U0+.24);f2=quando(2,emu(f1)+.27);f3=quando(3,emu(f2)+.27)
KT=[18.20,18.42,19.72,20.00,21.28,21.56,23.12];KU=[emu(f1-1.5),emu(f1-h),emu(f1+h),emu(f2-h),emu(f2+h),emu(f3-h*.92),emu(f3+h*.92)]
def real(t):
    if t<CR:return mx(U0-.070,U0+.135,(t-CB)/(CR-CB))
    if t<CD:return suave(t,KT,KU)
    return U1-1.42+(t-CD)
ts=np.arange(CB,25.4,1/200);uu=np.array([real(t) for t in ts])
om=np.gradient(np.interp(uu,us,FA)/4,us[1]-us[0]) if 0 else np.gradient(np.interp(uu,us,FA)/4)/np.maximum(np.gradient(uu),1e-9)
taxa=np.gradient(uu)*200
print('U1',U1,'KU',np.round(KU,3));B=[]
for u,v in bat:
    k=np.where(np.diff(np.sign(uu-u)))[0]
    for i in k:
        if abs(uu[i+1]-uu[i])>.05: continue
        B.append((round(float(ts[i]),3),v,round(float(taxa[i]),3)));print('bate u=%.3f v=%.2f filme t=%.3f taxa=%.2f'%(u,v,ts[i],taxa[i]))
for t in np.arange(17.1,25.4,.3): i=int((t-CB)*200);print('%.2f u=%.3f taxa=%.3f voltas/s=%.2f'%(t,uu[i],taxa[i],om[i]*taxa[i]))
json.dump(dict(t=ts.tolist(),taxa=taxa.tolist(),giro=(om*taxa).tolist(),bat=B),open('som/abertura/lata-tempos.json','w'))
