#!/usr/bin/env python3
"""Fila 11: as 8 falas que o Victor reprovou na fila 10 (29/12, 1h52), tres versoes de cada. A escolhida vira o arquivo sem letra; as outras saem."""
import json, os
AQUI = os.path.dirname(os.path.abspath(__file__)); VOZ = {'ele': 'EeTjZnu1OfgjhGKT6ywY', 'ela': 'Elem61ktaoH7KEkgpgSF'}
T = '''
ela|carro_toma_2|low, steady, menacing|Desce devagar. Isso. Agora anda.||.3
ela|carro_toma_2|tense, trying to sound in control|Desce. Devagar... isso. Agora vai andando.||.25
ela|carro_toma_2|firm, impatient|Vai, desce. Sem gracinha. Anda.||.25
ele|carro_abre_1|muttering under his breath, concentrated|Vamo... vamo... abre, vai.|p|.35
ele|carro_abre_1|low voice, impatient, struggling with something|Qual é, colabora. Abre logo.|p|.3
ele|carro_abre_1|quiet, then satisfied|Quase... quase... aí. Abriu.|p|.3
ela|carro_bate_1|groaning, dazed, slow|Ai... minha cabeça. Que que foi isso?||.25
ela|carro_bate_1|short scream, then breathing hard|Aah! ...Tá. Tá, eu tô viva.||.25
ela|carro_bate_1|shaken, voice trembling|Nossa... nossa senhora. Tá todo mundo bem?||.3
ele|insulta_1|annoyed, dismissive|Ah, vai se catar, vai.||.3
ele|insulta_1|irritated, raising his voice|Vai encher outro, mano! Me deixa!||.25
ele|insulta_1|sarcastic, tired|Cê é chato assim sempre ou hoje caprichou?||.3
ele|insulta_2|angry, loud|Qual é o teu problema, caralho?!||.25
ele|insulta_2|exploding with anger|Vai tomar no cu, porra! Sai da minha frente!||.25
ele|insulta_2|cold, contemptuous|Olha o tamanho do palhaço que me aparece.||.3
ele|policia_escapa_1|panting, relieved|Caralho... despistei.|p|.25
ele|policia_escapa_1|out of breath, quiet laugh|Foi por pouco. Foi por muito pouco.|p|.3
ele|policia_escapa_1|exhaling, exhausted|Acho que perderam. Respira... respira.|p|.3
ela|levanta_1|in pain, determined|Levanta. Vai, levanta.|p|.25
ela|levanta_1|gritted teeth, pushing herself up|Não vai ser hoje. Não vai ser aqui.|p|.25
ela|levanta_1|breathing hard, stubborn|Já caí pior. Bora. De pé.|p|.3
ele|medo_1|low, tense, slow|Tem alguém aqui.|p|.35
ele|medo_1|nervous, hushed, but voiced|Ouvi alguma coisa. Quieto... quieto.|p|.3
ele|medo_1|scared, swallowing hard|Não tô sozinho aqui dentro, não.|p|.3
'''
c = {}; fila = []
for l in T.strip().splitlines():
    q, k, tom, tx, p, e = l.split('|'); i = c[q, k] = c.get((q, k), 0) + 1; sit, n = k.rsplit('_', 1)
    fila.append({'arq': f"protagonista/{q}/{k}_{'abc'[i - 1]}.opus", 'vozes': [VOZ[q]], 'linhas': [[0, f'[{tom}] {tx}']], 'ev': 'protagonista', 'sit': sit, 'n': int(n), 'versao': 'abc'[i - 1], 'quem': q, 'texto': tx, 'tom': tom, 'pensa': p == 'p', 'ajuste': {'stability': float(e), 'similarity_boost': .75}})
assert len(c) == 8 and len(fila) == 24
L = sum(len(t['linhas'][0][1]) for t in fila); teto = int(L * .5) + 120
json.dump(fila, open(os.path.join(AQUI, 'filas/11-refaz.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'rodada': 21, 'modo': 'grava', 'fila': 'filas/11-refaz.json', 'confirmar': 'sim', 'teto': teto, 'reserva': 5500, 'juntos': 3, 'liberadas': list(VOZ.values()), 'autorizado': 'Victor, 29/12/2026 1h52, pediu para refazer 8 falas dos protagonistas'}, open(os.path.join(AQUI, 'filas/PEDIDO-11.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(fila), L, 'letras, teto', teto)
