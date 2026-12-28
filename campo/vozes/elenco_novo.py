#!/usr/bin/env python3
"""Fecha o elenco pelas amostras: uma voz por pessoa de gente.py e um papel do ciclo para cada segunda colocada que passou. Nenhuma escolha usa cor, rosto ou papel no crime.
Criterio, nesta ordem: texto certo na amostra; rotulo da regiao da pessoa; menos de 0,88 de semelhanca com qualquer outra voz; som limpo; grito que sobe de verdade."""
PESSOA = dict(l.split('=') for l in 'ana=a osvaldo=a zefa=b jussara=b edvan=a severino=a lourdes=a geraldo=a renata=a nilton=b mauricio=a manu=b socorro=a iago=a ruben=a jean=a sunhee=a emeka=a yuli=a tiao=b solange=b helena=a caue=a dirceu=a cleide=b wesley=a'.split())
# segunda colocada: papel no ciclo. Desmanche so com voz sem regiao no rotulo
PAPEL = {'policial': ['mauricio-b', 'solange-a', 'lourdes-b'], 'vitima': ['ana-b', 'iago-b', 'manu-a', 'caue-b', 'yuli-b', 'osvaldo-b', 'zefa-a'], 'testemunha': ['emeka-b', 'jean-b', 'cleide-a'], 'central': ['jussara-a', 'severino-b'], 'desmanche': {'galpao': 'tiao-a', 'ferro_velho': 'Bianca', 'oficina': 'dirceu-b'}, 'fregues': ['edvan-b', 'renata-b', 'sunhee-b', 'geraldo-b'], 'delegado': ['nilton-a'], 'padeiro': ['Jonas'], 'hospital': ['jussara-b']}
FORA = {'helena-b': 'parecida demais com a Lucinda (0,89)'}
import json, os, pickle, shutil, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8'))
J = le(P('falas-gente.json'))['jeitos']
REGIAO = [('interior', 'interior de São Paulo'), ('minas', 'mineiro'), ('goiano', 'goiano'), ('northeast', 'nordestino'), ('northern brazil', 'nortista'), ('rio de janeiro', 'carioca'), ('carioca', 'carioca'), ('rio grande', 'gaúcho'), ('gaucha', 'gaúcho'), ('gaúcho', 'gaúcho'), ('southern brazil', 'sulista'), ('creole', 'haitiano'), ('haitian', 'haitiano'), ('bolivian', 'boliviano'), ('nigerian', 'nigeriano'), ('venezuel', 'venezuelano'), ('korean', 'coreano'), ('são paulo', 'paulista'), ('sao paulo', 'paulista')]
E = le(P('elenco.json')); G = le(P('gravado.json')); M = le(P('medidas.json')); T = le(P('amostras-timbre.json')); por = {t['pasta']: (i, t) for i, t in T.items()}; dic = {v['id']: v for v in E['vozes']}
usa = {f'{p}-{l}': ('pessoa', p) for p, l in PESSOA.items()}
for papel, L in PAPEL.items():
    for x in (L.values() if isinstance(L, dict) else L):
        if x in por and x not in usa: usa[x] = ('papel', papel)
for x, (i, t) in por.items():
    v = dic[i]; am = [a for a in G if a.startswith(f'amostra/{x}/')]; ok = all(not M[a]['reprova'] for a in am); a, b = (M[next(q for q in am if s in q)] for s in ('_passa_', '_insulto3_'))
    v['medidas'] = {'altura_hz': t['altura'], 'altura_no_grito_hz': t['altura_grito'], 'brilho_hz': a['centro'], 'grito_sobe_lufs': round(b['lufs'] - a['lufs'], 1), 'fundo_db': a['fundo'], 'texto_certo': ok, 'parecidas': t['parecidas']}; v['pasta'] = x
    if x in FORA or not ok or t['parecidas'][0][1] >= .88: v['estado'] = 'reprovada: ' + FORA.get(x, 'texto errado na amostra' if not ok else 'parecida demais'); continue
    if x not in usa: v['estado'] = 'reserva'; continue
    v['estado'] = 'aprovada'; v['serve'] = usa[x][1]; v['uso'] = usa[x][0]; r = (v['rotulo'] + ' ' + v['nome']).lower(); reg = next((n for k, n in REGIAO if k in r), None); v['sotaque_no_rotulo'] = reg; v['sotaque'] = (J[v['serve']]['sotaque'] + ('' if reg else ' (só no texto; o rótulo da voz não diz região)')) if v['uso'] == 'pessoa' else reg or 'brasileiro (sem região no rótulo)'
json.dump(E, open(P('elenco.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    import collections; print(collections.Counter(v['estado'].split(':')[0] for v in E['vozes'])); ap = [v for v in E['vozes'] if v['estado'].startswith('aprovada')]; print(len(ap), collections.Counter(v['sexo'] for v in ap), collections.Counter(v['idade'] for v in ap)); print([v['pasta'] for v in E['vozes'] if v['estado'] == 'reserva' or v['estado'].startswith('repr')])
