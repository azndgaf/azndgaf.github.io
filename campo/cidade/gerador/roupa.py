# Roupa de quem está na Paulista, em %, por temperatura, tipo de dia e hora. Sai: dados/roupa-por-clima.json
import json
CIMA = ['camiseta', 'regata', 'polo', 'camisa_curta', 'camisa', 'vestido']; FORA = ['nenhum', 'moletom', 'jaqueta', 'cardiga', 'blazer']; BAIXO = ['jeans', 'calca_social', 'calca_larga', 'bermuda_ou_short', 'saia_ou_vestido', 'legging_ou_moletom']; PE = ['tenis', 'sapato', 'sandalia_ou_sapatilha', 'chinelo', 'bota']
T = {'util': {
  'frio':      ([52, 0, 5, 1, 40, 2],  [10, 32, 36, 8, 14], [57, 25, 10, 1, 2, 5],  [70, 18, 2, 0, 10]),
  'ameno':     ([48, 2, 9, 4, 33, 4],  [45, 19, 18, 9, 9],  [53, 24, 10, 4, 5, 4],  [70, 18, 5, 1, 6]),
  'agradavel': ([50, 6, 9, 5, 25, 5],  [84, 5, 3, 3, 5],    [48, 22, 9, 10, 8, 3],  [68, 16, 9, 4, 3]),
  'calor':     ([53, 11, 8, 6, 15, 7], [96, 1, 1, 0, 2],    [39, 17, 8, 22, 11, 3], [64, 12, 14, 9, 1])}, 'fds': {
  'frio':      ([72, 1, 5, 2, 18, 2],  [10, 40, 40, 9, 1],  [60, 7, 14, 4, 3, 12],  [82, 4, 2, 1, 11]),
  'ameno':     ([66, 5, 6, 6, 13, 4],  [50, 24, 19, 6, 1],  [50, 6, 13, 16, 6, 9],  [80, 4, 7, 4, 5]),
  'agradavel': ([65, 13, 4, 8, 5, 5],  [90, 5, 3, 2, 0],    [37, 4, 10, 32, 10, 7], [74, 3, 11, 9, 3]),
  'calor':     ([62, 21, 3, 7, 1, 6],  [98, 1, 1, 0, 0],    [27, 2, 8, 46, 11, 6],  [66, 2, 14, 17, 1])}}
# acessório é independente: uma pessoa pode ter vários
AC = {'util': dict(mochila=30, bolsa_atravessada=14, bolsa_de_ombro=18, sacola=7, bone=7, oculos_de_sol=10, cracha=12, fone=14, guarda_chuva_fechado=3), 'fds': dict(mochila=20, bolsa_atravessada=18, bolsa_de_ombro=14, sacola=8, bone=16, oculos_de_sol=20, cracha=1, fone=11, guarda_chuva_fechado=2)}
HORA = {'manha': (5, 11, dict(camisa=1.25, blazer=1.6, calca_social=1.15, regata=.6, bermuda_ou_short=.6, chinelo=.5, mochila=1.3, cracha=.7, oculos_de_sol=.7)),
        'almoco': (11, 14, dict(blazer=.5, jaqueta=.8, cracha=1.8, mochila=.6, bolsa_de_ombro=.8, sacola=1.2)),
        'tarde': (14, 17, {}),
        'volta': (17, 21, dict(blazer=1.2, mochila=1.3, cracha=.6, oculos_de_sol=.3, sacola=1.3)),
        'noite': (21, 29, dict(blazer=.3, calca_social=.6, camisa=.7, cracha=.2, mochila=.8, oculos_de_sol=0, sacola=.6, bone=1.2))}
def ajusta(nomes, v, k):
    w = [a*k.get(n, 1) for n, a in zip(nomes, v)]; s = sum(w); w = [a*100/s for a in w]; r = [int(a) for a in w]
    for i in sorted(range(len(w)), key=lambda i: r[i]-w[i])[:100-sum(r)]: r[i] += 1
    return dict(zip(nomes, r))
tab = {}
for dia in T:
    tab[dia] = {}
    for faixa, (c, f, b, p) in T[dia].items():
        tab[dia][faixa] = {}
        for h, (_, _, k) in HORA.items():
            if dia == 'fds': k = {n: x for n, x in k.items() if n in ('oculos_de_sol', 'chinelo', 'regata')}
            tab[dia][faixa][h] = dict(cima=ajusta(CIMA, c, k), por_cima=ajusta(FORA, f, k), baixo=ajusta(BAIXO, b, k), pe=ajusta(PE, p, k), acessorio={n: round(a*k.get(n, 1)*(.4 if n == 'oculos_de_sol' and faixa == 'frio' else 1)) for n, a in AC[dia].items()})
MED = [22.5, 22.7, 21.8, 20.3, 17.6, 16.7, 16.2, 16.9, 18.1, 19.6, 20.3, 21.9]; MIN = [18.6, 18.7, 18.0, 16.2, 13.5, 12.3, 11.4, 11.9, 13.8, 15.5, 16.2, 17.8]
CURVA = [.22, .17, .12, .08, .04, .01, 0, .07, .2, .37, .54, .7, .84, .94, .99, 1, .95, .84, .69, .56, .46, .38, .32, .27]   # 0 = mínima, 1 = máxima
mes = [dict(mes=i+1, media=a, minima=b, maxima_estimada=round(a+1.45*(a-b), 1)) for i, (a, b) in enumerate(zip(MED, MIN))]
S = dict(formato='roupa-1', faixas=dict(frio='abaixo de 18 °C', ameno='18 a 22,9', agradavel='23 a 26,9', calor='27 ou mais'), horas={k: [a, b] for k, (a, b, _) in HORA.items()},
 como_usar='roupa.js: alvo({ temp, hora, fds }) devolve o bloco. cima, por_cima, baixo e pe somam 100; acessório é cada um por si. Peças com nome igual ao de campo/personagem/roupa; camiseta inclui camiseta_larga e baby_look; blazer é o paletó.',
 cor_de_cima=dict(clara=42, escura=33, viva=25), tabela=tab, temperatura=dict(por_mes=mes, curva_do_dia=CURVA, conta='minima + curva[hora] x (maxima - minima)', fonte='Normal 1991-2020 da estação do IAG/USP, Água Funda, publicada pela Prefeitura (SMUL/Geoinfo). Máxima e curva do dia: estimativa nossa'),
 chuva=dict(guarda_chuva_aberto=40, capa=4, capuz=10, nota='40% é o valor que a rotina.js já usa; em garoa, metade abre. Guarda-chuva preto 70%, estampado 15%, transparente 15%'),
 base='ESTIMATIVA nossa. Apoio: contagem a olho, sem identificar ninguém, em cinco fotos livres da avenida: quinta de sol (abril de 2025) e domingos de sol (2015 e 2016). Nos domingos, cerca de 31 pessoas legíveis: 13 de bermuda ou short, 18 de camiseta, 3 de regata, 4 de mochila, nenhum paletó. Na quinta: camiseta clara, jeans e bermuda na maioria, um de camisa social, nenhum paletó. Frio, noite e acessórios pequenos não têm foto de apoio.',
 regra='Roupa sai de clima, hora, dia e ocupação. Nunca de cor, origem ou renda, e não diz quem é suspeito.')
s = json.dumps(S, ensure_ascii=False, separators=(',', ':'))
for k in ('"tabela"', '"temperatura"', '"chuva"', '"base"', '"frio":{"manha"', '"ameno":{"manha"', '"agradavel":{"manha"', '"calor":{"manha"'): s = s.replace(k, '\n'+k)
open('dados/roupa-por-clima.json', 'w').write(s); print(len(s)//1024, 'KB'); print([m['maxima_estimada'] for m in mes])
for d in tab:
    for f in tab[d]:
        q = tab[d][f]['almoco']; print(d, f, q['cima'], q['por_cima']['blazer'], q['baixo']['bermuda_ou_short'], q['acessorio']['mochila'])
        for h in tab[d][f].values(): assert all(sum(h[k].values()) == 100 for k in ('cima', 'por_cima', 'baixo', 'pe'))
