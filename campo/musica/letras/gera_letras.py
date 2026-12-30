#!/usr/bin/env python3
"""Lê *.txt desta pasta e gera ler.html, FICHAS.md e letras.json. Uso: python3 gera_letras.py"""
import json,re,pathlib,unicodedata
R=pathlib.Path(__file__).resolve().parent;ORDEM=['grave-011','passaporte-falso','sudor','sem-pressa','grude','matadouro-666','luto-fechado','franja','goma-laca']
CAMPOS=['artista','tema','bpm','tom','estrutura','instrumentos','voz','levada','contraste','prompt'];CRED=1560/114;LIMPO=', heavy, deep clean controlled sub bass, articulate bassline with movement, punchy kick, headroom, no distortion, no clipping'
sl=lambda t:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',t).encode('ascii','ignore').decode().lower()).strip('-')
D=[]
for rid in ORDEM:
    p=R/f'{rid}.txt'
    if not p.exists(): continue
    cab,*ms=re.split(r'^# ',p.read_text('utf8'),flags=re.M);_,nome,lang,desc=[x.strip() for x in cab.strip().removeprefix('@radio ').split('|')];M=[]
    for m in ms:
        top,letra=m.split('\n---\n');t,*cs=top.strip().split('\n');f=dict(c.split(': ',1) for c in cs)
        assert all(c in f for c in CAMPOS) and (lang=='pt' or 'pt' in f),(t,f.keys())
        B=[]
        for b in letra.strip().split('\n\n'):
            r,*ls=b.split('\n');assert r[0]=='[' and r[-1]==']' and ls,(t,r);B.append([r[1:-1],ls])
        f['prompt']+=LIMPO;bar=240/int(f['bpm'])*float(f.get('passo',1));n=sum(len(l) for r,l in B if not re.search('falado|spoken',r));fala=sum(len(' '.join(l).split()) for r,l in B if re.search('falado|spoken',r))
        s=round(n*bar*1.08+fala/2.2+4*bar);a,h=f['artista'].split(' | ')
        for r,ls in B:
            fim=[re.sub(r'\W','',(re.sub(r'\(.*?\)','',l).split() or [''])[-1]).lower() for l in ls]
            for i in range(0,len(fim)-1,2):
                if fim[i]==fim[i+1]!='' and ls[i]!=ls[i+1]: print('rima repetida:',t,r,fim[i])
            for l in ls:
                if len(l.split())>26: print('verso longo:',t,l)
        M.append(dict(id=rid+'-'+sl(t),titulo=t,artista=a,quem=h,seg=s,letra=B,**{k:f.get(k,'') for k in CAMPOS[1:]+['pt','aprovada']}))
    D.append(dict(id=rid,nome=nome,lang=lang,desc=desc,musicas=M))
mm=lambda s:f'{s//60}:{s%60:02d}'
(R/'letras.json').write_text(json.dumps(D,ensure_ascii=False,indent=1),'utf8')
o='# Fichas e letras das rádios\nTudo escrito por nós. **Nada gravado.** Duração estimada pela conta de compassos, não cronometrada.\n'
for r in D:
    o+=f"\n# {r['nome']}\n{r['desc']}\n"
    for m in r['musicas']:
        o+=f"\n## {m['titulo']}\n**{m['artista']}.** {m['quem']}\n\n**Tema:** {m['tema']}\n"+(f"**Em português:** {m['pt']}\n" if m['pt'] else '')+f"**Estrutura:** {m['estrutura']}\n**Andamento:** {m['bpm']} bpm, {m['tom']}, uns {mm(m['seg'])}\n**Instrumentos:** {m['instrumentos']}\n**Voz:** {m['voz']}\n**Levada:** {m['levada']}\n**O que ela não é:** {m['contraste']}\n**Pedido de som:** `{m['prompt']}`\n\n"+'\n\n'.join(f"[{a}]\n"+'\n'.join(x+'  ' for x in l) for a,l in m['letra'])+'\n'
(R/'FICHAS.md').write_text(o,'utf8')
css=re.search(r'<style>(.*?)</style>',(R.parent.parent/'som/ouvir.html').read_text('utf8'),re.S)[1]
(R/'ler.html').write_text((R/'modelo-letras.html').read_text('utf8').replace('/*CSS*/',css).replace('/*DADOS*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/')),'utf8')
T=0
for r in D:
    t=sum(m['seg'] for m in r['musicas']);T+=t;print(r['nome'],len(r['musicas']),mm(t),[(m['titulo'],mm(m['seg'])) for m in r['musicas']])
print('total',mm(T),'créditos estimados',round(T*CRED))
