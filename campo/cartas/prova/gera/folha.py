import subprocess,os,sys
from tatu import *
def roda(prog,W,H,fig,var):
    f=f'/tmp/ct/g_{prog}_{fig}_{var}_{W}.b'
    if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime('/tmp/ct/'+prog): subprocess.run(['/tmp/ct/'+prog,str(W),str(H),f],env={**os.environ,'FIG':str(fig),'VAR':str(var)},check=True)
    return le(f,W,H)
def palhaco(W=1300,H=1625,var=0):
    b=roda('palhaco',W,H,0,var);g=W/900;m=b[...,4];k=tatua(b,claro={3:.7,4:.42,1:.12,15:.15},preto=(6,10,8),escuro={12:.2,5:.6,9:.30,16:.30,2:.12,7:.30},g=g)
    hair=m==12;L=traco(b,g,.42);k2=np.where(hair,.80,k);k2=penteia(k2,b,hair,58*g,3.6*g,int(3800),esc=(1.0,.0),curva=.9,volta=1.5,abre=.5,passos=14);out=np.where(cv2.dilate(hair.astype(np.uint8),np.ones((3,3)))>0,k2,k);ex=k2*(b[...,0]>9e3);out=np.maximum(out,ex)
    keep=np.where(cv2.dilate(hair.astype(np.uint8),np.ones((9,9)))>0,0,1);return np.maximum(out,L*keep),b
def sabia(W=1000,H=1200,var=0):
    b=roda('folha',W,H,5,var);g=W/900;m=b[...,4];k=tatua(b,claro={14:.35,2:.05},preto=(8,),escuro={10:.12,11:.10,5:.25,1:.10,13:.1},g=g)
    for ms,comp,la,n,es in((1,30,3.0,2600,(1,.06)),(2,24,2.4,1500,(.85,.0)),(3,17,2.0,420,(.95,.1)),(10,30,4.2,650,(1,.12))): k=penteia(k,b,m==ms,comp*g,la*g,n,esc=es,abre=.16,curva=.18)
    return np.maximum(k,traco(b,g,.45,ig=((2,1),(3,1)))),b
if __name__=='__main__':
    a,_=palhaco(650,812);b,_=sabia(650,812);c=tatua(roda('folha',650,812,1,0),claro={22:.6,20:.2,4:.2},preto=(6,),g=.72);d=tatua(roda('folha',650,812,2,2),claro={17:.3},escuro={18:.3,19:.2},g=.72);cv2.imwrite('v.png',(255*(1-.93*np.hstack([a,b,c]))).clip(0,255).astype(np.uint8))
