# Assa a luz rebatida com cor: para cada ponto de uma grade fina, toda a luz que chega sem ser o sol direto (céu + rebatidas), em harmônicos de grau 1 por canal.
# Traçado de raio com Embree, contra a mesma malha e as mesmas cores do alvo. NÃO usa segundo UV: a grade é por posição no mundo, então vale para qualquer malha nova.
# Sai em partes que o jogo soma com a cor do momento: céu, sol em várias alturas do dia e (com o arquivo de luzes) lâmpadas.
# uso: python3 assa.py pasta camera saida.bin raios [obra] [luzes.json] ['{"x0":..., "piso":...}']
import sys,json,time,numpy as np
from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
OBRA=len(sys.argv)>5            # quinto argumento: malha da Obra, que já traz o chão com cor
O,cam,out,NR=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]);e=json.load(open(f'{O}/{cam}-est.json'));rng=np.random.default_rng(7)
G=dict(x0=-56.,z0=8.,y0=.3,dx=1.25,dz=1.25,dy=.95,nx=90,nz=42,ny=9)       # vão do MASP e a borda em volta
T=[];A=[];K=[]
for i,q in enumerate(json.load(open(f'{O}/malhas.json'))):
    V=np.fromfile(f'{O}/m{i}.bin',np.float32).reshape(-1,3,3);T.append(V);A.append(np.tile(np.clip(q['cor'],.004,.86),(len(V),1)));K.append(np.full(len(V),1 if q['nome']=='folha' else 0))
if len(sys.argv)>7: G.update(json.loads(sys.argv[7]))          # outro trecho: canto, passo e tamanho da grade; 'piso' = altura do terreno em volta
a=1500;h=G.pop('piso',-.35 if OBRA else -.002);T.append(np.array([[[-a,h,-a],[-a,h,a],[a,h,a]],[[-a,h,-a],[a,h,a],[a,h,-a]]],np.float32));A.append(np.full((2,3),.1));K.append(np.zeros(2))
T=np.concatenate(T);A=np.concatenate(A).astype(np.float32);K=np.concatenate(K);N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12;N=N.astype(np.float32);sc=rs.EmbreeScene();TriangleMesh(sc,T)
# cor do chão por lugar: praça de pedra, calçada, asfalto
def chao(P,al):
    if OBRA: return al
    y=P[:,1]<.25;pr=y&(P[:,2]>16.5)&(P[:,0]>-41)&(P[:,0]<39.5);ca=y&~pr&(np.abs(P[:,2])>13.8);ru=y&(np.abs(P[:,2])<=13.8);al=al.copy();al[pr]=CP;al[ca]=CC;al[ru]=CR;return al
if not OBRA:
    c=np.fromfile(f'{O}/vao-cor.f32',np.float32).reshape(540,960,4);CP=np.median(c[20:150,60:500,:3].reshape(-1,3),0);c=np.fromfile(f'{O}/frente-cor.f32',np.float32).reshape(540,960,4);CC=np.median(c[10:120,40:500,:3].reshape(-1,3),0);c=np.fromfile(f'{O}/canteiro-cor.f32',np.float32).reshape(540,960,4);CR=np.median(c[20:120,100:800,:3].reshape(-1,3),0);print('cores do chão',CP,CC,CR)
P=np.fromfile(f'{O}/{cam}-pano.f32',np.float32).reshape(128,256,4)[...,:3];P=np.minimum(P,6)
def ceu(d): u=((np.arctan2(d[:,2],d[:,0])/(2*np.pi)+.5)*256).astype(int)%256;v=np.clip(((np.arcsin(np.clip(d[:,1],-1,1))/np.pi+.5)*128).astype(int),0,127);return P[v,u]*(d[:,1:2]>-.02)
SOIS=np.array(json.load(open(f'{O}/sois.json')),np.float32);SOIS/=np.linalg.norm(SOIS,axis=1,keepdims=True);NS=len(SOIS);AMB=np.array(e['amb'],np.float32)
LZ=json.load(open(sys.argv[6])) if len(sys.argv)>6 else [];NP=1+NS+(1 if LZ else 0)
if LZ:
    lp=np.array([[l['x'],l['y'],l['z']] for l in LZ],np.float32);lc=np.array([l['cor'] for l in LZ],np.float32)*.44;la=np.array([l['alc'] for l in LZ],np.float32);lm=np.array([l['mole'] for l in LZ],np.float32);ld=np.array([l.get('dir',[0,0,0]) for l in LZ],np.float32);lab=np.array([l.get('abre',0) for l in LZ],np.float32);lla=np.array([l.get('larg',1) for l in LZ],np.float32);tem=np.abs(ld).sum(1)>0;pr=np.sqrt(lc.max(1));pr/=pr.sum()
def lampadas(H,M):          # mesma conta de umaLuz() em noite.js, uma lâmpada sorteada por ponto
    i=rng.choice(len(LZ),len(H),p=pr);d=lp[i]-H;d2=(d*d).sum(1);l=d/np.sqrt(d2+1e-4)[:,None];j=np.minimum(d2/la[i]**2,1);at=(1-j)**2/(d2+lm[i]);u=np.clip((-(l*ld[i]).sum(1)-lab[i])/lla[i],0,1);at*=np.where(tem[i],u*u*(3-2*u),1);at*=np.maximum((l*M).sum(1),0);k=np.where(at>1e-6)[0];v=np.zeros((len(H),3),np.float32)
    if len(k):
        D=np.sqrt(d2[k]);r=sc.run((H[k]).astype(np.float32),l[k].astype(np.float32),output=1);ok=(r['primID']<0)|(r['tfar']>D-.35);v[k[ok]]=lc[i[k[ok]]]*(at[k[ok]]/pr[i[k[ok]]])[:,None]
    return v
def bate(o,d):
    prim=np.full(len(o),-1);t=np.full(len(o),1e9,np.float32);viv=np.arange(len(o));oo=o.copy()
    for _ in range(6):        # folha deixa passar metade: dispensa abrir a textura
        r=sc.run(oo[viv].astype(np.float32),d[viv].astype(np.float32),output=1);p=r['primID'];ok=p>=0;f=ok&(K[np.maximum(p,0)]==1)&(rng.random(len(p))<.5);fim=~f;prim[viv[fim]]=p[fim];t[viv[fim]]=np.linalg.norm(oo[viv[fim]]+d[viv[fim]]*r['tfar'][fim,None]-o[viv[fim]],axis=1);oo[viv[f]]+=d[viv[f]]*(r['tfar'][f,None]+.02);viv=viv[f]
        if not len(viv): break
    return prim,t
def tra(o,d,n=5):
    L=np.zeros((NP,len(o),3),np.float32);W=np.ones((len(o),3),np.float32);ix=np.arange(len(o))
    for b in range(n):
        p,t=bate(o,d);f=p<0;L[0,ix[f]]+=W[ix[f]]*ceu(d[f])/AMB;k=~f
        if not k.any(): break
        o,d,p,t,ix=o[k],d[k],p[k],t[k],ix[k];H=o+d*t[:,None];M=N[p];M=np.where((M*d).sum(1,keepdims=True)>0,-M,M);al=chao(H,A[p]);H=H+M*.01;W[ix]*=al;
        for q_ in range(NS):
            sd=SOIS[q_];nl=(M*sd).sum(1);s=np.where(nl>0)[0]
            if len(s): q,_=bate(H[s],np.tile(sd,(len(s),1)));v=q<0;L[1+q_,ix[s[v]]]+=W[ix[s[v]]]*nl[s[v],None]
        if LZ: L[-1,ix]+=W[ix]*lampadas(H,M)
        r1,r2=rng.random(len(H)),rng.random(len(H));z=2*r1-1;ph=6.28318*r2;r=np.sqrt(1-z*z);d=M+np.stack([r*np.cos(ph),r*np.sin(ph),z],1);d=(d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-9)).astype(np.float32);o=H.astype(np.float32)
    return L
g=G;X=np.stack(np.meshgrid(np.arange(g['ny']),np.arange(g['nz']),np.arange(g['nx']),indexing='ij'),-1).reshape(-1,3);PT=np.stack([g['x0']+(X[:,2]+.5)*g['dx'],g['y0']+X[:,0]*g['dy'],g['z0']+(X[:,1]+.5)*g['dz']],1).astype(np.float32);n=len(PT);S=np.zeros((NP,n,4,3),np.float32);dentro=np.zeros(n);t0=time.time()
LO=32;ang=2.399963
for r0 in range(0,NR,LO):
    i=np.arange(r0,r0+LO)+.5;y=1-2*i/NR;r=np.sqrt(np.maximum(1-y*y,0));gi=np.arange(r0,r0+LO)*ang;D=np.stack([r*np.cos(gi),y,r*np.sin(gi)],1).astype(np.float32);rot=rng.random(n)*6.28;co,si=np.cos(rot),np.sin(rot)
    d=np.stack([D[None,:,0]*co[:,None]-D[None,:,2]*si[:,None],np.tile(D[:,1],(n,1)),D[None,:,0]*si[:,None]+D[None,:,2]*co[:,None]],-1).reshape(-1,3).astype(np.float32);o=np.repeat(PT,LO,0);l=np.minimum(tra(o,d),20).reshape(NP,n,LO,3);dd=d.reshape(n,LO,3);S[:,:,0]+=l.sum(2);S[:,:,1:]+=2*np.einsum('nri,pnrc->pnic',dd,l)
S/=NR
# ponto dentro de parede: maioria dos raios bate no lado de trás da face
d=rng.normal(size=(n,3)).astype(np.float32);d/=np.linalg.norm(d,axis=1,keepdims=True);B=np.zeros(n)
for k in range(9):
    d=np.roll(d,1,0);r=sc.run(PT,d,output=1);p=r['primID'];B+=(p>=0)&((N[np.maximum(p,0)]*d).sum(1)>0)&(K[np.maximum(p,0)]==0)&(r['tfar']<12)
ruim=B>=5;m0=~ruim.reshape(g['ny'],g['nz'],g['nx']);print('dentro de parede',ruim.sum(),'de',n);SAI=[]
for p_ in range(NP):
    R=S[p_].reshape(g['ny'],g['nz'],g['nx'],12).copy();m=m0
    for _ in range(4):        # ponto dentro de parede recebe a média dos vizinhos livres, para não vazar preto
        ac=np.zeros_like(R);w=np.zeros(m.shape)
        for ax in range(3):
            for s in (-1,1): ac+=np.roll(R*m[...,None],s,ax);w+=np.roll(m,s,ax)
        f=(~m)&(w>0);R[f]=ac[f]/w[f][:,None];m=m|f
    R=R.reshape(g['ny'],g['nz'],g['nx'],4,3);SAI.append(np.concatenate([R[...,c] for c in range(3)],0).astype(np.float16))
np.stack(SAI).tofile(out);json.dump({**g,'partes':NP,'sois':SOIS.round(4).tolist(),'lampadas':bool(LZ),'raios':NR},open(out.replace('.bin','.json'),'w'));print('tempo %.0f s'%(time.time()-t0),'MB',NP*n*24/1e6);c=(1*g['nz']+18)*g['nx']+45;print('meio do vão, piso, por parte',S[:,c,0].round(3).tolist())
