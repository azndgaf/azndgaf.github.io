# peças da base: sobrados, comércio, blocos, ponte, estação, poste, mata. Lido por conjunto_monta.py
TINTA = [(.62, .50, .30), (.48, .56, .60), (.62, .36, .28), (.66, .62, .52), (.38, .50, .40), (.60, .46, .50), (.70, .66, .60), (.55, .42, .26), (.36, .44, .56), (.70, .56, .22), (.56, .60, .48), (.66, .44, .34), (.50, .48, .46), (.62, .60, .66)]
TINTA = [tuple(.80*a+.20*b for a, b in zip(t, (.52, .49, .43))) for t in TINTA]          # tinta que já tomou sol
FERRO = [(.05, .05, .055), (.30, .30, .30), (.10, .16, .12), (.55, .55, .53), (.22, .07, .05), (.06, .10, .20)]
def donos():
    """quem é quem: nenhuma casa repete a mesma combinação a menos de dez casas, na fileira e na de frente"""
    out = {}; r = np.random.default_rng(14)
    for j, l in enumerate(K.linhas):
        hist = []
        for u, i in l['us']:
            perto = {out[a]['chave'] for a, (uu, jj) in lug.items() if a in out and abs(uu-u) < 38 and jj in (j-1, j+1, j)} if (lug := {a: (q, jj) for jj, ll in enumerate(K.linhas) for q, a in ll['us']}) else set()
            for _ in range(200):
                d = dict(tinta=int(r.integers(len(TINTA))), acab=r.choice(['reboco', 'reboco', 'reboco', 'reboco', 'chapisco', 'bloco']), muro=int(r.integers(5)), cima=int(r.integers(4)), ferro=int(r.integers(len(FERRO))), barra=int(r.integers(4)), topo=r.choice(['telha', 'telha', 'telha', 'telha', 'telha', 'zinco', 'laje', 'puxado'])); d['chave'] = (d['tinta'], d['acab'], d['muro'], d['cima']); viz = {(out[a]['tinta']) for a in out if lug[a][1] == j and abs(lug[a][0]-u) < 7.5}
                if d['chave'] not in perto and d['tinta'] not in viz: break
            out[i] = d
    return out
def sobrado(i, l, uc, d):
    f = l['f']; nP = K.V*f; Xd = np.cross(Y, v3(nP)); Xp = np.array([Xd[0], -Xd[2]]); o = K.U*uc+K.V*l['frente']-Xp*1.85; b = bl_de(*(K.U*uc+K.V*(l['frente']-f*4))); m = novo(b, 'predios', f'sobrado_{i:03d}'); s = F(m, g3(*o, l['H']), v3(nP)); c = np.array(TINTA[d['tinta']]); k = d['acab']; cc = c if k == 'reboco' else np.array([1, 1, 1]); fe = FERRO[d['ferro']]; h = lambda j: sorte(i*1.37, j*3.1); eu = i == K.D14
    PEC[b].append(dict(tipo='sobrado', no=f'sobrado_{i:03d}', pos=[round(float(a), 3) for a in s.o], giro=round(math.degrees(math.atan2(s.n[0], s.n[2])) % 360, 2), dono={a: (int(v) if not isinstance(v, str) else str(v)) for a, v in d.items() if a != 'chave'}, **({'casa_dele': True} if eu else {})))
    if not eu:
        pe = [None, (.62, 'azulejo', (.75, .78, .80)), (.35, 'cimento', (.75, .75, .75)), (.5, 'reboco', tuple(c*.55))][d['barra']]
        s.parede(k, 0, 3.7, 0, 2.80, 0, [(.375, 1.175, .10, 2.20), (2.175, 3.175, 1.05, 2.15)], cc, pe=pe); s.janela(2.175, 3.175, 1.05, 2.15, 0, (.55, .55, .55) if h(1) < .6 else (.12, .12, .13), 2, h(2), 3.0, fe if h(3) < .75 else None, None, .1, 2.6)
        s.caixa('ferro', .375, 1.175, .10, 2.20, -.10, -.06, np.array(fe)*1.4+.05, 'f'); s.caixa('ferro', .47, 1.08, 1.25, 1.95, -.06, -.05, np.array(fe)*.8+.03, 'fted'); s.caixa('cimento', .30, 1.25, 0, .10, -.02, .30, (.9, .9, .9), 'fted')
        v = d['cima']; jan = [(.85, 2.35, 3.80, 4.90), (1.1, 2.6, 3.75, 4.85), (.7, 1.5, 2.95, 5.0), (1.35, 2.35, 3.80, 4.80)][v]; vv = [jan]+([(1.9, 3.0, 3.8, 4.85)] if v == 2 else [])
        s.parede(k, 0, 3.7, 2.80, 5.44, 0, vv, cc*(1 if h(4) < .8 else .86)); s.caixa('concreto', 0, 3.7, 2.66, 2.80, 0, .06, (.95, .93, .9), 'fts')
        for a in vv: s.janela(*a, 0, (.6, .6, .6) if h(5) < .5 else (.10, .10, .11), 3 if a[1]-a[0] > 1.2 else 2, h(6), 2.8, fe if v == 2 and a is not jan else None, None, 2.92, 5.3)
        if v == 2:          # sacada
            s.caixa('concreto', .3, 3.4, 2.72, 2.86, 0, .85, (.9, .88, .85), 'ftsed')
            for u in np.arange(.36, 3.4, .13): s.caixa('ferro', u-.008, u+.008, 2.86, 3.85, .80, .816, fe, 'fbed')
            for u in (.33, 3.37): s.caixa('ferro', u-.012, u+.012, 2.86, 3.85, .02, .82, fe, 'fed') if h(8) < .5 else [s.caixa('ferro', u-.008, u+.008, 2.86, 3.85, w, w+.016, fe, 'fbed') for w in np.arange(.08, .8, .13)]
            s.caixa('ferro', .3, 3.4, 3.83, 3.87, .79, .83, fe, 'fbts')
        elif h(9) < .45: s.caixa('concreto', jan[0]-.15, jan[1]+.15, jan[3]+.05, jan[3]+.12, 0, .38, (.9, .88, .85), 'ftsed')
        # muro da frente e portão
        t = d['muro']; hm = [1.0, 1.75, .55, 2.1, 1.35][t]; mc = cc*.92 if h(10) < .5 else np.array([.9, .88, .84]); mk = k if h(10) < .5 else 'cimento'
        for a, e in ((0, .75), (2.55, 3.7)): s.caixa(mk, a, e, -.06, hm, 2.47, 2.60, mc, 'fbted')
        gh = max(hm, 1.55 if t != 3 else 2.1)
        if t in (1, 3): s.caixa('ferro', .77, 2.53, .04, gh, 2.52, 2.55, np.array(fe)*1.5+.04, 'fbts'); [s.caixa('ferro', .77, 2.53, y, y+.03, 2.55, 2.565, fe, 'fts') for y in (.06, gh/2, gh-.04)]
        else:
            for u in np.arange(.80, 2.53, .12): s.caixa('ferro', u-.007, u+.007, .05, gh, 2.53, 2.544, fe, 'fbed')
            for y in (.06, gh*.55, gh-.04): s.caixa('ferro', .77, 2.53, y, y+.03, 2.52, 2.552, fe, 'fbts')
        if t in (0, 2):
            for a, e in ((.06, .75), (2.55, 3.66)):
                for u in np.arange(a+.05, e, .12): s.caixa('ferro', u-.007, u+.007, hm, 1.75, 2.53, 2.544, fe, 'fbed')
                s.caixa('ferro', a, e, 1.72, 1.75, 2.52, 2.552, fe, 'fbts')
        s.caixa('ferro', 3.05, 3.40, .25, .55, 2.60, 2.63, (.5, .5, .5), 'ftsed'); s.caixa('ferro', .1, .42, .95, 1.4, 2.60, 2.66, (.42, .43, .42), 'ftsed') if hm > 1.4 else None
        if h(11) < .28: s.q('zinco', [(.1, 2.62, .05), (3.6, 2.62, .05), (3.6, 2.35, 2.4), (.1, 2.35, 2.4)], (0, 1, .1), c=(.8, .8, .82)); s.q('zinco', [(.1, 2.60, .05), (3.6, 2.60, .05), (3.6, 2.33, 2.4), (.1, 2.33, 2.4)], (0, -1, -.1), c=(.5, .5, .5)); [s.caixa('ferro', u-.03, u+.03, 0, 2.35, 2.30, 2.36, fe, 'fbed') for u in (.2, 3.5)]
    # muro entre as casas: cada uma faz o da esquerda; o da casa 14 já vem na peça pronta
    idx = [q for _, q in l['us']]; p = idx.index(i); esq = p+1 if Xp@K.U < 0 else p-1; viz = idx[esq] if 0 <= esq < len(idx) else None; dirt = p-1 if Xp@K.U < 0 else p+1
    if not eu and viz != K.D14: s.caixa('cimento', -.06, .06, -.06, 1.75, 0, 2.6, (.95, .93, .9), 'fted')
    if not 0 <= dirt < len(idx) and not eu: s.caixa('cimento', 3.62, 3.74, -.06, 1.75, 0, 2.6, (.95, .93, .9), 'fted')
    # empena, fundo, quintal
    for w_, lado in ((0, esq), (3.7, dirt)):
        if not 0 <= lado < len(idx):
            q = s.sub(0, 0, -8.3, 'e') if w_ == 0 else s.sub(3.7, 0, 0, 't'); q.parede('chapisco' if h(12) < .5 else 'reboco', 0, 8.3, 0, 5.44, 0, [(3.4, 4.0, 3.9, 4.6)], cc*.95); q.janela(3.4, 4.0, 3.9, 4.6, 0, (.5, .5, .5), 1, h(13), 1.4, None, None, 2.92, 5.3); z = -1 if w_ == 0 else 1
            for a in (0, 1): pass
    r = s.sub(3.7, 0, -8.3, 'a'); r.parede('chapisco' if h(14) < .6 else 'reboco', 0, 3.7, 0, 5.44, 0, [(.5, 1.3, .1, 2.2), (2.0, 3.0, 1.15, 2.15), (1.2, 2.5, 3.8, 4.9)], (cc if h(14) >= .6 else np.ones(3))*.95); r.caixa('ferro', .5, 1.3, .1, 2.2, -.1, -.06, np.array(FERRO[(d['ferro']+1) % 6])*1.3+.04, 'f'); r.janela(2.0, 3.0, 1.15, 2.15, 0, (.5, .5, .5), 2, h(15), 2.6, fe, None, .1, 2.6); r.janela(1.2, 2.5, 3.8, 4.9, 0, (.55, .55, .55), 2, h(16), 2.4, None, None, 2.92, 5.3)
    r.caixa('cimento', -.06, .06, 0, 2.05, 0, 4.2, (.92, .9, .86), 'fted'); r.caixa('bloco', 0, 3.7, 0, 2.1, 4.12, 4.2, (1, 1, 1), 'bted' if True else ''); r.caixa('zinco', .2, 1.2, 0, .9, .3, .8, (.8, .8, .8), 'fted') if h(17) < .4 else None
    if h(18) < .25 and not eu: r.parede('bloco', 0, 3.7, 0, 2.5, 1.6+0, [(1.3, 2.1, .02, 2.1)]); r.q('zinco', [(-.05, 2.5, 1.4), (3.75, 2.5, 1.4), (3.75, 2.75, 4.25), (-.05, 2.75, 4.25)], (0, 1, -.1)); r.sala(1.3, 2.1, .02, 2.3, 1.45+.0, h(19), 2.2) if False else None
    # cobertura
    tp = 'telha' if eu else d['topo']; j0 = .1*(h(20)-.5); cr = np.array([1, 1, 1])*(.82+.3*h(21)); y0 = 5.36; inc = .45; w0 = -1.2 if eu else .42
    if tp in ('telha', 'zinco'):
        km = tp; cu = -4.15; ye = lambda w: y0+inc*(.42-w) if w > cu else y0+inc*(.42-cu)-inc*(cu-w); 
        if tp == 'zinco': inc = .16; y0 = 5.5
        for a, b_ in ((w0, cu), (cu, -8.72)):
            L_ = abs(b_-a)*math.hypot(1, inc); uv = [(0, L_/2.2), (3.7/2.2, L_/2.2), (3.7/2.2, 0), (0, 0)] if a > b_ and a == w0 else [(0, 0), (3.7/2.2, 0), (3.7/2.2, L_/2.2), (0, L_/2.2)]; s.q(km, [(0, ye(a), a), (3.7, ye(a), a), (3.7, ye(b_), b_), (0, ye(b_), b_)], (0, 1, inc if a == w0 else -inc), uv=[(p_[0]+h(22), p_[1]) for p_ in uv], c=np.clip(cr, 0, 1.1)); s.q('concreto', [(0, ye(a)-.07, a), (3.7, ye(a)-.07, a), (3.7, ye(b_)-.07, b_), (0, ye(b_)-.07, b_)], (0, -1, 0), c=(.5, .42, .36))
        for a in (w0, -8.72): s.caixa(km, 0, 3.7, ye(a)-.08, ye(a), a-.01, a+.01, cr*.7, 'fb')
        s.caixa(km, 0, 3.7, ye(cu)-.03, ye(cu)+.07, cu-.11, cu+.11, cr*.85, 'fbted')
        for uu, nn in ((0, -1), (3.7, 1)):
            for a, b_ in ((0 if not eu else -1.2, cu), (cu, -8.3)): s.q('chapisco', [(uu, 5.40, a), (uu, 5.40, b_), (uu, ye(b_)-.02, b_), (uu, ye(a)-.02, a)], (nn, 0, 0))
    else:
        s.caixa('concreto', 0, 3.7, 5.40, 5.54, -8.35, .06, (.8, .78, .75), 'ftbed')
        for a, e, w_, x_ in ((0, 3.7, -.06, .06), (0, 3.7, -8.35, -8.23)): s.caixa(k, a, e, 5.54, 6.1, w_, x_, cc*.95, 'fbted')
        for uu in (0, 3.6): s.caixa(k, uu, uu+.1, 5.54, 6.1, -8.23, -.06, cc*.9, 'ted')
        if tp == 'puxado':          # andar de bloco que ainda não acabou
            q = s.sub(0, 5.54, -3.2); q.parede('bloco', 0, 3.7, 0, 2.5, 0, [(.5, 1.3, .02, 2.1), (2.0, 3.1, 1., 2.1)]); q.sala(2.0, 3.1, .05, 2.3, -.16, h(23), 2.4, False); q.caixa('ferro', .5, 1.3, .02, 2.1, -.1, -.07, (.2, .2, .2), 'f'); r2 = s.sub(3.7, 5.54, -8.2, 'a'); r2.parede('bloco', 0, 3.7, 0, 2.5, 0, [(1.2, 2.2, 1., 2.1)]); r2.sala(1.2, 2.2, .05, 2.3, -.16, h(24), 2., False)
            for uu, nm in ((0, 'e'), (3.7, 't')): z = s.sub(uu, 5.54, -8.2 if nm == 'e' else -3.2, nm); z.parede('bloco', 0, 5.0, 0, 2.5, 0)
            s.q('zinco', [(-.05, 8.06, -3.0), (3.75, 8.06, -3.0), (3.75, 8.3, -8.4), (-.05, 8.3, -8.4)], (0, 1, .05)); s.q('zinco', [(-.05, 8.04, -3.0), (3.75, 8.04, -3.0), (3.75, 8.28, -8.4), (-.05, 8.28, -8.4)], (0, -1, 0), c=(.5, .5, .5))
        else:          # laje com ferro de espera
            for uu in (.12, 3.58):
                for w_ in (-.15, -4.2, -8.1): [s.caixa('ferro', uu+a-.006, uu+a+.006, 5.5, 6.5+.3*h(25+w_), w_+e-.006, w_+e+.006, (.20, .10, .06), 'fbed') for a in (-.05, .05) for e in (-.05, .05)]
    if h(30) < .5 or tp in ('laje', 'puxado'):          # caixa-d'água: tampa e doze lados
        yb_ = 5.54 if tp in ('laje', 'puxado') else 6.6; wc = -1.6 if tp in ('laje', 'puxado') else -6.4; uc_ = 1.1+1.4*h(31); s.caixa('bloco', uc_-.5, uc_+.5, yb_-.5, yb_+.35, wc-.5, wc+.5); cr_ = [(uc_+.52*math.cos(a), wc+.52*math.sin(a)) for a in np.linspace(0, 2*math.pi, 13)]
        for (a, b_), (e, g_) in zip(cr_, cr_[1:]): an = ((a+e)/2-uc_, 0, (b_+g_)/2-wc); s.q('ferro', [(a, yb_+.35, b_), (e, yb_+.35, g_), (uc_+(e-uc_)*1.1, yb_+1.0, wc+(g_-wc)*1.1), (uc_+(a-uc_)*1.1, yb_+1.0, wc+(b_-wc)*1.1)], an, c=(.10, .24, .42)); s.q('ferro', [(uc_+(a-uc_)*1.14, yb_+1.0, wc+(b_-wc)*1.14), (uc_+(e-uc_)*1.14, yb_+1.0, wc+(g_-wc)*1.14), (uc_, yb_+1.14, wc), (uc_, yb_+1.14, wc)], (an[0], 1.5, an[2]), c=(.12, .27, .46))
    if h(33) < .6: uu, w_ = .4+2.8*h(34), -.5; yt = 5.5 if tp in ('laje', 'puxado') else 5.7; s.caixa('ferro', uu-.015, uu+.015, yt, yt+1.9, w_-.015, w_+.015, (.5, .5, .5), 'fbed'); [s.caixa('ferro', uu-.02+a*.18, uu+.0+a*.18, yt+1.8, yt+1.82, w_-.4+abs(a)*.04, w_+.4-abs(a)*.04, (.6, .6, .6), 'fbtsed') for a in range(-3, 4)]
    if h(35) < .35: uu = .5+2.6*h(36); s.caixa('ferro', uu-.02, uu+.02, 4.95, 5.3, .02, .20, (.4, .4, .4), 'fbted')
    caixa_col(b, f'sobrado_{i:03d}', s, 0, 3.7, 0, 5.5, -8.3 if not eu else -8.3, 0 if not eu else -8.1)
    if not eu: caixa_col(b, f'sobrado_{i:03d}_muro_a', s, 0, .75, 0, 1.75, 2.47, 2.6); caixa_col(b, f'sobrado_{i:03d}_muro_b', s, 2.55, 3.7, 0, 1.75, 2.47, 2.6)
    if not eu and viz != K.D14: caixa_col(b, f'sobrado_{i:03d}_divisa', s, -.06, .06, 0, 1.75, 0, 2.6)
LOJAS = {'Farmácia': (0, 'reboco', (.80, .82, .80), 2, 'azulejo'), 'Padaria': (1, 'azulejo', (.72, .56, .40), 1, 'azulejo'), 'Barbearia': (2, 'reboco', (.32, .36, .42), 2, 'reboco'), 'Salão, açaí': (3, 'reboco', (.56, .38, .58), 1, 'reboco'), 'Mercado e caixa': (4, 'reboco', (.66, .66, .60), 1, 'azulejo'), 'Tabacaria': (5, 'chapisco', (.42, .42, .44), 2, 'reboco'), 'Tatuagem': (6, 'bloco', (1, 1, 1), 2, 'reboco'), 'Loja de tudo': (7, 'reboco', (.70, .58, .30), 1, 'reboco'), 'Bar com sinuca': (8, 'azulejo', (.40, .52, .44), 2, 'azulejo'), 'Borracharia': (9, 'bloco', (1, 1, 1), 1, 'chapisco')}
def loja(l):
    n = l['nome']; pi, k, c, an, dk = LOJAS[n]; o = l['o']+l['n']*8; s = F(novo('conjunto-entrada', 'predios', 'loja_'+n.lower().replace('ã', 'a').replace('ç', 'c').replace('í', 'i').replace('á', 'a').replace(', ', '_').replace(' ', '_')), g3(*o, l['H']), v3(-l['n'])); a, e = -11.5, 11.5; hh = 3.9 if an == 1 else 7.0; h = lambda j: sorte(pi+3.3, j*2.7); c = np.array(c)
    if l['entra']: vs = [(-1.0, 1.0, 0., 2.5), (-9.6, -2.2, .55, 2.6), (2.2, 9.6, .55, 2.6)] if n != 'Bar com sinuca' else [(-1.6, 1.6, 0., 2.9), (-10, -2.6, 0., 2.9), (2.6, 10, .9, 2.7)]
    else: vs = [(-9.8, -5.2, 0., 2.9), (-3.6, .8, 0., 2.9), (2.4, 9.4, 0., 3.1)] if n == 'Borracharia' else [(-9.8, -6.0, 0., 2.8), (-4.4, -.8, 0., 2.8), (1.0, 4.6, 0., 2.8), (6.0, 9.8, 0., 2.8)]
    s.parede(k, a, e, 0, 3.0, 0, vs, c, pe=(.5, 'cimento', (.7, .7, .7)) if k != 'azulejo' else None); s.parede('reboco' if k != 'bloco' else 'bloco', a, e, 3.0, hh, 0, [] if an == 1 else [(u, u+1.6, 4.5, 5.7) for u in (-9.6, -5.8, -.8, 4.2, 8.0)], c*.96 if k != 'bloco' else (1, 1, 1))
    s.caixa('placa', -9.8, 9.8, 3.02, 3.82, 0, .14, (1, 1, 1), ''); s.q('placa', [(-9, 3.05, .15), (9, 3.05, .15), (9, 3.80, .15), (-9, 3.80, .15)], (0, 0, 1), uv=[(.0+.02, (pi+.97)/12), (.98, (pi+.97)/12), (.98, (pi+.03)/12), (.02, (pi+.03)/12)]); s.caixa('ferro', -9.05, 9.05, 3.0, 3.85, 0, .14, (.12, .12, .13), 'tsed')
    if l['entra']:          # salão aberto, 12 m de fundo: o interior é dos Interiores
        for j, v in enumerate(vs):
            if v[2] > .1: s.caixa('ferro', v[0], v[1], v[2], v[2]+.05, -.12, -.06, (.4, .4, .4), 'fbt'); s.q('vidro', [(v[0], v[2], -.09), (v[1], v[2], -.09), (v[1], v[3], -.09), (v[0], v[3], -.09)], (0, 0, 1)); [s.caixa('ferro', u-.025, u+.025, v[2], v[3], -.12, -.06, (.4, .4, .4), 'fbed') for u in np.linspace(v[0]+.02, v[1]-.02, 5)]
        q = s.sub(0, 0, 0); D_ = 12.; ci = np.array([(.62, .62, .58), (.60, .52, .42), (.46, .42, .38), (.5, .5, .5), (.62, .62, .56), (.26, .24, .30), (.5, .5, .5), (.5, .5, .5), (.56, .54, .42)][pi]); q.q(dk, [(a+.15, 0, -D_), (e-.15, 0, -D_), (e-.15, 3.2, -D_), (a+.15, 3.2, -D_)], (0, 0, 1), c=ci); q.q('sala_parede', [(a+.15, 0, -.15), (a+.15, 0, -D_), (a+.15, 3.2, -D_), (a+.15, 3.2, -.15)], (1, 0, 0), c=ci); q.q('sala_parede', [(e-.15, 0, -.15), (e-.15, 0, -D_), (e-.15, 3.2, -D_), (e-.15, 3.2, -.15)], (-1, 0, 0), c=ci); q.q('sala_parede', [(a, 3.2, -.1), (e, 3.2, -.1), (e, 3.2, -D_), (a, 3.2, -D_)], (0, -1, 0), c=(.7, .7, .68)); q.q('azulejo', [(a, .003, -.15), (e, .003, -.15), (e, .003, -D_), (a, .003, -D_)], (0, 1, 0), c=ci*.8)
        z = F(s.m, s.p(0, 0, -.15), -s.n); z.parede('sala_parede', a, e, 0, 3.2, 0, [(-v[1], -v[0], v[2], v[3]) for v in vs], ci, fundo=0.001)
        for u in (-8, -4, 0, 4, 8):
            for w in (-3, -7.5): s.caixa('luz_quente' if pi in (1, 2, 5, 8) else 'luz_fria', u-.6, u+.6, 3.13, 3.17, w-.07, w+.07, f='sfbed'); LUZ['conjunto-entrada'].append([round(float(x), 2) for x in s.p(u, 3.0, w)]+['loja'])
        s.caixa('ferro', -9.9, 9.9, 2.60 if n != 'Bar com sinuca' else 2.92, 3.02, .0, .10, (.35, .35, .35), 'fs')
        PEC['conjunto-entrada'].append(dict(tipo='loja', nome=n, no=[q_ for q_ in OBJ['conjunto-entrada']['predios']][-1], porta=[round(float(x), 3) for x in s.o], giro=round(math.degrees(math.atan2(s.n[0], s.n[2])) % 360, 2), salao=[22.7, 11.85, 3.2]))
    else:
        for j, v in enumerate(vs): s.caixa('enrolar', v[0], v[1], v[2], v[3], -.12, -.08, np.array([(.5, .5, .5), (.36, .42, .5), (.5, .42, .3), (.42, .42, .42)][(j+pi) % 4]), 'f'); s.caixa('ferro', v[0]-.05, v[1]+.05, v[3]-.02, v[3]+.12, -.02, .10, (.35, .35, .35), 'ftsed')
    if an == 2:
        for j, u in enumerate((-9.6, -5.8, -.8, 4.2, 8.0)): s.janela(u, u+1.6, 4.5, 5.7, 0, (.55, .55, .55) if h(3) < .5 else (.1, .1, .1), 2, h(j+5), 3.2, (.06, .06, .07) if h(j+20) < .4 else None, None, 3.6, 6.6)
        s.caixa('concreto', a, e, 3.88, 4.02, 0, .10, (.9, .88, .84), 'fts')
    s.caixa('concreto', a, e, hh, hh+.12, -14, .12, (.8, .78, .74), 'ftbseld'.replace('l', '')); s.caixa('reboco', a, e, hh+.12, hh+.75, -.14, .02, c*.9 if k != 'bloco' else (.7, .68, .64), 'fbted'); s.q('zinco', [(a, hh+.2, -.2), (e, hh+.2, -.2), (e, hh+.55, -13.9), (a, hh+.55, -13.9)], (0, 1, .03))
    for uu, nm in ((a, 'e'), (e, 't')): z = s.sub(uu, 0, -14 if nm == 'e' else 0, nm); z.parede('chapisco', 0, 14, 0, hh, 0, [(3, 4, 2.2, 2.9), (9, 10, 2.2, 2.9)], (1.1, 1.08, 1.02)); [z.janela(x, x+1, 2.2, 2.9, 0, (.3, .3, .3), 1, h(x+30), .1 if l['entra'] else 1.5, (.08, .08, .08), False) for x in (3, 9)]
    z = s.sub(e, 0, -14, 'a'); z.parede('chapisco', 0, 23, 0, hh, 0, [(3, 4, 0, 2.1), (8, 9.4, 1.4, 2.4), (15, 16.4, 1.4, 2.4)], (1, .98, .94)); z.caixa('ferro', 3, 4, 0, 2.1, -.1, -.06, (.25, .26, .28), 'f'); [z.janela(x, x+1.4, 1.4, 2.4, 0, (.3, .3, .3), 2, h(x+40), 1.5, (.08, .08, .08), False) for x in (8, 15)]
    for uu in (a, e-.12): s.caixa('bloco', uu, uu+.12, 0, 2.3, -22, -14, f='fbted')          # quintal da loja
    s.caixa('bloco', a, e, 0, 2.3, -22, -21.88, f='fbted'); s.caixa('cimento', a-.0, e, -.02, .004, -22, -14, f='t')
    nm = 'loja_%02d' % pi; p0 = [v for v in vs if v[2] < .1] if l['entra'] else []; us = sorted([a, *[x for v in p0 for x in v[:2]], e])
    if l['entra']: [caixa_col('conjunto-entrada', f'{nm}_{j}', s, us[2*j], us[2*j+1], 0, 3.9, -.15, 0) for j in range(len(us)//2)]; caixa_col('conjunto-entrada', nm+'_e', s, a, a+.15, 0, 3.9, -14, 0); caixa_col('conjunto-entrada', nm+'_d', s, e-.15, e, 0, 3.9, -14, 0); caixa_col('conjunto-entrada', nm+'_f', s, a, e, 0, 3.9, -14, -12); caixa_col('conjunto-entrada', nm+'_t', s, a, e, 3.2, hh, -14, 0)
    else: caixa_col('conjunto-entrada', nm, s, a, e, 0, hh, -14, 0)
def predio(i, pol, H, nome):
    c = np.array(pol.exterior.coords)[:4]; L_ = [np.linalg.norm(c[(j+1) % 4]-c[j]) for j in range(4)]; j = int(np.argmax(L_)); a, b_ = c[j], c[(j+1) % 4]; ce = c.mean(0); t = (b_-a)/np.linalg.norm(b_-a); n = np.array([-t[1], t[0]]); n = n if n@((a+b_)/2-ce) > 0 else -n; bn = bl_de(*ce); s0 = F(novo(bn, 'predios', nome), g3(*(ce+n*4.75), H+.12), v3(n)); cor = np.array([(.62, .58, .48), (.60, .50, .42), (.52, .56, .54)][i % 3]); h = lambda q: sorte(i+.7, q*1.9); AN = 2.75
    for lado in (0, 1):
        s = s0 if lado == 0 else s0.sub(0, 0, -9.5, 'a'); vs = []
        for an in range(4):
            y = an*AN; vs += [(u, u+w, y+(1. if w > .9 else 1.5), y+(2.2 if w > .9 else 2.1)) for u, w in ((-8.6, 1.5), (-6.2, .6), (-4.6, 1.5), (3.1, 1.5), (5.6, .6), (7.1, 1.5))]+([(-.75, .75, y+.0 if an == 0 else y-1.0, y+(2.3 if an == 0 else .4))] if lado == 0 else [])
        s.parede('reboco', -9.5, 9.5, 0, 4*AN, 0, vs, cor, pe=(.7, 'cimento', (.7, .68, .64)))
        for q, v in enumerate(vs):
            an = int((v[3]-.05)//AN)
            if lado == 0 and v[0] == -.75:
                if v[2] < .01: s.caixa('ferro', -.75, .75, 0, 2.3, -.12, -.09, (.20, .22, .22), 'f'); s.caixa('concreto', -1.6, 1.6, 2.45, 2.6, 0, 1.1, (.9, .88, .84), 'ftsed')
                else: s.janela(*v, 0, (.3, .3, .3), 2, h(q), 2.2, None, True)
            else: s.janela(*v, 0, (.55, .55, .55), 2 if v[1]-v[0] > 1 else 1, h(q+40*lado), 3. if v[1]-v[0] > 1 else 1.2, (.07, .07, .08) if h(q+90+lado*50) < (.9 if an == 0 else .25) else None, None, an*AN+.05, an*AN+2.55)
        for an in range(1, 4): s.caixa('concreto', -9.5, 9.5, an*AN-.07, an*AN+.05, 0, .04, (.8, .78, .72), 'fts')
    for uu, nm in ((-9.5, 'e'), (9.5, 't')):
        z = s0.sub(uu, 0, -9.5 if nm == 'e' else 0, nm); z.parede('reboco', 0, 9.5, 0, 4*AN, 0, [(4.4, 5.1, an*AN+1.4, an*AN+2.1) for an in range(4)], cor*.96, pe=(.7, 'cimento', (.7, .68, .64))); [z.janela(4.4, 5.1, an*AN+1.4, an*AN+2.1, 0, (.55, .55, .55), 1, h(an+200), 1.2, None, None) for an in range(4)]
    T_ = 4*AN; s = s0; e = 10.1
    for a, b1, sn in ((.7, -4.75, 1), (-4.75, -10.2, -1)): ya, yb1 = (T_+.1, T_+1.9) if sn > 0 else (T_+1.9, T_+.1); s.q('telha', [(-e, ya, a), (e, ya, a), (e, yb1, b1), (-e, yb1, b1)], (0, 1, .33*sn), uv=[(0, 2.6*(sn > 0)), (9.18, 2.6*(sn > 0)), (9.18, 2.6*(sn < 0)), (0, 2.6*(sn < 0))], c=(.42, .40, .42)); s.q('concreto', [(-e, ya-.1, a), (e, ya-.1, a), (e, yb1-.1, b1), (-e, yb1-.1, b1)], (0, -1, 0), c=(.8, .78, .74)); s.caixa('concreto', -e, e, T_-.02, T_+.1, (a if sn > 0 else b1)-.02, (a if sn > 0 else b1)+.02, (.8, .78, .74), 'fb')
    for uu, nn in ((-9.5, -1), (9.5, 1)): s.q('reboco', [(uu, T_, 0), (uu, T_, -4.75), (uu, T_+1.75, -4.75), (uu, T_+.2, 0)], (nn, 0, 0), c=cor*.96); s.q('reboco', [(uu, T_, -9.5), (uu, T_, -4.75), (uu, T_+1.75, -4.75), (uu, T_+.2, -9.5)], (nn, 0, 0), c=cor*.96)
    s.caixa('reboco', -1.6, 1.6, T_+1.2, T_+3.4, -6.2, -3.4, cor*.9, 'fbted'); caixa_col(bn, nome, s, -9.5, 9.5, -.3, T_+1.5, -9.5, 0); PEC[bn].append(dict(tipo='bloco', no=nome, pos=[round(float(x), 3) for x in s.o], giro=round(math.degrees(math.atan2(s.n[0], s.n[2])) % 360, 2)))
def poste(x, y, dirp, k):
    b = bl_de(x, y); h = float(K.alt_calc(np.array([x]), np.array([y]))[0]) if K.calc.contains(Point(x, y)) else hg(x, y); s = F(novo(b, 'rua', f'poste_{k:03d}'), g3(x, y, h), v3(dirp)); an = np.linspace(0, 2*math.pi, 9)
    for a, e in zip(an, an[1:]): r0, r1 = .15, .10; s.q('concreto', [(r0*math.cos(a), -.1, r0*math.sin(a)), (r0*math.cos(e), -.1, r0*math.sin(e)), (r1*math.cos(e), 9, r1*math.sin(e)), (r1*math.cos(a), 9, r1*math.sin(a))], (math.cos((a+e)/2), 0, math.sin((a+e)/2)))
    s.caixa('concreto', -.9, .9, 8.3, 8.42, -.06, .06, (.8, .8, .8)); s.caixa('ferro', -.03, .03, 6.9, 6.96, .1, 1.7, (.5, .5, .5)); s.caixa('ferro', -.13, .13, 6.88, 7.0, 1.6, 2.2, (.45, .46, .47), 'fbted'); s.caixa('luz_quente' if k % 3 else 'luz_fria', -.1, .1, 6.86, 6.88, 1.65, 2.15, f='sfbed'); [s.caixa('ferro', u-.03, u+.03, 8.42, 8.58, -.03, .03, (.5, .45, .4), 'fbted') for u in (-.8, -.3, .3, .8)]
    LUZ[b].append([round(float(q), 2) for q in s.p(0, 6.85, 1.9)]+['poste']); PEC[b].append(dict(tipo='poste', no=f'poste_{k:03d}', pos=[round(float(q), 3) for q in s.o])); caixa_col(b, f'poste_{k:03d}', s, -.15, .15, 0, 9, -.15, .15); return [s.p(u, 8.58, 0) for u in (-.8, -.3, .3, .8)]
def fio(a, b_, bl, k):
    m = novo(bl, 'rua', 'fios'); n = 10; t = np.linspace(0, 1, n+1)
    for p, q in zip(a, b_):
        P = np.array([p*(1-x)+q*x-Y*(.022*np.linalg.norm(q-p)*4*x*(1-x)) for x in t]); d = P[-1]-P[0]; l = np.cross(Y, d); l = l/np.linalg.norm(l)*.012
        for i in range(n):
            for w in (l, Y*.012): m.q('ferro', [P[i]-w, P[i+1]-w, P[i+1]+w, P[i]+w], np.cross(d, w), c=(.03, .03, .03)); m.q('ferro', [P[i]-w, P[i+1]-w, P[i+1]+w, P[i]+w], -np.cross(d, w), c=(.03, .03, .03))
def postes():
    k = 0
    for nome, l, fora, passo, lado in (('c', K.RUAS['Rua do Conjunto'][0], 5.45, 26, 1), ('m', K.RUAS['Rua do Meio'][0], 3.5, 25, -1), ('e', K.RUAS['Rua da Escola'][0], 3.95, 25, -1), ('b', K.RUAS['Rua dos Blocos'][0], 3.45, 24, 1), ('v', K.RUAS['Volta de Cima'][0], 3.45, 25, -1), ('g', K.RUAS['Rua do Campo'][0], 3.95, 20, 1), *[(f'd{j}', LineString([W2(60, K.Q0+K.PER*j+2.72), W2(230, K.Q0+K.PER*j+2.72)]).intersection(K.dentro[j].difference(K.pista.buffer(2))), 0, 24, 1) for j in range(1, 7)]):
        if l.is_empty: continue
        l = max(l.geoms, key=lambda q: q.length) if hasattr(l, 'geoms') else l; ant = None; s = 9.
        while s < l.length-3:
            a, e = (np.array(l.interpolate(s+d).coords[0]) for d in (-.5, .5)); t = (e-a)/np.linalg.norm(e-a); n = np.array([-t[1], t[0]])*lado; p = (a+e)/2+n*fora
            if fora == 0: n = K.V
            if not K.ponte.buffer(1).contains(Point(p)) and not K.pista.contains(Point(p)) and not (fora == 0 and abs((p@K.U)-K.u14) < 3) and p[0] > -216: q = poste(*p, -n, k); ant is not None and np.linalg.norm(ant[0]-q[0]) < 45 and fio(ant, q, bl_de(*p), k); ant = q; k += 1
            else: s += 3-passo
            s += passo
W2 = lambda u, v: tuple(K.U*u+K.V*v)
def copa(v):
    """árvore: tronco, galhos e ramos de folha recortada"""
    r = np.random.default_rng(100+v); m = Malha(); H = [7.5, 9, 6, 10.5, 8, 5][v]; f = F(m, (0, 0, 0), (0, 0, 1)); tr = H*.45; an = np.linspace(0, 2*math.pi, 8); incl = r.normal(0, .05, 2); r0 = H*.022
    for a, e in zip(an, an[1:]): f.q('casca', [(r0*1.35*math.cos(a), -.3, r0*1.35*math.sin(a)), (r0*1.35*math.cos(e), -.3, r0*1.35*math.sin(e)), (r0*.7*math.cos(e)+incl[0]*tr, tr*1.25, r0*.7*math.sin(e)+incl[1]*tr), (r0*.7*math.cos(a)+incl[0]*tr, tr*1.25, r0*.7*math.sin(a)+incl[1]*tr)], (math.cos((a+e)/2), 0, math.sin((a+e)/2)), uv=[(a/6, 0), (e/6, 0), (e/6, tr/1.2), (a/6, tr/1.2)])
    ct = []; ng = 7+v % 3
    for g in range(ng):
        a = g*2.4+r.random(); d = H*(.16+.16*r.random()); c = np.array([math.cos(a)*d, H*(.5+.38*((g+.5)/ng)), math.sin(a)*d]); ct.append(c); b0 = np.array([incl[0]*tr, tr*(.8+.4*g/ng), incl[1]*tr]); q = np.cross(c-b0, [0, 1, 0]); q = q/np.linalg.norm(q)*H*.007
        m.q('casca', [b0-q, b0+q, c+q*.4, c-q*.4], np.cross(q, c-b0)); m.q('casca', [b0-q, b0+q, c+q*.4, c-q*.4], -np.cross(q, c-b0))
    qd = [0, 1, 2, 3][v % 4]
    for c in ct:
        R_ = H*(.15+.05*r.random())
        for j in range(11):
            d = r.normal(size=3); d[1] = d[1]*.7+.25; d /= np.linalg.norm(d); p = c+d*R_*(.5+.5*r.random()); a = np.cross(d, r.normal(size=3)); a /= np.linalg.norm(a); b1 = np.cross(d, a); t = H*.105*(.8+.5*r.random()); k = qd if r.random() < .8 else (qd+1) % 4; u0, v0 = (k % 2)*.25, (k//2)*.25; som = .55+.45*min(1, max(0, (p[1]-H*.42)/(H*.5))); n = d*.7+np.array([0, .5, 0]); cc = np.array([.62, .70, .56])*som*(.8+.35*r.random())
            P = np.float32([p-a*t-b1*t, p+a*t-b1*t, p+a*t+b1*t, p-a*t+b1*t]); n = n/np.linalg.norm(n); m.tri('folha', P, [n]*4, [(u0, v0+.25), (u0+.25, v0+.25), (u0+.25, v0), (u0, v0)], [cc]*4, [0, 1, 2, 0, 2, 3])
    return m
ARV = collections.defaultdict(list)
def blocos():
    """os 16 blocos: cada um montado na origem dele e posto no lugar por nó. Escada, guarda-corpo, cobertura e colisão são a mesma malha em todos"""
    GB = {}
    for b in K.BLO:
        aq, lu = BM.monta(b['grupo'], b['num'], b['viela']); g = GB.setdefault('blocos-'+b['grupo'].lower(), (collections.defaultdict(dict), [], [])); giro = math.atan2(b['w'][0], -b['w'][1]); P = g3(*b['c'], b['L']); ca, sa = math.cos(giro), math.sin(giro); lev = lambda p: P+np.float32([p[0]*ca+p[2]*sa, p[1], -p[0]*sa+p[2]*ca]); n = b['nome'].lower()
        for a, q in aq.items():
            for nome, v in q.items():
                if isinstance(v, tuple): ch, M, p, gi, es = v; g[0][a][f'{n}_{nome}'] = (ch, M, lev(p), giro+gi, es); continue
                if not v.d: continue
                igual = a in ('escadas', 'ferro', 'colisao') or nome == 'cobertura'; no = f'UCX_{n}_{nome[4:]}' if nome.startswith('UCX_') else f'{n}_{nome}'; g[0][a][no] = (f'comum/{nome}' if igual else f'{n}/{a}/{nome}', v, P, giro, 1.)
        g[1].extend([[round(float(z), 2) for z in lev(l[:3])]+[l[3]] for l in lu]); g[2].append(dict(tipo='bloco', nome=f"{b['grupo']} {b['num']}", pos=[round(float(z), 3) for z in P], giro=round(math.degrees(giro) % 360, 2), viela=b['viela'], cores=BM.PARES[b['grupo']][b['num']-1]))
    return GB
def capim(s_, H=.42, n=13):
    """touceira de lâmina, 13 folhas dobradas"""
    r = np.random.default_rng(s_); m = Malha()
    for j in range(n):
        a = j*2.4+r.random(); q = r.uniform(0, .10); b0 = np.array([q*math.cos(a), -.02, q*math.sin(a)]); L_ = H*r.uniform(.6, 1.2); d = np.array([math.cos(a)*r.uniform(.2, .8), 1, math.sin(a)*r.uniform(.2, .8)]); d /= np.linalg.norm(d); l = np.array([-math.sin(a), 0, math.cos(a)])*.006; p1 = b0+d*L_*.55; p2 = p1+(d+np.array([0, -.55, 0]))*L_*.5; c = np.array([(.24, .30, .085), (.36, .33, .13), (.17, .25, .07)][int(r.integers(3))])*r.uniform(.7, 1.25); nn = np.cross(l, d); nn = nn if nn[1] > 0 else -nn; m.tri('mato_folha', [b0-l, b0+l, p1+l*.8, p1-l*.8, p2], [nn+Y*.6]*5, [(0, 0)]*5, [c*.6, c*.6, c, c, c*1.15], [0, 1, 2, 0, 2, 3, 3, 2, 4])
    return m
MAT['mato_folha'] = (None, 1, (1, 1, 1), .85, 'dois'); MAT['poca'] = (None, 1, (.030, .024, .018), .05); MAT['fuligem'] = (CM+'bloco', 2.4, (.10, .09, .085), 1); MAT['madeira'] = (OB+'casca', 1.2, (.8, .62, .45), 1)
def planta(faz): m = Malha(); faz(m); return m
def estradinha():
    B_ = 'conjunto-blocos-b'; r = np.random.default_rng(31); T5 = [capim(q) for q in range(6)]; L_ = K.EST.length; pt = lambda s, d: (lambda a, b: tuple((a+b)/2+np.array([-(b-a)[1], (b-a)[0]])/np.linalg.norm(b-a)*d))(*(np.array(K.EST.interpolate(s+e).coords[0]) for e in (-.3, .3))); k = 0; alt = lambda p: float(np.ravel(K.alt_est(np.array([p[0]]), np.array([p[1]])))[0])
    for s in np.arange(4, L_-2, .17):
        for d, pr in ((r.normal(0, .13), .62), (r.uniform(1.25, 1.75), .55), (-r.uniform(1.25, 1.75), .55), (r.uniform(1.8, 2.8), .8), (-r.uniform(1.8, 2.8), .8)):
            if r.random() > pr: continue
            p = pt(s, d); h = alt(p) if abs(d) < 1.7 else hg(*p); q = int(r.integers(6)); OBJ[bl_de(*p)]['mata'][f'capim_{k:04d}'] = (f'capim_{q}', T5[q], g3(*p, h), r.uniform(0, 6.28), r.uniform(.45, .8) if abs(d) < 1.3 else r.uniform(.8, 1.7)); k += 1
    P_ = novo(B_, 'chao', 'poca')
    for s, sd, a, b in ((14, 1, 1.3, .30), (27, -1, .9, .26), (41, 1, 1.7, .33), (55, -1, 1.1, .28), (66, 1, .8, .25)):
        if s > L_-4: continue
        an = np.linspace(0, 2*math.pi, 25)[:-1]; q_ = lambda p: g3(*p, alt(p)+.012); Q = [q_(pt(s, sd*.78))]+[q_(pt(s+a*k_*math.cos(t)*(1+.12*math.sin(3*t)), sd*.78+b*.8*k_*math.sin(t)*(1+.15*math.cos(2*t)))) for k_ in (.33, .66, 1.) for t in an]; T_ = [[0, 1+j, 1+(j+1) % 24] for j in range(24)]+[q for g_ in (0, 1) for j in range(24) for a_, b_, c_, d_ in [(1+24*g_+j, 1+24*g_+(j+1) % 24, 25+24*g_+(j+1) % 24, 25+24*g_+j)] for q in ([a_, d_, c_], [a_, c_, b_])]; T_ = [t if np.cross(Q[t[1]]-Q[t[0]], Q[t[2]]-Q[t[0]])[1] > 0 else [t[0], t[2], t[1]] for t in T_]; P_.tri('poca', Q, [Y]*73, [(0, 0)]*73, [(1, 1, 1)]*73, T_)
def churrasqueira():
    """base da área de churrasco: quiosque, churrasqueira de tijolo, pia, mesas, tambor, varal de lâmpada, placa. Interiores 1 faz a de perto"""
    B_ = 'conjunto-blocos-b'; c = np.array(K.CHU.exterior.coords)[:4]; ce = c.mean(0); up = (c[1]-c[0])/np.linalg.norm(c[1]-c[0]); H = K.HCH; f = F(novo(B_, 'predios', 'churrasqueira'), g3(*ce, H), v3(up)); mm = f.m; k0 = -3.7; con = (.95, .93, .88); r = np.random.default_rng(8)          # +w = norte, por onde a estradinha chega
    f.q('cimento', [(-4.6, .004, k0+3.1), (4.6, .004, k0+3.1), (4.6, .004, k0-3.1), (-4.6, .004, k0-3.1)], (0, 1, 0), c=(.92, .88, .82))
    for u in (-4., 0, 4.):
        for w in (k0-2.5, k0+2.5): f.caixa('bloco', u-.15, u+.15, 0, 2.5, w-.15, w+.15, f='fbed'); f.caixa('concreto', u-.17, u+.17, 0, .3, w-.17, w+.17, con, 'fbted'); caixa_col(B_, f'quiosque_{u}_{w:.1f}', f, u-.15, u+.15, 0, 2.5, w-.15, w+.15)
        for sg in (-1, 1): f.q('madeira', [(u-.05, 2.46, k0+sg*3.0), (u+.05, 2.46, k0+sg*3.0), (u+.05, 3.72, k0), (u-.05, 3.72, k0)], (0, -1, 0)); [f.q('madeira', [(u+e*.05, 2.46, k0+sg*3.0), (u+e*.05, 2.60, k0+sg*3.0), (u+e*.05, 3.86, k0), (u+e*.05, 3.72, k0)], (e, 0, 0)) for e in (-1, 1)]
    for w in (k0-2.5, k0+2.5): f.caixa('madeira', -4.5, 4.5, 2.5, 2.64, w-.06, w+.06)
    f.caixa('madeira', -4.6, 4.6, 3.74, 3.88, k0-.06, k0+.06)
    for sg in (-1, 1):
        ps = [(0, 3.98), (3.35, 2.60)]; f.q('telha', [(-4.9, 3.98, k0), (4.9, 3.98, k0), (4.9, 2.60, k0+sg*3.35), (-4.9, 2.60, k0+sg*3.35)], (0, 1, .41*sg), uv=[(0, 0), (4.45, 0), (4.45, 1.647), (0, 1.647)], c=(.9, .86, .82)); f.q('madeira', [(-4.9, 3.93, k0), (4.9, 3.93, k0), (4.9, 2.55, k0+sg*3.35), (-4.9, 2.55, k0+sg*3.35)], (0, -1, -.41*sg), c=(.55, .5, .45)); f.caixa('telha', -4.9, 4.9, 2.53, 2.61, k0+sg*3.35-.01, k0+sg*3.35+.01, (.7, .65, .6), 'fb')
    f.caixa('telha', -4.9, 4.9, 3.94, 4.06, k0-.12, k0+.12, (.8, .76, .72), 'fbted')
    # churrasqueira de tijolo e pia, encostadas no fundo
    g = f.sub(-1.6, 0, k0-2.35); caixa_col(B_, 'churrasqueira', g, -1.3, 1.3, 0, 2.2, 0, .95); g.caixa('bloco', -1.3, -1.15, 0, 1.75, 0, .95); g.caixa('bloco', 1.15, 1.3, 0, 1.75, 0, .95); g.caixa('bloco', -1.15, 1.15, 0, .70, .0, .95, f='ft'); g.q('fuligem', [(-1.15, .705, .95), (1.15, .705, .95), (1.15, .705, .02), (-1.15, .705, .02)], (0, 1, 0)); g.q('fuligem', [(-1.15, .7, .02), (1.15, .7, .02), (1.15, 1.75, .02), (-1.15, 1.75, .02)], (0, 0, 1)); [g.q('fuligem', [(sg*1.148, .7, .02), (sg*1.148, .7, .9), (sg*1.148, 1.75, .9), (sg*1.148, 1.75, .02)], (-sg, 0, 0)) for sg in (-1, 1)]; g.caixa('bloco', -1.3, 1.3, 1.75, 2.0, 0, .95); g.q('fuligem', [(-.9, 1.76, .955), (.9, 1.76, .955), (.55, 2.0, .955), (-.6, 1.98, .955)], (0, 0, 1)); [g.caixa('bloco', a, b_, 2.0, 4.75, *z) for a, b_, z in ((-.36, .36, (.1, .70)),)]; g.caixa('fuligem', -.40, .40, 4.75, 4.83, .06, .74); [BM.tubo(mm, 'ferro', g.p(u, .98, .06), g.p(u, .98, .98), .006, (.10, .09, .08), 5) for u in np.arange(-1.05, 1.06, .07)]; [g.caixa('fuligem', a, a+.09, .705, .705+q, z, z+.08) for a, q, z in zip(r.uniform(-1, .95, 40), r.uniform(.03, .08, 40), r.uniform(.15, .8, 40))]
    g = f.sub(2.1, 0, k0-2.35); caixa_col(B_, 'pia', g, -1.1, 1.1, 0, .9, 0, .62); g.caixa('azulejo', -1.1, 1.1, 0, .82, 0, .58, (.80, .82, .80), 'fed'); g.caixa('cimento', -1.14, 1.14, .82, .88, 0, .64, (.8, .78, .75)); g.caixa('aluminio_', -.35, .35, .878, .884, .12, .52, (.34, .35, .36), 'ft'); g.caixa('azulejo', -1.1, 1.1, .88, 1.45, 0, .03, (.80, .82, .80), 'fted'); BM.tubo(mm, 'aluminio_', g.p(0, 1.05, .02), g.p(0, 1.05, .22), .013, (.6, .6, .6)); BM.tubo(mm, 'aluminio_', g.p(0, 1.05, .22), g.p(0, .98, .24), .011, (.6, .6, .6))
    # mesas de concreto: duas embaixo do quiosque, duas no terreiro
    def mesa(u, w, i): h_ = f.sub(u, 0, w); h_.caixa('concreto', -.85, .85, .70, .77, -.38, .38, con); h_.caixa('concreto', -.5, -.38, 0, .70, -.22, .22, con, 'fbed'); h_.caixa('concreto', .38, .5, 0, .70, -.22, .22, con, 'fbed'); [(h_.caixa('concreto', -.85, .85, .40, .46, *sorted((sg*.60, sg*.90)), con), [h_.caixa('concreto', q-.06, q+.06, 0, .40, *sorted((sg*.66, sg*.84)), con, 'fbed') for q in (-.5, .5)]) for sg in (-1, 1)]; caixa_col(B_, f'mesa_{i}', h_, -.85, .85, 0, .77, -.38, .38); [caixa_col(B_, f'banco_{i}_{sg}', h_, -.85, .85, 0, .46, *sorted((sg*.6, sg*.9))) for sg in (-1, 1)]
    [mesa(*q, i) for i, q in enumerate(((-2.3, k0+.9), (2.2, k0+.9), (-5.9, .9), (5.6, .6)))]
    # tambor de lixo, placa da regra, poste de lâmpada, pneu pintado na borda, banco de tora
    BM.torno(mm, np.array(f.p(4.9, 0, k0+2.9)), [(.0, .0), (.29, .0), (.29, .30), (.305, .31), (.29, .32), (.29, .58), (.305, .59), (.29, .60), (.29, .88), (.27, .88), (.27, .5), (0, .5)], (.06, .15, .30), 14); caixa_col(B_, 'tambor', f, 4.6, 5.2, 0, .9, k0+2.6, k0+3.2)
    g = f.sub(-5.4, 0, k0+2.9); [g.caixa('madeira', u-.04, u+.04, 0, 1.9, -.04, .04, f='fbed') for u in (-.55, .55)]; g.caixa('aluminio_', -.65, .65, 1.05, 1.95, .04, .06, (.70, .69, .62)); BM.NUM = 0; [BM.texto(g, t, a, 0, y, .064, c=cc) for t, a, y, cc in (('CHURRASQUEIRA', .085, 1.80, (.10, .22, .12)), ('RESERVE NA ADM', .055, 1.66, (.12, .12, .12)), ('SOM ATÉ 22H', .055, 1.54, (.12, .12, .12)), ('LEVE O SEU LIXO', .055, 1.42, (.12, .12, .12)), ('CARVÃO QUENTE NÃO VAI NO MATO', .038, 1.30, (.40, .06, .05)), ('PROIBIDO CAVALO', .045, 1.17, (.12, .12, .12)))]
    pl = f.sub(5.6, 0, 4.6); BM.tubo(mm, 'madeira', pl.p(0, -.1, 0), pl.p(0, 3.6, 0), .055); caixa_col(B_, 'poste_lampada', pl, -.06, .06, 0, 3.6, -.06, .06); A0 = pl.p(0, 3.5, 0)
    for alvo in (f.p(4., 2.75, k0+2.7), f.p(-4., 2.75, k0+2.7)):
        P = [A0*(1-t)+alvo*t-Y*(1.2*t*(1-t)) for t in np.linspace(0, 1, 13)]; [BM.tubo(mm, 'ferro', a, b_, .006, (.03, .03, .03), 4) for a, b_ in zip(P, P[1:])]
        for q in P[1:-1:2]: BM.torno(mm, q-Y*.04, [(.012, .03), (.028, -.01), (.030, -.04), (.016, -.065), (.0, -.072)], (1, 1, 1), 8, 'luz_quente'); LUZ[B_].append([round(float(z), 2) for z in q-Y*.08]+['lampada'])
    for i, t in enumerate(np.linspace(-7.2, 7.2, 13)):
        if abs(t) < 0: continue
        g = f.sub(t, 0, -7.7); an = np.linspace(0, math.pi, 9); cc = [(.62, .60, .55), (.45, .07, .05), (.08, .18, .36), (.55, .42, .08)][i % 4]; [g.q('plastico_', [(.30*math.cos(a), .30*math.sin(a), .09), (.30*math.cos(b_), .30*math.sin(b_), .09), (.30*math.cos(b_), .30*math.sin(b_), -.09), (.30*math.cos(a), .30*math.sin(a), -.09)], (math.cos((a+b_)/2), math.sin((a+b_)/2), 0), c=cc) for a, b_ in zip(an, an[1:])]; [g.q('plastico_', [(.17*math.cos(a), .17*math.sin(a), sg*.09), (.17*math.cos(b_), .17*math.sin(b_), sg*.09), (.30*math.cos(b_), .30*math.sin(b_), sg*.09), (.30*math.cos(a), .30*math.sin(a), sg*.09)], (0, 0, sg), c=np.array(cc)*.8) for a, b_ in zip(an, an[1:]) for sg in (-1, 1)]
    for u, w, gi in ((-6.6, 4.4, .5), (6.9, 3.0, -.7)): a, b_ = f.p(u-.8*math.cos(gi), .22, w-.8*math.sin(gi)), f.p(u+.8*math.cos(gi), .22, w+.8*math.sin(gi)); BM.tubo(mm, 'casca', a, b_, .21, (1, .95, .9), 12); d_ = (b_-a)/np.linalg.norm(b_-a); l_ = np.cross(d_, Y); [mm.tri('madeira', [o_]+[o_+.21*(l_*math.cos(t)+Y*math.sin(t)) for t in np.linspace(0, 2*math.pi, 13)], [sg*d_]*14, [(0, 0)]+[(.2*math.cos(t), .2*math.sin(t)) for t in np.linspace(0, 2*math.pi, 13)], [(1.1, 1., .85)]*14, [[0, j+1, j+2] if sg > 0 else [0, j+2, j+1] for j in range(12)]) for o_, sg in ((a, -1), (b_, 1))]
    PEC[B_].append(dict(tipo='churrasqueira', pos=[round(float(x), 3) for x in f.o], giro=round(math.degrees(math.atan2(f.n[0], f.n[2])) % 360, 2)))
MAT['aluminio_'] = (None, 1, (1, 1, 1), .4); MAT['plastico_'] = (None, 1, (1, 1, 1), .75)
def horta():
    """o terreno no fim da favelinha: horta de canteiro e galinheiro"""
    c = np.array(K.BIQ.exterior.coords)[:4]; ce = c.mean(0); t = (c[1]-c[0])/np.linalg.norm(c[1]-c[0]); f = F(novo('favelinha', 'predios', 'horta'), g3(*ce, K.HC+K.SOBEV), v3(np.array([-t[1], t[0]]))); Pl = novo('favelinha', 'mata', 'horta')
    for i, u in enumerate((-9, -6.6, -4.2, -1.8, .6)):
        f.caixa('terra', u-.6, u+.6, 0, .18, -7, 4, (.62, .60, .56), 'fbted'); [f.caixa('madeira', *q, 0, .22, *z, f='fbted') for q, z in (((u-.65, u-.6), (-7.05, 4.05)), ((u+.6, u+.65), (-7.05, 4.05)))]; caixa_col('favelinha', f'canteiro_{i}', f, u-.65, u+.65, 0, .22, -7, 4)
        for k, w in enumerate(np.arange(-6.6, 3.8, .62)): p = f.p(u+.25*(-1)**k, .18, w); (BM.moita if i % 2 == 0 else BM.espada)(Pl, p[0], p[2], 700+i*40+k, p[1], .42 if i % 2 == 0 else .55)
    g = f.sub(6.5, 0, -3.5); g.caixa('madeira', -2.2, 2.2, 0, .5, -.03, .03, f='fbted'); [g.caixa('madeira', u-.05, u+.05, 0, 2.0, w-.05, w+.05, f='fbed') for u in (-2.2, 0, 2.2) for w in (0, -3)]; [BM.tubo(f.m, 'aluminio_', g.p(a, .5, 0), g.p(a+.9 if a < 1.3 else 2.2, 1.95, 0), .005, (.45, .45, .43), 4) for a in np.arange(-2.2, 2.2, .14)]; [BM.tubo(f.m, 'aluminio_', g.p(a, .5, 0), g.p(max(-2.2, a-.9), 1.95, 0), .005, (.45, .45, .43), 4) for a in np.arange(-2.2, 2.2, .14)]; g.sub(2.2, 0, -3, 'a').parede('bloco', 0, 4.4, 0, 2.0, 0); [g.caixa('madeira', *q, 0, 1.2, -3, 0, f='fbted') for q in ((-2.23, -2.18), (2.18, 2.23))]; g.q('zinco', [(-2.5, 2.02, .3), (2.5, 2.02, .3), (2.5, 2.3, -3.3), (-2.5, 2.3, -3.3)], (0, 1, .1), c=(.8, .72, .66)); g.q('zinco', [(-2.5, 2.0, .3), (2.5, 2.0, .3), (2.5, 2.28, -3.3), (-2.5, 2.28, -3.3)], (0, -1, 0), c=(.5, .46, .42)); caixa_col('favelinha', 'galinheiro', g, -2.25, 2.25, 0, 2.2, -3, 0)
def mata():
    """mata de verdade: as árvores grandes são as do Catálogo, postas por lista; embaúba, jerivá, bananeira, moita e capim são nossos. Dentro é escuro e livre; na borda o mato fecha"""
    r = np.random.default_rng(7); ES = dict(embauba=[planta(lambda m, q=q: (BM.mamoeiro(m, 0, 0, [7.5, 9.5, 6.][q], 50+q), BM.mamoeiro(m, .5, .3, [5.5, 7., 4.5][q], 60+q))) for q in range(3)], jeriva=[planta(lambda m, q=q: BM.palmeira(m, 0, 0, [7.5, 9.5, 5.5][q], 70+q)) for q in range(3)], bananeira=[planta(lambda m, q=q: [BM.bananeira(m, x, z, h_, 80+q*5+i) for i, (x, z, h_) in enumerate(((0, 0, 2.9), (.9, .4, 2.2), (-.7, .7, 1.7), (.2, -.9, 2.4)))]) for q in range(3)], moita=[planta(lambda m, q=q: [BM.moita(m, x, z, 90+q*7+i, 0, e, [2, 1, 0][(i+q) % 3]) for i, (x, z, e) in enumerate(((0, 0, 1.6), (.6, .3, 1.2), (-.5, .5, 1.3), (.1, -.7, 1.1)))]) for q in range(4)], capim=[capim(q) for q in range(6)])
    seco = shapely.unary_union([K.pista.buffer(1.2), K.calc.buffer(.6), K.caixa.buffer(1.5), K.TR.buffer(8), K.LOT.buffer(1.), K.CAMPO.buffer(4), K.CAMV.buffer(1.), *[a.buffer(1.) for a in K.FAV], *[a.buffer(.6) for a in K.ATA], K.ADM.buffer(2.), *[b.buffer(.5) for b in K.BL], *[l['pol'].buffer(1.) for l in K.LOJ], *[d.buffer(.5) for d in K.dentro], K.EST.buffer(2.3), K.CHU.buffer(.3)]); longe = seco.buffer(2.6); jard = shapely.unary_union(K.BA+[K.anel]); morro = K.MORRO.union(K.BIQ); [shapely.prepare(q) for q in (seco, longe, jard, morro)]; n = 0; cont = collections.Counter(); usado = {}
    def alt(x, y): return min(hg(x, y), float(K.fundo_corte(np.array([x]), np.array([y]))[0])) if K.TR.distance(Point(x, y)) < 24 else hg(x, y)
    def livre(x, y, e, cl): c = (int(x//10), int(y//10)); return all((x-a)**2+(y-b_)**2 >= (max(e, e2) if cl == c2 else .8)**2 for dx in (-1, 0, 1) for dy in (-1, 0, 1) for a, b_, e2, c2 in usado.get((c[0]+dx, c[1]+dy), ()))
    def poe(tp, x, y, e, cl, **kw): usado.setdefault((int(x//10), int(y//10)), []).append((x, y, e, cl)); cont[tp] += 1
    for t in range(34000):          # copa alta
        x, y = r.uniform(K.X0+2, K.X1-2), r.uniform(K.Y0+2, K.Y1-2); j = shapely.contains_xy(jard, x, y); mo = shapely.contains_xy(morro, x, y); e = 11 if j else 5.6
        if shapely.contains_xy(longe, x, y) or mo and r.random() < .93 or not livre(x, y, e, 'copa'): continue
        q = r.random(); b = bl_de(x, y); h = alt(x, y); es = float(r.uniform(.88, 1.12)); gi = float(r.uniform(0, 360))
        if q < (.60 if not j else .75):
            p = r.choice(['adulta', 'larga', 'nova'], p=[.55, .30, .15] if not j else [.25, .5, .25]); ARV[b].append([f'sibipiruna-{p}', *[round(float(v), 2) for v in g3(x, y, h)], round(gi, 1), round(es, 2), int(j)]); poe(f'sibipiruna-{p}', x, y, e, 'copa')
        else: tp = 'embauba' if q < .80 and not j else 'jeriva'; v = int(r.integers(3)); OBJ[b]['mata'][f'{tp}_{n:04d}'] = (f'{tp}_{v}', ES[tp][v], g3(x, y, h), math.radians(gi), es*(1. if tp == 'jeriva' else 1.1)); poe(tp, x, y, e, 'copa'); n += 1
        if j or K.EST.distance(Point(x, y)) < 14: caixa_col(b, f'tronco_{len(OBJ[b]["colisao"]):04d}', F(None, g3(x, y, h), (0, 0, 1)), -.18, .18, 0, 3, -.18, .18)
    borda = longe.buffer(9); shapely.prepare(borda)
    for t in range(90000):          # borda fechada: bananeira, moita, capim. Miolo só com moita rala
        x, y = r.uniform(K.X0+2, K.X1-2), r.uniform(K.Y0+2, K.Y1-2); j = shapely.contains_xy(jard, x, y)
        if shapely.contains_xy(seco, x, y): continue
        nb = shapely.contains_xy(borda, x, y); q = r.random()
        if j: tp = 'capim' if q < .22 else 'moita' if q < .24 else None
        elif shapely.contains_xy(morro, x, y): tp = 'capim' if q < .12 else 'moita' if q < .14 else 'bananeira' if q < .146 else None
        elif nb: tp = 'moita' if q < .42 else 'bananeira' if q < .47 else 'capim' if q < .85 else None
        else: tp = 'moita' if q < .13 else 'capim' if q < .20 else 'bananeira' if q < .212 else None
        if not tp or not livre(x, y, dict(capim=.5, moita=1.7, bananeira=3.2)[tp], tp): continue
        b = bl_de(x, y); v = int(r.integers(len(ES[tp]))); OBJ[b]['mata'][f'{tp}_{n:05d}'] = (f'{tp}_{v}', ES[tp][v], g3(x, y, alt(x, y)), float(r.uniform(0, 6.28)), float(r.uniform(.8, 1.5) if tp != 'capim' else r.uniform(.5, .9) if j else r.uniform(.9, 2.2))); poe(tp, x, y, dict(capim=.5, moita=1.7, bananeira=3.2)[tp], tp); n += 1
    # cupinzeiro no gramado dos blocos
    for i in range(400):
        if cont['cupim'] >= 14: break
        x, y = r.uniform(-14, 155), r.uniform(-18, 203)
        if not shapely.contains_xy(jard, x, y) or shapely.contains_xy(seco.buffer(.4), x, y) or shapely.contains_xy(K.anel, x, y) or not livre(x, y, 14, 'cupim'): continue
        e = r.uniform(.7, 1.3); BM.torno(novo(bl_de(x, y), 'mata', 'cupinzeiro'), np.array(g3(x, y, hg(x, y))), [(.34*e, -.08), (.31*e, .10*e), (.27*e, .24*e), (.20*e, .38*e), (.11*e, .47*e), (.0, .50*e)], (.34, .17, .09), 11, 'terra'); poe('cupim', x, y, 14, 'cupim')
    print('mata', dict(cont))
def tinta():
    """faixa pintada, 6 mm acima do asfalto, acompanhando a rua"""
    def traco(l, d, s0, s1, larg, cor):
        for s in np.arange(s0, s1-.01, .5):
            q = [(min(s+.5, s1), d+larg/2), (s, d+larg/2), (s, d-larg/2), (min(s+.5, s1), d-larg/2)]; P = []
            for a, w in q: p0, p1 = (np.array(l.interpolate(a+e).coords[0]) for e in (-.2, .2)); t = (p1-p0)/np.linalg.norm(p1-p0); P.append((p0+p1)/2+np.array([-t[1], t[0]])*w)
            c = np.mean(P, 0)
            if not K.pista.contains(Point(c)): continue
            h = .82+.18*sorte(*map(float, c)); novo(bl_de(*c), 'pintura', 'faixas').q('pintura_'+cor, [g3(*p, hg(*p)+.006) for p in P], Y, c=(h, h, h))
    R_ = K.RUAS['Rua do Conjunto'][0]
    for s in np.arange(4, R_.length-12, 6): traco(R_, 0, s, s+2.5, .12, 'amarela')
    for x, l in ((-24, R_), (-140, R_), (62, R_), (-60, R_), (-100, R_), (-172, R_)):          # travessia
        s = l.project(l.intersection(LineString([(x, 0), (x, 200)])))
        for d in np.arange(-4.4, 4.5, .9): traco(l, d, s-1.6, s+1.6, .45, 'branca')
    A_ = K.AV
    for d in (-7.4, -4.2, 4.2, 7.4):
        for s in np.arange(2, A_.length-4, 7): traco(A_, d, s, s+3 if abs(d) < 7 else s+7, .12 if abs(d) < 7 else .2, 'branca')
    for d in (-1.35, 1.35): traco(A_, d, 0, A_.length, .1, 'branca')
def ponte_e_estacao():
    B = 'estacao'; m = novo(B, 'rua', 'guarda_corpo'); chd = shapely.unary_union([K.ponte, K.calc.difference(K.corte.difference(K.flat(K.eR, 9))), K.pista, K.bar]); vz = shapely.unary_union([K.corte.difference(chd), K.caixa.difference(K.ponte)]).buffer(-.02).buffer(.12); esc_ = shapely.unary_union([LineString([K.TR.offset_curve(d*l).interpolate(K.TR.offset_curve(d*l).project(Point(-157-d*l, 71))) for d in (8.45, 10.75)]).buffer(.7, cap_style=2) for l in (-1, 1)]); an = shapely.ops.linemerge(chd.boundary.intersection(vz).difference(esc_)); an = an.simplify(.02).intersection(K.TR.buffer(26))
    for l in (an.geoms if hasattr(an, 'geoms') else [an]):          # guarda-corpo onde a ponte dá no vazio
        for a, b_ in zip(l.coords, l.coords[1:]):
            a, b_ = np.array(a), np.array(b_); L_ = np.linalg.norm(b_-a)
            if L_ < .3: continue
            n = np.array([-(b_-a)[1], (b_-a)[0]])/L_; s = F(m, g3(*((a+b_)/2), max(float(K.alt_calc(np.array([q[0]]), np.array([q[1]]))[0]) for q in (a, b_))), v3(n)); s.caixa('concreto', -L_/2, L_/2, -.1, 1.15, -.09, .09, (.9, .88, .84)); s.caixa('ferro', -L_/2, L_/2, 1.95, 2.0, -.03, .03, (.08, .20, .22)); [s.caixa('ferro', u-.012, u+.012, 1.15, 1.97, -.012, .012, (.08, .20, .22), 'fbed') for u in np.arange(-L_/2+.1, L_/2, .14)]; caixa_col(B, f'guarda_{len(OBJ[B]["colisao"])}', s, -L_/2, L_/2, 0, 2, -.09, .09)
    # trilho e dormente
    m = novo(B, 'estacao', 'trilhos'); L_ = K.TR.length
    def pt(s, d): p0, p1 = (np.array(K.TR.interpolate(min(max(s+e, 0), L_)).coords[0]) for e in (-.5, .5)); t = (p1-p0)/np.linalg.norm(p1-p0); return (p0+p1)/2+np.array([-t[1], t[0]])*d, t
    for via in (-2.1, 2.1):
        for s in np.arange(.5, L_-.5, .62):
            p, t = pt(s, via)
            if -75 < p[1] < 350: F(m, g3(*p, K.TRILHO), v3(t)).caixa('concreto', -1.2, 1.2, .0, .14, -.12, .12, (.75, .73, .70), 'fbted')
        for r_ in (-.8, .8):
            for s in np.arange(0, L_-4, 4):
                a, _ = pt(s, via+r_); b_, _ = pt(s+4, via+r_); d = b_-a; le = np.linalg.norm(d); f = F(m, g3(*((a+b_)/2), K.TRILHO+.14), v3(d/le)); f.caixa('ferro', -.07, .07, 0, .03, -le/2, le/2, (.22, .13, .09), 'ted'); f.caixa('ferro', -.035, .035, .03, .16, -le/2, le/2, (.30, .24, .20), 'ed'); f.caixa('ferro', -.035, .035, .15, .16, -le/2, le/2, (.75, .76, .78), 't')
    # plataformas, cobertura, mezanino e escadas. s0 = ponta sul, s1 = ponta norte
    s0, s1 = K.TR.project(Point(-161, 16)), K.TR.project(Point(-157, 70)); PH = K.TRILHO+1.15; m = novo(B, 'estacao', 'plataformas'); co = novo(B, 'estacao', 'cobertura'); es = novo(B, 'estacao', 'escadas'); passo = 3.
    ss = np.linspace(s0, s1, int((s1-s0)/passo)+1)
    for lado in (-1, 1):
        for a, b_ in zip(ss, ss[1:]):
            q = lambda s, d: pt(s, d*lado)[0]; ca = lambda k, d0, d1, h, n, mm, c=(1, 1, 1): mm.q(k, [g3(*q(a, d0), h), g3(*q(b_, d0), h), g3(*q(b_, d1), h), g3(*q(a, d1), h)], n, c=c)
            ca('calcada', 3.75, 10.95, PH, Y, m); m.q('concreto', [g3(*q(a, 3.75), K.TRILHO), g3(*q(b_, 3.75), K.TRILHO), g3(*q(b_, 3.75), PH), g3(*q(a, 3.75), PH)], v3(q(a, 0)-q(a, 3.75)), c=(.8, .78, .74)); ca('pintura_amarela', 4.1, 4.45, PH+.004, Y, m)
            ca('zinco', 3.4, 10.9, PH+4.1, Y, co, (.8, .82, .84)); ca('zinco', 3.4, 10.9, PH+4.04, -Y, co, (.6, .62, .64)); co.q('ferro', [g3(*q(a, 3.4), PH+3.8), g3(*q(b_, 3.4), PH+3.8), g3(*q(b_, 3.4), PH+4.2), g3(*q(a, 3.4), PH+4.2)], v3(q(a, 0)-q(a, 3.4)), c=(.05, .22, .24))
            if round((a-s0)/passo) % 2 == 0: p, t = pt(a+.5, 8.6*lado); f = F(co, g3(*p, PH), v3(t)); f.caixa('ferro', -.11, .11, 0, 4.05, -.11, .11, (.05, .22, .24), 'fbed'); f.caixa('ferro', -2.6, 2.3, 3.85, 4.03, -.06, .06, (.05, .22, .24), 'fbts'); f.caixa('luz_fria', -1.2, 1.2, 3.78, 3.82, .3, .42, f='sfbed'); LUZ[B].append([round(float(x), 2) for x in f.p(0, 3.7, .36)]+['plataforma']); caixa_col(B, f'pilar_{len(OBJ[B]["colisao"])}', f, -.11, .11, 0, 4, -.11, .11)
        p, t = pt(s0, 7.35*lado); F(m, g3(*p, K.TRILHO), v3(-t)).caixa('concreto', -3.6, 3.6, 0, 1.15, -.1, 0, f='f')
        # escada: do mezanino (nível da rua) até a plataforma, 2,4 m de largura, encostada no muro
        hx = K.DECK+.15; n = round((hx-PH)/.17); sob = (hx-PH)/n; pis = .29; tp = K.TR.project(LineString([(-200, 71), (-120, 71)]).intersection(shapely.ops.substring(K.TR, 30, K.TR.length-30).offset_curve(9.6*lado)))+.12; 
        for j in range(n):
            y1 = hx-(j+1)*sob; extra = 1.5 if j == n//2 else 0; a = tp-(j*pis+(1.5 if j > n//2 else 0)); b_ = a-pis-extra
            if j == n-1: break
            q = [pt(a, 8.4*lado)[0], pt(a, 10.8*lado)[0], pt(b_, 10.8*lado)[0], pt(b_, 8.4*lado)[0]]; es.q('concreto', [g3(*x, y1) for x in q], Y, c=(.85, .84, .8)); es.q('concreto', [g3(*q[0], y1), g3(*q[1], y1), g3(*q[1], y1+sob), g3(*q[0], y1+sob)], v3(q[3]-q[0]), c=(.7, .69, .66)); es.q('pintura_amarela', [g3(*x, y1+.004) for x in (q[3]+(q[0]-q[3])*.0, q[2], q[2]+(q[1]-q[2])*(.04/np.linalg.norm(q[1]-q[2])), q[3]+(q[0]-q[3])*(.04/np.linalg.norm(q[0]-q[3])))], Y)
            for d0 in (8.4,): u0, u1 = pt(a, d0*lado)[0], pt(b_, d0*lado)[0]; [es.q('concreto', [g3(*u0, y1-.35), g3(*u1, y1-.35), g3(*u1, y1+.02), g3(*u0, y1+.02)], v3(sn*(q[0]-q[1])), c=(.8, .78, .74)) for sn in (1, -1)]; es.q('concreto', [g3(*x, y1-.35) for x in q], -Y, c=(.7, .68, .65)); [es.q('ferro', [g3(*u0, y1+h_+sob*.5), g3(*u1, y1+h_-sob*.5), g3(*u1, y1+h_+.05-sob*.5), g3(*u0, y1+h_+.05+sob*.5)], v3(sn*(q[0]-q[1])), c=(.6, .62, .62)) for sn in (1, -1) for h_ in (.55, .95)]
            q0 = F(None, g3(*np.mean(q, 0), 0), v3(q[3]-q[0])); caixa_col(B, f'escada_{lado}_{j:02d}', q0, -1.2, 1.2, y1-.35, y1, -(pis+extra)/2, (pis+extra)/2)
        ESC.append([tuple(pt(tp+1, 9.6*lado)[0])]+[tuple(pt(tp-x, 9.6*lado)[0]) for x in np.linspace(0, n*pis+1.5, 30)]+[tuple(pt(tp-n*pis-4, 9.0*lado)[0])])
    # casa da estação em cima da ponte: teto e letreiro; catraca e bilheteria são da Obra
    p, t = pt(K.TR.project(Point(-157, 78)), 0); H = K.DECK+.15; f = F(novo(B, 'estacao', 'casa'), g3(*p, H), v3(t)); [f.caixa('ferro', u-.12, u+.12, 0, 4.3, w-.12, w+.12, (.05, .22, .24), 'fbed') for u in (-10.6, -4, 4, 10.6) for w in (-6.2, 0, 4.9)]; f.caixa('zinco', -11.2, 11.2, 4.3, 4.45, -6.8, 5.6, (.8, .82, .84)); f.caixa('ferro', -11.25, 11.25, 4.05, 4.75, 5.55, 5.7, (.05, .22, .24)); f.q('placa', [(-7, 4.08, 5.71), (7, 4.08, 5.71), (7, 4.72, 5.71), (-7, 4.72, 5.71)], (0, 0, 1), uv=[(.02, 10.97/12), (.98, 10.97/12), (.98, 10.03/12), (.02, 10.03/12)]); [f.caixa('luz_fria', u-.6, u+.6, 4.22, 4.27, w-.06, w+.06, f='sfbed') for u in (-7, 0, 7) for w in (-3, 2.5)]; [LUZ[B].append([round(float(x), 2) for x in f.p(u, 4.1, w)]+['estacao']) for u in (-7, 0, 7) for w in (-3, 2.5)]; [caixa_col(B, f'casa_{u}_{w}', f, u-.12, u+.12, 0, 4.3, w-.12, w+.12) for u in (-10.6, -4, 4, 10.6) for w in (-6.2, 0, 4.9)]
ESC = []
def portarias():
    """provisório: volume da portaria, cancela e muro. Sai quando a Obra entregar"""
    for nome, (x, y), n, b, w in (('principal', K.D['portarias']['blocos_a'], (-1, .04), 'conjunto-entrada', 5), ('casas', K.D['portarias']['casas'], (1, 0), None, 3.5), ('adm', K.D['portarias']['adm'], (-.99, .14), None, 3.5)):
        b = b or (bl_de(211, 103.8) if nome == 'casas' else bl_de(95, 87.4)); xx = 210.5 if nome == 'casas' else x; yy = 87.38 if nome == 'adm' else float(K.eR.intersection(LineString([(xx, 0), (xx, 200)])).y) if nome == 'principal' else 103.9; h = hg(xx, yy); s = F(novo(b, 'provisorio', 'portaria_'+nome), g3(xx, yy, h), v3(n)); g = s.sub(-w-1.7, .15, 0); g.parede('reboco', -1.1, 1.1, 0, 2.7, 1.2, [(-.8, .8, 1., 2.1)], (.66, .62, .5)); g.janela(-.8, .8, 1., 2.1, 1.2, (.2, .2, .2), 2, .3, 2., None, True, .05, 2.5)
        for nm, u, z in (('e', -1.1, -1.2), ('t', 1.1, 1.2)): q = g.sub(u, 0, z, nm); q.parede('reboco', 0, 2.4, 0, 2.7, 0, [(.8, 1.6, 1. if nm == 'e' else 1., 2.1)], (.66, .62, .5)); q.janela(.8, 1.6, 1., 2.1, 0, (.2, .2, .2), 1, .4, .9, None, True)
        g.sub(1.1, 0, -1.2, 'a').parede('reboco', 0, 2.2, 0, 2.7, 0, [], (.66, .62, .5)); g.caixa('concreto', -1.5, 1.5, 2.7, 2.85, -1.6, 1.6, (.85, .83, .8)); caixa_col(b, 'guarita_'+nome, g, -1.1, 1.1, 0, 2.7, -1.2, 1.2)
        s.caixa('concreto', -w-3.2, w+2.2, 4.6, 5.3, -.6, .6, (.85, .83, .8)); s.q('placa', [(-w, 4.62, .61), (w, 4.62, .61), (w, 5.28, .61), (-w, 5.28, .61)], (0, 0, 1), uv=[(.1, 11.97/12), (.9, 11.97/12), (.9, 11.03/12), (.1, 11.03/12)]); s.caixa('concreto', w+1.5, w+2.0, .0, 4.6, -.25, .25, (.85, .83, .8), 'fbed'); s.caixa('concreto', -w-3.1, -w-2.85, .0, 4.6, -.25, .25, (.85, .83, .8), 'fbed'); s.caixa('ferro', -w-.35, -w-.1, .1, 1.15, .3, .6, (.6, .40, .05), 'fbted')
        L_ = 2*w-1
        for j in range(8): s.caixa('ferro', -w-.2+j*L_/8, -w-.2+(j+1)*L_/8, 1.02+j*.02, 1.10+j*.02, .42, .48, (.62, .62, .6) if j % 2 else (.5, .04, .03), 'fbts')
def casinhas():
    r = np.random.default_rng(5)
    for i, (p, h) in enumerate(zip(K.FAV, K.HF)):
        c = np.array(p.exterior.coords)[:4]; ce = c.mean(0); alvo = K.VIE.interpolate(K.VIE.project(Point(ce))); cand = [min(((K.VIE if q is None else q) for q in [None]+K.ATA), key=lambda l: l.distance(Point(ce)))][0]; al = np.array(cand.interpolate(cand.project(Point(ce))).coords[0]); j = max(range(4), key=lambda j: (lambda a, b_: (np.array([(b_-a)[1], -(b_-a)[0]])*(1 if np.array([(b_-a)[1], -(b_-a)[0]])@((a+b_)/2-ce) > 0 else -1)/np.linalg.norm(b_-a))@(al-ce))(c[j], c[(j+1) % 4])); a, b_ = c[j], c[(j+1) % 4]; L_ = float(np.linalg.norm(b_-a)); P_ = float(np.linalg.norm(c[(j+2) % 4]-b_)); mid = (a+b_)/2; n = np.array([(b_-a)[1], -(b_-a)[0]]); n = n/np.linalg.norm(n); n = n if n@(mid-ce) > 0 else -n; s = F(novo('favelinha', 'predios', f'casinha_{i:02d}'), g3(*mid, h+.1), v3(n)); an = 2 if r.random() < .38 else 1; k = r.choice(['bloco', 'bloco', 'bloco', 'chapisco', 'reboco']); cc = np.array(TINTA[r.integers(14)]) if k == 'reboco' else np.ones(3); hh = an*2.6; u = L_/2; fe = FERRO[r.integers(6)]; q = lambda j: sorte(i+.3, j*2.1)
        for a_ in range(an):
            y = a_*2.6; vs = ([(-u+.4, -u+1.2, y+.02, y+2.1)] if a_ == 0 else [])+[(u-1.5, u-.5, y+1.0, y+2.0)]; s.parede(k if a_ == 0 or q(3) < .5 else 'bloco', -u, u, y, y+2.6, 0, vs, cc if a_ == 0 or q(3) < .5 else (1, 1, 1)); s.janela(*vs[-1], 0, (.45, .45, .45), 2, q(a_+4), min(2.2, P_-.6), fe if q(a_+8) < .5 else None, None, y+.05, y+2.4)
            if a_ == 0: s.caixa('ferro', -u+.4, -u+1.2, .02, 2.1, -.1, -.07, np.array(FERRO[r.integers(6)])*1.8+.05, 'f')
        for uu, nm in ((-u, 'e'), (u, 't')): z = s.sub(uu, 0, -P_ if nm == 'e' else 0, nm); z.parede('bloco' if q(11) < .7 else 'chapisco', 0, P_, 0, hh, 0, [(P_*.4, P_*.4+.8, 1.1, 1.9)]); z.janela(P_*.4, P_*.4+.8, 1.1, 1.9, 0, (.4, .4, .4), 1, q(12), min(1.5, L_-.6), None, None, .05, 2.4)
        s.sub(u, 0, -P_, 'a').parede('bloco', 0, L_, 0, hh, 0)
        if q(20) < .55 or an == 2 and q(20) < .8: s.q('zinco', [(-u-.25, hh+.06, .4), (u+.25, hh+.06, .4), (u+.25, hh+.5, -P_-.25), (-u-.25, hh+.5, -P_-.25)], (0, 1, .1), c=np.array([1, .95, .9])*(.7+.3*q(21))); s.q('zinco', [(-u-.25, hh+.03, .4), (u+.25, hh+.03, .4), (u+.25, hh+.47, -P_-.25), (-u-.25, hh+.47, -P_-.25)], (0, -1, -.1), c=(.5, .48, .45)); [s.q('bloco', [(uu, hh, 0), (uu, hh, -P_), (uu, hh+.46, -P_), (uu, hh+.08, 0)], (nn, 0, 0)) for uu, nn in ((-u, -1), (u, 1))]; s.sub(u, hh, -P_, 'a').parede('bloco', 0, L_, 0, .46, 0)
        else: s.caixa('concreto', -u-.1, u+.1, hh, hh+.14, -P_-.1, .25, (.75, .73, .7)); [s.caixa('ferro', x-.006, x+.006, hh+.1, hh+.9+.4*q(x+30), w-.006, w+.006, (.2, .1, .06), 'fbed') for x in (-u+.1, -u+.2, u-.2, u-.1) for w in (-.1, -.2, -P_+.1, -P_+.2)]
        caixa_col('favelinha', f'casinha_{i:02d}', s, -u, u, -.2, hh+.2, -P_, 0)
def adm():
    predio_baixo('conjunto-blocos-a', 'adm', K.ADM, K.HADM+.12, (.62, .64, .56))
def predio_baixo(b, nome, pol, H, cor):
    c = np.array(pol.exterior.coords)[:4]; j = max(range(4), key=lambda j: np.linalg.norm(c[(j+1) % 4]-c[j])*10+((c[j]+c[(j+1) % 4])/2)[1]); a, b_ = c[j], c[(j+1) % 4]; ce = c.mean(0); L_ = np.linalg.norm(b_-a); mid = (a+b_)/2; n = (mid-ce)/np.linalg.norm(mid-ce); D_ = 2*np.linalg.norm(mid-ce); s = F(novo(b, 'predios', nome), g3(*mid, H), v3(n)); u = L_/2; vs = [(-1.1, 1.1, .0, 2.3), (-8, -5, 1., 2.2), (-4.4, -2, 1., 2.2), (2.4, 5, 1., 2.2), (6, 8.6, 1., 2.2)]; s.parede('reboco', -u, u, 0, 3.4, 0, vs, cor, pe=(.6, 'cimento', (.6, .62, .6))); [s.janela(*v, 0, (.5, .5, .5), 3, .2*i+.1, 3.5, (.08, .08, .08), None, .05, 2.8) for i, v in enumerate(vs[1:])]
    s.q('sala_parede', [(-u+.15, 0, -4), (u-.15, 0, -4), (u-.15, 2.9, -4), (-u+.15, 2.9, -4)], (0, 0, 1), c=(.6, .6, .54)) if False else None; s.sala(-1.4, 1.4, .02, 2.8, -.16, .2, 5, True); 
    for uu, nm in ((-u, 'e'), (u, 't')): s.sub(uu, 0, -D_ if nm == 'e' else 0, nm).parede('reboco', 0, D_, 0, 3.4, 0, [], np.array(cor)*.95)
    z = s.sub(u, 0, -D_, 'a'); z.parede('reboco', 0, L_, 0, 3.4, 0, [(3, 4.6, 1., 2.1), (12, 13.6, 1., 2.1)], np.array(cor)*.95); [z.janela(x, x+1.6, 1., 2.1, 0, (.5, .5, .5), 2, x/20, 3, (.08, .08, .08), None, .05, 2.8) for x in (3, 12)]; s.caixa('concreto', -u-.3, u+.3, 3.4, 3.55, -D_-.3, .6, (.8, .78, .74)); s.q('telha', [(-u-.3, 3.56, .6), (u+.3, 3.56, .6), (u+.3, 4.9, -D_/2), (-u-.3, 4.9, -D_/2)], (0, 1, .2), uv=[(0, 3.3), (9, 3.3), (9, 0), (0, 0)]); s.q('telha', [(-u-.3, 3.56, -D_-.3), (u+.3, 3.56, -D_-.3), (u+.3, 4.9, -D_/2), (-u-.3, 4.9, -D_/2)], (0, 1, -.2), uv=[(0, 3.3), (9, 3.3), (9, 0), (0, 0)]); [s.q('reboco', [(uu, 3.5, .5), (uu, 3.5, -D_-.2), (uu, 4.88, -D_/2), (uu, 4.88, -D_/2)], (nn, 0, 0), c=cor) for uu, nn in ((-u-.2, -1), (u+.2, 1))]; caixa_col(b, nome, s, -u, u, 0, 4, -D_, 0)
def pecas():
    d = donos()
    for l in K.linhas:
        for u, i in l['us']: sobrado(i, l, u, d[i])
    for l in K.LOJ: loja(l)
    adm(); postes(); tinta(); ponte_e_estacao(); portarias(); casinhas(); estradinha(); churrasqueira(); horta(); mata(); json.dump(ESC, open(E+'/escadas.json', 'w'))
