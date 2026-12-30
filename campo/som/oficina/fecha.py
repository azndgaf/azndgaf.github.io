#!/usr/bin/env python3
"""Junta aprovados e novos em som-rua.json/csv, credito e pagina so dos novos. Uso: fecha.py novo1.json ..."""
import json,csv,sys,re,base64,subprocess,os
from rua_lib import *
B=json.load(open(O+'som-rua.json'));V={s['arquivo']:s for s in B['sons']}
for p in sys.argv[1:]:
    for s in json.load(open(p)):V[s['arquivo']]=s
for k in list(V):
    if not os.path.exists(O+k):del V[k]
for s in V.values():
    s.setdefault('estado','aprovado pelo Victor')
    for f in s['fontes']:
        i=re.search(r'freesound\.org/s/(\d+)',f['pagina'])
        if i and 'fs'+i[1] in CR:f['nome'],f['licenca']=CR['fs'+i[1]][:2]
B['sons']=list(V.values());json.dump(B,open(O+'som-rua.json','w'),ensure_ascii=False,indent=1)
with open(O+'som-rua.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['---','Arquivo','Grupo','Laco','GanhoDb','DistPertoM','DistLongeM','DuracaoS','Canais','Estado'])
    for s in V.values():w.writerow([s['arquivo'].split('/')[-1][:-5],s['arquivo'],s['grupo'],s['laco'],s['ganho'],s['dist_perto_m'],s['dist_longe_m'],s['dur'],s['canais'],s['estado'].split(' ')[0]])
C={}
for s in V.values():
    for f in s['fontes']:C.setdefault((f['nome'],f['licenca'],f['pagina']),set()).add(re.sub(r'-\d+$','',s['arquivo'].split('/')[-1][:-5]))
R='/home/claude/azndgaf.github.io/campo/som/CREDITOS.md';t=open(R).read().split('\n<!-- som da rua -->')[0].rstrip()+'\n\n<!-- som da rua -->\n## Som da rua (`campo/unreal/prontos/som-rua/`)\n\nCortadas, filtradas e emendadas.\n\n'+'\n'.join(f'- [{n}]({p}), {l}: '+', '.join(sorted(v)) for (n,l,p),v in C.items())+'\n';open(R,'w').write(t);print('sem licenca anotada:',[k for k in C if 'conferir' in k[1]])
# pagina curta com o que espera nota
N=[s for s in V.values() if s['estado']=='esperando'];A=[]
for s in N:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',O+s['arquivo'],'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2);P=4800
    if s['laco']:x=np.concatenate([x[-P:],x,x[:P]])
    b=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-c:a','libmp3lame','-b:a','96k','-f','mp3','-'],input=x.tobytes(),capture_output=True,check=True).stdout;A.append(dict(n=s['arquivo'].split('/')[-1][:-5],g=s['ganho'],l=s['laco'],d=s['dur'],s='rua',b=base64.b64encode(b).decode()))
NO={s['arquivo'].split('/')[-1][:-5].rstrip('0123456789').rstrip('-'):s.get('titulo',s['arquivo']) for s in N};v={'x':dict(n='',c=['#000','#000'],cama={})};j=lambda x:json.dumps(x,ensure_ascii=False)
h=open('/home/claude/som/pagina-rua-modelo.html').read().replace('/*DADOS*/',f'const A={j(A)},HORAS={j(v)},CLIMAS={j(dict(chuva=dict(n="",cama={})))},LUGARES={j(dict(calcada=dict(n="")))},NOMES={j(NO)};').replace('</style>','#ceu,.g,#liga{display:none!important}</style>').replace('>A rua e a chuva<','>Sons novos, esperando nota<').replace('Ouvir a rua:','Sons novos:').replace('<h1 style="margin-top:34px">Um por um</h1>','').replace('Exemplo: a chuva no toldo está ótima, o cachorro toca demais','Exemplo: o guarda-chuva B é o certo').replace("minWidth='190px'","minWidth='min(330px,100%)'")
open(O+'ouvir-novos.html','w').write(h);print(len(V),'sons,',len(N),'esperando,',round(len(h)/1e6,1),'MB')
