"""forma.py -> /tmp/pv/m/forma.npz: braço da base CC0, juntas, veias, e a malha com veia e nó levantados de verdade. cm"""
import numpy as np
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra; from scipy.spatial import cKDTree
z=np.load('/tmp/pv/braco0.npz'); X=z['X']*100; F=z['F']; uv=z['uv']; l=np.load('/tmp/pv/linhas.npz'); nor=lambda a:a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-9)
K=['polegar','indicador','medio','anelar','minimo']; TH=[92,15,22,10,-17]; JT=[(3.5,3.5,99),(2.9,5.15,99),(3.15,6.35,99),(3.1,6.1,99),(2.4,4.15,99)]      # DIP, PIP: distância da ponta
D=[]      # por dedo: origem, eixo, dorso, lado
for k,th in zip(K,TH):
    P=l[k]; ax=nor(P[1]-P[8]); e1=nor(np.array([1.,0,.1])-ax*(ax@np.array([1.,0,.1]))); e2=np.cross(ax,e1); a=np.radians(th); d=l['d_'+k]; h=((X[d<3.4]-P[5])@ax).max(); D.append(np.stack([P[5]+ax*h,ax,e1*np.cos(a)+e2*np.sin(a),-e1*np.sin(a)+e2*np.cos(a)]))
D=np.array(D)
# veias marcadas em pixel na vista do dorso
vm,va=np.load('/tmp/pv/v_mao.npz'),np.load('/tmp/pv/v_ante.npz')
def sobe(v,pts,s,jit=2.2,mm=1.):
    p=np.array(pts,float); t=np.arange(len(p)); u=np.linspace(0,len(p)-1,len(p)*24)
    def cr(q):
        i=np.clip(u.astype(int),0,len(p)-2); f=(u-i)[:,None]; g=lambda j:q[np.clip(j,0,len(p)-1)]; a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
    q=cr(p); r=np.random.default_rng(s); w=sum(np.sin(u[:,None]*r.uniform(1.,3.4)+r.uniform(0,6.28,2))*jit*r.uniform(.4,1) for _ in range(4)); q=q+w; o=v['Q'][np.clip(q[:,1].astype(int),0,1149),np.clip(q[:,0].astype(int),0,899)]; ok=np.abs(o).sum(1)>1; return o[ok]
def px(v,Y): W,H=900,1150; q=(Y-v['c'])@v['B'].T*float(v['esc']); return [W/2+q[0],H/2-q[1]]
M=[([(412,712),(424,650),(442,590),(462,530),(497,470),(505,410),(484,340),(458,262),(440,170),(430,80),(425,8)],1.),
   ([(506,712),(520,650),(532,575),(524,522),(497,470)],.85),
   ([(602,728),(606,660),(596,592),(585,525),(590,452),(601,384),(592,300),(572,205),(580,100),(592,8)],.95),
   ([(532,575),(556,548),(596,560)],.55),([(236,540),(292,500),(345,452),(400,392),(440,325),(458,262)],.7),([(372,628),(402,578),(436,540),(462,530)],.6),([(648,712),(642,628),(622,560),(585,525)],.6),
   ([(505,410),(545,395),(590,452)],.4),([(425,8),(470,60),(572,205)],.0)]
V=[]; w=[]
for i,(p,f) in enumerate(M):
    if f>0: o=sobe(vm,p,i); V.append(o); e=np.linspace(0,1,len(o)); w.append(f*(.35+.65*np.clip(e/.22,0,1))*(1+.10*np.sin(e*17+i)))      # nasce fina no dedo
a0,b0=px(va,V[0][-1]),px(va,V[2][-1])
A=[([a0,(262,800),(276,720),(284,640),(291,560),(301,470)],.62),([b0,(371,820),(386,740),(400,640),(395,540),(411,440)],.5),([(386,740),(346,680),(311,612),(289,560)],.35),([(262,800),(322,772),(386,740)],.25)]
for i,(p,f) in enumerate(A): o=sobe(va,p,20+i,1.6); V.append(o); e=np.linspace(0,1,len(o)); f0,f1=[(1.,.30),(.95,.22),(.42,.30),(.45,.35)][i]; w.append((f0+(f1-f0)*e**.7)*(1+.10*np.sin(e*13+i)))      # continua a da mão e afunda
VP=np.concatenate(V); VW=np.concatenate(w); print('veia',len(VP),'pontos')
np.savez('/tmp/pv/m/forma.npz',X=X,F=F,uv=uv,N=l['N'],D=D,JT=np.array(JT),VP=VP,VW=VW)
