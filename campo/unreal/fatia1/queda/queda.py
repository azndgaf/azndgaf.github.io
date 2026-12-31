# Junta o que roupa_dele.junta guardou (SAIDA) com os ossos na pose parada, tirados do jogo, e escreve o .bin de queda.cs. Uso: queda.py peca.json ossos.json PESSOA saida.bin [instante]
import json, struct, sys
d = json.load(open(sys.argv[1])); v = json.load(open(sys.argv[2]))[sys.argv[3]]; k = int(sys.argv[5]) if len(sys.argv) > 5 else 2; ix = {}; O = []
for pre, ini, viv in (('', d['ossos'], v['corpo'][k]), ('f:', d['ossos_rosto'], v['rosto'][k])):
    for n, (p, q) in ini.items(): ix[pre+n] = len(O); O.append((p, q, viv[n][0], viv[n][1]))
o = open(sys.argv[4], 'wb'); f = lambda *x: o.write(struct.pack('<%df' % len(x), *x)); i = lambda *x: o.write(struct.pack('<%di' % len(x), *x)); i(len(O), ix['upperarm_l'])
for a in O: [f(*b) for b in a]
def peca(Rs, W, T, pre=''):
    i(len(Rs[0])); [f(*p) for R in Rs for p in R]
    for w in W: z = sorted(w.items(), key=lambda a: -a[1])[:8]; t = sum(b for _, b in z); i(len(z)); [o.write(struct.pack('<if', ix[pre+n], b/t)) for n, b in z]
    i(len(T)); [i(*t) for t in T]
P, W, T = [], [], []                                     # corpo, pescoço e calça numa malha só
for b in d['batem']:
    n = len(P); ini = n; pre = 'f:' if b['nome'] == 'rosto' else ''; P += b['P']; W += [{pre+a: x for a, x in w.items()} for w in b['W']]; T += [[a+n for a in t] for t in b['T']]
peca([P], W, T); i(ini); o.write(bytes(max(w, key=w.get).split(':')[-1].startswith(('lowerarm', 'hand', 'index_', 'middle_', 'ring_', 'pinky_', 'thumb_')) if w else 0 for w in W)); m = d['molde']; peca([m['R'], m['P']], m['W'], m['T']); f(*m['braco']); m = d['fina']; peca([m['R'], m['P']], m['W'], m['T']); o.close()
