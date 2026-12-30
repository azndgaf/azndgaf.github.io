import sys;sys.path.insert(0,'.');import prova_b as p,basico,numpy as np,pickle,json
from scipy.spatial import cKDTree
q=sys.argv[1];R=pickle.load(open(f'{q}_basico.pkl','rb'));d=np.load(f'corpo_{q}{"84" if q=="ela" else ""}.npz',allow_pickle=True);nm=[str(n) for n in d['nomes']];Wc=d['W']/d['W'].sum(1,keepdims=True);v=d['v'].astype(float);f=d['f'];h=p.altura(q);_,some=p.pele_visivel(q,f,Wc,nm,v)
Pz=basico.poses(q)['poses'];G={k:(R[k]['jogo'],basico.pesa(q,k,R[k]['jogo']['x'],R[k]['jogo']['f'],f'corpo_{q}{"84" if q=="ela" else ""}.npz')[0]) for k in R}
from junta import normais
for nome in Pz:
    vv=p.posa(q,v,Wc,nm,Pz[nome],h);N=normais(vv,f);vis=np.where(~some)[0];t=cKDTree(vv);r=[]
    X={}
    for k,(g,P) in G.items():
        x=p.posa(q,g['x'],P,nm,Pz[nome],h);X[k]=x;dd,i=t.query(x);s=((x-vv[i])*N[i]).sum(1);m=(s<-.002)&(dd<.03);mv=m&~some[i];r.append(f'{k}: fundo {-1000*s[dd<.03].min():.0f} mm, {100*m.mean():.1f}% dentro, onde a pele aparece {int(mv.sum())}')
    print(nome,'|',' | '.join(r))
