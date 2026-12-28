import cv2,numpy as np,math,json
from eixo import P,E,S
M=0.15*1900/1511.0
TILES={0:((330637,7393804),46),1:((330821,7393995),46),2:((331008,7394181),43),3:((331220,7394335),29),
 'c0':((330729.5,7393899),46),'c1':((330962.5,7394134),45)}
def px2utm(t,px,py):
    (cx,cy),a=TILES[t]; a=math.radians(a); dx=(px-763.5)*M; dy=(py-394.5)*M
    return cx+dx*math.cos(a)+dy*math.sin(a), cy+dx*math.sin(a)-dy*math.cos(a)
A=np.array(E); SS=np.array(S)
def st(x,y):
    """UTM -> (s ao longo do eixo, t lateral; t>0 = lado direito indo para o centro = ímpar)"""
    p=np.array([x,y]); a=A[:-1]; b=A[1:]; d=b-a; L=np.linalg.norm(d,axis=1); u=d/L[:,None]
    q=p-a; al=np.clip((q*u).sum(1),0,L); al[0]=(q[0]*u[0]).sum() if al[0]==0 else al[0]
    r=q-u*al[:,None]; k=np.argmin((r**2).sum(1)); 
    return SS[k]+al[k], -(u[k,0]*q[k,1]-u[k,1]*q[k,0])
cal=json.load(open('entrada/cal.json')); B=np.array(cal['B']); tb=np.array(cal['tb'])+np.array([1.4,-8.5])
def jogo(x,y): return np.array([x,y])@B+tb
dec=lambda b:(b>>4)*10+(b&15) if (b&15)<10 and (b>>4)<10 else None
VAL=np.array([(i//10)*16+i%10 for i in range(100)])
def qd(v): return np.abs(VAL[None]-np.asarray(v).reshape(-1,1)).argmin(1)
