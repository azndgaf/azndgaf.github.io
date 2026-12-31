"""Jab e direto em primeira pessoa. python soco.py [foto] -> ../soco.json e ../fotos/soco.jpg"""
import sys
from comum import *
Q = 1/60; FINO = 1/960
PUNHO = dict(indicador=(82, 102, 48), medio=(85, 104, 52), anelar=(85, 105, 54), minimo=(84, 102, 52))
JUN = {k: dedo(k, *v) for k, v in PUNHO.items()}
_m = lambda k, u: JUN[k][1] + (JUN[k][2] - JUN[k][1])*u
# o polegar atravessa por fora, sobre o indicador e o médio. Nunca dentro do punho nem ao lado
POL = [np.array([46., 38., -30.]), _m('indicador', .75) + np.array([4, 9, -15]), _m('medio', .60) + np.array([2, -1, -17.5])]
CAP = capsulas_mao(PUNHO, POL); FACE = (JUN['indicador'][0][0] + JUN['medio'][0][0])/2 + 12
# a guarda: pé esquerdo na frente, tronco 25 graus para a direita, punhos nos cantos de baixo da tela
EIXO = np.array([-40., 0, -250.]); MEIO = 180.
GUARDA = {1: np.array([262., 112., -182.]), -1: np.array([188., -112., -186.])}; T0 = -25.
def ombro(gira, frente, avanca, alto, lado):
    c, s = np.cos(rad(gira)), np.sin(rad(gira)); y = MEIO*lado; return EIXO + np.stack([frente - s*y + avanca, c*y + 0*frente, 0*frente + alto], -1)
G = dict(
 jab=dict(lado=1, tronco=-50., quadril=(-15, -24), frente=60., avanca=42., alvo=np.array([800., -4., -84.]), kq=(0, .135), kt=(.015, .165), ka=(.045, .180), ke=(.068, .188), dist=725., fora=(14, 48), massa=1.9, volta=.235, aberto=.02, vmiss=.27),
 direto=dict(lado=-1, tronco=44., quadril=(-15, 38), frente=100., avanca=44., alvo=np.array([850., 4., -84.]), kq=(0, .185), kt=(.055, .222), ka=(.120, .240), ke=(.168, .256), dist=762., fora=(12, 50), massa=2.9, volta=.33, aberto=.10, vmiss=.36))
def ida(g, t):
    return dict(quadril=g['quadril'][0] + (g['quadril'][1] - g['quadril'][0])*sobe(t, *g['kq'], 2.2, 2.), tronco=T0 + (g['tronco'] - T0)*sobe(t, *g['kt'], 2.4, 1.9),
                frente=g['frente']*sobe(t, g['kq'][0], g['ke'][1], 2., 1.7), avanca=g['avanca']*sobe(t, *g['ka'], 2.6, 1.7), estica=sobe(t, *g['ke'], 2.6, 1.15))
def pose_ida(g, e):
    L = g['lado']; z = np.array(0.); S = ombro(e['tronco'], e['frente'], e['avanca'], 26*e['avanca']/g['avanca'], L); v0 = GUARDA[L] - ombro(np.array(T0), z, z, z, L); r0 = np.linalg.norm(v0); W = np.zeros_like(S)
    for i, s in enumerate(e['estica']): m = 1 - (1 - s)**2.2; W[i] = S[i] + nor(v0/r0*(1 - m) + nor(g['alvo'] - S[i])*m)*(r0 + (.985*(L1 + L2) - r0)*s)
    return S, W
def bate(g, v0, meff):                    # punho contra cabeça, no eixo do golpe: mola dura com amortecedor
    k, c, m, h = 30000., 34., g['massa'], 1e-5; x = y = vy = 0.; vx = v0; X = []; F = []
    for n in range(int(.06/h)):
        d = x - y; f = max(k*d + c*(vx - vy), 0) if d > 0 else 0.; pux = -min(max(n*h - .006, 0)/.02, 1)*95.*m/2 if vx > -.6 else 0
        vx += (-f + pux)/m*h; vy += f/meff*h; x += vx*h; y += vy*h; X.append(x*1000); F.append(f)
    F = np.array(F); return np.array(X), F, np.where(F > 0)[0].max()*h, F.sum()*h, vy, h
CH = ['quadril', 'tronco', 'frente', 'avanca', 'estica']
def monta(nome):
    g = G[nome]; L = g['lado']; t = np.arange(0, 1.4, FINO); base = dict(quadril=g['quadril'][0], tronco=T0, frente=0., avanca=0., estica=0.); dv = lambda x: np.gradient(x, FINO, axis=0)
    e = ida(g, t); S, W = pose_ida(g, e); face = np.array([W[i, 0] + nor(W[i] - cotovelo(S[i], W[i], 40, L))[0]*FACE for i in range(len(t))])
    v = dv(W); vel = np.linalg.norm(v, axis=1)/1000; ic = np.where(face >= g['dist'])[0][0]; tc = t[ic]
    def volta(e, W, i0, T, atraso, w):    # a mão sai antes, o corpo depois; o cotovelo cai um pouco no caminho
        tt = np.arange(len(t) - i0)*FINO; r = {k: np.r_[e[k][:i0], quintica(e[k][i0], dv(e[k])[i0 - 2], 0., base[k], T*(1.12 if k in CH[:3] else 1.) + atraso, tt)] for k in CH}; r['estica'] = np.clip(r['estica'], 0, 1)
        Tm = T + atraso*.6; X = quintica(W[i0], w, np.zeros(3), GUARDA[L], Tm, tt); u = np.clip(tt/Tm, 0, 1); X[:, 2] -= 90*(u*(1 - u))**1.5*(1.6 if atraso > .05 else 1)
        z = np.clip(tt - Tm*.93, 0, None); X += np.outer(6*np.exp(-z*22)*np.sin(z*30), nor(GUARDA[L] - W[i0])); return r, np.r_[W[:i0], X]
    i1 = int(round(g['ke'][1]/FINO)); eE, WE = volta(e, W, i1, g['vmiss'], g['aberto'], v[i1])
    ax = nor(v[ic]); X, F, dur, J, vq, h = bate(g, vel[ic], 2.9); ns = int(.045/FINO); W2 = W.copy(); W2[ic:ic + ns + 1] = W[ic] + X[(np.arange(ns + 1)*FINO/h).astype(int)][:, None]*ax; w = (W2[ic + ns] - W2[ic + ns - 4])/4/FINO
    ea = {k: np.r_[e[k][:ic], e[k][ic] + dv(e[k])[ic]*.018*(1 - np.exp(-np.arange(len(t) - ic)*FINO/.018))] for k in CH}; eA, WA = volta(ea, W2, ic + ns, g['volta'], 0., w)
    out = dict(tc=tc, ic=ic, i1=i1, J=J, F=F.max(), dur=dur, vq=vq, v=vel[ic], ax=ax, t=t, X=X, h=h, e=e, vel=vel)
    for tipo, e, W in (('errou', eE, WE), ('acertou', eA, WA)):
        dT = e['tronco'] - T0; f = e['estica']; av = e['avanca']/g['avanca']; O = 0*f
        cp = np.stack([.55*e['frente'], .05*dT, -10*f], -1); cg = np.stack([.075*dT, -1.2*f, .022*dT], -1)
        if tipo == 'acertou':             # tranco curto, por mola: 7 Hz, morre em 0,15 s
            bt = np.clip(t - tc, 0, None); z = np.exp(-bt*20)*np.sin(bt*44); a = J/9.; cg += np.stack([-.45*a*L*z, .75*a*z, -.7*a*L*z], -1); cp += np.stack([-3.2*a*z, O, O], -1)
        SB = ombro(e['tronco'], e['frente'], e['avanca'], 26*av, L)
        for i in np.where(np.linalg.norm(W - SB, axis=1) > L1 + L2 - 2)[0]: SB[i] += nor(W[i] - SB[i])*(np.linalg.norm(W[i] - SB[i]) - L1 - L2 + 2)
        CB = np.array([cotovelo(SB[i], W[i], g['fora'][0] + (g['fora'][1] - g['fora'][0])*f[i]**1.5, L) for i in range(len(t))])
        # a outra mão mora no rosto: acompanha a câmera, não o ombro; e sobe um dedo para proteger o queixo
        SO = ombro(e['tronco'], e['frente'], O, 6*f, -L); WO = GUARDA[-L] + cp*.85 + np.stack([-14*f, 8*L*f, 14*f], -1); CO = np.array([cotovelo(SO[i], WO[i], 14, -L) for i in range(len(t))])
        out[tipo] = dict(e=e, S=SB, C=CB, W=W, ro=22 + 62*f**2.2, fold=np.array([flexao(a, b, c) for a, b, c in zip(SB, CB, W)]), SO=SO, CO=CO, WO=WO, cp=cp, cg=cg)
    return out
def corpo_da_cena(s, i, L):
    pr = []
    for S, C, W, ro, l in ((s['S'], s['C'], s['W'], s['ro'][i], L), (s['SO'], s['CO'], s['WO'], 22, -L)): pr += braco(S[i], C[i], W[i]) + [(*c, PELE) for c in poe_mao(CAP, W[i], *eixos(W[i] - C[i], ro, l))]
    return pr
def outro(x, vira=0): c = np.array([x, 0, -20.]); return [(c + [0, 0, 45], c + [0, 0, -5], 82, 78, CINZA), (c + [-22, 0, -30], c + [-46, 0, -72], 52, 26, CINZA), (c + [30, 0, -90], c + [35, 0, -190], 58, 62, CINZA), (c + [40, 190, -260], c + [40, -190, -260], 62, 62, CINZA)]
def eu(cp, frente): return [(np.array([-95., 0, 30]) + cp, np.array([-95., 0, 5]) + cp, 82, 78, CINZA), (np.array([-70., 0, -25]) + cp, np.array([-45., 0, -75]) + cp, 50, 25, CINZA), (EIXO + [frente, 0, -40], np.array([-40., 0, -560]), 120, 120, PANO)]
if __name__ == '__main__':
    M = {n: monta(n) for n in G}
    COL = ['t', 'punho_mm', 'cotovelo_mm', 'ombro_mm', 'dedos', 'dorso', 'antebraco_rola', 'cotovelo_dobra', 'outro_punho_mm', 'outro_cotovelo_mm', 'outro_ombro_mm', 'quadril_graus', 'tronco_graus', 'corpo_frente_mm', 'camera_mm', 'camera_graus']
    J = dict(
      leia="Espaço do OLHO PARADO (antes do soco): mm, x frente, y esquerda, z cima; graus. A câmera anda à parte, em camera_mm e camera_graus (guinada + esquerda, arfagem + cima, rolagem + ombro direito desce). Para ver a mão na tela: gira(camera)^-1 * (ponto - camera_mm). UNREAL: X=x/10, Y=-y/10, Z=z/10, e a guinada troca de sinal. 60 quadros por segundo; entre dois, curva cúbica, nunca reta. dedos e dorso são vetores da mão: com eles não há dúvida de giro. Pulso = junta do punho.",
      base="Destro, pé esquerdo na frente: jab = esquerda, direto = direita. Canhoto: troque o sinal de y, da guinada e da rolagem.",
      ossos_mm=dict(braco=L1, antebraco=L2, pulso_ate_a_frente_dos_nos=round(float(FACE), 1)),
      punho_fechado=dict(angulos_base_meio_ponta=PUNHO, polegar_pontos_mm_dedos_polegar_dorso=[num(p) for p in POL], regra="Dedos fecham com IK até encostar na palma. Polegar por fora, sobre a falange do meio do indicador e do médio, nunca dentro. Pulso reto com o antebraço. Quem encosta são os nós do indicador e do médio.", aperto=[["na guarda", .35], ["sobe em 60 ms até o contato", 1.0], ["80 ms depois", .35]]),
      guarda=dict(punho_esq=num(GUARDA[1]), punho_dir=num(GUARDA[-1]), tronco_graus=T0),
      no_jogo=["Toque sempre `errou`. No instante em que a varredura do punho (esfera de 38 mm nos nós) encosta em alguém, o pulso passa a andar os mm de `depois_do_contato`, no eixo do golpe, a partir de onde estava. Depois volta à guarda em `volta_s`, saindo com a velocidade que tinha. `acertou` é esse exemplo pronto, na `distancia_prova_mm` (do olho à pele do queixo).", "A força sai da velocidade real naquele instante, não da tabela. Abaixo de 60% da velocidade de pico é empurrão, não soco.", "O punho não atravessa: entra no máximo 15 mm.", "Nunca dois iguais. Sorteie uma vez por golpe: tempo x 0,96 a 1,05; mira do punho 12 mm; giro do tronco 2 graus."],
      colunas=COL, golpes={})
    for n, m in M.items():
        g = G[n]; L = g['lado']; pc = lambda x: round(float(np.argmax(np.abs(np.gradient(x[:m['i1']], FINO)))*FINO), 3)
        ii = (np.arange(10)*.005/m['h']).astype(int)
        o = dict(mao='esquerda' if L > 0 else 'direita', contato_s=round(float(m['tc']), 4), distancia_prova_mm=g['dist'], velocidade_no_contato_m_s=round(float(m['v']), 2), eixo_do_golpe=num(m['ax'], 3), impulso_N_s=round(float(m['J']), 1), forca_maior_N=int(round(m['F'], -1)), encostado_ms=round(float(m['dur'])*1000, 1), massa_atras_kg=g['massa'],
                 pico_de_velocidade_s=dict(quadril=pc(m['e']['quadril']), tronco=pc(m['e']['tronco']), ombro=pc(m['e']['avanca']), mao=round(float(m['vel'][:m['i1']].argmax()*FINO), 3)), volta_s=g['volta'], depois_do_contato=dict(ms=(np.arange(10)*5).tolist(), anda_mm=num(m['X'][ii])))
        print(n, o)
        for tipo in ('acertou', 'errou'):
            s = m[tipo]; fora = (np.linalg.norm(s['W'] - GUARDA[L], axis=1) > 1.5) | (np.abs(s['e']['tronco'] - T0) > .3); q = int(np.ceil(m['t'][np.where(fora)[0].max()]/Q)) + 1; lin = []
            for k in range(q + 1):
                i = int(round(k*Q/FINO)); f, r, dd = eixos(s['W'][i] - s['C'][i], s['ro'][i], L); a = lambda x, c=1: num(x[i], c)
                lin.append([round(k*Q, 4), a(s['W']), a(s['C']), a(s['S']), num(f, 3), num(dd, 3), a(s['ro']), a(s['fold']), a(s['WO']), a(s['CO']), a(s['SO']), a(s['e']['quadril']), a(s['e']['tronco']), a(s['e']['frente']), a(s['cp']), a(s['cg'], 2)])
            o[tipo] = dict(dura_s=round(q*Q, 3), quadros=lin)
            if tipo == 'errou': o[tipo]['aberto_s'] = [round(float(m['tc']) + .03, 3), round(g['ke'][1] + g['aberto'] + g['vmiss']*.7, 3)]
            vw = np.linalg.norm(np.gradient(s['W'], FINO, axis=0), axis=1)/1000; cv = np.linalg.norm(np.gradient(s['C'], FINO, axis=0), axis=1)/1000
            print('  ', tipo, 'dura', round(q*Q, 3), '| cotovelo', s['fold'].min().round(1), s['fold'].max().round(1), '| osso varia', np.ptp(np.linalg.norm(s['C'] - s['S'], axis=1)).round(3), np.ptp(np.linalg.norm(s['W'] - s['C'], axis=1)).round(3), '| câmera', np.abs(s['cg']).max(0).round(1), '| m/s ida', vw[:m['i1']].max().round(1), 'volta', vw[m['i1'] + 45:].max().round(1), 'cotovelo', cv.max().round(1), '| tranco fora do contato', np.abs(np.diff(vw[m['i1'] + 45:])).max().round(3))
        J['golpes'][n] = o
    json.dump(J, open(os.path.join(SAI, 'soco.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    if 'foto' in sys.argv:
        tar, nomes = [], []
        for n, tipo, ts in (('jab', 'acertou', [0, .11, .14, 'c', .24, .33]), ('jab', 'errou', [.13, .16, .19, .27, .36, .44]), ('direto', 'acertou', [0, .15, .21, 'c', .36, .47]), ('direto', 'errou', [.2, .235, .268, .38, .5, .65])):
            for vista in ('olho', 'lado'):
                for x in ts:
                    m = M[n]; x = m['tc'] + .012 if x == 'c' else x; i = int(x/FINO); s = m[tipo]; L = G[n]['lado']; pr = corpo_da_cena(s, i, L)
                    if tipo == 'acertou': pr += outro(G[n]['dist'] + 95 + (0 if x < m['tc'] else 60*(1 - np.exp(-(x - m['tc'])*30))))
                    if vista == 'lado': pr += eu(s['cp'][i], s['e']['frente'][i])
                    tar.append((pr, s['cp'][i], s['cg'][i], 336, 189, 58.) if vista == 'olho' else (pr, (380, 1900*L, -150), (-90*L, 0, 0), 336, 189, 27.)); nomes.append(f"{n} {tipo} {x*1000:.0f} ms" if vista == 'olho' else '')
        folha(tar, nomes, 6, 'soco.jpg')
