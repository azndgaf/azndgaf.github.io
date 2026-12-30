#!/usr/bin/env python3
"""Gera ouvir.html, faixas.json e CREDITOS.md das rádios novas a partir de dados.py e ../modelo.html."""
import json,re,pathlib
from dados import RADIOS
R=pathlib.Path(__file__).resolve().parent;A=R.parent
LIC={'CC0 1.0':'https://creativecommons.org/publicdomain/zero/1.0/'};D=[]
lu=lambda x:LIC.get(x) or 'https://creativecommons.org/licenses/by/'+x.split()[-1]+'/'
for rid,nome,desc,fs in RADIOS:
    L=[]
    for i,t,a,s,p,m,diz,risco,nota,*lic in fs:
        lic=lic[0] if lic else 'CC BY 4.0'
        fma='freemusicarchive.org/music' in p
        L.append(dict(id=f'{rid}-{i}',titulo=t,autor=a,segundos=s,pagina=p,url=m,reserva=f"https://freemusicarchive.org/track/{p.rstrip('/').split('/')[-1]}/stream/" if fma else m,diz=diz,risco=risco,nota=nota,licenca=lic,licenca_url=p if lic=='Domínio público' else lu(lic),ia='A página diz que não foi feita por IA.' if fma else '' if lic=='Domínio público' else 'A página não tem campo sobre IA.' ))
    D.append(dict(id=rid,nome=nome,desc=desc,faixas=L))
ids=[f['id'] for r in D for f in r['faixas']];assert len(ids)==len(set(ids))
(R/'faixas.json').write_text(json.dumps({'conferido':'2026-12-30','ouvidas_por_nos':False,'radios':D},ensure_ascii=False,indent=1),'utf8')
(R/'CREDITOS.md').write_text('# Créditos das rádios novas\nCandidatas: nenhuma está no jogo. Licença lida em 30/12/2026.\n'+''.join(f"\n## {r['nome']}\n"+''.join(f"- {f['titulo']}, {f['autor']}, [{f['licenca']}]({f['licenca_url']}), [página]({f['pagina']}). Risco {f['risco']}. {f['nota']}\n" for f in r['faixas']) for r in D),'utf8')
h=(A/'modelo.html').read_text('utf8');css=re.search(r'<style>(.*?)</style>',(A.parent/'som/ouvir.html').read_text('utf8'),re.S)[1]
def troca(a,b):
    global h;assert h.count(a)==1,(h.count(a),a[:60]);h=h.replace(a,b)
troca('Rádio Concreto: ouvir e aprovar','Rádios: ouvir e aprovar');troca('<h1>Rádio Concreto</h1>','<h1>Rádios</h1>')
h=re.sub(r'<nav .*?</nav>','<nav role="tablist" aria-label="Rádios"></nav><p class="previa">Sem som? A prévia dentro do Claude bloqueia. Abra esta página em uma aba normal do navegador.</p>',h,flags=re.S)
troca('</style>','.previa{margin:6px 0 0;font-size:13px;color:var(--fraco)}nav[role=tablist]{gap:8px;flex-wrap:wrap}nav button{white-space:nowrap}nav button{font:inherit;min-height:36px;padding:6px 14px;border:1px solid var(--linha);border-radius:8px;background:none;color:inherit;cursor:pointer}nav button[aria-selected=true]{background:var(--faixa);border-color:var(--faixa);color:var(--fundo);font-weight:600}section[hidden]{display:none}.toca[hidden]{display:none}.so>div:first-of-type{grid-column:1/3}.fora{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border:1px solid var(--linha);border-radius:8px;color:inherit;text-decoration:none;font-weight:600}.fora:hover{border-color:currentColor}</style>')
troca("'crime-radio-concreto'","'crime-radios-novas'")
i=h.index("let g=secao('faixas'");j=h.index('for(const f of D.faixas)');h=h[:i]+"const nav=$('nav');function abre(id){for(const r of D.radios){const on=r.id===id;$('#'+r.id).hidden=!on;$('#aba-'+r.id).setAttribute('aria-selected',on);$('#aba-'+r.id).tabIndex=on?0:-1}try{history.replaceState(null,'','#r-'+id)}catch(_){}scrollTo(0,0)}\nfor(const r of D.radios){const g=secao(r.id,r.nome,r.desc+' Ninguém da equipe ouviu.'),sc=$('#'+r.id),ab=el('button','',r.nome);ab.id='aba-'+r.id;ab.setAttribute('role','tab');ab.setAttribute('aria-controls',r.id);sc.setAttribute('role','tabpanel');sc.setAttribute('aria-labelledby',ab.id);ab.onclick=()=>abre(r.id);nav.append(ab);\n"+h[j:]
troca('for(const f of D.faixas)','for(const f of r.faixas)');troca("A página diz que não foi feita por IA.'","'+f.ia");troca('29/12/2026','30/12/2026')
troca('de,n);g.append(cx)}','de,n);g.append(cx)}}\nnav.onkeydown=e=>{const d=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(!d)return;const a=[...nav.children],b=a[(a.indexOf(document.activeElement)+d+a.length)%a.length];b.click();b.focus()};\nabre(D.radios.some(r=>"#r-"+r.id===location.hash)?location.hash.slice(3):D.radios[0].id);')
troca("const c={f,b,cx,r,st};","const c={f,b,cx,r,st};if(!f.url){const s=new URL(f.pagina).hostname.replace('www.',''),k=el('a','fora','Tocar no '+({'discografiabrasileira.com.br':'IMS','ccmixter.org':'ccMixter','opengameart.org':'OpenGameArt','silvermansound.com':'site do autor','ende.app':'site do autor','free-stock-music.com':'Free Stock Music'}[s]||s)+' ↗');k.href=f.pagina;k.target='_blank';k.rel='noopener';cx.classList.add('so');b.disabled=true;b.hidden=true;a.append(k);if(f.segundos)a.append(el('span','',mm(f.segundos)))}else ");troca('a.append(r,st);','if(f.url)a.append(r,st);')
i=h.index('function texto(');j=h.index("$('#vol')");h=h[:i]+h[j:]
i=h.index("const q=k=>");j=h.index(';try{await navigator',i)
h=h[:i]+"const q=(r,k)=>r.faixas.filter(f=>(R[f.id]?.v||'')===k).map(f=>`- ${f.titulo}, ${f.autor}${R[f.id]?.n?.trim()?': '+R[f.id].n.trim():''}`).join('\\n')||'nenhuma',t='Respostas das rádios\\n'+D.radios.map(r=>`\\n${r.nome.toUpperCase()}\\nSim:\\n${q(r,'sim')}\\nNão:\\n${q(r,'nao')}\\nSem resposta:\\n${q(r,'')}`).join('\\n')"+h[j:]
h=h.replace('/*CSS*/',css).replace('/*DADOS*/',json.dumps({'radios':D},ensure_ascii=False).replace('</','<\\/'))
(R/'ouvir.html').write_text(h,'utf8');print({r['id']:len(r['faixas']) for r in D})
