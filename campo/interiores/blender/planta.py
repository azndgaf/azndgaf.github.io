# Onde fica cada caixote da loja, para a física e para a montagem. X para a direita, Y para o fundo (rua em -8,70), Z para cima
from base import *
CW, CD, CH = .445, .405, .135
def fila(M0, y, z, a, n, x0=.63, passo=.46): return [M0 @ T(x0 + i * passo, y, z, a, 0, .02 * math.sin(i * 7 + y * 9)) for i in range(n)]
B1 = T(); B2 = T(0, -6.62, 0, 0, 0, PI / 2); IA = T(1.72, -4.05, 0); IB = T(4.04, -4.05, 0, 0, 0, PI); VI = T(-.18, -7.52, 0)
def dois(M0, n): return fila(M0, -.80, .56, .33, n), fila(M0, -.345, .86, .31, n)
b1b, b1a = dois(B1, 3); b2b, b2a = dois(B2, 3); iab, iaa = dois(IA, 4); ibb, iba = dois(IB, 4); vib = fila(VI, -.80, .56, .33, 3)
CX = {}      # zona -> [(tipo, matriz, quantos)]
CX['canto'] = [('laranja', b1b[0], 104), ('limao', b1b[1], 235), ('tomate', b1b[2], 110), ('maca', b1a[0], 94), ('manga', b1a[1], 46), ('goiaba', b1a[2], 112), ('mamao', T(.80, -1.30, .012, 0, 0, .22), 17)]
CX['ilha_frente'] = [('pim_verm', iab[0], 84), ('cenoura', iab[1], 135), ('berinjela', iab[2], 50), ('pim_amar', iab[3], 84), ('mexerica', iaa[0], 120), ('siciliano', iaa[1], 170), ('pera', iaa[2], 90), ('maracuja', iaa[3], 115)]
CX['ilha_fundo'] = [('chuchu', ibb[0], 82), ('beterraba', ibb[1], 84), ('pepino', ibb[2], 115), ('abacate', ibb[3], 68), ('roxa', iba[0], 92), ('pim_verde', iba[1], 60), ('batata', iba[2], 110), ('doce', iba[3], 90)]
CX['esquerda'] = [('repolho', b2b[0], 9), ('alface', b2b[1], 12), ('repolho', b2b[2], 9), ('couve', b2a[0], 20), ('cheiro', b2a[1], 32), ('alface', b2a[2], 12)]
CX['vitrine'] = [('maca', vib[0], 90), ('laranja', vib[1], 98), ('manga', vib[2], 46)]
SAC = {'batata': (.215, -.62, .185, .50, 'batata', 50), 'cebola': (.235, -1.09, .165, .40, 'cebola', 48), 'batata2': (3.45, -2.36, .19, .46, 'batata', 52), 'cebola2': (3.02, -2.30, .17, .40, 'cebola', 48), 'roxa': (.24, -7.12, .175, .42, 'roxa', 46), 'coco': (.235, -4.50, .19, .40, 'coco', 12)}
CX['sacos'] = []; MONTE = (4.72, -7.86, 1.30, .86, .15)      # melancia e abóbora em cima do estrado, na vitrine da direita
CX['monte'] = []
TAM = {'limao': .062, 'manga': .108, 'mamao': .175, 'maca': .082, 'goiaba': .078, 'batata': .098, 'cebola': .088, 'roxa': .088, 'pim_verm': .098, 'pim_amar': .098, 'pim_verde': .098, 'cenoura': .10, 'berinjela': .13, 'mexerica': .076, 'siciliano': .074, 'pera': .098, 'maracuja': .076, 'chuchu': .105, 'beterraba': .088, 'pepino': .125, 'abacate': .108, 'doce': .125, 'repolho': .19, 'alface': .235, 'couve': .215, 'cheiro': .19, 'coco': .19, 'melancia': .31, 'abobora': .29}
VAR = {t: 4 for t in TAM}; VAR.update(repolho=3, alface=3, couve=3, cheiro=3, coco=3, melancia=2, abobora=3, mamao=4)
MASSA = {'laranja': .18, 'limao': .084, 'tomate': .117, 'maca': .127, 'manga': .32, 'goiaba': .13, 'mamao': 1.2, 'pim_verm': .19, 'pim_amar': .19, 'pim_verde': .19, 'cenoura': .11, 'berinjela': .28, 'mexerica': .12, 'siciliano': .10, 'pera': .17, 'maracuja': .11, 'chuchu': .28, 'beterraba': .16, 'pepino': .22, 'abacate': .38, 'roxa': .14, 'batata': .13, 'cebola': .134, 'doce': .30, 'repolho': 1.1, 'alface': .30, 'couve': .35, 'cheiro': .12, 'coco': 1.9, 'melancia': 8.7, 'abobora': 4.5, 'alho': .046, 'abacaxi': 1.07}
