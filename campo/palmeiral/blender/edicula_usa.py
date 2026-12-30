# As paredes da edícula para o confere.py e as provas de uso do salão.
import numpy as np, edicula_med as E
def obra(caixa, par_furo, e): W, D, H, t = E.W, E.D, E.H, E.ES_; return [caixa('chão', -.2, W + .2, -t, D + .2, -.2, -.0016), caixa('chão do quintal', -.2, W + .2, -4, -t, -.2, -.02), caixa('laje', -.2, W + .2, -t, D + .2, H + .009, 2.7), caixa('parede esquerda', -.2, -e, -t, D + .2, 0, H), caixa('parede direita', W + e, W + .2, -t, D + .2, 0, H), caixa('parede do fundo', 0, W, D + e, D + .2, 0, H)] + par_furo('parede da frente', 'x', 0, W, -t, -e, sorted([E.JF, (E.PF[0], E.PF[1], 0, E.PF[2])]), 0, H)
CHUMBADO = 'janela batente estante_de_esmalte paleta_na_parede bancada quadro_de_servicos espelho_da_parede cartaz gancheira calha eletrica placa forro rodape arame estrado mesa_de_unha'.split()
PAR = [('janela', 'vidro_janela'), ('calha', 'aceso_tubo'), ('calha', 'forro'), ('eletrica', 'forro'), ('rodape', 'batente'), ('rodape', 'estrado'), ('rodape', 'bancada'), ('eletrica', 'rodape'), ('cortininha', 'arame'), ('arame', 'bancada'), ('anel_de_luz', 'aceso_anel'), ('cabine_uv', 'aceso_uv'), ('estante_de_esmalte', 'rodape')]
FORA = ('parede', 'fachada', 'chao', 'fora_quintal')
def uso(o, v, L, C, G, giro, caixa, cruza, nu):
    R = []; ok = lambda t, c, d='': R.append((t, bool(c), d)); raso = lambda x: x.b[2] < .035
    def livre(t, x0, x1, y0, y1, fora=(), z0=.04, z1=1.75): q = caixa('uso', x0, x1, y0, y1, z0, z1); s = [x.nome for x in o if nu(x.nome) not in fora and not raso(x) and cruza(q, x) is not None]; ok(t, not s, ', '.join(s))
    q = L['mexe']['porta']; x = C('porta', *G['X_porta'], giro('porta', 0), 'mexe'); bate = set()
    for g in np.linspace(0, q['abre'], 24)[1:]: x.poe(giro('porta', g)); bate |= {f'{y.nome} a {g:.0f} graus' for y in o if nu(y.nome) not in ('porta', 'batente') and (cruza(x, y) or 0) > 3}
    ok(f'porta abre os {abs(q["abre"])} graus', not bate, ', '.join(sorted(bate)[:4])); livre('60 cm na frente da bancada, entre a mesa e ela', .62, 1.9, 1.38, 2.00, ('toalha_da_mesa', 'cortininha', 'cortininha_barra')); livre('quem senta na mesa tem 40 cm de joelho', 1.24, 1.38, .34, .74, ('poltrona_da_cliente', 'toalha_da_mesa'), .10, .60)
    import cv2; from scipy.ndimage import distance_transform_edt, label
    r = .01; im = np.zeros((int(3.2 / r), int(3.7 / r)), np.uint8); oy = .5
    for x in o:
        if x.nome in ('chão', 'chão do quintal', 'laje') or raso(x) or x.a[2] > 1.8: continue
        if x.nome == 'porta': x = C('porta', *G['X_porta'], giro('porta', q['abre']), 'mexe')
        t = x.v[x.t]; s = (t[:, :, 2].min(1) < 1.8) & (t[:, :, 2].max(1) > .04); [cv2.fillConvexPoly(im, np.round((p[:, :2] + [0, oy]) / r).astype(np.int32), 1) for p in t[s]]
        if x.tipo == 'obra': cv2.rectangle(im, tuple(int(round(z / r)) for z in x.a[:2] + [0, oy]), tuple(int(round(z / r)) for z in x.b[:2] + [0, oy]), 1, -1)
    dt = distance_transform_edt(im == 0) * r; cv2.imwrite('/tmp/n/planta.png', 255 - im[::-1] * 200)
    def rota(t, A, B, pede):
        larg = 0; pt = lambda l, k: set(np.unique(l[int((k[2] + oy) / r):int((k[3] + oy) / r), int(k[0] / r):int(k[1] / r)])) - {0}
        for w in np.arange(.30, 1.6, .01):
            lb, _ = label(dt >= w / 2)
            if pt(lb, A) & pt(lb, B): larg = w
            else: break
        ok(f'{t} (pede {pede * 100:.0f} cm)', larg >= pede - 1e-6, f'{larg * 100:.0f} cm no ponto mais estreito')
    P = (2.60, 2.90, -.45, -.30); rota('do quintal à cadeira da cliente', P, (2.1, 2.3, .55, .75), .60); rota('do quintal à bancada', P, (1.2, 1.7, 1.60, 1.75), .60); rota('do quintal à poltrona do pé', P, (2.25, 2.6, 1.45, 1.6), .45)
    return R
