# Cara de dor: escreve no editor, em cima da animação do rosto de cada um, o susto do golpe, a dor que vem em ondas e o rosto de quem apagou.
# AS_<q>_dor, 10 s: 0 a 1,5 susto (olho aperta em 60 ms, boca abre); 1,5 a 7,5 três ondas iguais de 2 s (dá para repetir); 7,5 a 9 volta ao normal. AS_<q>_apagado: parado.
import bisect, math, unreal as X
E = X.EditorAssetLibrary; AL = X.AnimationLibrary; FT = X.RawCurveTrackTypes.RCT_FLOAT; ONDA, FIM, VOLTOU = 1.5, 7.5, 9.
# músculo: (no susto, no vale da onda, no pico da onda). No pico ele cerra o dente e prende o ar; no vale solta o ar pela boca
DOR = dict(eyeBlink=(1., .34, .96), eyeSquintInner=(.95, .60, .95), eyeCheekRaise=(.95, .50, .95), eyeLidPress=(.8, 0., .55), browDown=(.95, .70, 1.), browLateral=(.75, .70, .9), browRaiseIn=(.30, .55, .30), noseWrinkle=(.65, .25, .70), noseWrinkleUpper=(.50, .20, .55), noseNasolabialDeepen=(.85, .55, .9), noseNostrilDilate=(.8, .6, .4), mouthUpperLipRaise=(.55, .25, .62), mouthStretch=(.80, .35, .80), mouthLowerLipDepress=(.70, .30, .66), mouthCornerPull=(.20, .10, .28), mouthCornerDepress=(.10, .35, .15), jawClench=(0., 0., .9), neckStretch=(.75, .30, .85), neckMastoidContract=(.6, .3, .7))
MEIO = dict(jawOpen=(.58, .24, .045))                    # sem lado
sv = lambda t: 0. if t <= 0 else 1. if t >= 1 else t*t*(3-2*t)
def peso(t, v):
    a, b, c = v
    if t < ONDA: k = sv(t/.065); d = sv((t-.38)/(ONDA-.38)); return k*(a+(b-a)*d), k
    g = .5-.5*math.cos((min(t, FIM)-ONDA)*math.pi); g = g**.8; s = 1-sv((t-FIM)/(VOLTOU-FIM)); return (b+(c-b)*g)*s, s
def poe(ro, nome, L):
    n = 'CTRL_expressions_'+nome
    if AL.does_curve_exist(ro, n, FT): AL.remove_curve(ro, n, False)
    AL.add_curve(ro, n, FT, False); AL.add_float_curve_keys(ro, n, [a for a, _ in L], [float(b) for _, b in L])
def faz(q, D='/Game/Gente/Anima/AS_%s_'):
    o = D % q+'rosto'; src = E.load_asset(o); r = {}
    for n in ('dor', 'apagado'):
        c = D % q+n; ro = E.load_asset(c) if E.does_asset_exist(c) else E.duplicate_asset(o, c); T = [i/60. for i in range(601)]
        def velha(nome):
            try: ts, vs = AL.get_float_keys(src, 'CTRL_expressions_'+nome)
            except Exception: return lambda t: 0.
            P = list(zip(ts, vs)); ts_ = [x for x, _ in P]
            def le(t):
                if not P: return 0.
                k = min(len(P)-1, bisect.bisect_left(ts_, t)); return P[k][1]
            return le
        if n == 'dor':
            for m, v in DOR.items():
                for l, f in (('L', 1.), ('R', .88)):     # um lado puxa mais que o outro
                    w = velha(m+l); poe(ro, m+l, [(t, max(0., min(1., w(t)*(1-peso(t, v)[1])+peso(t, v)[0]*(f if m[:3] != 'eye' else 1.)))) for t in T])
            for m, v in MEIO.items(): poe(ro, m, [(t, peso(t, v)[0]) for t in T])
        else:
            for l, f in (('L', .74), ('R', .66)):
                poe(ro, 'eyeBlink'+l, [(0., f), (10., f)])
                for m, v in (('eyeLookLeft', 0.), ('eyeLookRight', 0.), ('eyeLookDown', 0.), ('eyeLookUp', .22), ('eyeCheekRaise', 0.), ('browLateral', 0.), ('noseNostrilDilate', 0.), ('eyeRelax', .5)): poe(ro, m+l, [(0., v), (10., v)])
            poe(ro, 'jawOpen', [(0., .17), (10., .17)])
        r[n] = E.save_loaded_asset(ro)
    return r
