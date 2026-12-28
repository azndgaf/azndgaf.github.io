#!/usr/bin/env python3
"""Fila 2: regravacoes da policia, balcao (campo/sistemas/falas-balcao.json, homem e mulher), amostras das candidatas a gente nova e teste de reacao (grito, dor, tosse, riso)."""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8')); grava = lambda o, c: json.dump(o, open(c, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
E = le(P('elenco.json')); cand = {c['id'][:6]: c for c in le(P('filas', 'candidatas.json'))}; prev = le(P('previas.json')); G = le(P('falas-gente.json'))['jeitos']; Q = []
quem = {v['nome'].split(' ')[0]: v for v in E['vozes'] if v['estado'] == 'aprovada pelo Victor' and not v['nome'].startswith('Roberta')}
# 1. regravar: tres sairam do servico sem o comeco da palavra e uma trocou "Mao" por "Nao". Outra tomada do mesmo texto
um = {q['arq']: q for q in le(P('filas', '1-policia.json'))}
for a in ('betinho/atendente_190_m_fecha_0', 'betinho/atendente_190_m_pergunta_2', 'will/policial_m_sai_do_carro_2', 'fabio/policial_m_sai_do_carro_1'): Q.append({**um['policia/' + a + '.opus'], 'toma': 1})
Q[-1]['linhas'] = [[0, 'A mão pra fora da janela! Agora!']]
# 2. balcao
QB = {'f': {'animada': 'Dani', 'seca': 'Rafaella', 'antiga': 'Edna', 'novata': 'Larissa'}, 'm': {'animada': 'Vilaca', 'seca': 'MarcusAlemao', 'antiga': 'Francisco', 'novata': 'Gabriel'}}
for sx, vs in QB.items():
    for ch, L in le(P('..', 'sistemas', 'falas-balcao.json')).items():
        if ch == 'aviso': continue
        for j, t in L:
            t = t.replace('brigada', 'brigado') if sx == 'm' else t; f = 3 if ch in ('volta_aqui', 'sai_da_minha_casa') and j != 'seca' else 1
            Q.append({'arq': f'balcao/{vs[j].lower()}/{ch}_{j}_{sx}.opus', 'vozes': [quem[vs[j]]['id']], 'linhas': [[0, ('[gritando] ' if f == 3 else '') + t]], 'ev': 'balcao', 'sit': ch, 'jeito': j, 'forca': f, 'quem': vs[j].lower()})
# 3. amostras: uma fala normal e uma gritada da propria pessoa, para a da escolhida ja valer como gravacao final
DUPLA = '''ana LN9HWL xMGbst|osvaldo 362PVG zoe2cQ|zefa tafm7E 9K5K6k|jussara eabgQy VNaz9w|edvan Bbljys SAA76G|severino cbaZLM QSVsrN|lourdes f9bIZ8 mmTLZX|geraldo NgMOW3 75FhDG|renata 0cbJtW F29zjl|nilton hhrmk2 ybT9EL|mauricio S6JRAR aTj4VB|manu MLAEAe EsbcEf|socorro Fy0y2P|iago EssZfj JNI7HK|ruben 3wMlqz|jean o7g0i2 uOTaQ3|sunhee qNaZx6 ZjAPD4|emeka ideEOM t5u10n|yuli fqf2iY bfzeMr|tiao tgNw6t sNOgqy|solange B2J9b1 4RyYr3|helena BQzELs 9LwXyq|caue 8KoOqo E9a8Ll|dirceu hwnuNy khDw9l|cleide qzHwNM ltwuRv|wesley M6aJV5'''
E['vozes'] = [v for v in E['vozes'] if v['estado'] != 'em teste']; usa = set()
for d in DUPLA.split('|'):
    k, *vs = d.split(); g = G[k]; F = g['falas']; n = min(range(len(F['passa'])), key=lambda i: abs(len(F['passa'][i]) - 55))
    for letra, p in zip('ab', vs):
        c = cand[p]; m = prev[c['id']]; assert c['rate'] == 1 and c['id'] not in usa; usa.add(c['id'])
        assert (c['sexo'] == 'female') == (g['sexo'] == 'f'), (k, p)
        E['vozes'].append({'nome': c['nome'], 'id': c['id'], 'sexo': g['sexo'], 'idade': g['faixa'], 'sotaque': g['sotaque'], 'timbre': '', 'energia': c['jeito'], 'estado': 'em teste', 'para': k, 'rotulo': c['descr'][:160], 'lingua': c['local'], 'medidas': {'altura_hz': m['altura'][0], 'brilho_hz': m['brilho']}})
        for s, i in (('passa', n), ('insulto3', 0)): Q.append({'arq': f"amostra/{k}-{letra}/{k}_{g['sexo']}_{s}_{i}.opus", 'vozes': [c['id']], 'linhas': [[0, F[s][i]]], 'ev': 'gente', 'sit': s, 'n': i, 'jeito': k, 'forca': 3 if s == 'insulto3' else 1, 'quem': f'{k}-{letra}'})
# 4. teste de reacao, com uma voz de homem e uma de mulher
for nome in ('Will', 'Larissa'):
    for i, (s, t) in enumerate([('dor', '[gritando de dor] Aaai!'), ('dor', '[gemendo] Ai... ai...'), ('susto', '[assustado] Ah!'), ('esforco', '[fazendo força] Hnnf!'), ('riso', '[rindo] Ha, ha, ha!'), ('tosse', '[tossindo] Cof, cof!'), ('panico', '[gritando] Aaah!'), ('choro', '[chorando]')]):
        sx = quem[nome]['sexo']; Q.append({'arq': f'reacao/{nome.lower()}/{s}_{sx}_{i}.opus', 'vozes': [quem[nome]['id']], 'linhas': [[0, t.replace('assustado', 'assustada') if sx == 'f' else t]], 'ev': 'reacao', 'sit': s, 'n': i, 'forca': 2, 'quem': nome.lower()})
assert len({q['arq'] for q in Q}) == len(Q); grava(Q, P('filas', '2-amostras.json')); json.dump(E, open(P('elenco.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
L = lambda ev: sum(len(q['linhas'][0][1]) for q in Q if q['ev'] == ev); tot = sum(len(q['linhas'][0][1]) for q in Q)
print(len(Q), 'arquivos', tot, 'letras', {e: L(e) for e in {q['ev'] for q in Q}}, len(usa), 'candidatas')
json.dump({'rodada': 8, 'modo': 'grava', 'fila': 'filas/2-amostras.json', 'confirmar': 'sim', 'teto': int(tot * .5) + 100, 'reserva': 16200, 'juntos': 3}, open(P('filas', 'PEDIDO-2.json'), 'w'), indent=1)
