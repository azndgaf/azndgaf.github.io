#!/usr/bin/env python3
"""Gente dos balcoes. Le textos/<id>.txt e escreve <id>.json (ficha + falas) e fila/<id>.json (mesmo formato da fila 10, pronto para o grava.py).
NAO cria PEDIDO: nada aqui dispara gravacao nem gasta credito. Linha do texto: situacao|tom|frase, igual a fila10.py. Conversa: > sexo_do_fregues F: ... | N: ..."""
import glob, json, os, re, sys, collections
A = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(A); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8')); grava = lambda o, c: json.dump(o, open(c, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
SIT = ['primeira_vez', 'de_sempre', 'chuva', 'madrugada', 'mexe_sem_comprar', 'sem_dinheiro', 'susto', 'assalto', 'volta_foi_voce', 'volta_foi_outro', 'briga_fora']
E = [v for v in le(os.path.join(V, 'elenco.json'))['vozes'] if v['estado'].startswith('aprovada')]; proibidas = set(le(os.path.join(V, 'nunca.json')).values())
def voz(n):
    L = [v for v in E if v['nome'].startswith(n)]; assert len(L) == 1, (n, [v['nome'] for v in L]); assert L[0]['id'] not in proibidas; return L[0]
FREGUES = {'m': ['Talis', 'Francis ', 'Gabriel - Casual', 'Olatunji', 'Anderson Carlos'], 'f': ['Lucinda', 'Ara- BR', 'Tatiana', 'Haemi', 'Alice']}
TENSO = {'susto', 'assalto', 'volta_foi_voce', 'briga_fora'}
limpa = lambda t: re.sub(r'[^\w ]', '', t.lower()).strip()
# o jogador pode ser ele ou ela: frase dita a voce nao pode ter genero. Quem fala de outra pessoa entra em OUTRO
GENERO = re.compile(r'\b(moço|moça|amigo|amiga|senhor|senhora|filho|filha|menino|menina|mano|cara|querido|querida|rapaz|sozinho|sozinha|molhado|molhada|cansado|cansada|perdido|perdida|obrigado|obrigada|doutor|doutora|mesmo|mesma|bem-vindo|bem-vinda|campeão|irmão|parceiro|colega)\b', re.I)
def fila_de(q, f, conv):
    Q = []; v = voz(f['voz'])
    for s, L in f['falas'].items():
        for n, x in enumerate(L, 1): Q.append({'arq': f'comercios/{q}/{s}_{n}.opus', 'vozes': [v['id']], 'linhas': [[0, f"[{x['tom']}] {x['texto']}"]], 'ev': 'comercio', 'sit': s, 'n': n, 'quem': q, 'texto': x['texto'], 'tom': x['tom'], 'ajuste': {'stability': .25 if s in TENSO else .35, 'similarity_boost': .75}})
    for n, c in enumerate(conv, 1):
        sx = c['sexos'][c['a'] == q]; o = voz(FREGUES[sx][n % len(FREGUES[sx])]); vz = [v['id'], o['id']] if c['a'] == q else [o['id'], v['id']]
        Q.append({'arq': f'comercios/{q}/conversa_{n}.opus', 'vozes': vz, 'linhas': [[i % 2, (f"[{f['tom_conversa'] if (i % 2 == 0) == (c['a'] == q) else 'casual, natural'}] " if i < 2 else '') + t] for i, t in enumerate(c['falas'])], 'ev': 'conversa', 'sit': 'conversa', 'n': n, 'quem': q, 'texto': ' / '.join(c['falas'])})
    return Q
def main():
    os.makedirs(P('fila'), exist_ok=True); vistos = {}; aviso = []; tot = collections.Counter()
    for g in le(os.path.join(V, 'gravado.json')).values():
        for _, x in g['linhas']: vistos[limpa(re.sub(r'\[[^\]]*\]', '', x))] = 'ja gravada'
    for c in sorted(glob.glob(P('textos', '*.txt'))):
        q = os.path.basename(c)[:-4]
        if q == 'rua': continue
        cab, corpo = open(c, encoding='utf-8').read().split('\n---\n'); f = {'quem': []}; conv = []
        for l in cab.splitlines():
            k, x = l.split(': ', 1); f['quem'].append(x) if k == 'quem' else f.__setitem__(k, x)
        f['idade'] = int(f['idade']); assert len(f['quem']) == 5, q; f['falas'] = {s: [] for s in SIT}
        for l in corpo.strip().splitlines():
            if l.startswith('>'):
                sx, r = l[1:].strip().split(' ', 1); L = [p.strip().split(': ', 1) for p in r.split(' | ')]; assert all(a[0] != b[0] for a, b in zip(L, L[1:])) and 2 <= len(L) <= 4, l
                eu = L[0][0] == 'N'; conv.append({'id': f'{q}_conv_{len(conv) + 1}', 'onde': 'balcao', 'a': q if eu else 'fregues', 'b': 'fregues' if eu else q, 'sexos': [f['sexo'], sx] if eu else [sx, f['sexo']], 'falas': [x for _, x in L]}); T = [x for _, x in L]
            else:
                s, tom, t = l.split('|'); f['falas'][s].append({'texto': t, 'tom': tom}); T = [t]
                if s != 'briga_fora' and GENERO.search(t): aviso.append((q, s, t))
            for t in T:
                k = limpa(t); assert len(k.split()) < 4 or k not in vistos, (q, t, vistos.get(k)); vistos[k] = q; assert not re.search(r'\d', t), t
                if len(t) > 90: aviso.append((q, 'longa', len(t), t))
        for s, L in f['falas'].items(): assert (4 if s == 'volta_foi_outro' else 6) <= len(L) <= 10, (q, s, len(L))
        assert 6 <= len(conv) <= 10, (q, len(conv)); f['voz_id'] = voz(f['voz'])['id']; f['conversas'] = conv; f = {'id': q, **f}; Q = fila_de(q, f, conv)
        grava(f, P(q + '.json')); grava(Q, P('fila', q + '.json')); l = sum(len(x) for t in Q for _, x in t['linhas']); tot['falas'] += len(Q); tot['letras'] += l; print(q, len(Q), 'arquivos', l, 'letras')
    if os.path.exists(P('textos', 'rua.txt')):
        C = []; hora = {'manha', 'almoco', 'tarde', 'noite', 'madrugada', 'qualquer'}; clima = {'seco', 'garoa', 'chuva', 'calor', 'frio', 'pos_chuva', 'qualquer'}
        for l in open(P('textos', 'rua.txt'), encoding='utf-8').read().strip().splitlines():
            h, k, sx, tom, r = l.split('|', 4); assert h in hora and k in clima and re.fullmatch('[mf]{2}', sx), l; F = [x.strip() for x in r.split(' / ')]; assert 2 <= len(F) <= 3, l
            for t in F: k2 = limpa(t); assert len(k2.split()) < 4 or k2 not in vistos, (t, vistos.get(k2)); vistos[k2] = 'rua'; assert not re.search(r'\d', t), t
            C.append({'id': f'passa_{len(C) + 1:02}', 'onde': 'andando', 'hora': h, 'clima': k, 'a': 'rua', 'b': 'rua', 'sexos': list(sx), 'tom': tom, 'falas': F})
        Q = []; vez = collections.Counter()
        for c in C:
            z = []
            for s in c['sexos']:
                x = FREGUES[s][vez[s] % 5]; vez[s] += 1; z.append(voz(x)['id'])
            Q.append({'arq': f"comercios/rua/{c['id']}.opus", 'vozes': z, 'linhas': [[i % 2, (f"[{c['tom']}] " if i < 2 else '') + t] for i, t in enumerate(c['falas'])], 'ev': 'conversa', 'sit': 'andando', 'hora': c['hora'], 'clima': c['clima'], 'quem': 'rua', 'texto': ' / '.join(c['falas'])})
        grava({'sobre': 'Conversas ouvidas passando, por hora e clima. Mesmo formato de campo/vozes/conversas.json, com hora, clima e tom a mais.', 'conversas': C}, P('conversas-rua.json')); grava(Q, P('fila', 'rua.json')); l = sum(len(x) for t in Q for _, x in t['linhas']); tot['falas'] += len(Q); tot['letras'] += l; print('rua', len(Q), 'conversas', l, 'letras', collections.Counter(c['hora'] for c in C), collections.Counter(c['clima'] for c in C))
    print(dict(tot), 'custaria', round(tot['letras'] * .44)); [print('OLHAR', a) for a in aviso]
main()
