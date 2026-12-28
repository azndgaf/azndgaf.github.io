#!/usr/bin/env python3
"""Árvores do trecho-vitrine. Escreve ../dados/masp-arvores.json. Uso: python3 masp_arvores.py (depois do masp_mobiliario.py)
Posição de calçada: cadastro de árvore viária do GeoSampa (CC BY-SA 4.0). Espécies: Prefeitura de São Paulo. Mata: distribuição nossa, com semente fixa."""
import json, math, random
R = random.Random(1892); M = json.load(open('../dados/masp-mobiliario.json')); T = []
u = lambda a, b: R.uniform(a, b)
# altura, copa (diâmetro), começo da copa e tronco, em metros, para a árvore como ela está ali
E = {
 'pau-ferro': dict(cient='Libidibia ferrea var. leiostachya', alt=(8.5, 12), copa=(6, 8.5), base=(2.8, 3.6), tronco=(.20, .32), forma='tronco liso que racha em 3 ou 4 galhos a uns 3 m, copa arredondada, aberta, vê-se o céu por dentro', casca='creme e cinza-esverdeado em manchas, lisa, como mármore', folha=dict(tipo='miúda, folíolo de 1 a 2,5 cm em pena dupla', cor='sol', nova='#7d5a48'), queda='perde pouco no inverno', flor='amarela miúda, primavera e verão'),
 'tipuana': dict(cient='Tipuana tipu', alt=(10, 12), copa=(10, 13), base=(3.2, 4), tronco=(.5, .75), forma='copa larga e baixa, mais larga que alta, galho torto', casca='cinza-escura, rachada, com samambaia e bromélia em cima', folha=dict(tipo='folíolo de 4 cm, em pena', cor='sol'), queda='perde no fim do inverno, volta em outubro', flor='amarelo-ouro, outubro e novembro; forra a calçada'),
 'jeriva': dict(cient='Syagrus romanzoffiana', alt=(7, 12), copa=(4.5, 6), base=(5, 9), tronco=(.25, .35), forma='palmeira de tronco único, cinza com anéis; folha em pena desarrumada, pontas caídas, folha seca pendurada', casca='cinza-clara, anéis', folha=dict(tipo='palma de 3 a 4 m', cor='palmeira', seca='#8a7550'), queda='sempre verde', flor='cacho creme; coquinho laranja no chão'),
 'jequitiba': dict(cient='Cariniana estrellensis', alt=(24, 29), copa=(12, 16), base=(13, 17), tronco=(.9, 1.25), forma='emergente: tronco reto e limpo até acima das outras, copa redonda em poucas massas', casca='marrom-acinzentada, rachas compridas', folha=dict(tipo='5 a 9 cm, borda serrilhada', cor='mata'), queda='troca em agosto e setembro', flor='miúda'),
 'sapopemba': dict(cient='Sloanea hirsuta', alt=(18, 24), copa=(10, 14), base=(9, 12), tronco=(.8, 1.2), forma='pé em tábuas (raiz tabular) de até 1,5 m, tronco com caneluras', casca='marrom, lisa', folha=dict(tipo='10 a 18 cm', cor='mata'), queda='sempre verde', flor='miúda'),
 'jatoba': dict(cient='Hymenaea courbaril', alt=(17, 22), copa=(10, 14), base=(8, 11), tronco=(.7, 1.05), forma='copa redonda e fechada', casca='cinza-clara, lisa', folha=dict(tipo='par de folhas de 6 a 9 cm, brilhante', cor='mata'), queda='troca no inverno', flor='branca'),
 'canela': dict(cient='Ocotea teleiandra e Nectandra megapotamica', alt=(11, 16), copa=(6, 9), base=(5, 8), tronco=(.22, .4), forma='tronco fino, às vezes inclinado para a luz da avenida, copa alta e estreita', casca='cinza com mancha de líquen', folha=dict(tipo='comprida, 8 a 12 cm, brilho de cera', cor='mata'), queda='sempre verde', flor='branca miúda'),
 'cedro': dict(cient='Cedrela fissilis', alt=(18, 23), copa=(9, 12), base=(9, 12), tronco=(.5, .8), forma='galhos em taça, folha juntada na ponta', casca='marrom, rachas fundas', folha=dict(tipo='pena de até 60 cm', cor='mata'), queda='fica pelado de junho a agosto', flor='creme'),
 'seafortia': dict(cient='Archontophoenix cunninghamiana', alt=(6, 12), copa=(3.5, 4.5), base=(4.5, 9.5), tronco=(.13, .2), forma='palmeira fina e reta, bainha verde-clara lisa no alto do tronco', casca='cinza-clara, anéis', folha=dict(tipo='palma de 2 a 2,5 m', cor='palmeira'), queda='sempre verde', flor='cacho roxo, fruto vermelho'),
 'jussara': dict(cient='Euterpe edulis', alt=(6, 11), copa=(3, 4), base=(4.5, 9), tronco=(.09, .14), forma='palmeira muito fina, bainha verde-escura', casca='cinza com líquen', folha=dict(tipo='palma de 1,5 a 2 m, franja que pende', cor='palmeira'), queda='sempre verde', flor='cacho claro, fruto preto'),
 'arbusto': dict(cient='mistura do sub-bosque: Philodendron, Dracaena, cafeeiro, muda de canela, palmeira-de-leque-da-china nova', alt=(.8, 2.6), copa=(1.2, 2.8), base=(0, .2), tronco=(.02, .05), forma='massa baixa e escura; na borda, folha larga e brilhante', casca='', folha=dict(tipo='de 5 a 60 cm', cor='sombra'), queda='sempre verde', flor='')}
def por(e, x, z, onde, base, k=1, **q):
    f = E[e]; t = R.random(); v = lambda n: round((f[n][0]+(f[n][1]-f[n][0])*min(1, max(0, t+u(-.12, .12))))*k, 2)
    T.append(dict(tipo='arvore', especie=e, x=round(x, 2), z=round(z, 2), giro=round(u(0, 360)), altura_m=v('alt'), copa_m=v('copa'), copa_base_m=v('base'), tronco_m=v('tronco'), inclina=q.pop('inclina', round(u(0, 3), 1)), onde=onde, base=base, **q))
def folga(x, z, r=2.6): return all(math.hypot(q['x']-x, q['z']-z) > (4.6 if q['tipo'] == 'banca' else 3.4 if q['tipo'] in ('ponto', 'poste') else r if q['tipo'] in ('totem_semaforo', 'totem_rua', 'placa', 'base_policia', 'estatua') else 1.3) for q in M['pecas'] if q['tipo'] != 'camera')
# calçada
for x, z, e, b in ((-69.0, -15.6, 'pau-ferro', ''), (-67.6, -20.6, 'jeriva', ''), (-28.6, -18.4, 'jeriva', ''), (54.9, 15.6, 'pau-ferro', ''), (86.8, -16.2, 'pau-ferro', ''), (92.6, -16.2, 'jeriva', ''), (102.4, 15.8, 'pau-ferro', ''), (113.9, 15.8, 'pau-ferro', ''), (-71.5, 15.6, 'tipuana', 'foto')): por(e, x, z, 'calcada', b or 'cadastro (posição); espécie nossa')
for s in (1, -1):
    x = -108.
    while x < 118:
        z = 15.6*s; vao = s > 0 and -45 < x < 52; ru = -68 < x < -40 or x > 113 or (s > 0 and 34 < x < 56)
        if vao or ru or any(math.hypot(t['x']-x, t['z']-z) < 13 for t in T) or not folga(x, z) or any(abs(x-f['x']) < 5 for f in M['faixas']) or (s < 0 and 30 < x < 47): x += .8; continue
        por('pau-ferro', x, z, 'calcada', 'regra: 230 pau-ferro na avenida desde 2008, um a cada 24 m por lado'); x += 24
# mata do Trianon
PO = [p['x'] for p in M['portoes_do_parque']['itens']]; dentro = lambda x, z: -43.5 < x < 117 and -61 < z < -26.2 and all(abs(x-p) > 3.6 for p in PO)
def planta(e, n, d, z0, z1, k=1, inc=None):
    c = t = 0
    while c < n and t < 9000:
        t += 1; x, z = u(-43, 116.5), u(z1, z0)
        if not dentro(x, z) or any(math.hypot(q['x']-x, q['z']-z) < (d if (q['especie'] in GR) == (e in GR) else 1.6) for q in T): continue
        por(e, x, z, 'mata', 'distribuição nossa', k, **({'inclina': round(u(*inc), 1)} if inc else {})); c += 1
GR = {'jequitiba', 'sapopemba', 'jatoba', 'cedro', 'canela'}
planta('jequitiba', 6, 9, -31, -60); planta('sapopemba', 6, 7.5, -29, -60); planta('jatoba', 5, 7.5, -29, -60); planta('cedro', 4, 7.5, -29, -60)
planta('canela', 9, 4.6, -26.8, -30, inc=(5, 14)); planta('canela', 14, 4.8, -31, -60)
planta('seafortia', 26, 1.9, -27, -60); planta('jussara', 9, 1.9, -30, -60); planta('jeriva', 3, 3, -27, -40, 1.25)
for _ in range(110):
    for _ in range(60):
        x, z = u(-43, 116.5), (u(-29.5, -26.4) if R.random() < .55 else u(-50, -29.5))
        if dentro(x, z) and all(math.hypot(q['x']-x, q['z']-z) > 1.15 for q in T): por('arbusto', x, z, 'mata', 'distribuição nossa'); break
from collections import Counter
D = dict(formato='arvore-1', eixos='os do masp.json', licenca='Posição de calçada: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0. Lista de espécies: Prefeitura de São Paulo. Mata: criação nossa.',
 como_usar='tire do masp.json toda árvore com x entre -112 e 118 e ponha `arvores`. Se a peça ainda não aceita altura e copa: porte = (altura_m - 4,2) / 5,5, só para a calçada; na mata a copa começa alta e o porte sozinho não serve.',
 especies=E, contagem=dict(Counter(f"{t['onde']}: {t['especie']}" for t in T)),
 mata=dict(teto=30, nota='o Plano Diretor do parque diz que as árvores não passam de 30 m. Quatro andares: emergente 24 a 29 m; copa fechada 11 a 23 m; palmeira 6 a 12 m; sub-bosque até 2,6 m. A borda inclina 5 a 14 graus para a avenida e a copa passa 3 a 5 m por cima da grade e da calçada',
   de_fora='da calçada não se vê o céu por baixo da copa: a mata é parede escura, com poucos furos de luz. Os troncos aparecem só nos primeiros 6 m',
   seafortia='palmeira invasora: o plano do parque mandava tirar cerca de 750. Por isso são tantas aqui',
   barato='tronco e folha de verdade nos primeiros 8 m a partir da grade; dali para trás, cartão em camadas e um plano escuro no fundo'),
 cor=dict(metodo='mediana da folha em luz linear dividida pelo branco ao sol da mesma foto (tinta de faixa 0,55; pedra branca 0,50). Quatro fotos livres de 2010 a 2025. A curva da câmera entra na conta: use como razão, não como albedo absoluto',
   paleta=dict(sol=dict(ao_sol='#6b764e', meia_luz='#2a3420', sombra='#0b120a'), mata=dict(ao_sol='#5d6c45', meia_luz='#263023', sombra='#07110b'), palmeira=dict(ao_sol='#748060', meia_luz='#333922', sombra='#0c110c'), sombra=dict(ao_sol='#313e34', meia_luz='#151c15', sombra='#0c110c'), brilho_no_topo='#919f53'),
   medido={'mata fev 2010': [[.109, .151, .060], [.017, .029, .009]], 'mata nov 2016': [[.174, .217, .117], [.020, .029, .017]], 'mata jul 2025': [[.147, .176, .075], [.033, .041, .016]], 'árvore de calçada nov 2016': [[.079, .096, .072], [.006, .009, .006]], 'de cima nov 2025': [[.281, .345, .086], [.091, .131, .027]]},
   na_obra_hoje={'mata': [[.058, .085, .030], [.009, .015, .005]], 'calcada': [[.035, .057, .020], [.005, .009, .003]]},
   recado='a folha da Obra tem metade da claridade da foto, ao sol e à meia-luz. Suba 1,8 vez. O verde está saturado demais: vermelho dividido por verde é 0,68 na Obra e 0,72 a 0,84 na foto',
   estacao=dict(verao='topo mais amarelo e claro, broto', inverno='mata mais seca, 10 a 15% das copas ralas, folha marrom no chão', chuva='escurece a folha uns 20% e ganha reflexo do céu na face de cima')), arvores=T)
json.dump(D, open('../dados/masp-arvores.json', 'w'), ensure_ascii=False, indent=1); print(D['contagem'], len(T))
print([(t['especie'], t['x'], t['z'], t['altura_m']) for t in T if t['onde'] == 'calcada'])

for i, a in enumerate(T):                    # confere: tronco longe de peça, de faixa, de portão e de outro tronco
    for b in M['pecas']:
        if b['tipo'] not in ('camera', 'bicicleta', 'camelo') and math.hypot(a['x']-b['x'], a['z']-b['z']) < (2.8 if b['tipo'] == 'banca' else .75) and a['especie'] != 'arbusto': print('PERTO', a['especie'], b['tipo'], a['x'], a['z'])
    if a['onde'] == 'calcada' and any(abs(a['x']-f['x']) < 2.6 for f in M['faixas']): print('FAIXA', a)
