import numpy as np; from sdf import *; from ruido import *; from scipy import ndimage as nd
from tintas import C, mix, cheio, poeira, plast, metal, riscos, PO, trama
OLEO = C(.018, .012, .007)
def suja(c, r, E, f=1., sem=400):
    w, ao, nw = E['w'], E['ao'], E['nw']; g = np.clip(sg(-.3, 1.6, fbm(w, .05, sem, 5) + 1.2 * (1 - ao) + .8 * E['conc'])[:] * .75 * f, 0, .95); c = mix(c, OLEO, g * .8); d = np.clip(sg(.1, .9, nw[:, 2]) * (.45 + .25 * fbm(w, .03, sem + 1, 5)) * f, 0, .85); c = mix(c, C(.20, .165, .12), d * .7); return c, np.clip(r + .25 * d + .15 * g, .1, .97)
def pele(q, E):
    m = q['mat']; p, w, nw, ao = E['p'], E['w'], E['nw'], E['ao']; N = len(p); x, y, z = p.T; Z = np.zeros(N, 'f4')
    if m == 'ferro_fundido': n = fbm(w, .0022, 410, 4); c = cheio(p, (.115, .108, .10)) * (1 + .12 * n)[:, None]; f = sg(-.2, 1.2, fbm(w, .03, 411, 5)); c = mix(c, C(.17, .075, .036), f * .75); c, r = suja(c, np.full(N, .72, 'f4'), E); return c, .16 * n + .2 * f * fbm(w, .003, 412, 2), r, .35 * (1 - f)
    if m == 'aluminio': n = fbm(w, .0016, 413, 4); c = cheio(p, (.48, .48, .47)) * (1 + .08 * n)[:, None]; ox = celula(w, .006, 414); o = sg(.22, .10, ox[:, 0]) * (ox[:, 2] > .6); c = mix(c, C(.62, .60, .55), o * .5); c, r = suja(c, np.full(N, .48, 'f4'), E, .85, 415); return c, .10 * n + .08 * o, r, np.clip(.85 - 1.2 * (r - .48), .1, .9)
    if m in ('plastico_motor', 'borracha_motor', 'plastico_azul', 'plastico_claro'):
        c, h, r, me = plast(E, dict(plastico_motor=(.032, .032, .033), borracha_motor=(.024, .024, .024), plastico_azul=(.03, .10, .42), plastico_claro=(.6, .58, .5))[m], gr=.0010, fg=.03, rug=.55 if m != 'borracha_motor' else .72, po=.5, gasto=.2, sem=416); c, r = suja(c, r, E, .8, 417); return c, h, r, me
    if m == 'fita_preta': s = np.sin((x * .7 + y + z * .5) / .0035); c = cheio(p, (.018, .018, .018)); c, r = suja(c, np.full(N, .45, 'f4') + .1 * s, E, .8, 418); return c, .22 * np.abs(s), r, Z
    if m == 'cabo_vela': c = cheio(p, (.055, .11, .30)); c, r = suja(c, np.full(N, .5, 'f4'), E, .7, 419); return c, Z, r, Z
    if m in ('cabo_vermelho', 'cabo_preto'): c = cheio(p, (.45, .02, .015) if 'verm' in m else (.02, .02, .02)); c, r = suja(c, np.full(N, .45, 'f4'), E, .7, 420); return c, Z, r, Z
    if m == 'aco_motor' : c, h, r, me = metal(E, (.40, .39, .37), .42, .6, 421); f = sg(0, 1.4, fbm(w, .012, 422, 5)); c = mix(c, C(.19, .085, .035), f * .7); return c, h, np.clip(r + .3 * f, .2, .95), me * (1 - f)
    if m == 'chumbo': c, h, r, me = metal(E, (.38, .38, .40), .5, .2, 423); f = sg(-.4, .7, fbm(w, .006, 424, 5)); c = mix(c, mix(cheio(p, (.62, .70, .66)), C(.20, .52, .45), sg(-1, 1, fbm(w, .003, 425, 3))), f * .9); return c, .5 * f * np.abs(fbm(w, .0014, 426, 3)), np.clip(r + .4 * f, .3, .97), me * (1 - f)
    if m == 'bateria': c, h, r, me = plast(E, (.030, .030, .032), gr=.0012, fg=.02, rug=.45, po=.5, gasto=.1, sem=427); po_ = np.exp(-((L_(w[:, 0] + .31, 0 * x) / .03) ** 2)) * sg(.3, 1.2, fbm(w, .008, 428, 5)) * (nw[:, 2] > .4); c = mix(c, C(.60, .68, .63), po_ * .8); return c, h + .3 * po_, r + .3 * po_, me
    if m == 'radiador':
        al = np.abs(w[:, 2] - .560) < .150; f = np.abs(np.sin(w[:, 2] / .0011)); c = cheio(p, (.034, .034, .035)); r = np.full(N, .55, 'f4'); c = mix(c, C(.28, .275, .265) * .8, al * (.35 + .4 * f)); tu = al & (np.abs(((w[:, 2] / .010) % 1) - .5) < .16); c = mix(c, C(.20, .19, .18), tu * .8); bz = celula(w, .012, 430); b = sg(.16, .10, bz[:, 0]) * (bz[:, 2] > .75) * al * (nw[:, 1] < -.3); c = mix(c, C(.10, .075, .03), b); c, r = suja(c, r, E, .6, 431); return c, .35 * f * al + .3 * b, r, .5 * al * (1 - b)
    if m == 'agua_rosa' or m == 'agua_azul': ni = (.735 if 'rosa' in m else .650); c = cheio(p, (.60, .53, .37)); li = sg(ni + .0015, ni - .0015, w[:, 2] + .001 * fbm(w, .02, 432, 2)); c = mix(c, C(.56, .13, .16) if 'rosa' in m else C(.08, .22, .48), li * .75); c, r = suja(c, np.full(N, .38, 'f4'), E, .45, 433); return c, .03 * fbm(w, .004, 434, 2), r, Z
    if m == 'servo': pr = (w[:, 1] > -1.09); c = np.where(pr[:, None], C(.022, .022, .023), C(.36, .35, .33)); c = np.where(((w[:, 2] > .752) & ~pr)[:, None], C(.58, .50, .34), c).astype('f4'); f = sg(.6, 1.4, fbm(w, .02, 435, 5)) * pr; c = mix(c, C(.20, .085, .035), f); c, r = suja(c, np.full(N, .38, 'f4'), E, .6, 436); return c, .04 * fbm(w, .002, 437, 2) + .1 * f, r, np.where(pr, .1, .5 * (w[:, 2] < .752)).astype('f4')
    if m == 'amarelo': return cheio(p, (.72, .46, .02)), Z, np.full(N, .4, 'f4'), Z
    if m == 'manta': n = fbm(w, .0022, 438, 4); c = cheio(p, (.075, .070, .064)) * (1 + .3 * n)[:, None]; ras = sg(1.2, 1.5, fbm(w, .05, 439, 5)); c = mix(c, C(.42, .33, .17), ras); c, r = suja(c, np.full(N, .95, 'f4'), E, .4, 440); return c, .4 * n - .8 * ras, r, Z
    if m == 'feltro_mala': n1 = fbm(p, .0011, 441, 3, .8); c = cheio(p, (.034, .034, .037)) * (1 + .45 * np.clip(n1, -1.4, 2))[:, None]; k = celula(p, .005, 442); fi = sg(.15, .06, k[:, 0]) * (k[:, 2] > .5); c = mix(c, C(.20, .18, .16), fi * .5); te = sg(.3, 1.6, fbm(w, .05, 443, 6)) * sg(.75, .4, w[:, 2]); c = mix(c, C(.20, .15, .10), te * .5); fl = sg(.10, .05, k[:, 1] - k[:, 0]) * (k[:, 2] < .08); c = mix(c, C(.02, .30, .13), fl * .8); return mix(c, PO, .5 * poeira(E, .5, 444)), .32 * n1, np.full(N, .97, 'f4'), Z
    if m == 'maleta':
        c, h, r, me = plast(E, (.16, .27, .245), gr=.0016, fg=.05, rug=.45, po=.5, gasto=0, sem=445); b = z < -.062; c = mix(c, C(.50, .45, .35), b * 1.); ga = sg(.22, .5, E['conv'] * sg(-.5, .8, fbm(p, .012, 446, 4))); c = mix(c, C(.42, .33, .22), ga); k = riscos(p, E['n'], [((0, .1, 0), (.12, .01, .08), 40)], 447); c = mix(c, c * 1.5 + .06, k * .7); return c, h - .1 * ga, r + .25 * ga, me
    if m in ('papelao_pardo',): v = np.sin(x / .0021); c = cheio(p, (.40, .265, .145)) * (1 + .04 * v + .06 * fbm(w, .04, 448, 4))[:, None]; ga = sg(.2, .5, E['conv'] * sg(-.5, .8, fbm(p, .01, 449, 4))); return mix(c, C(.52, .38, .24), ga), .05 * v, np.full(N, .88, 'f4'), Z
    if m.startswith('retalho'):
        ax = np.argmax(np.abs(E['n']), 1); a = np.where(ax == 0, y, x); b = np.where(ax == 2, y, z); H_, up, fn, i, j = trama(a, b, .0007, 15)
        if 'flor' in m: c = cheio(p, (.70, .60, .50)); k = celula(p, .026, 450); fl = sg(.30, .26, k[:, 0]); c = mix(c, np.where((k[:, 2] > .5)[:, None], C(.62, .06, .14), C(.85, .42, .06)), fl); c = mix(c, C(.90, .75, .15), sg(.10, .08, k[:, 0])); fo = sg(.38, .36, k[:, 0]) * (1 - fl) * (fbm(p, .008, 451, 2) > .2); c = mix(c, C(.08, .25, .09), fo)
        elif 'listra' in m: c = np.where((np.abs(((x / .016) % 1) - .5) < .22)[:, None], C(.72, .68, .60), C(.05, .11, .32)).astype('f4')
        else: c = cheio(p, (.06, .28, .33))
        return c * ((.8 + .3 * fn) * (.45 + .55 * ao))[:, None], .12 * H_ + .1 * fbm(p, .006, 452, 3), np.full(N, .92, 'f4'), Z
    if m == 'triangulo': l = L_(x, y); c = cheio(p, (.62, .02, .012)); k = np.abs(((x / .004) % 1) - .5) + np.abs(((y / .004) % 1) - .5); c = c * (.7 + .5 * (k > .5))[:, None]; return mix(c, PO, .35 * sg(-1, 1, fbm(w, .04, 453, 4))), .1 * k, np.full(N, .30, 'f4'), Z
    if m == 'lata': import tintas_fora as tf; q = dict(q); return tf.lata(q, E)
    if m == 'preto_fosco': return plast(E, (.012, .012, .012), rug=.85, po=1.2, gasto=0, sem=454)
    return None
