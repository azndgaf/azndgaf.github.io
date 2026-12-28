# Lugares onde gente PARA no trecho 1480 a 1640. Sai: dados/masp-paradas.json. Cada parada tem vagas prontas (x, z, para onde olha, clipe)
# em ordem: com n pessoas, use as n primeiras. Tamanho dos grupos ESTIMADO, salvo a hora do museu e da avenida aberta.
import json, math, random
D = 'dados/'; M = json.load(open(D+'masp-mobiliario.json')); A = json.load(open(D+'masp-arvores.json'))['arvores']; H = json.load(open(D+'masp-por-hora.json'))
DIAS = ['domingo', 'segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado']; UTIL = DIAS[1:6]
R = random.Random(1578)
RAIO = {'camelo': .75, 'banca': 1.9, 'base_policia': 1.6, 'mastro': .4, 'poste': .16, 'totem_semaforo': .2, 'totem_rua': .3, 'estatua': 1.0, 'lixeira': .3, 'orelhao': .5, 'relogio': .5, 'caixa_eletrica': .6, 'hidrante': .25, 'placa': .12, 'paraciclo': .9}
OBST = [(q['x'], q['z'], RAIO[q['tipo']], q['tipo']) for q in M['pecas'] if q['tipo'] in RAIO] + [(a['x'], a['z'], a['tronco_m']/2+.05, 'arvore') for a in A if abs(a['z']) < 24.5]
USADO = []; fora = 0
def livre(x, z, ig=()): return all(math.hypot(x-a, z-b) > r+.22 for a, b, r, t in OBST if t not in ig) and all(math.hypot(x-a, z-b) > .5 for a, b in USADO)
def vaga(x, z, ox, oz, clipe, ig=(), livre_de_teste=False):
    global fora
    if not livre_de_teste:
        for t in range(40):
            k = t*.05; a = R.random()*6.283; X, Z = x+math.cos(a)*k, z+math.sin(a)*k
            if livre(X, Z, ig): x, z = X, Z; break
        else: fora += 1; return None
    USADO.append((x, z)); n = math.hypot(ox-x, oz-z) or 1
    return [round(x, 2), round(z, 2), round((ox-x)/n, 2), round((oz-z)/n, 2), clipe]
um = R.choice
EM_PE = ['parado_espera', 'parado_solto', 'parado_peso', 'parado_neutro', 'parado_celular', 'parado_olha']
def roda(x, z, n, r=.62, cl=EM_PE):
    f = R.random()*6; return [vaga(x+math.cos(f+i*6.283/n)*r, z+math.sin(f+i*6.283/n)*r, x, z, um(cl)) for i in range(n)]
P = []
def poe(id, tipo, postura, x, z, vagas, por_hora, chuva=.3, **o):
    v = [q for q in vagas if q]; ph = {d: [min(len(v), int(n)) for n in por_hora(d)] for d in DIAS}
    P.append(dict(id=id, tipo=tipo, postura=postura, x=round(x, 2), z=round(z, 2), cabe=len(v), chuva=chuva, por_hora=ph, vagas=v, **o))
def curva(util, sab=None, dom=None):   # pares (hora, valor), degrau
    def f(L): return [next((n for a, b, n in L if a <= h < b), 0) for h in range(24)]
    return lambda d: f(dom if d == 'domingo' and dom is not None else sab if d in ('sabado', 'domingo') and sab is not None else util)

# 1. sinal: a rotina já faz a pessoa parar. Aqui só ONDE ela fica (não criar gente)
for F in M['faixas']:
    for s in (1, -1):
        v = []
        for g, (gx, k) in enumerate([(-.9, 3), (1.0, 3), (.1, 4), (-1.7, 2)]):
            for i in range(k): v.append(vaga(F['x']+gx+(i-(k-1)/2)*.62, s*(14.45+.6*(g//2)+.12*R.random()+.35*(g % 2)), F['x']+gx, 0, um(['parado_espera', 'parado_solto', 'parado_celular', 'parado_peso', 'parado_olha', 'parado_nervoso'])))
        poe(f"sinal-{F['id'].replace('nº ', '')}-{'par' if s > 0 else 'impar'}", 'sinal', 'em pé, de frente para a pista, grupos de 2 a 4', F['x'], s*14.9, v,
            curva([(0, 6, 1), (6, 7, 2), (7, 10, 7), (10, 12, 5), (12, 14, 9), (14, 17, 6), (17, 20, 9), (20, 22, 4), (22, 24, 2)], [(0, 7, 1), (7, 10, 2), (10, 20, 6), (20, 24, 3)], [(0, 7, 1), (7, 9, 2), (16, 20, 6), (20, 24, 2)]), 1, cria=False, nota='n é o máximo no fim do vermelho; quem espera vem da rotina')
# 2. ponto de ônibus: encosta, senta e olha para onde vem o ônibus (na pista do parque ele vem de +x)
px, pz = 38.5, -15.0; v = [vaga(px+i, pz-.62, px+i, 0, 'sentado_espera', livre_de_teste=True) for i in (-1.2, -.5, .2, .9)]
v += [vaga(px+x, pz+z, px+x+8, 4, um(['parado_espera', 'parado_celular', 'parado_olha', 'parado_peso'])) for x, z in [(1.9, .3), (2.6, .1), (3.4, .4), (-2.2, .2), (4.1, -.3), (2.9, -.9), (5.0, .1), (-2.9, -.5), (3.8, -1.2), (5.7, -.5), (4.7, -1.3), (-3.6, .2)]]
poe('onibus-parque', 'ponto_de_onibus', 'os 4 primeiros sentados no banco do abrigo; os outros em pé, olhando para +x', px, pz, v, curva([(0, 1, 2), (4, 6, 2), (6, 7, 5), (7, 10, 9), (10, 12, 5), (12, 14, 7), (14, 17, 6), (17, 20, 14), (20, 22, 6), (22, 24, 3)], [(0, 1, 2), (5, 8, 3), (8, 22, 6), (22, 24, 3)], [(0, 1, 2), (5, 8, 3), (17, 22, 6), (22, 24, 2)]), 1, troca=[40, 420])
# 3. fila do museu: encostada no lado do museu, começa perto da escada e anda para -x... ordem = começo da fila
v = [vaga(-8-i*.66, 22.6+(.24 if i % 3 == 1 else -.16 if i % 3 == 2 else 0), -8-i*.66+1, 22.6, um(['parado_espera', 'parado_celular', 'parado_peso', 'parado_solto', 'parado_boceja'])) for i in range(24)]
poe('fila-museu', 'fila', 'fila de um em um, com casal lado a lado; todos olham para +x', -8, 22.6, v, lambda d: [math.ceil(H['linha'][d][h]['fila_museu']*.52) for h in range(24)], .7, forma='fila', anda_a_cada=[25, 60], nota='horário grátis é do museu; tamanho é estimativa')
# 4. camelôs: os N primeiros ligados na hora; freguês em volta da mesa, do lado da calçada
C = H['camelos']['posicoes']
for k, c in enumerate(C):
    x, z = c['x'], c['z']; s = 1 if z > 0 else -1; cx = [0, .7, -.7, 1.3, -1.3][:5]; w = c['vende']; OBST.append((x, z, .75, 'camelo')) if not any(o[3] == 'camelo' and math.hypot(o[0]-x, o[1]-z) < .1 for o in OBST) else 0
    dono = vaga(x+.2, z-s*1.05, x, z+s*3, um(['parado_solto', 'parado_espera', 'parado_olha']), ('camelo',)); v = [vaga(x+i, z+s*(1.05+abs(i)*.12), x, z, um(['parado_olha', 'parado_solto', 'parado_peso']), ('camelo',)) for i in cx]
    m = 1 if 'mesa' in w or 'livro' in w or 'óculos' in w else 1.35
    poe(f'camelo-{k+1}', 'camelo', 'dono atrás da mesa (vaga 1), freguês em pé na frente', x, z, [dono]+v, lambda d, k=k, m=m: [0 if H['linha'][d][h]['camelo'] <= k else 1+round(m*(1 if h < 11 else 2 if d in UTIL else 3)*(.6+.8*((k*7+h*3) % 5)/4)) for h in range(24)], .15, vende=w, troca=[15, 90])
# 5. bancas
for i, q in enumerate(q for q in M['pecas'] if q['tipo'] == 'banca'):
    s = 1 if q['z'] > 0 else -1; v = [vaga(q['x']+a, q['z']+s*1.75, q['x']+a, q['z'], um(['parado_olha', 'parado_peso', 'parado_solto']), ('banca',)) for a in (.3, -.8, 1.2)]
    poe(f'banca-{i+1}', 'banca', 'em pé, de frente para o balcão', q['x'], q['z'], v, curva([(6, 9, 2), (9, 12, 1), (12, 14, 3), (14, 17, 1), (17, 20, 2)], [(7, 20, 2)]), .8, troca=[20, 120])
# 6. vão: bancos, borda do espelho d'água, rodas
for i, x in enumerate((-26, -10, 8, 24)):
    v = [vaga(x+a, 25.68, x+a, 25.68+b*9, c, livre_de_teste=True) for a, b, c in ((-1.05, -1, 'sentado'), (.95, -1, 'sentado_olha'), (-.35, -1, 'sentado_espera'), (.3, 1, 'sentado'))]
    poe(f'banco-vao-{i+1}', 'banco', 'sentado; três virados para a avenida, um para o vão', x, 25.68, v, curva([(8, 11, 1+i % 2), (11, 12, 2), (12, 14, 4), (14, 17, 2+i % 2), (17, 20, 3), (20, 22, 1)], [(9, 11, 2), (11, 20, 4), (20, 23, 2)]), 1.2, altura=.62, troca=[180, 1500], nota='chove, enche: o vão é coberto')
for i, x in enumerate((-37, 37)):
    v = [vaga(x+a, 24.44, x+a, 10, c, livre_de_teste=True) for a, c in ((-1.2, 'sentado_olha'), (.5, 'sentado'), (1.2, 'sentado'))]+[vaga(x-(1.84 if x > 0 else -1.84), 27+k*1.1, 0, 27+k*1.1, um(['sentado', 'sentado_espera']), livre_de_teste=True) for k in range(4)]
    poe(f'borda-espelho-{i+1}', 'mureta', 'sentado na borda de granito do espelho d’água', x, 26, v, curva([(9, 12, 1), (12, 14, 5), (14, 17, 2), (17, 21, 4), (21, 23, 1)], [(10, 12, 3), (12, 20, 7), (20, 23, 3)]), 1, altura=.5, troca=[120, 1200])
for i, (x, z, n) in enumerate([(-3, 33, 5), (16, 30.5, 4), (-16.5, 30, 3), (27, 38, 6), (5, 42, 4), (-4, 46, 5)]):
    poe(f'roda-vao-{i+1}', 'roda', 'em pé, em roda, conversando', x, z, roda(x, z, n, .5+n*.06), curva([(10, 12, n if i < 1 else 0), (12, 14, n if i < 3 else 0), (14, 17, n if i < 2 else 0), (17, 22, n if i < 5 else 0)], [(10, 12, n if i < 3 else 0), (12, 21, n), (21, 23, n if i < 3 else 0)]), 1.2, troca=[300, 1800])
poe('guarda-corpo', 'encostado', 'de costas para o vão, olhando o vale', 0, 48.3, [vaga(x, 48.5, x, 90, um(['parado_olha', 'parado_solto', 'parado_celular'])) for x in (-20, -19.3, 2, 11, 11.7, 12.4, -8, 25)], curva([(10, 12, 2), (12, 14, 4), (14, 17, 3), (17, 19, 6), (19, 22, 2)], [(10, 16, 6), (16, 19, 8), (19, 22, 3)]), .6, troca=[60, 400], nota='pico no fim da tarde')
poe('seguranca-museu', 'servico', 'em pé, dupla; uma vaga junto ao elevador', -21.5, 35.2, [vaga(-21.9, 35, -10, 24, 'parado_neutro'), vaga(28, 27.5, 10, 24, 'parado_olha')], lambda d: [2 if 9 <= h < 22 else 1 for h in range(24)], 1)
# 7. foto do museu, da calçada do parque
v = [vaga(3, -16.2, 0, 24, 'parado_celular')]+[vaga(3+a, -19.0+b, 3, -16, 'parado_solto') for a, b in ((-.4, 0), (.3, .1), (1, 0), (-1.1, .2))]+[vaga(-8.6, -17, 0, 24, 'parado_celular'), vaga(10.5, -17.4, 0, 24, 'parado_celular'), vaga(20, -17, 0, 24, 'parado_celular')]
poe('foto-do-museu', 'turistas', 'quem fotografa na beira da pista (vaga 1); a turma posa de costas para a grade', 3, -17.5, v, curva([(9, 11, 2), (11, 18, 5), (18, 20, 3)], [(9, 11, 5), (11, 19, 8), (19, 21, 3)]), .2, troca=[25, 90])
# 8. grade do parque: encostado; portões
for i, x in enumerate((-26, 4.5, 27, 50.5)):
    v = [vaga(x+a, -23.95, x+a, 0, um(['apoiado_parede_lado', 'parado_celular', 'parado_celular', 'parado_peso'])) for a in (0, .75, 2.4)]
    poe(f'grade-parque-{i+1}', 'encostado', 'costas na grade, celular na mão', x, -23.95, v, curva([(7, 10, 1), (10, 12, 1), (12, 14, 3), (14, 17, 1), (17, 20, 2), (20, 23, 1)], [(9, 12, 1), (12, 20, 3), (20, 23, 1)]), .4, troca=[60, 600])
for i, q in enumerate(M['portoes_do_parque']['itens']):
    poe(f'portao-parque-{i+1}', 'roda', 'em pé, esperando alguém ou decidindo', q['x'], -22.6, roda(q['x']+1.6, -22.4, 3)+[vaga(q['x']-2.2, -22.9, q['x'], -15, 'parado_celular')], curva([(6, 9, 1), (9, 12, 3), (12, 14, 4), (14, 18, 3)], [(6, 9, 2), (9, 18, 4)]), .3, troca=[40, 300], nota='parque abre das 6h às 18h')
# 9. base da polícia
poe('base-policia', 'servico', 'em pé, um de cada lado da porta; em serviço, não anda atrás de ninguém', -14.8, -19.2, [vaga(-15.9, -19.2, -15.9, 0, 'parado_neutro'), vaga(-13.6, -19.1, -8, 0, 'parado_olha')], lambda d: [1 if h < 6 else 2 for h in range(24)], 1)
# 10. porta de prédio e de loja
for i, (x, z, n, t) in enumerate([(-74, 22.6, 4, 'util'), (-93, 22.6, 5, 'util'), (66, 22.4, 4, 'util'), (-92, -21.6, 4, 'util'), (-74, -20.6, 3, 'cafe')]):
    c = curva([(9, 10, 2), (10, 12, 3), (12, 14, n), (14, 15, 2), (15, 17, n), (17, 19, 3)], [], []) if t == 'util' else curva([(7, 10, 2), (12, 15, 3), (15, 18, 2)], [(9, 18, 3)])
    poe(f'porta-{i+1}', 'porta_de_escritorio' if t == 'util' else 'porta_de_cafe', 'roda fora da faixa livre, crachá, cigarro ou café na mão', x, z, roda(x, z, n, cl=['parado_solto', 'parado_peso', 'parado_celular', 'bebe_pe']), c, .5, troca=[240, 720])
# 11. entregador esperando chamado
poe('entregadores', 'entregadores', 'sentados na moto ou em pé ao lado, bolsa térmica nas costas', -84.5, -16.6, [vaga(-84.5+i*.95, -16.4-.4*(i % 2), -84.5+i*.95, -20 if i % 2 else 0, um(['parado_celular', 'parado_solto'])) for i in range(5)], curva([(10, 11, 1), (11, 14, 4), (14, 18, 2), (18, 22, 5), (22, 24, 2)], [(11, 15, 5), (15, 18, 2), (18, 23, 5)]), 1, troca=[180, 900])
# 12. artista: roda em meia-lua; domingo na pista, fora do domingo na calçada
for i, q in enumerate(H['artistas']['posicoes']+[H['artistas']['fora_do_domingo']]):
    x, z = q['x'], q['z']; dom = i < 3; s = 1 if z > 0 else -1; N = round(q['plateia']*.4) if dom else 8; v = [vaga(x, z, x, z-s*4, 'parado_solto', livre_de_teste=True)]; k = 0; r = 3.0
    if not dom: r = 2.0
    while k < N and r < 9:
        m = max(3, int(2.5*r/.75))
        for j in sorted(range(m), key=lambda j: abs(j-(m-1)/2)):
            if k >= N: break
            a = -1.25+2.5*(j+.5)/m; X, Z = x+math.sin(a)*r, z-s*math.cos(a)*r
            if abs(X+12.4) < .1: continue
            q2 = vaga(X, Z, x, z, um(['parado_olha', 'parado_celular', 'parado_solto', 'parado_peso'])); k += 1; v.append(q2)
        r += .85
    f = (lambda d, i=i, n=N+1: [n if d == 'domingo' and H['linha'][d][h]['artista'] > i and 9 <= h < 16 else 0 for h in range(24)]) if dom else (lambda d, n=N+1: [n if H['linha'][d][h]['artista'] and not (d == 'domingo' and 9 <= h < 16) else 0 for h in range(24)])
    poe(f'artista-{i+1}', 'artista_de_rua', 'artista (vaga 1) e plateia em meia-lua'+(', na pista fechada' if dom else ', na calçada'), x, z, v, f, 0, forma='plateia', som=q['som'], troca=[90, 600])
# teto: fora do vão, os parados são no máximo metade (dia útil) ou 60% (sábado e domingo) da lotação daquela hora
import re
G = {k: json.loads('['+v+']') for k, v in re.findall(r'(util|sabado|domingo): \[([^\]]+)\]', re.search(r'export const GENTE = (.*)', open('../sistemas/ritmo.js').read()).group(1))}
CHEIO = 450*(M['trecho'][1]-M['trecho'][0])/600; VAO = ('banco-vao', 'borda-', 'roda-vao', 'guarda-corpo', 'fila-museu', 'seguranca')
def zona(p): return 'vao' if p['id'].startswith(VAO) else 'rua'
for p in P: p['zona'] = zona(p)
def lot(d, h): k = d if d in G else 'util'; return round(CHEIO*G[k][h]/3200)
for d in DIAS:
    for h in range(24):
        L = [p for p in P if p['zona'] == 'rua' and p.get('cria', True) and p['por_hora'][d][h]]; teto = max(4, lot(d, h)*(.5 if d in UTIL else .6))
        piso = lambda p: 1 if p['tipo'] in ('camelo', 'servico') else 4 if p['tipo'] == 'artista_de_rua' else 0
        while sum(p['por_hora'][d][h] for p in L) > teto:
            c = [p for p in L if p['por_hora'][d][h] > piso(p)]
            if not c: break
            q = max(c, key=lambda p: (p['por_hora'][d][h]-piso(p))/p['cabe']+p['por_hora'][d][h]*.02+(.0 if p['tipo'] != 'ponto_de_onibus' else -.25)); q['por_hora'][d][h] -= 1
for p in P:
    if p['tipo'] in ('roda', 'porta_de_escritorio', 'porta_de_cafe') and not p['id'].startswith('portao'):   # roda de um só não existe
        for d in DIAS: p['por_hora'][d] = [0 if n == 1 else n for n in p['por_hora'][d]]
# conta por hora do que a parada cria
tot = {d: [sum(p['por_hora'][d][h] for p in P if p.get('cria', True)) for h in range(24)] for d in DIAS}
S = dict(formato='paradas-1', trecho=M['trecho'], eixos=M['eixos'].split(';')[0], dias='0 a 6 = domingo a sabado, igual a rotina.js',
 como_usar='import { paradas } de campo/cidade/paradas.js; paradas(dado, { dia, hora, chuva }) devolve a mesma lista de concentracoes() da rotina.js, mais `gente`. Vaga: [x, z, ux, uz, clipe], ux e uz iguais aos da rotina. Com n pessoas, as n primeiras vagas.',
 cria='cria=false (sinal): a rotina já para a pessoa; use as vagas só para arrumar quem espera. As outras tiram gente da lotação, não somam por cima.',
 clipes='nomes de campo/anima/clipes; sentado* está em loja-*.glb, apoiado_parede_lado em corpo-*.glb',
 escala='números já na conta do Victor (450 no pico em 600 m), que é cerca de metade da contagem real. Fora do vão, os parados nunca passam de metade da lotação da hora em dia útil, 60% no sábado e no domingo. O vão tem conta própria (`zona`).',
 base='POSIÇÃO: mobiliário do cadastro e do mapa aberto, bancos e borda do vão do desenho da Obra. HORA: museu, parque e avenida aberta são oficiais. TAMANHO DO GRUPO: estimativa nossa; o único apoio é a foto de quinta 3/4/2025 (metade parada, grupos de 3 a 6 no sinal).',
 licenca='posições sobre GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0) e © colaboradores do OpenStreetMap (ODbL)', total_por_hora=tot, rua_por_hora={d: [sum(p['por_hora'][d][h] for p in P if p['zona'] == 'rua' and p.get('cria', True)) for h in range(24)] for d in DIAS}, lotacao_do_trecho={d: [lot(d, h) for h in range(24)] for d in DIAS}, paradas=P)
s = json.dumps(S, ensure_ascii=False, separators=(',', ':')).replace('{"id"', '\n{"id"'); open(D+'masp-paradas.json', 'w').write(s)
print(len(P), 'paradas,', sum(p['cabe'] for p in P), 'vagas, sem lugar:', fora, len(s)//1024, 'KB')
for d in ('terca', 'sexta', 'sabado', 'domingo'): print(d, 'rua', S['rua_por_hora'][d], 'lotação', S['lotacao_do_trecho'][d], 'tudo', tot[d])
for p in P:
    for x, z, *_ in p['vagas']:
        if abs(z) < 13.9 and 'artista' not in p['id']: print('NA PISTA', p['id'], x, z)
