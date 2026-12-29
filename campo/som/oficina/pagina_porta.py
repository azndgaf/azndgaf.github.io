# Monta campo/som/ouvir-porta.html com os arquivos de arquivos/porta/
import json,base64,os
R='/home/claude/azndgaf.github.io/campo/som/';A=R+'arquivos/porta/';J=json.load(open(A+'porta.json'))['sons'];E={}
for s in J:E.setdefault(s['evento'],[]).append(dict(a=s['arquivo'],g=s['ganho'],l=s['laco'],d=base64.b64encode(open(A+s['arquivo'],'rb').read()).decode()))
G=[('Cliques','do abafado ao seco, no volume do jogo','mixa-clique'),('O toc','a fechadura cede: hora de forçar','mixa-toc'),('Zumbido','enquanto está livre, em laço','mixa-zumbido'),('Mixa cansando','de leve a quase quebrando','mixa-cansa'),('Mixa quebrando','aço fino partindo','mixa-quebra'),('Toco caindo','no piso','mixa-toco-cai'),('Maçaneta trancada','','macaneta-trancada'),('Trinco abrindo','','trinco-abre'),('Dobradiça velha','','dobradica-velha'),('Dobradiça pesada','portão, aço grosso e porta de celeiro','dobradica-pesada')]
P=dict(madeira='porta de madeira',macica='porta maciça',blindada='porta blindada')
for g,n in(('ombro','Ombro'),('chute','Chute')):G+=[(f'{n}, {v}','fraco, médio e forte, dois de cada',f'{g}-{k}') for k,v in P.items()]
G+=[('Madeira rachando','','madeira-racha'),('Lasca caindo','','lasca-cai'),('Porta cedendo','extra: o golpe final','porta-cede')]
O=[];n=0
for a,d,k in G:
    if k.startswith(('ombro','chute')):L=[dict(x,r=('Fraco','Médio','Forte')[f-1]+f' {i+1}') for f in(1,2,3) for i,x in enumerate(E[f'{k}-f{f}'])]
    else:L=[dict(x,r=str(i+1)+(' em laço' if x['l'] else '')) for i,x in enumerate(E[k])]
    n+=len(L);O.append(dict(n=a,d=d,e=k,k=[x['a'] for x in L],s=L))
assert n==len(J)
U='const U={'+','.join(f'"{x["a"]}":"{x["d"]}"' for g in O for x in g['s'])+'};'
for g in O:
    del g['k']
    for x in g['s']:x['d']=x.pop('a')
T=U+'const G='+json.dumps(O,ensure_ascii=False)+';for(const g of G)for(const y of g.s)y.d=U[y.d];const SONS=Object.fromEntries(G.map(g=>[g.e,g.s]));'
H=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pagina-porta-modelo.html')).read().replace('/*DADOS*/',T);open(R+'ouvir-porta.html','w').write(H);print(round(len(H)/1e6,2),'MB',n)
