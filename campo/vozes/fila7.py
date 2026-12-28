#!/usr/bin/env python3
"""Fila 7: esforco e batida (campo/anima/MAOS.md): puxar, empurrar porta, subir muro, susto, tranco, pancada, dor, tontura, folego. Rode depois da fila6.py.
Quem e puxado do carro geme com a mesma voz com que fala. O jogador e a protagonista tem vozes proibidas na rua (nunca.json): aqui entra a aprovada mais parecida, medida pelo timbre."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8'))
E = le(P('elenco.json'))['vozes']; pasta = {v['pasta']: v for v in E if v.get('pasta')}; casa = {v['nome'].split(' ')[0].lower(): v for v in E if v['estado'] == 'aprovada pelo Victor'}; quem = lambda x: pasta.get(x) or casa[x]
# tipo: tomadas diferentes entre si. A primeira e a mais comum. "o/a" acerta com o sexo da voz
T = {
 'puxa':     ['[fazendo força] Hnnn... hah!', '[puxando com força] Hmmmf!', '[esforço curto] Hngh!', '[puxando peso] Nnn... ahh!'],
 'empurra':  ['[empurrando com força] Hmpf!', '[fazendo força] Hnnn... ah!', '[esforço curto] Hup!'],
 'carrega':  ['[levantando peso] Hff... hnn!', '[voz presa de esforço] Nnnh... pronto.', '[largando o peso] Hah... ufa.'],
 'sobe':     ['[subindo um muro, esforço] Hnn... hup!', '[tomando impulso] Hup!', '[esforço longo] Nnnngh... hah!', '[esforço no limite] Aah... hnnn!'],
 'pousa':    ['[caindo de pé] Hff!', '[impacto no chão] Uff!', '[aterrissando] Hmpf! Ai...'],
 'susto':    ['[susto, puxando o ar] Hhh! Ah!', '[assustad{o}] Opa!', '[levando um susto] Ai, meu Deus!', '[assustad{o}] Ei! Ei!'],
 'tranco':   ['[jogad{o} para a frente] Uh!', '[tranco no corpo] Ôpa... hff.', '[impacto leve] Mmf!'],
 'pancada':  ['[pancada na cabeça] Agh!', '[batendo o rosto] Ugh... ai!', '[pancada forte, sem ar] Uhh... hhh...', '[levando um soco] Ungh!'],
 'dor':      ['[dor] Ai! Ai, ai...', '[gemendo de dor] Aaai... ssss...', '[dor forte] Aaagh!', '[dor contida] Mmmh... ai.'],
 'dor_mao':  ['[dor na mão] Ai! Ssss... minha mão.', '[dor rápida] Tss! Ai!', '[sacudindo a mão] Ai, ai... ssss.'],
 'tonto':    ['[tont{o}, fraco] Mmmh... minha cabeça...', '[atordoad{o}] Ah... que que foi isso...', '[tont{o}, respirando] Hhh... calma... calma...', '[voltando a si] Mmh... tô sangrando?'],
 'ofega':    ['[ofegante] Hah... hah... hah... hah...', '[recuperando o fôlego] Hhh... hhh... ai...', '[sem fôlego] Hah... peraí... hah...'],
 'resiste':  ['[se debatendo] Nnn! Solta! Me solta!', '[sendo puxad{o}] Ai! Meu braço!', '[agarrad{o} ao volante] Não! Nnngh... não!', '[lutando, sem ar] Hnn! Sai! Sai!'],
 'cai':      ['[caindo no chão] Ah! Uff...', '[queda] Ai! Hnn...', '[batendo no asfalto] Agh... ai, meu joelho.'],
 'alivio':   ['[aliviad{o}] Hhh... ufa.', '[soltando o ar] Hahh... tá bom... passou.'],
}
FORCA = {'tranco': 2, 'alivio': 1, 'ofega': 1, 'tonto': 1, 'pancada': 3, 'resiste': 3, 'cai': 3}
JOGA = [k for k in T if k != 'resiste']
Q = []


def poe(x, tipos, i=0, n=1, papel='rua'):
    """n tomadas de cada tipo, a partir da posicao i, para uma voz nao repetir a outra"""
    v = quem(x); sx = v['sexo']
    for j, s in enumerate(tipos):
        L = T[s]
        for k in sorted({(i + j + a) % len(L) for a in range(min(n, len(L)))}): Q.append({'arq': f'esforco/{x}/{s}_{sx}_{k}.opus', 'vozes': [v['id']], 'linhas': [[0, L[k].replace('{o}', 'a' if sx == 'f' else 'o')]], 'ev': 'reacao', 'sit': s, 'n': k, 'forca': FORCA.get(s, 2), 'quem': x, 'dono': papel})


poe('davi', JOGA, n=4, papel='jogador'); poe('cleide-a', JOGA, n=4, papel='jogador')
for i, x in enumerate(('francisco', 'roberta', 'ana-b', 'iago-b', 'manu-a', 'caue-b', 'yuli-b', 'osvaldo-b', 'zefa-a')): poe(x, ('resiste', 'cai', 'pancada', 'tonto', 'dor', 'susto'), i, papel='vitima')
for i, x in enumerate(('will', 'fabio', 'rafaella', 'mauricio-b', 'solange-a')): poe(x, ('puxa', 'empurra', 'ofega', 'dor'), i, papel='policia')
for i, x in enumerate(('marcusalemao', 'rafael', 'bianca')): poe(x, ('tranco', 'pancada', 'tonto', 'susto', 'dor_mao'), i, papel='motorista')
assert len({q['arq'] for q in Q}) == len(Q); l = sum(len(x) for q in Q for _, x in q['linhas']); json.dump(Q, open(P('filas', '7-esforco.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump({'rodada': 17, 'modo': 'grava', 'fila': 'filas/7-esforco.json', 'confirmar': 'sim', 'teto': int(l * .5) + 100, 'reserva': 6900, 'juntos': 3}, open(P('filas', 'PEDIDO-7.json'), 'w'), indent=1)
import collections; print(len(Q), 'arquivos,', len({q['quem'] for q in Q}), 'vozes,', l, 'letras, ate', int(l * .46), 'creditos', dict(collections.Counter(q['dono'] for q in Q)))
