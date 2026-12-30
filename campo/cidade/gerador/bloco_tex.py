"""Texturas do bloco de quatro andares, todas por conta: placa pintada, concreto de escada, caco de cerâmica, fibrocimento e folhas. python3 bloco_tex.py SAIDA"""
import sys, numpy as np
sys.argv = [sys.argv[0], sys.argv[1]]
src = open(__file__.replace('bloco_tex', 'conjunto_tex')).read().split('# telha:')[0]; exec(src)
from scipy.spatial import cKDTree
an = lambda sx, sy: (lambda a: (a-a.mean())/a.std())(gaussian_filter(R.normal(size=(n, n)), (sy, sx), mode='wrap'))
# placa pintada, 5,2 m: tinta desbotada, escorrido que desce, remendo, lasca com concreto embaixo. Clara: a cor vem do vértice
esc = an(3, 90)+.6*an(1.5, 60); som = g(40); gr = g(1.2); lasca = sm(2.32, 2.46, .75*g(9)+.62*g(2.6)+.3*sm(.7, 1.6, g(60))*2); rem = sm(1.55, 1.62, g(34)); c0 = .80+.035*som+.012*gr+.02*g(8); c0 = c0*(1-.20*sm(.7, 2.6, esc))*(1-.10*sm(.6, 2., g(18)))
cor = C(1, 1, 1)*c0[..., None]; cor = mix(cor, C(.70, .71, .69), rem*.35); cor = mix(cor, C(.36, .35, .32)*(1+.1*gr)[..., None], lasca); linha = np.abs(g(55)+.10*g(7)+.03*g(2)); fis = sm(.016, .004, linha)*sm(-.1, .7, g(48)); cor = cor*(1-.55*fis)[..., None]
grava('placa_pintada', cor, .0005*gr+.0005*g(5)-.0016*lasca-.001*fis, .84+.05*g(6)+.08*lasca, 5.2)
# concreto de escada, 2,6 m: poro, mancha de água, junta de tábua da fôrma
tb = np.abs(yy*13-np.round(yy*13)); poro = sm(2.3, 2.6, g(1.6)); cor = C(.40, .385, .355)*(1+.07*g(1.2)+.11*g(26)+.05*g(7))[..., None]; cor = cor*(1-.38*sm(.4, 2.2, .7*an(5, 55)+.6*g(20)))[..., None]; cor = cor*(1-.25*sm(.035, .008, tb))[..., None]*(1-.6*poro)[..., None]; grava('escada', cor, .0009*gr+.0016*sm(.01, .05, tb)-.003*poro+.001*g(6), .88+.03*g(4), 2.6)
# caco de cerâmica, 2 m: vermelho, amarelo queimado, preto e branco encardido, rejunte grosso
p = R.random((330, 2)); P9 = np.concatenate([p+np.array([i, j]) for i in (-1, 0, 1) for j in (-1, 0, 1)]); d, i = cKDTree(P9).query(np.stack([xx.ravel(), yy.ravel()], 1), k=2); j = ((d[:, 1]-d[:, 0]).reshape(n, n)*2+.0012*g(3)); i = (i[:, 0] % 330).reshape(n, n); pal = np.array([(.30, .062, .040), (.27, .055, .038), (.34, .085, .05), (.42, .25, .09), (.045, .042, .04), (.46, .43, .37), (.29, .06, .04)])[R.integers(0, 7, 330)]*(.8+.4*R.random((330, 1))); b = sm(.006, .012, j); cor = mix(C(.20, .185, .16)*(1+.15*g(3))[..., None], pal[i], b)*(1-.35*sm(.3, 1.8, g(35)))[..., None]*(1+.05*g(1.5))[..., None]; inc = (R.random(330)-.5)[i]; grava('caco', cor, .004*b+.0012*inc*b+.0004*g(2), .42+.42*(1-b)+.18*sm(.2, 1.6, g(35)), 2.)
# fibrocimento velho, 3 m: cinza quase preto de fungo, claro onde a chuva lava
cor = mix(C(.150, .146, .135), C(.062, .061, .055), sm(-1.6, 1.8, .7*g(26)+.9*an(1.5, 160)+.25*g(3))); cor = mix(cor, C(.16, .17, .10), sm(1.5, 2.3, g(5)+.6*g(22))*.7)*(1+.08*gr)[..., None]; grava('fibro', cor, .0012*g(2)+.0008*gr, .93+.02*g(5), 3.)
# folhas com recorte: banana, palmeira, mamão, espada (2 x 2 na mesma imagem)
from PIL import ImageFilter
Q = 1024; A = Image.new('RGBA', (2*Q, 2*Q)); rr = np.random.default_rng(3)
def folha(poly, base, nerv, lar, ox, oy, extra=None):
    m = Image.new('L', (Q, Q)); d = ImageDraw.Draw(m); [d.polygon([tuple(q) for q in pl], fill=255) for pl in poly]; im = np.ones((Q, Q, 3))*np.array(base); f = gaussian_filter(rr.normal(size=(Q, Q)), 14); f /= f.std(); im *= (1+.10*f)[..., None]; L = Image.new('L', (Q, Q)); d = ImageDraw.Draw(L); [d.line([tuple(q) for q in l], fill=v, width=w) for l, w, v in nerv]; L = np.asarray(L.filter(ImageFilter.GaussianBlur(1.2)), float)/255; im = im*(1-L[..., None])+np.array(base)*np.array([1.9, 1.55, 1.5])*L[..., None]; e = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), float)/255; sec = np.clip((.80-e)*3, 0, 1)*np.clip(gaussian_filter(rr.normal(size=(Q, Q)), 30)*60+.2, 0, 1); im = im*(1-sec[..., None])+np.array((.30, .20, .07))*sec[..., None]; im = np.where(im <= .0031308, im*12.92, 1.055*np.clip(im, 0, 1)**(1/2.4)-.055); o = Image.fromarray((np.clip(im, 0, 1)*255).astype(np.uint8)).convert('RGBA'); cheio = o.copy(); o.putalpha(m); A.paste(o, (ox, oy))
# banana: ponta em cima, rasgada pelo vento
c = Q/2; lb = lambda t: 330*np.sin(np.pi*np.clip(t, 0, 1)**.72)**.55; T = np.linspace(.02, 1, 60); pol = []
for s in (-1, 1):
    k = 0
    while k < 59:
        q = int(rr.integers(4, 12)); a, b_ = T[k], T[min(59, k+q)]-(.014 if rr.random() < .6 else .004); ts = np.linspace(a, b_, 6); f = rr.uniform(4, 16); pol.append([(c, Q-20-a*980)]+[(c+s*lb(t), Q-20-t*980-60*(1-abs(2*(t-a)/(b_-a)-1))*0-46+(f if t == ts[0] else 0)) for t in ts]+[(c, Q-20-b_*980)]); k += q
folha(pol, (.075, .155, .030), [([(c, Q), (c, 20)], 16, 255)]+[([(c, Q-20-t*980), (c+s*340, Q-20-t*980-70)], 2, 90) for t in np.linspace(0, 1, 75) for s in (-1, 1)], 0, 0, 0)
# palmeira: pena
pol = []; ner = [([(c, Q), (c, 20)], 10, 255)]
for t in np.linspace(.08, .99, 44):
    for s in (-1, 1): L_ = 430*np.sin(np.pi*(t*.86+.10))**.8*rr.uniform(.9, 1.05); x0, y0 = c, Q-10-t*990; x1, y1 = c+s*L_*.93, y0-L_*.34+rr.uniform(-14, 14)+40; pol.append([(x0, y0-8), ((x0+x1)/2, (y0+y1)/2-13), (x1, y1), ((x0+x1)/2, (y0+y1)/2+11), (x0, y0+8)]); ner.append(([(x0, y0), (x1, y1)], 2, 120))
pol.append([(c-5, Q), (c-4, 10), (c+4, 10), (c+5, Q)]); folha(pol, (.060, .125, .030), ner, 0, Q, 0)
# mamão: folha de sete pontas
pol = []; ner = []; cx, cy = c, c+70
for a, L_ in ((-90, 480), (-128, 440), (-52, 440), (-166, 390), (-14, 390), (155, 300), (25, 300)):
    a = np.radians(a); u = np.array([np.cos(a), np.sin(a)]); v = np.array([-u[1], u[0]]); P0 = np.array([cx, cy]); pol.append([P0-v*26, P0+u*L_*.45-v*44, P0+u*L_*.62-v*104, P0+u*L_*.72-v*50, P0+u*L_*.84-v*60, P0+u*L_, P0+u*L_*.84+v*60, P0+u*L_*.72+v*50, P0+u*L_*.62+v*104, P0+u*L_*.45+v*44, P0+v*26]); ner.append(([tuple(P0), tuple(P0+u*L_)], 8, 230)); ner += [([tuple(P0+u*L_*k), tuple(P0+u*L_*(k+.16)+v*s*90)], 4, 150) for k in (.35, .5) for s in (-1, 1)]
pol.append([(cx+90*np.cos(a), cy+90*np.sin(a)) for a in np.linspace(0, 6.28, 20)]); folha(pol, (.085, .165, .035), ner, 0, 0, Q)
# espada-de-são-jorge: três lâminas listradas
pol = []; ner = []
for x, h, w in ((c-240, 800, 74), (c, 990, 86), (c+230, 720, 70)): pol.append([(x-w*.55, Q), (x-w, Q-h*.45), (x-w*.6, Q-h*.85), (x+6, Q-h), (x+w*.7, Q-h*.8), (x+w, Q-h*.4), (x+w*.55, Q)]); ner += [([(x-w, Q-h*t), (x, Q-h*t-rr.uniform(-16, 16)), (x+w, Q-h*t)], int(rr.integers(6, 15)), 70) for t in np.linspace(.04, .9, 24)]; ner += [([(x+s*w*.98, Q-h*.42), (x+s*w*.62, Q-h*.84)], 9, 255) for s in (-1, 1)]
folha(pol, (.055, .105, .040), ner, 0, Q, Q)
a = np.array(A); m = a[..., 3] > 0; from scipy.ndimage import distance_transform_edt; ix = distance_transform_edt(~m, return_distances=False, return_indices=True); a[..., :3] = a[ix[0], ix[1], :3]; Image.fromarray(a).resize((1024, 1024), Image.LANCZOS).save(S+'/T_conj_folhas.png')
