#!/usr/bin/env python3
"""Monta elenco.json (as 21 vozes que o Victor escolheu, com as medidas) e a fila 1: policia, socorro, transito, carro tomado, loja, padaria e casa.
Quem faz comercio escondido ou desmanche usa voz sem regiao no rotulo, para nenhum sotaque virar voz de bandido."""
import json, os, subprocess
A = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(A, *a); le = lambda c: json.load(open(c, encoding='utf-8'))
main = lambda f: json.loads(subprocess.check_output(['git', '-C', A, 'show', 'origin/main:' + f]))
tim, resp, jei = le(P('timbre.json')), le(P('prova-respostas-medidas.json')), le(P('prova-jeito-medidas.json'))
V = []
for v in main('paulista/data/vozes.json')['vozes']:
    ms = [m for m in list(resp.values()) + list(jei.values()) if m['voz'] == v['id']]; t = tim[v['id']]
    V.append({'nome': v['nome'], 'id': v['id'], 'sexo': v['sexo'], 'idade': v['idade'], 'sotaque': v['sotaque'], 'timbre': v['timbre'], 'energia': v['energia'], 'estado': 'aprovada pelo Victor',
        'medidas': {'falas_conferidas': len(ms), 'texto_certo': sum(not m['reprova'] for m in ms), 'altura_hz': t['altura'], 'brilho_hz': t['brilho'], 'parecidas': t['parecidas'][:2]}})
novo = {'sobre': 'Elenco da rua. As 21 primeiras foram escolhidas pelo Victor e ficam. As novas entram com estado aprovada depois da amostra e das medidas. Lax Whisper e Bah nunca entram aqui.', 'vozes': V}
velho = le(P('elenco.json')) if os.path.exists(P('elenco.json')) else {'vozes': []}; ids = {v['id'] for v in V}; novo['vozes'] += [v for v in velho['vozes'] if v['id'] not in ids]
json.dump(novo, open(P('elenco.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
quem = {v['nome'].split(' ')[0]: v for v in V if not v['nome'].startswith('Roberta')} | {'Roberta': next(v for v in V if v['nome'].startswith('Roberta'))}

EXTRA = {
 'atendente_padaria': {'recebe': ['Bom dia! Pode falar.', 'Oi, bom dia! Já foi atendido?'], 'quantos': ['Quantos?', 'Quantos vão ser?'], 'mais': ['Mais alguma coisa?', 'Só isso mesmo?'], 'total': ['Deu quatro e oitenta.', 'Dá nove e cinquenta.', 'Deu doze reais.'],
   'paga': ['Crédito ou débito?', 'Na aproximação?', 'Pode encostar aqui.'], 'fecha': ['Obrigada, volte sempre!', 'Obrigada, viu? Bom dia!'], 'fornada': ['O pão acabou de sair, tá quentinho!', 'Olha o pão! Saiu agora!']},
 'loja': {'posso_ajudar': ['Oi, posso ajudar?', 'Tá procurando alguma coisa?', 'Qualquer coisa me chama, tá?', 'Esse aí tem em outras cores.'], 'vai_pagar': ['Moço, vai pagar isso aí?', 'Desculpa, acho que esqueceu de passar no caixa.', '[firme] O caixa é pra cá, viu?', 'Eu vi, tá? Põe de volta que fica tudo certo.'],
   'volta_aqui': ['[gritando] Ei! Volta aqui!', '[gritando] Ô! Não pagou, não!', '[gritando] Segura ele! Tá levando!'], 'nao_entra_mais': ['[firme] Aqui você não entra mais.', 'Eu lembro de você. Pode ir saindo.', '[irritado] De novo você? Fora, por favor.']},
 'morador': {'ouviu': ['Tem alguém aí?', '[sussurrando] Escuta. Tem alguém na sala.', 'Quem é? Eu vou chamar a polícia!'], 'sai_da_minha_casa': ['[gritando] Sai da minha casa!', '[gritando] Fora! Fora daqui!', '[gritando] Eu já liguei pra polícia! Sai!', 'Leva o que quiser, só não sobe a escada.'],
   'liga': ['[sussurrando] Moça, entraram na minha casa. Eu tô trancada no banheiro.', '[sussurrando] Manda alguém. Rápido. Eu tô ouvindo ele.'], 'depois': ['Reviraram tudo. Até a gaveta dos talheres.', 'Eu não durmo mais aqui hoje.']}}
# papel: [(nome curto da voz, sexo)]
PAPEL = {'policial': ['Will', 'Fabio', 'Rafaella'], 'atendente_190': ['Monica', 'Betinho'], 'atendente_192': ['Dani'], 'atendente_193': ['Vilaca'], 'socorrista': ['Jonas', 'Lala'], 'testemunha_ligando': ['Gabriel', 'Larissa'],
         'transito': ['MarcusAlemao', 'Rafael', 'Bianca'], 'vitima_carro': ['Francisco', 'Roberta'], 'comerciante': ['Davi'], 'desmanche': ['Eduardo'], 'atendente_padaria': ['Lala'], 'loja': ['Larissa', 'Jonas'], 'morador': ['Tatiana', 'Will']}
GRITA = {('policial', 'parado'), ('policial', 'larga_a_arma'), ('policial', 'perdeu'), ('transito', 'bate_boca_forte'), ('transito', 'empurra'), ('transito', 'farol'), ('transito', 'motoboy_fechada'), ('vitima_carro', 'xinga'), ('vitima_carro', 'arranca'), ('vitima_carro', 'luta')}
BRAVO = {('policial', 'sai_do_carro'), ('transito', 'bate_boca'), ('vitima_carro', 'implora')}
F = {**le(P('..', 'sistemas', 'falas-policia.json'))['falas'], **EXTRA}; Q = []
for papel, vs in PAPEL.items():
    for nome in vs:
        v = quem[nome]; sx = v['sexo']; slug = nome.lower()
        for sit, L in F[papel].items():
            for n, t in enumerate(L):
                calma = t in ('Não corre não, que é pior.', 'Não grita comigo que eu não sou seu filho.')
                forca = 3 if '[gritando]' in t or ((papel, sit) in GRITA and not calma) else 2 if '[irritad' in t or '[firme' in t or (papel, sit) in BRAVO or calma else 1
                x = t if t.startswith('[') or forca < 3 else '[gritando] ' + t
                if sx == 'f': x = x.replace('[irritado]', '[irritada]').replace('Eu tava parado! Parado!', 'Eu tava parada! Parada!').replace('que eu não sou seu filho', 'que eu não sou sua filha')
                if sx == 'm': x = x.replace('Eu tô trancada', 'Eu tô trancado').replace('Obrigada', 'Obrigado')
                Q.append({'arq': f'policia/{slug}/{papel}_{sx}_{sit}_{n}.opus', 'vozes': [v['id']], 'linhas': [[0, x]], 'ev': papel, 'sit': sit, 'n': n, 'forca': forca, 'quem': slug})
json.dump(Q, open(P('filas', '1-policia.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(Q), 'arquivos', sum(len(q['linhas'][0][1]) for q in Q), 'letras'); assert len({q['arq'] for q in Q}) == len(Q)
print([ (v['nome'][:14], v['medidas']['texto_certo'], v['medidas']['falas_conferidas']) for v in V])
