#!/usr/bin/env python3
"""Confere as tabelas de armas. Uso: python3 campo/armas/conferidor.py  (sai com 1 se houver erro)
Arma nova: copie uma linha da mesma família em dados/fogo.json ou dados/corpo.json, mude, rode isto."""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / 'dados'
LOJAS = AQUI.parent / 'sistemas/comercio/dados/lojas'

SUPERFICIES = set('concreto reboco tijolo azulejo pedra asfalto terra madeira compensado chapa_fina aco vidro_temperado vidro_laminado vidro_comum plastico borracha tecido papelao gesso louca folha agua carne'.split())
RARIDADES = {'comum', 'incomum', 'rara', 'colecionador'}
CLASSES = {'curta', 'longa'}
CALIBRES = {'miuda', 'curta_38', 'curta_9', 'curta_grossa', 'cartucho', 'fuzil', 'longa', 'antiga', 'curiosa'}
FORCAS = {'leve', 'media', 'pesada', 'chumbo'}
ANIMACOES = {'fogo': {'pistola', 'arma_longa'},
             'corpo': {'golpe_curto', 'golpe_longo', 'golpe_duas_maos', 'lamina_curta', 'lamina_longa', 'estocada', 'chicote'}}
SONS = {'fogo': {'tiro', 'recarga', 'saque'}, 'corpo': {'golpe', 'erro', 'cai'}}
MINIMO = {'fogo': 100, 'corpo': 50}
N = (int, float)
COMUNS = dict(id=str, familia=str, marca=str, nome=str, raridade=str, bairro=str, loja=str, preco=N, dano=N, cadencia=N, alcance=N,
              empurra=N, barulho=N, peso=N, comp=N, encaixes=list, animacao=str, sons=dict, superficie=dict, clima=str)
CAMPOS = {'fogo': {**COMUNS, **dict(epoca=int, automatica=bool, recuo=N, abre=N, ate=N, chumbos=int, classe=str, calibre=str, forca=str, pente=int, recarga=N)},
          'corpo': {**COMUNS, **dict(sangra=N, tonteia=N, carro=N, usos=int)}}
# faixas de jogo: fora disto é erro de digitação
FAIXAS = {'fogo': dict(preco=(0, 100000), dano=(1, 130), cadencia=(10, 1200), recuo=(.5, 12), abre=(.1, 9), alcance=(3, 120), ate=(10, 320), chumbos=(1, 12), empurra=(0, 1.3),
                       barulho=(15, 480), peso=(.2, 11), comp=(.1, 1.6), pente=(1, 100), recarga=(1, 7), epoca=(1800, 2026)),
          'corpo': dict(preco=(0, 3000), dano=(1, 70), cadencia=(15, 130), alcance=(.6, 2.6), sangra=(0, 1.3), tonteia=(0, 1), empurra=(0, 1.3), carro=(0, 4), barulho=(1, 30), peso=(.03, 8), comp=(.1, 2.1), usos=(0, 200))}
# marca e modelo reais que não podem aparecer em nome, marca ou clima
REAIS = r'glock|taurus|beretta|bernardelli|bersa|colt|smith|wesson|ruger|rossi|imbel|walther|luger|mauser|sig ?sauer|heckler|koch|uzi|kalashnikov|winchester|remington|mossberg|benelli|boito|barrett|steyr|famas|galil|dragunov|browning|derringer|thompson|desert eagle|makarov|tokarev|nagant|canik|springfield|kel-?tec|geco'
MODELOS = r'\b(ak|ar|mp|sks|fal|fn|hk|pt|cz|m|p|g)[- ]?(?!9\b)\d{1,3}\b|\b1911\b|\bg19\b'

erros = []
def liso(s): return unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
def abre(nome):
    try: return json.loads((DADOS / nome).read_text(encoding='utf-8'))
    except (OSError, ValueError) as e: sys.exit(f'ERRO {nome}: {e}')

fam, pecas, est = abre('familias.json'), abre('pecas.json'), abre('estados.json')
encaixes = {p['encaixe'] for p in pecas['pecas']}
lojas = {p.stem: json.loads(p.read_text(encoding='utf-8'))['bairro'] for p in LOJAS.glob('*.json')}
if not lojas: print('aviso: sem a pasta das lojas aqui; confiro só os lugares próprios das armas')
vistos, nomes = {}, {}

def confere(tab, a, onde):
    def e(m): erros.append(f'{onde}: {m}')
    for c, t in CAMPOS[tab].items():
        if c not in a: e(f'falta o campo "{c}"')
        elif not isinstance(a[c], t) or (isinstance(a[c], bool) and t is not bool): e(f'"{c}" tem tipo errado: {a[c]!r}')
        elif a[c] in ('', [], {}) and c != 'encaixes': e(f'"{c}" está vazio')
    for c in a:
        if c not in CAMPOS[tab]: e(f'campo desconhecido "{c}"')
    if any(m.startswith(onde + ':') for m in erros): return
    if not re.fullmatch(r'[a-z0-9]+(_[a-z0-9]+)*', a['id']): e('id só com minúscula, número e _')
    if a['id'] in vistos: e(f'id repetido, já está em {vistos[a["id"]]}')
    if liso(a['nome']) in nomes: e(f'nome repetido, já está em {nomes[liso(a["nome"])]}')
    vistos[a['id']] = nomes[liso(a['nome'])] = onde
    f = fam[tab].get(a['familia'])
    if not f: return e(f'família "{a["familia"]}" não existe')
    if a['marca'] not in fam['marcas']: e(f'marca "{a["marca"]}" não existe')
    if a['raridade'] not in RARIDADES: e(f'raridade "{a["raridade"]}"')
    lugar = fam['lugares'].get(a['loja'], {}).get('bairro') or lojas.get(a['loja'])
    if lugar is None and lojas: e(f'loja "{a["loja"]}" não existe')
    elif lugar and lugar != a['bairro']: e(f'bairro "{a["bairro"]}", mas a loja fica em "{lugar}"')
    for c, (lo, hi) in FAIXAS[tab].items():
        if not lo <= a[c] <= hi: e(f'{c} = {a[c]} fora de {lo} a {hi}')
    for x in a['encaixes']:
        if x not in encaixes: e(f'encaixe "{x}" não tem nenhuma peça')
        elif x not in f['encaixes']: e(f'encaixe "{x}" não é da família')
    if a['animacao'] not in ANIMACOES[tab]: e(f'animação "{a["animacao"]}" não existe')
    if set(a['sons']) != SONS[tab]: e(f'sons precisa de {sorted(SONS[tab])}')
    for p, s in a['superficie'].items():
        if s not in SUPERFICIES: e(f'superfície "{s}" em "{p}" não está em MARCAS-DE-TIRO.md')
    for c in ('nome', 'clima'):
        achou = re.search(rf'\b({REAIS})\b|{MODELOS}', liso(a[c]))
        if achou: e(f'"{achou.group()}" em {c} lembra marca ou modelo real')
    if tab == 'fogo':
        if a['classe'] not in CLASSES: e(f'classe "{a["classe"]}"')
        if a['calibre'] not in CALIBRES: e(f'calibre "{a["calibre"]}"')
        if a['forca'] not in FORCAS: e(f'força "{a["forca"]}"')
        if (a['forca'] == 'chumbo') != (a['chumbos'] > 1): e('força chumbo e mais de um chumbo andam juntos')
        if a['ate'] <= a['alcance']: e('ate precisa ser maior que alcance')

total = {}
for tab in ('fogo', 'corpo'):
    lista = abre(tab + '.json')['armas']
    for n, a in enumerate(lista, 1): confere(tab, a, f'{tab} {n} ({a.get("id", "sem id")})')
    conta = Counter(a.get('familia') for a in lista); total[tab] = (lista, conta)
    if len(lista) < MINIMO[tab]: erros.append(f'{tab}: {len(lista)} armas, o mínimo é {MINIMO[tab]}')
    for f in fam[tab]:
        if not conta[f]: erros.append(f'{tab}: a família "{f}" não tem nenhuma arma')
ids = [x['id'] for g in ('pecas', 'skins') for x in pecas[g]]
for i, n in Counter(ids).items():
    if n > 1: erros.append(f'pecas: id repetido "{i}"')
numeros = {c for t in FAIXAS.values() for c in t} | {'saque'}
for p in pecas['pecas']:
    for m in p['muda']:
        if not (m.endswith(('_x', '_+')) and m[:-2] in numeros): erros.append(f'pecas ({p["id"]}): não sei mudar "{m}"')
for tab in ('fogo', 'corpo'):
    for f, d in fam[tab].items():
        for x in d['encaixes']:
            if x not in encaixes: erros.append(f'família {f}: encaixe "{x}" não tem nenhuma peça')

ESTADO = dict(id=str, nome=str, desgaste=N, trava=N, precisao=N, preco_x=N, som_solto=N, treme=N, apertos=list, clima=str)
antes = None
for x in est['estados']:
    q = f'estado {x.get("id", "sem id")}'
    ruins = [c for c, t in ESTADO.items() if not isinstance(x.get(c), t)]
    if ruins: erros.append(f'{q}: campo faltando ou errado: {", ".join(ruins)}'); continue
    if not (0 <= x['desgaste'] <= 1 and 0 <= x['trava'] <= .1 and .5 <= x['precisao'] <= 1): erros.append(f'{q}: número fora da faixa')
    if antes and not (x['desgaste'] > antes['desgaste'] and x['trava'] >= antes['trava'] and x['precisao'] <= antes['precisao']): erros.append(f'{q}: tem de ser pior que "{antes["id"]}"')
    antes = x
if 'estado' in {c for t in total.values() for a in t[0] for c in a}: erros.append('"estado" é do exemplar, não do modelo: tire da tabela')
ex = est['exemplar']
if ex['estado'] not in {x['id'] for x in est['estados']} or ex['skin'] not in {x['id'] for x in pecas['skins']} or ex['arma'] not in vistos: erros.append('estados: o exemplar cita algo que não existe')

for e in erros: print('ERRO', e)
if erros: print(f'\n{len(erros)} erro(s). Nada disso entra no jogo.'); sys.exit(1)
for tab, (lista, conta) in total.items():
    print(f'{tab}: {len(lista)} armas em {len(conta)} famílias ·', ', '.join(f'{k} {v}' for k, v in Counter(a["raridade"] for a in lista).most_common()))
print(f'{len(pecas["pecas"])} peças, {len(pecas["skins"])} skins, {len(est["estados"])} estados. Tudo certo.')
