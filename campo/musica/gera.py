#!/usr/bin/env python3
"""Gera ouvir.html, ROTEIRO.md, CREDITOS.md e as fichas a partir de concreto/*.json. Uso: python3 gera.py"""
import json,re,pathlib
A=pathlib.Path(__file__).resolve().parent;C=A/'concreto'
F=json.loads((C/'faixas.json').read_text('utf8'));P=json.loads((C/'programa.json').read_text('utf8'))
BASE='https://files.freemusicarchive.org/storage-freemusicarchive-org/tracks/'
LINK={'CC BY 4.0':'https://creativecommons.org/licenses/by/4.0/','CC0 1.0':'https://creativecommons.org/publicdomain/zero/1.0/'}
FRASE={'CC BY 4.0':'a Attribution 4.0 International License','CC0 1.0':'a CC0 1.0 Universal License'}
mm=lambda s:f'{int(s)//60}:{int(s)%60:02d}'
fx={f['id']:f for f in F['faixas']}
for f in fx.values():
    f['url']=BASE+f['mp3']+'.mp3'
    slug=f['pagina'].rstrip('/').split('/')[-1]; f['reserva']=f'https://freemusicarchive.org/track/{slug}/stream/'
    f['licenca_url']=LINK[f['licenca']]
    (C/'fichas'/(f['id']+'.md')).write_text(f"""# {f['titulo']}
- Autor: {f['autor']}
- Licença: {f['licenca']} ({f['licenca_url']})
- Escrito na página: "is licensed under {FRASE[f['licenca']]}"
- Página: {f['pagina']}
- Conferido em: {F['conferido']}
- Feita por IA, segundo a página: não
- Duração: {mm(f['segundos'])}
- Crédito no jogo: {f['titulo']}, {f['credito']}, {f['licenca']}, com o endereço da página. Avisar se a faixa foi cortada ou editada.
- Risco de sample: {f['risco']}. {f['nota']}
- Ouvida por nós: não
""",'utf8')
(A/'CREDITOS.md').write_text('# Créditos da música\nCandidatas: nenhuma está no jogo ainda. A licença de cada uma foi lida na página da própria faixa.\n\n| Faixa | Autor | Licença | Página |\n|---|---|---|---|\n'+''.join(f"| {f['titulo']} | {f['credito']} | [{f['licenca']}]({f['licenca_url']}) | [página]({f['pagina']}) |\n" for f in fx.values()),'utf8')
pec={x['id']:x for x in P['vinhetas']+P['propagandas']}
def dur(t): # 2,3 palavras por segundo; variável vale 3 s
    n=len(re.sub(r'\{\w+\}','',t).split()); return round(n/2.3+3*len(re.findall(r'\{(?:hora|tempo)\}',t))+1.5*t.count('{pausa}'))
linha=[];t=0
for o in P['ordem']:
    k=o['t']
    if k=='fala':
        d=dur(o['texto']); linha.append(dict(t=t,seg=d,tipo='fala',id=o['id'],texto=o['texto'],sobre=o.get('sobre')))
        t+=d-(min(d,12) if o.get('sobre') else 0) # até 12 s por cima da introdução
    elif k=='faixa': f=fx[o['id']]; linha.append(dict(t=t,seg=f['segundos'],tipo='faixa',id=f['id'],texto=f"{f['titulo']}, {f['autor']}")); t+=f['segundos']
    else: x=pec[k]; linha.append(dict(t=t,seg=x['seg'],tipo='peça',id=k,texto=x['nome'])); t+=x['seg']
(C/'linha.json').write_text(json.dumps({'total_s':t,'aviso':'Tempo de fala estimado a 2,3 palavras por segundo; nada gravado.','linha':linha},ensure_ascii=False,indent=1),'utf8')
L=P['locutor'];r=[f"# Rádio {P['radio']}, programa {P['programa']}: {mm(t)}\nSó texto, nada gravado. O tempo de fala é estimado.\n\n## O locutor: {L['nome']}\n{L['quem']}\n\n**Voz:** {L['voz']}\n\n**Faz:** {L['faz']}\n\n**Nunca:** {L['nunca']}\n\n## O programa\n"]
for x in linha:
    r.append(f"**{mm(x['t'])}** · "+({'fala':f"{L['nome'].split(',')[0]}"+(' (os últimos segundos por cima da introdução)' if x.get('sobre') else '')+f": {x['texto']}",'faixa':f"♪ {x['texto']} ({mm(x['seg'])})",'peça':x['texto']}[x['tipo']])+'\n')
r.append('## Vinhetas\n')
for v in P['vinhetas']: r.append(f"**{v['nome']}, {v['seg']} s.** \"{v['texto']}\"\nTom: {v['tom']} Som: {v['som']}\n")
r.append('## Propagandas\n')
for v in P['propagandas']: r.append(f"**{v['nome']}, {v['seg']} s**\n"+''.join(f"- {a}: {b}\n" for a,b in v['falas'])+f"\nSom: {v['som']}\n")
r.append('## O que muda sozinho\n'+''.join(f"- `{a}`: {b}\n" for a,b in P['variaveis'].items()))
(C/'ROTEIRO.md').write_text('\n'.join(r),'utf8')
css=re.search(r'<style>(.*?)</style>',(A.parent/'som/ouvir.html').read_text('utf8'),re.S)[1]
dados=json.dumps({'faixas':list(fx.values()),'p':P,'linha':linha,'total':t},ensure_ascii=False).replace('</','<\\/')
h=(A/'modelo.html').read_text('utf8').replace('/*CSS*/',css).replace('/*DADOS*/',dados)
(A/'ouvir.html').write_text(h,'utf8'); print('total',mm(t)); [print(mm(x['t']),x['seg'],x['id']) for x in linha]
