import pickle,numpy as np,osso as o,prova_corpo as p,glb,subprocess
C=[];D=[]
for n in('ele','ela'): o.usa(n);M=p.solto(n);C+=p.cena(n,[('frente',M,0),('lado',M,90),('costas',M,180)],elev=2,dist=5.2)
for n in('ele','ela'):
    X,F,W=o.usa(n);P=o.poses(n);C+=p.cena(n,[(k,P[k],42) for k in('sentar no carro','braço para cima','agachar')],elev=5,dist=5.9);ms=[]
    for q in(['jaqueta'] if n=='ele' else ['camiseta','jaqueta']):
        g,ac=glb.le(f'ent/roupa/{n}_{q}.glb')
        for me in g['meshes']:
            z=me['primitives'][0]
            if me['name'].endswith('ponto'): continue
            V=ac(z['attributes']['POSITION']).astype(float)*100;w=np.zeros((len(V),len(o.NO)));np.put_along_axis(w,ac(z['attributes']['JOINTS_0']).astype(int),ac(z['attributes']['WEIGHTS_0']).astype(float),1);ms.append((V,ac(z['indices']).astype(int).reshape(-1,3),w,(.10,.09,.05) if n=='ele' else (.55,.54,.50) if q=='camiseta' else (.10,.17,.30)))
    for k,M in [('parado',p.solto(n))]+[(k,P[k]) for k in('andar','sentar no carro','abrir porta')]:
        c=p.cena(n,[(k,M,35)],elev=4,dist=5.2)[0]
        if n=='ela': c['m']=[c['m'][0],c['m'][2]]
        c['m']+=[dict(V=o.aplica(V,w,M),F=f,cor=cc,rug=.9) for V,f,w,cc in ms];D.append(c)
for a,c,s,k in((C,6,'corpo-e-poses',(420,640)),(D,4,'roupa-antiga-no-corpo-novo',(460,640))): pickle.dump(a,open('c.pkl','wb'));subprocess.run(['python3','ve.py','c.pkl',f'ent/fotos/{s}.jpg',str(k[0]),str(k[1]),'12',str(c)],capture_output=True)
