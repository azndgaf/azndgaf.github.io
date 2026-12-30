#!/usr/bin/env python3
"""Gera falas.html e FALAS.md a partir de falas.py. Uso: python3 gera_falas.py"""
import json,re,pathlib
from falas import DJS,NOTICIA,VARIAVEIS
R=pathlib.Path(__file__).resolve().parent
def seg(t): return round(len(re.sub(r'\{.*?\}|^\w+:','',t).split())/2.3+2*len(re.findall(r'\{(?:pausa|respira)',t))+3*len(re.findall(r'\{(?:hora|previsao|bairro)',t)))
D=[]
for i,n,r,q,v,fs in DJS:
    L=[]
    for k,t in enumerate(fs,1):
        m=re.match(r'\((.*?)\) ',t);x=t[m.end():] if m else t
        L.append(dict(id=f'{i}-{k}',quando=m[1] if m else '',linhas=[p.split(': ',1) if re.match(r'(Marisol|Ramiro|Duda|Theo|Klaus|Mette): ',p) else ['',p] for p in x.split('|')],seg=max(2,sum(seg(p) for p in x.split('|')))))
    assert len(L)==10,(i,len(L));D.append(dict(id=i,nome=n,radio=r,quem=q,voz=v,falas=L))
N=[dict(id=i,nome=t,quando=w,nota=o,linhas=[list(x) for x in l],seg=sum(seg(x[1]) for x in l)) for i,t,w,o,l in NOTICIA]
for d in D:
    for f in d['falas']:
        if f['seg']>27: print('longa',f['id'],f['seg'])
print([(n['id'],n['seg']) for n in N],sum(bool(f['quando']) for d in D for f in d['falas']),'reações')
(R/'FALAS.md').write_text('# Falas dos apresentadores e Rádio Urgente\nSó texto, nada gravado. Tempo estimado a 2,3 palavras por segundo.\n'+''.join(f"\n## {d['nome']} ({d['radio']})\n{d['quem']} **Voz:** {d['voz']}\n\n"+''.join(f"{k}. "+(f"*Quando: {f['quando']}.* " if f['quando'] else '')+' / '.join((a+': ' if a else '')+b for a,b in f['linhas'])+f" ({f['seg']} s)\n" for k,f in enumerate(d['falas'],1)) for d in D)+'\n# Rádio Urgente, a notícia antes de acontecer\n'+''.join(f"\n## {n['nome']} ({n['seg']} s)\n*{n['quando']}. {n['nota']}*\n\n"+''.join(f"**{a}:** {b}\n\n" for a,b in n['linhas']) for n in N),'utf8')
css=re.search(r'<style>(.*?)</style>',(R/'ouvir.html').read_text('utf8'),re.S)[1]
dados=json.dumps({'djs':D,'n':N},ensure_ascii=False).replace('</','<\\/')
(R/'falas.html').write_text((R/'modelo-falas.html').read_text('utf8').replace('/*CSS*/',css).replace('/*DADOS*/',dados),'utf8')
