# Assa a luz rebatida com cor: para cada ponto de uma grade fina, toda a luz que chega sem ser o sol direto (céu + rebatidas), em harmônicos de grau 1 por canal.
# Traçado de raio com Embree, contra a mesma malha e as mesmas cores do alvo. NÃO usa segundo UV: a grade é por posição no mundo, então vale para qualquer malha nova.
# uso: python3 assa.py pasta camera saida.bin raios
import sys,json,time,numpy as np
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
OBRA=len(sys.argv)>5            # quinto argumento: malha da Obra, que já traz o chão com cor
O,cam,out,NR=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);e=json.load(open(f'{O}/{cam}-est.json'));rng=np.random.default_rng(7)
G=dict(x0=-56.,z0=8.,y0=.3,dx=1.25,dz=1.25,dy=.95,nx=90,nz=42,ny=9)       # vão do MASP e a borda em volta
T=[];A=[];K=[]
for i,q in enumerate(json.load(open(f'{O}/malhas.json'))):
    V=np.fromfile(f'{O}/m{i}.bin',np.float32).reshape(-1,3,3);T.append(V);A.append(np.tile(np.clip(q['cor'],.004,.86),(len(V),1)));K.append(np.full(len(V),1 if q['nome']=='folha' else 0))
a=1500;h=-.35 if OBRA else -.002;T.append(np.array([[[-a,h,-a],[-a,h,a],[a,h,a]],[[-a,h,-a],[a,h,a],[a,h,-a]]],np.float32));A.append(np.full((2,3),.1));K.append(np.zeros(2))
T=np.concatenate(T);A=np.concatenate(A).astype(np.float32);K=np.concatenate(K);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;N=N.astype(np.float32);sc=rs.EmbreeScene();TriangleMesh(sc,T)
# cor do chão por lugar: praça de pedra, calçada, asfalto
def chao(P,al):
    if OBRA: return al
    y=P[:,1]<.25;pr=y&(P[:,2]>16.5)&(P[:,0]>-41)&(P[:,0]<39.5);ca=y&~pr&(np.abs(P[:,2])>13.8);ru=y&(np.abs(P[:,2])<=13.8);al=al.copy();al[pr]=CP;al[ca]=CC;al[ru]=CR;return al
if not OBRA:
    c=np.fromfile(f'{O}/vao-cor.f32',np.float32).reshape(540,960,4);CP=np.median(c[20:150,60:500,:3].reshape(-1,3),0);c=np.fromfile(f'{O}/frente-cor.f32',np.float32).reshape(540,960,4);CC=np.median(c[10:120,40:500,:3].reshape(-1,3),0);c=np.fromfile(f'{O}/canteiro-cor.f32',np.float32).reshape(540,960,4);CR=np.median(c[20:120,100:800,:3].reshape(-1,3),0);print('cores do chão',CP,CC,CR)
P=np.fromfile(f'{O}/{cam}-pano.f32',np.float32).reshape(128,256,4)[...,:3];P=np.minimum(P,6)
def ceu(d): u=((np.arctan2(d[:,2],d[:,0])/(2*np.pi)+.5)*256).astype(int)%256;v=np.clip(((np.arcsin(np.clip(d[:,1],-1,1))/np.pi+.5)*128).astype(int),0,127);return P[v,u]*(d[:,1:2]>-.02)
sd=np.array(e['sol'],np.float32);sd/=np.linalg.norm(sd);sc_=np.array(e['cor'],np.float32)
def bate(o,d):
    prim=np.full(len(o),-1);t=np.full(len(o),1e9,np.float32);viv=np.arange(len(o));oo=o.copy()
    for _ in range(6):        # folha deixa passar metade: dispensa abrir a textura
        r=sc.run(oo[viv].astype(np.float32),d[viv].astype(np.float32),output=1);p=r['primID'];ok=p>=0;f=ok&(K[np.maximum(p,0)]==1)&(rng.random(len(p))<.5);fim=~f;prim[viv[fim]]=p[fim];t[viv[fim]]=np.linalg.norm(oo[viv[fim]]+d[viv[fim]]*r['tfar'][fim,None]-o[viv[fim]],axis=1);oo[viv[f]]+=d[viv[f]]*(r['tfar'][f,None]+.02);viv=viv[f]
        if not len(viv): break
    return prim,t
def tra(o,d,n=5):
    L=np.zeros((len(o),3),np.float32);W=np.ones((len(o),3),np.float32);ix=np.arange(len(o))
    for b in range(n):
        p,t=bate(o,d);f=p<0;L[ix[f]]+=W[ix[f]]*ceu(d[f]);k=~f
        if not k.any(): break
        o,d,p,t,ix=o[k],d[k],p[k],t[k],ix[k];H=o+d*t[:,None];M=N[p];M=np.where((M*d).sum(1,keepdims=True)>0,-M,M);al=chao(H,A[p]);H=H+M*.01;W[ix]*=al;nl=(M*sd).sum(1);s=np.where(nl>0)[0]
        if len(s): q,_=bate(H[s],np.tile(sd,(len(s),1)));v=q<0;L[ix[s[v]]]+=W[ix[s[v]]]*sc_*nl[s[v],None]
        r1,r2=rng.random(len(H)),rng.random(len(H));z=2*r1-1;ph=6.28318*r2;r=np.sqrt(1-z*z);d=M+np.stack([r*np.cos(ph),r*np.sin(ph),z],1);d=(d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9)).astype(np.float32);o=H.astype(np.float32)
    return L
g=G;X=np.stack(np.meshgrid(np.arange(g['ny']),np.arange(g['nz']),np.arange(g['nx']),indexing='ij'),-1).reshape(-1,3);PT=np.stack([g['x0']+(X[:,2]+.5)*g['dx'],g['y0']+X[:,0]*g['dy'],g['z0']+(X[:,1]+.5)*g['dz']],1).astype(np.float32);n=len(PT);S=np.zeros((n,4,3),np.float32);dentro=np.zeros(n);t0=time.time()
LO=32;ang=2.399963
for r0 in range(0,NR,LO):
    i=np.arange(r0,r0+LO)+.5;y=1-2*i/NR;r=np.sqrt(np.maximum(1-y*y,0));gi=np.arange(r0,r0+LO)*ang;D=np.stack([r*np.cos(gi),y,r*np.sin(gi)],1).astype(np.float32);rot=rng.random(n)*6.28;co,si=np.cos(rot),np.sin(rot)
    d=np.stack([D[None,:,0]*co[:,None]-D[None,:,2]*si[:,None],np.tile(D[:,1],(n,1)),D[None,:,0]*si[:,None]+D[None,:,2]*co[:,None]],-1).reshape(-1,3).astype(np.float32);o=np.repeat(PT,LO,0);l=np.minimum(tra(o,d),20).reshape(n,LO,3);dd=d.reshape(n,LO,3);S[:,0]+=l.sum(1);S[:,1:]+=2*np.einsum('nri,nrc->nic',dd,l)
S/=NR
# ponto dentro de parede: maioria dos raios bate no lado de trás da face
d=rng.normal(size=(n,3)).astype(np.float32);d/=np.linalg.norm(d,axis=1,keepdims=True);B=np.zeros(n)
for k in range(9):
    d=np.roll(d,1,0);r=sc.run(PT,d,output=1);p=r['primID'];B+=(p>=0)&((N[np.maximum(p,0)]*d).sum(1)>0)&(K[np.maximum(p,0)]==0)&(r['tfar']<12)
ruim=B>=5;R=S.reshape(g['ny'],g['nz'],g['nx'],12).copy();m=~ruim.reshape(R.shape[:3]);print('dentro de parede',ruim.sum(),'de',n)
for _ in range(4):        # e recebe a média dos vizinhos livres, para não vazar preto
    ac=np.zeros_like(R);w=np.zeros(m.shape)
    for ax in range(3):
        for s in (-1,1): ac+=np.roll(R*m[...,None],s,ax);w+=np.roll(m,s,ax)
    f=(~m)&(w>0);R[f]=ac[f]/w[f][:,None];m=m|f
R=R.reshape(g['ny'],g['nz'],g['nx'],4,3);np.concatenate([R[...,c] for c in range(3)],0).astype(np.float16).tofile(out);json.dump({**g,'sol':e['sol'],'corSol':e['cor'],'raios':NR},open(out.replace('.bin','.json'),'w'));print('tempo %.0f s'%(time.time()-t0),'MB',n*24/1e6,'meio do vão (piso, laje)',S[(1*g['nz']+18)*g['nx']+45,0],S[(7*g['nz']+18)*g['nx']+45,0])
