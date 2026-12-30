# Peça 2, prateleira de quem vende: falta, torto, caído, produto da frente puxado, resto atrás, etiqueta que se lê.
import numpy as np, json; from g import *; from medidas import GONDOLAS, EST, X0
Rg = np.random.default_rng(41)
def ilha(SM, SL, assenta):
    _exp(SM, SL, assenta)      # a ilha é da Lúcia: pouca coisa, a que ela quer vender
    for sx in (-1, 1):
        for (a, b, z), ks in zip(SL.DEG[:2], ((('F_talco', 'C_tirazica', 'F_xampu', 'C_sabonete'), ('F_aguaflor', 'C_broto', 'C_creme', 'F_desodorante'))[sx > 0], (('C_creme', 'F_aguaflor', 'C_vista'), ('F_talco', 'C_folego', 'C_tosse'))[sx > 0])):
            y = SL.IY0 + .06
            for k in ks:
                s = SM[k]; w, h, d = s['medida_m']; n = int(Rg.integers(3, 6)) if w > .08 else int(Rg.integers(5, 8))
                for i in range(n):
                    if y + w > SL.IY1 - .05: break
                    if Rg.random() > .16: assenta(s, SL.IX + sx * ((a + b) / 2 - .004), y + w / 2, z + .0006, (np.pi / 2 if sx > 0 else -np.pi / 2) + Rg.normal(0, .07))
                    y += w + Rg.uniform(.006, .014)
                y += Rg.uniform(.03, .09)
    y = SL.IY0 + .10
    for k, n in (('P_algodao', 3), ('F_xampu', 5), ('F_condicionador', 4), ('C_repelente', 4)):
        s = SM[k]; w, h, d = s['medida_m']
        for i in range(n):
            if y + w < SL.IY1 - .05 and Rg.random() > .12: assenta(s, SL.IX + Rg.normal(0, .012), y + w / 2, .7806, (np.pi / 2 if i % 2 else -np.pi / 2) + Rg.normal(0, .08))
            y += w + .012
        y += .05
def _exp(SM, SL, assenta):
    s = SM['C_repelente']; w, h, d = s['medida_m']
    for z, f in zip(SL.EZ, (.95, .7, .3)):
        for i in range(4):
            for p in range(4 if f > .8 else int(Rg.integers(1, 4)) if f > .5 else int(Rg.random() < .6)): assenta(s, SL.EX - .15 + i * .0975 + Rg.normal(0, .002), SL.EY - .108 + p * .056, z + .0006, np.pi + Rg.normal(0, .035))
    s = SM['P_fralda']; w, h, d = s['medida_m']; [assenta(s, -4.95 + a, 6.12 + b, .0075 , .28 + c) for a, b, c in ((-.03, -.07, .0), (.02, .08, .03))]
# cada lance: zona, e de cima para baixo o que a Lúcia pôs. Só o que faz sentido junto, com vizinho de família
HIG = ['F_xampu', 'F_condicionador', 'C_sabonete', 'C_dental', 'F_desodorante', 'F_talco', 'C_creme', 'F_aguaflor', 'C_pelemansa']; BEB = ['P_fralda', 'P_algodao', 'F_talco', 'C_sabonete', 'F_enxagua', 'C_narizinho', 'C_pelemansa']; SOC = ['F_alcool', 'F_enxagua', 'C_curativo', 'P_algodao', 'C_repelente', 'C_protetor', 'C_pefirme', 'C_vista']; BEL = ['F_agua', 'F_suadouro', 'F_plantao', 'C_broto', 'C_tirazica', 'C_brisa', 'C_garganta']; TOS = ['C_tosse', 'C_folego', 'C_garganta', 'C_brisa', 'C_gastura', 'C_noite', 'C_broto', 'C_narizinho', 'F_suadouro']; MUL = ['C_absorvente', 'C_juizo', 'F_aguaflor', 'C_creme', 'F_desodorante', 'P_algodao', 'C_dental']
PESADO = {'P_fralda', 'F_agua', 'F_suadouro', 'F_enxagua', 'F_alcool', 'C_absorvente'}
def corre(SM, pos, comp, prof, z, vao, zona, dono, etq, usado, cheio):      # pos(x, y, z) -> planta; x corre na prateleira, y = 0 no fundo e -prof na beira
    x = .016; ant = None; g = Rg
    while x < comp - .05:
        c = [k for k in zona if k != ant and k not in usado[-5:] and SM[k]['medida_m'][1] < vao - .02 and SM[k]['medida_m'][0] < comp - x - .012 and ((k in PESADO) == dono or g.random() < .25)] or [k for k in zona if k != ant and SM[k]['medida_m'][1] < vao - .02 and SM[k]['medida_m'][0] < comp - x - .012]
        if not c: break
        k = c[g.integers(len(c))]; ant = k; usado.append(k); s = SM[k]; w, h, d = s['medida_m']; frasco = k[0] == 'F'; faces = max(1, int(round(g.uniform(.20, .46) / (w + .006)))); faces = min(faces, 7); x0 = x; emp = 1 if frasco or h > .12 else max(1, min(int((vao - .025) / h), int(g.integers(2, 6)) if h < .05 else int(g.integers(1, 4)))); fundo = max(1, int((prof - .045) / (d + .004))); pe = np.array([.34 * cheio, .36, .22, max(.02, .08 - .1 * (cheio - 1))]); estado = g.choice(['cheio', 'mexido', 'fim', 'zerado'], p=pe / pe.sum())
        for f in range(faces):
            if x + w > comp - .010: break
            falta = {'cheio': int(g.random() < .30), 'mexido': int(g.integers(0, 3)), 'fim': int(g.integers(max(1, fundo - 3), fundo + 1)), 'zerado': fundo}[estado]; falta = min(falta, fundo); puxa = g.random() < .22; torto = g.normal(0, .05)
            for p in range(falta, fundo if z > 1.1 and z < 1.2 else min(fundo, falta + 3)):      # a fila de trás que ninguém vê não entra
                topo = emp if p > falta else int(g.integers(1, emp + 1)); y = -prof + .020 + d / 2 + p * (d + .004)
                if puxa and p == falta: y = max(-prof + .012 + d / 2, y - g.uniform(.01, .05))
                base = z + .0006
                for a in range(topo):
                    gi = (g.uniform(-3.1, 3.1) if frasco and abs(w - d) < .004 and g.random() < .14 else g.normal(0, .16) if frasco else torto + g.normal(0, .012)); lim = .0028 / max(d, w) * 2.2 if not frasco else 9; gi = float(np.clip(gi, -lim - (.10 if p == falta and a == topo - 1 and estado != 'cheio' else 0), lim + (.10 if p == falta and a == topo - 1 and estado != 'cheio' else 0)))
                    P, yaw = pos(x + w / 2, y, base); assenta(s, *P, yaw + gi); base += h + .0004
            x += w + g.uniform(.004, .008)
        # um encostado torto na pilha do lado
        if not frasco and estado in ('mexido', 'cheio') and g.random() < .42:
            an = g.uniform(.10, .30); lw = w * np.cos(an) + h * np.sin(an)
            if x + lw < comp - .012: P, yaw = pos(x + lw / 2 - .002, -prof + .022 + d / 2, z + .0006); assenta(s, *P, yaw, an); x += lw + .003
        # largado por freguês: mudou de ideia e deixou aqui
        if g.random() < .13:
            q = [n for n in ('F_plantao', 'C_juizo', 'C_dental', 'F_agua', 'C_curativo', 'F_desodorante', 'C_brisa', 'C_sabonete') if n not in usado and SM[n]['medida_m'][1] < vao - .02]
            if q:
                o = SM[q[g.integers(len(q))]]; W, H, D = o['medida_m']; gi = g.uniform(-1.1, 1.1); lw = W * abs(np.cos(gi)) + D * abs(np.sin(gi))
                if x + lw + .02 < comp - .012: P, yaw = pos(x + .012 + lw / 2, -prof + .03 + (D * abs(np.cos(gi)) + W * abs(np.sin(gi))) / 2 + g.uniform(0, .05), z + .0006); assenta(o, *P, yaw + gi); x += lw + .02
        # um caído no lugar de quem levaram
        if estado in ('fim', 'zerado') and g.random() < .55 and x - x0 > h * .8 and w < .1 and d < .1 and h > .06:
            if frasco or h > w: P, yaw = pos((x0 + x) / 2 - .004, -prof + .03 + max(w, d) / 2, z + .0006); falta >= fundo - 1 and estado == 'zerado' and assenta(s, *P, yaw + g.normal(0, .12), np.pi / 2)
        etq.append((k, x0 + min(.05, (x - x0) / 2) + g.uniform(0, max(0, x - x0 - .10)), comp)); x += g.uniform(.006, .030) if g.random() < .8 else g.uniform(.05, .10)
def enche(J, SM, ARQ, assenta_):
    global assenta; assenta = assenta_
    import salao_novo as SL; from medidas import XC as _x; K = SL.Cena(); SL.K = K; n0 = 0
    for s in J['soltos']:      # sai o que estava em bloco: gôndolas e estante. O balcão, o armário e a geladeira ficam
        if s['malha'][:2] in ('C_', 'F_', 'P_') and s['malha'] not in ():
            q = [u for u in s['unidades'] if not ((planta(u['pos'])[1] < 6.3 and planta(u['pos'])[0] < -.95 and not u.get('novo')) or (planta(u['pos'])[0] < X0 + .40 and planta(u['pos'])[1] < 7.4))]; n0 += len(s['unidades']) - len(q); s['unidades'] = q
    J['_n'] = 0
    # sai a etiqueta em branco do salão; a da vitrine do balcão fica
    e = ARQ['moveis'].no('etiquetas')
    for p in e['ps']: c = planta(p['P'][p['I']].mean(1) + e['t']); p['I'] = p['I'][c[:, 1] > 6.3 - 0 if True else 0]; p['I'] = p['I']
    def frente(pos, prof, z, etq):
        for k, x, comp in etq:
            P, yaw = pos(min(x, comp - .034), -prof - .0118, z - .0215); id_ = k[2:]; M = SL.T(*P, 0, 0, yaw) @ SL.T(rx=-.10 + Rg.normal(0, .02), ry=Rg.normal(0, .012)); SL.papel('etiquetas_do_salao', 'et_' + id_, .058, .0232, M, 0, 1, 1); SL.papel('etiquetas_do_salao', 'branco', .058, .0232, M @ SL.T(0, .0006, 0, 0, 0, PI_), 0, 1, 1)
    ZGN = (.14, .50, .82, 1.12); ZON = {(0, -1): (BEB, BEB), (0, 1): (HIG, HIG), (1, -1): (BEL, SOC), (1, 1): (MUL, HIG)}
    for i, (gx, y0, y1) in enumerate(GONDOLAS):
        comp = (y1 - y0 - .06) / 2
        for lado in (-1, 1):
            for t in range(2):
                usado = []
                for j, z in enumerate(ZGN):
                    if lado < 0: pos = lambda x, y, zz, t=t: ((gx - .008 + y, y1 - .03 - t * comp - x, zz), -np.pi / 2)
                    else: pos = lambda x, y, zz, t=t: ((gx + .008 - y, y0 + .03 + t * comp + x, zz), np.pi / 2)
                    etq = []; corre(SM, pos, comp, .36, z, (ZGN + (1.36 + .16,))[j + 1] - z - (0 if j == 3 else .02), ZON[(i, lado)][t], j == 0, etq, usado, 1.0 + .25 * (j >= 2)); frente(pos, .36, z, etq)
    ZE = (.14, .52, .88, 1.22, 1.54, 1.84); ce = (EST[1] - EST[0]) / 6
    for i, zn in enumerate((BEB, BEB, HIG, HIG, SOC, TOS)):
        usado = []
        for j, z in enumerate(ZE): pos = lambda x, y, zz, i=i: ((X0 + .010 - y, EST[0] + i * ce + x, zz), np.pi / 2); etq = []; corre(SM, pos, ce - .002, .33, z, (ZE + (2.2,))[j + 1] - z - (0 if j == 5 else .02), zn, j == 0, etq, usado, .95 if j else .8); frente(pos, .33, z, etq)
    a = Arq(); K.junta(a); ARQ['salao'].nos += a.nos; J.pop('_n'); print('saíram', n0, 'unidades em bloco; etiquetas', K.nos['etiquetas_do_salao'].__len__() // 2)
PI_ = np.pi
