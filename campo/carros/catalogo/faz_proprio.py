"""Modelos com malha própria (moto, ônibus, micro). Uso, de dentro de campo/carros: python3 catalogo/faz_proprio.py ID   (grava /tmp/ID.npz e /tmp/ID-ficha.json)"""
import os,sys,time,json,numpy as np
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[os.path.join(A,'catalogo'),A]
def grava(id_,M,cor,fic=None):
    v,n,uv,f,m=M.junta(); m=np.array(m,dtype=object); q=v[f]; k=np.linalg.norm(np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0]),axis=1)>1e-9; f=f[k]; m=m[k]; M.p=[a for a,b in zip(M.p,k) if b]; u=sorted(set(m.tolist())); ix={a:i for i,a in enumerate(u)}; np.savez(f'/tmp/{id_}.npz',v=v,n=n,uv=uv,f=f,m=np.array([ix[a] for a in m]),nomes=np.array(u),p=np.array(M.p),cor=np.array(cor)); print(id_,'tri',len(f),v.min(0).round(3),v.max(0).round(3))
    if fic: json.dump(fic,open(f'/tmp/{id_}-ficha.json','w'),default=float)
PERTO=('interior','ar','chassi','luz_teto','ferros','bancos','posto','volante','catraca','catraca_giro','portal')
def mistura(i):
    """de perto: por fora a malha inteira, por dentro a do meio nível (peça chata não ganha nada com mais triângulo, e o simplificador a mastigava)"""
    A_,B=np.load(f'/tmp/{i}.npz'),np.load(f'/tmp/{i}-longe1.npz'); a=~np.isin(A_['p'].astype(str),PERTO); b=np.isin(B['p'].astype(str),PERTO); na,nb=A_['nomes'].astype(str),B['nomes'].astype(str); u=sorted(set(na)|set(nb)); ia,ib=(np.array([u.index(x) for x in w]) for w in (na,nb)); k=len(A_['v'])
    np.savez(f'/tmp/{i}-longe0.npz',v=np.vstack([A_['v'],B['v']]),n=np.vstack([A_['n'],B['n']]),uv=np.vstack([A_['uv'],B['uv']]),f=np.vstack([A_['f'][a],B['f'][b]+k]),m=np.r_[ia[A_['m'][a]],ib[B['m'][b]]],nomes=np.array(u),p=np.r_[A_['p'][a],B['p'][b]],cor=A_['cor']); print(i,'de perto',int(a.sum()+b.sum()))
if __name__=='__main__':
    i=sys.argv[1]; t=time.time()
    if i=='street160':
        import moto; M,f=moto.constroi(); grava(i,M,'#8e1b1b',f); grava('bau-entrega',moto.bau(),'#c8341c')
        for n in (2,3,4): moto.Q.n=n; M,_=moto.constroi(); grava(f'{i}-longe{n}',M,'#8e1b1b')
    else:
        import onibus; M,f=onibus.constroi(i); grava(i,M,f['cor'],f)
        for n in (1,2,3,4): onibus.Q.n=n; M,_=onibus.constroi(i); grava(f'{i}-longe{n}',M,f['cor'])
        mistura(i)
    print(round(time.time()-t,1),'s')
