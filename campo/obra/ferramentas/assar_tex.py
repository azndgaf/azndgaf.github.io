#!/usr/bin/env python3
"""Assa as camadas de material a partir das fotos CC0 que já estão em paulista/assets (Poly Haven e ambientCG).
Uso: python3 assar_tex.py PASTA_DO_JOGO   -> ../tex/c00.webp (cor) e ../tex/n00.webp (R,G = normal OpenGL; B = rugosidade)
As camadas marcadas com 1 saem com a cor média igualada (luz linear média 0,25, cor quase neutra): quem dá a cor é o prédio."""
import sys, os, json, cv2, numpy as np
J = sys.argv[1]; S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tex')
# nome, pasta, metros que a foto cobre na parede, neutra?, saturação que sobra
C = [('reboco','tex/reboco',3.0,1,.25), ('concreto','tex/concreto',3.0,1,.35), ('pastilha','acg/vidro_fachada',.8,1,.12), ('marmore_xadrez','acg/pastilha',2.4,0,1),
     ('granito','tex/granito',2.4,1,.5), ('porta_enrolar','acg/porta_enrolar',2.0,1,.2), ('metal','tex/metal',.9,1,.35), ('asfalto','tex/asfalto',2.6,1,.6),
     ('cimento','tex/concreto_piso',2.6,1,.3), ('placa','tex/calcada',2.4,1,.5), ('paralelepipedo','tex/paralelepipedo',1.5,1,.7), ('casca','tex/casca',1.2,0,.8),
     ('zinco','tex/porta_aco',2.0,1,.2), ('folhagem','tex/folhagem',2.0,0,1)]
lin = lambda a: np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4)
sr = lambda a: np.where(a <= .0031308, a*12.92, 1.055*np.power(np.maximum(a,1e-9), 1/2.4)-.055)
def le(p):
    for e in ('.webp', '.jpg'):
        if os.path.exists(p+e): return cv2.resize(cv2.imread(p+e), (1024,1024), interpolation=cv2.INTER_AREA)
lista = []
for i, (n, d, m, neutra, sat) in enumerate(C):
    p = f'{J}/assets/{d}/'; c = lin(le(p+'cor').astype(np.float32)/255)
    if neutra:
        # tira a mancha larga da foto (é ela que denuncia a repetição) e iguala a média
        y = c.mean(2, keepdims=True); c = y + (c-y)*sat
        b = np.dstack([cv2.blur(cv2.copyMakeBorder(c[...,k],256,256,256,256,cv2.BORDER_WRAP),(257,257))[256:-256,256:-256] for k in range(3)])
        c = c/(b*.75+c.mean((0,1))*.25); c = c/c.mean((0,1))*.25
    cv2.imwrite(f'{S}/c{i:02d}.webp', (sr(np.clip(c,0,1))*255+.5).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 86])
    nr = le(p+'normal'); arm = le(p+'arm'); r = arm[...,1] if arm is not None else le(p+'rugosidade')[...,1]
    o = np.dstack([r, nr[...,1], nr[...,2]])       # BGR: B = rugosidade, G = normal y, R = normal x
    cv2.imwrite(f'{S}/n{i:02d}.webp', o, [cv2.IMWRITE_WEBP_QUALITY, 88])
    lista.append({'nome': n, 'origem': d, 'metros': m}); print(i, n, 'rug media', r.mean()/255)
json.dump(lista, open(f'{S}/camadas.json','w'), ensure_ascii=False, indent=1)
