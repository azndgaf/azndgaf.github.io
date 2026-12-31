"""Sacar e guardar a V9, da cintura até a mira. python sacar.py [foto] -> ../sacar.json e ../fotos/sacar.jpg
A arma manda; as mãos vão nas poses do poses.json; o cotovelo se acha pela regra do LEIA (não torce, não quebra o punho)."""
import sys
from comum import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.spatial.transform import Rotation as Ro, Slerp
Q = 1/60; FINO = 1/480
VIRA = np.array([[1.], [-1.], [1.]])      # a esquerda é o espelho da direita: vira um eixo para poder misturar giros
JD, WD, FD = mao_da_pose('direita_fora'); JE, WE, FE = mao_da_pose('esquerda_apoio'); JS, _, _ = mao_da_pose('esquerda_solta'); WD = WD*[1, -1, 1]; FD = FD*[1, -1, 1]      # a direita do poses.json foi resolvida no espelho
MIRA = np.array([625., 0, -17.6])        # origem da arma no espaço do olho, mirando (55 cm do olho ao meio da alça)
OMB = {-1: np.array([-40., -180., -250.]), 1: np.array([-40., 180., -250.])}
RA = lambda y, p, r: Ro.from_euler('ZYX', [y, -p, r], degrees=True)      # guinada + esquerda, arfagem + cano sobe, rolagem + deita para a direita
# cintura do lado direito, na frente do osso do quadril: cano para baixo, cabo para trás
CINT = np.array([40., -165., -680.])
#        t     x     y     z    guin  arf  rol
SACA = [(0.00, *CINT, 4, -84, 0), (.36, *CINT, 4, -84, 0), (.44, 41, -166, -652, 4, -84, 0), (.56, 62, -166, -560, 4, -66, 3), (.66, 118, -152, -462, 6, -22, 6), (.76, 225, -104, -318, 6, 2, 6), (.88, 385, -54, -165, 3, 3, 3), (1.00, 530, -16, -66, 1, 2, 1), (1.12, 616, -2, -25, .2, .8, 0), (1.24, *MIRA, 0, 0, 0)]
GUARDA_ = [(0.00, *MIRA, 0, 0, 0), (.10, *MIRA, 0, 0, 0), (.32, 505, -24, -110, 1, -1, 1), (.55, 270, -92, -300, 5, -8, 6), (.78, 118, -150, -455, 6, -30, 5), (.98, 62, -167, -560, 4, -68, 2), (1.12, 48, -166, -590, 4, -78, 0), (1.40, 41, -166, -662, 4, -84, 0), (1.52, *CINT, 4, -84, 0), (1.95, *CINT, 4, -84, 0)]
# o tempo foi apertado no começo: até a arma aparecer na tela o jogador não vê nada
RITMO = lambda x: round(float(np.interp(x, [0, .36, .60, .77, .97, 1.24, 3], [0, .27, .43, .55, .73, 1.02, 2.78])), 3)
SACA = [(RITMO(a[0]), *a[1:]) for a in SACA]
def trilho(P_, t, s=.022):
    a = np.array(P_); T = np.r_[t, t[-1] + FINO*np.arange(1, 60)]; p = PchipInterpolator(a[:, 0], a[:, 1:4])(np.clip(T, a[0, 0], a[-1, 0])); e = PchipInterpolator(a[:, 0], a[:, 4:])(np.clip(T, a[0, 0], a[-1, 0]))
    f = lambda x: gaussian_filter1d(x, s/FINO, axis=0, mode='nearest')[:len(t)]; return f(p), f(e)
POLO = (-.75, 0, -.66)                  # com o braço caído, o cotovelo é para trás; esticado à frente, para baixo
FORAS = np.arange(-20., 131, 5)
def ikbom(S, W, F, lado):                # caminho do cotovelo no tempo todo: punho dobra pouco, fica fora da costela, e não pula
    n = len(W); cus = np.zeros((n, len(FORAS)))
    for i in range(n):
        for k, fo in enumerate(FORAS):
            C = cotovelo(S[i], W[i], fo, lado, POLO); dob = gr(np.arccos(np.clip(nor(W[i] - C)@F[i, 0], -1, 1)))
            cus[i, k] = (dob/30)**2 + 2.5*(max(dob - 38, 0)/8)**2 + ((fo - 48)/42)**2 + (max(165 - C[1]*lado, 0)/45)**2*(C[0] < 130)
    sal = ((FORAS[:, None] - FORAS[None])/9.)**2; ac = cus[0]; tr = []
    for i in range(1, n): m = ac[None] + sal; tr.append(m.argmin(1)); ac = m.min(1) + cus[i]
    k = ac.argmin(); cam = [k]
    for v in tr[::-1]: k = v[k]; cam.append(k)
    return FORAS[cam[::-1]]
def monta(tipo):
    P_ = SACA if tipo == 'sacar' else GUARDA_; fim = P_[-1][0] + (.12 if tipo == 'sacar' else .25); t = np.arange(0, fim, FINO); p, e = trilho(P_, t); R = RA(*e[0]) if 0 else Ro.from_euler('ZYX', np.stack([e[:, 0], -e[:, 1], e[:, 2]], 1), degrees=True); M_ = R.as_matrix()
    sacando = tipo == 'sacar'; presa = lambda W, F: (p + np.einsum('nij,j->ni', M_, W), np.einsum('nij,kj->nki', M_, F))
    Wd, Fd = presa(WD, FD); We, Fe = presa(WE, FE)
    # mão direita: solta ao lado -> cabo. Desce por trás do cabo, encaixa a teia no alto e só então fecha
    sol = {-1: (np.array([60., -245., -735.]), np.array(eixos([.35, .10, -1.], 8, -1))), 1: (np.array([95., 238., -715.]), np.array(eixos([.42, -.12, -1.], 8, 1)))}
    def mistura(u, W0, F0, W1, F1, arco, k=1.): # do solto (u=0) ao preso (u=1), por um arco
        W = W0*(1 - u[:, None]) + W1*u[:, None] + np.outer(np.sin(np.pi*u), arco); F0 = np.broadcast_to(F0, F1.shape)*k; a = Ro.from_matrix(np.swapaxes(F0, 1, 2)); b = Ro.from_matrix(np.swapaxes(F1*k, 1, 2)); d = (a.inv()*b).as_rotvec()
        return W, np.swapaxes((a*Ro.from_rotvec(d*u[:, None])).as_matrix(), 1, 2)*k
    if sacando: m = lambda a, b: macio(t, RITMO(a), RITMO(b)); ud = m(.0, .29); fe_d = m(.235, .355); ue = m(.60, .97); fe_e = m(.84, 1.02); up = m(.04, .42)
    else: ud = 1 - macio(t, 1.60, 2.05); fe_d = 1 - macio(t, 1.55, 1.68); ue = 1 - macio(t, .20, .60); fe_e = 1 - macio(t, .16, .30); up = 1 - macio(t, 1.5, 2.0)
    Wd, Fd = mistura(ud, *sol[-1], Wd, Fd, np.array([-55., -22., 30.]))
    # esquerda sobe para o peito, espera com a palma para dentro, e entra pelo lado, sempre atrás da boca do cano
    PE = (np.array([150., 92., -345.]), np.array(eixos([.75, -.62, .05], 25, 1))); W0, F0 = mistura(up, sol[1][0], sol[1][1], np.broadcast_to(PE[0], (len(t), 3)), np.broadcast_to(PE[1], (len(t), 3, 3)), np.array([20., 25., 0]), VIRA)
    We2, Fe2 = mistura(ue, W0, F0, We, Fe, np.array([-18., 34., -26.]), VIRA)
    est = np.clip((p[:, 0] - 150)/475, 0, 1)*(e[:, 1] > -40); est = gaussian_filter1d(est, 10); alto = np.clip(np.exp(-((p[:, 2] + 540)/80)**2)*(np.abs(p[:, 0]) < 150), 0, 1); alto = gaussian_filter1d(alto, 16)
    out = dict(t=t, p=p, e=e, R=M_, ud=ud, ue=ue, fd=fe_d, fe=fe_e)
    for l, W, F, u in ((-1, Wd, Fd, ud), (1, We2, Fe2, ue)):
        S = OMB[l] + np.stack([58*est*(1 if l < 0 else 1.05), -l*12*est, 10*est + (24*alto if l < 0 else 0*alto)], 1) + (np.stack([-26*alto, 0*alto, 0*alto], 1) if l < 0 else 0)
        for i in range(len(t)):
            D = np.linalg.norm(W[i] - S[i])
            if D > L1 + L2 - 4: S[i] += nor(W[i] - S[i])*(D - L1 - L2 + 4)
        fo = ikbom(S[::8], W[::8], F[::8], l); fo = gaussian_filter1d(np.interp(t, t[::8], fo), .03/FINO, mode='nearest'); C = np.array([cotovelo(a, b, c, l, POLO) for a, b, c in zip(S, W, fo)]); f3 = np.einsum('ni,ni->n', (W - C)/np.linalg.norm(W - C, axis=1)[:, None], F[:, 0])
        out['d' if l < 0 else 'e_'] = dict(W=W, F=F, S=S, C=C, fora=fo, dobra=gr(np.arccos(np.clip(f3, -1, 1))), cot=np.array([flexao(a, b, c) for a, b, c in zip(S, C, W)]), preso=u)
    # segurança: a boca do cano nunca aponta para a mão esquerda
    boca = p + M_@np.array([98., 0, 3.4]); fre = M_[:, :, 0]; pts = [We2 + np.einsum('nki,k->ni', Fe2, np.array(q)) for q in ((0, 0, 0), (85, 0, 0), (160, 0, 0))]; s = 1e9
    for X in pts: v = X - boca; ad = np.einsum('ni,ni->n', v, fre); per = np.linalg.norm(v - ad[:, None]*fre, axis=1); s = min(s, per[ad > 0].min() if (ad > 0).any() else 1e9)
    out['seguro'] = s
    # olho: ao sacar não olha para a mão; ao guardar dá uma olhada curta para baixo
    b = np.zeros_like(t); arf = -5*(macio(t, .04, .24) - macio(t, .34, .66)) if sacando else -11*(macio(t, .75, 1.02) - macio(t, 1.42, 1.72)); out['cam'] = np.stack([-.6*alto, arf, -.9*alto], 1); return out
def dedos(fecha, J, F): a = {k: JS[k]*(1 - fecha) + J[k]*fecha for k in JS}; return capsulas_juntas(a)
ARMA = [((-95, 0, 2), (92, 0, 2), 15.5, 15.5), ((-95, 0, 13), (92, 0, 13), 9, 9), ((-30, 0, -20), (80, 0, -17), 12, 11), ((-72, 0, -22), (-88, 0, -104), 16.5, 17), ((-60, 0, -24), (-73, 0, -104), 14, 15), ((-8, 0, -22), (-12, 0, -46), 4, 4), ((-12, 0, -46), (-48, 0, -48), 4, 4), ((84, 0, 21), (86, 0, 24), 2.5, 2.5), ((-88, -6, 21), (-88, 6, 21), 3, 3)]
if __name__ == '__main__':
    M = {k: monta(k) for k in ('sacar', 'guardar')}; J = dict(
      leia="Espaço do OLHO, como o soco.json: mm, x frente, y esquerda, z cima. `arma_mm` é a ORIGEM da arma do poses.json (origem da arma, x = cano) e `arma_graus` = guinada (+ esquerda), arfagem (+ cano sobe), rolagem (+ deita para a direita); quando a arfagem passa de -80 use `arma_quat` (x, y, z, w), que não se confunde. Mirando, a alça fica a 55 cm do olho, igual ao que já está no jogo. UNREAL: x/10, -y/10, z/10; quaternion (-x, y, -z, w).",
      maos="Quem manda é a arma. `dir_presa` = 1: mão direita colada na arma, pose `direita_fora` (indicador deitado no corpo da arma o tempo TODO; gatilho só depois da mira). `esq_presa` = 1: mão esquerda colada, pose `esquerda_apoio`. Entre 0 e 1 use os pulsos daqui. `dir_fecha` e `esq_fecha`: 0 = mão solta (`esquerda_solta`, espelhada na direita), 1 = a pose da arma; fecha mínimo, anelar, médio, com 15 ms entre um e outro.",
      onde="Cintura do lado direito, um pouco à frente do osso do quadril, cano para baixo, cabo para trás, por baixo da camisa. Com camisa comprida: a esquerda levanta o pano de 0 a 0,25 s (some 0,12 s ao tempo todo) e solta antes de subir para o peito.",
      ordem_sacar=[[RITMO(a), RITMO(b), c] for a, b, c in [[0, .30, "a mão desce por fora, sem olhar; a teia do polegar encaixa no alto do cabo"], [.24, .36, "os três dedos fecham; só agora a arma pode andar"], [.38, .60, "sobe reta, colada na costela, até o cano livrar o cinto (uns 12 cm), já começando a virar; o cotovelo vai para trás e o ombro sobe um pouco"], [.60, .77, "o cano vira para a frente ainda perto do corpo"], [.62, .97, "a mão esquerda, que esperava no peito, entra pelo lado, atrás da boca do cano"], [.84, 1.02, "os dedos dela fecham por cima dos da direita: as duas mãos já são uma"], [.77, 1.24, "as duas empurram para a frente; freia no fim, a mira assenta"]]],
      ordem_guardar=[[0, .10, "dedo fora do gatilho, confere"], [.16, .60, "a esquerda solta e volta para o peito"], [.32, .98, "a arma volta para perto da costela e só então o cano desce"], [.98, 1.12, "espera curta: acha a cintura pelo tato; a cabeça dá uma olhada para baixo"], [1.12, 1.52, "entra devagar; os últimos 3 cm são empurrados com o polegar atrás do ferrolho"], [1.55, 2.05, "os dedos abrem, a mão sai"]],
      regras=["Guardar NÃO é o sacar de trás para a frente: é mais lento, tem parada e olhada.", "Parou no meio? Volte da posição em que está, com a velocidade que tem; nunca salte.", "Nervoso: tempo x 0,85, a mão erra o cabo 1 vez em 8 e reencaixa em 0,15 s, tremor em dobro. Treinado: x 0,90. Sem treino: x 1,30.", "Peso: a arma atrasa 12 ms do pulso e passa 4 mm do ponto na chegada; use a mola do coice (coice.js), não outra curva.", "Correndo ou andando: some o balanço do passo só enquanto `esq_presa` for 0; com as duas mãos, 40% dele."],
      colunas=['t', 'arma_mm', 'arma_graus', 'arma_quat', 'dir_presa', 'dir_fecha', 'dir_pulso_mm', 'dir_dedos', 'dir_dorso', 'dir_cotovelo_mm', 'dir_ombro_mm', 'esq_presa', 'esq_fecha', 'esq_pulso_mm', 'esq_dedos', 'esq_dorso', 'esq_cotovelo_mm', 'esq_ombro_mm', 'camera_graus'], movimentos={})
    for n, m in M.items():
        lin = []; t = m['t']
        for k in range(int(t[-1]/Q) + 1):
            i = min(int(round(k*Q/FINO)), len(t) - 1); q = Ro.from_matrix(m['R'][i]).as_quat(); q = -q if q[3] < 0 else q; r = [round(k*Q, 4), num(m['p'][i]), num(m['e'][i]), num(q, 4)]
            for h, f in (('d', 'fd'), ('e_', 'fe')): x = m[h]; r += [num(x['preso'][i], 3), num(m[f][i], 3), num(x['W'][i]), num(x['F'][i, 0], 3), num(x['F'][i, 2], 3), num(x['C'][i]), num(x['S'][i])]
            lin.append(r + [num(m['cam'][i], 2)])
        J['movimentos'][n] = dict(dura_s=lin[-1][0], quadros=lin)
        print(n, 'dura', lin[-1][0], 'cano passa a', round(float(m['seguro'])), 'mm da mão esquerda')
        for h in ('d', 'e_'):
            x = m[h]; v = np.linalg.norm(np.gradient(x['W'], FINO, axis=0), axis=1)/1000; c = np.linalg.norm(np.gradient(x['C'], FINO, axis=0), axis=1)/1000; j = x['dobra'].argmax()
            print('  ', h, 'punho dobra no máx', x['dobra'].max().round(0), 'em', t[j].round(2), '| preso', x['dobra'][x['preso'] > .98].max().round(0), '| cotovelo', x['cot'].min().round(0), x['cot'].max().round(0), '| m/s mão', v.max().round(1), 'cotovelo', c.max().round(1), '| aceleração', (np.abs(np.gradient(c, FINO)).max()).round(0), '| osso', np.ptp(np.linalg.norm(x['C'] - x['S'], axis=1)).round(2), np.ptp(np.linalg.norm(x['W'] - x['C'], axis=1)).round(2), '| mirando', x['dobra'][-1 if n == 'sacar' else 0].round(0))
    json.dump(J, open(os.path.join(SAI, 'sacar.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    if 'foto' in sys.argv:
        tar, nomes = [], []
        for n, ts in (('sacar', [0, .13, .25, .34, .42, .48, .54, .60, .68, .78, .9, 1.1]), ('guardar', [.05, .3, .45, .6, .75, .9, 1.05, 1.2, 1.4, 1.55, 1.75, 2.1])):
            for meia in (0, 6):
                for vista in ('olho', 'lado'):
                    for x in ts[meia:meia + 6]:
                        m = M[n]; i = min(int(x/FINO), len(m['t']) - 1); pr = [(m['p'][i] + m['R'][i]@np.array(a, float), m['p'][i] + m['R'][i]@np.array(b, float), ra, rb, ACO) for a, b, ra, rb in ARMA]
                        for h, f, JJ in (('d', 'fd', JD), ('e_', 'fe', JE)): y = m[h]; pr += braco(y['S'][i], y['C'][i], y['W'][i]) + [(*c, PELE) for c in poe_mao(dedos(m[f][i], JJ, 0), y['W'][i], *y['F'][i])]
                        if vista == 'lado': pr += [(np.array([-95., 0, 30]), np.array([-95., 0, 5]), 82, 78, CINZA), (np.array([-70., 0, -25]), np.array([-45., 0, -75]), 50, 25, CINZA), (np.array([-55., 60, -290]), np.array([-45., 45, -640]), 105, 95, PANO), (np.array([-55., -60, -290]), np.array([-45., -45, -640]), 105, 95, PANO)]
                        tar.append((pr, (0, 0, 0), m['cam'][i], 336, 189, 58.) if vista == 'olho' else (pr, (900, -1700, -120), (117, -8, 0), 336, 230, 29.)); nomes.append(f"{n} {x*1000:.0f} ms" if vista == 'olho' else '')
        from PIL import Image
        for a, b, arq in ((0, 24, 'sacar.jpg'), (24, 48, 'guardar.jpg')):
            for c in range(2): folha(tar[a + 12*c:a + 12*c + 6], nomes[a + 12*c:a + 12*c + 6], 6, f'_{c}a.jpg'); folha(tar[a + 12*c + 6:a + 12*c + 12], nomes[a + 12*c + 6:a + 12*c + 12], 6, f'_{c}b.jpg')
            pt = [os.path.join(SAI, 'fotos', f'_{c}{k}.jpg') for c in range(2) for k in 'ab']; Image.fromarray(np.vstack([np.array(Image.open(z)) for z in pt])).save(os.path.join(SAI, 'fotos', arq), quality=86); [os.remove(z) for z in pt]
