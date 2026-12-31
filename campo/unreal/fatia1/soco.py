# Soco em primeira pessoa, mão nua. Golpe portado de gelatina/src/soco.js: sai da guarda, recua um tico, acelera, encosta, para no corpo e volta.
# Quem apanha: física nos ossos de cima com músculo puxando para a pose viva (Physical Animation). Nada de animação pronta.
# Conta em cm. Câmera: (frente, direita, cima). Corpo: x esquerda dele, y frente, z cima.
import json, math, os, random
import unreal as U
import arma_v9 as A
from sangue import Sangue
from arma_v9 import so, me, ve, pt, cr, tam, un, qm, qi, qv, qe, quadro, mistura, entre, suave, base
OMBRO, OLHO = A.OMBRO, A.OLHO
GUARDA = {-1: ((28.5, -11.5, -18.), (.60, .30, .74), (.50, -.80, -.10)), 1: ((22., 12.5, -18.5), (.52, -.30, .80), (.45, .82, -.10))}      # punho, para onde o nó aponta, para onde o dorso olha
BAIXO = {-1: ((20., -20., -58.), (.8, .1, -.5), (.2, -.9, 0)), 1: ((18., 20., -58.), (.8, -.1, -.5), (.2, .9, 0))}
TEMPO = dict(jab=.095, direto=.125, cruzado=.165); MASSA = dict(jab=1.7, direto=2.9, cruzado=3.1); VOLTA = dict(jab=.22, direto=.30, cruzado=.30); ALCANCE = 88.
# massa de cada parte, kg (corpo de 76), e músculo: (força, freio) da junta. O pescoço amolece no golpe e volta
KG = dict(head=5.2, neck_02=.9, neck_01=1.1, spine_05=7., spine_04=7., spine_03=6., spine_02=5., spine_01=5., pelvis=9., upperarm_l=2.1, upperarm_r=2.1, lowerarm_l=1.3, lowerarm_r=1.3, hand_l=.45, hand_r=.45, clavicle_l=1.2, clavicle_r=1.2, thigh_l=7.6, thigh_r=7.6, calf_l=3.3, calf_r=3.3, foot_l=1., foot_r=1.)
MUSCULO = dict(spine=(950., 48.), neck=(560., 34.), head=(440., 28.), upperarm=(300., 20.), lowerarm=(260., 18.), hand=(300., 20.), clavicle=(700., 34.))
SOM = {k: ['/Game/Gente/Som/S_soco_%s%d' % (k, i+1) for i in range(n)] for k, n in (('carne', 3), ('osso', 2))}                                                 # nome -> caminho do som, quando existir
def punho_fechado(M):                                    # cada dedo dobra na junta certa; o polegar deita por cima do indicador e do médio
    R = M.R; f = un(M.dH); n = un(me(M.dor, ve(f, pt(M.dor, f)))); eixo = un(cr(f, ve(n, -1))); rad = un(me(M.rad, so(ve(f, pt(M.rad, f)), ve(n, pt(M.rad, n))))); F = {}
    for d, T in dict(index=(82, 186, 256), middle=(86, 190, 260), ring=(88, 192, 262), pinky=(86, 188, 256)).items():
        for i in range(3):
            o = '%s_0%d' % (d, i+1); p = R[o][0]; q = R['%s_0%d' % (d, i+2)][0] if i < 2 else so(p, me(p, R[d+'_02'][0])); u = un(me(q, p)); a = math.atan2(-pt(u, n), pt(u, f)); lado = pt(u, rad)
            g = qe(eixo, math.radians(T[i])-a); F[o] = qm(qm(qe(un(cr(rad, qv(g, u))), math.asin(max(-1, min(1, lado)))*.7), g), R[o][1])
    for i, v in enumerate(((.80, -.42, .30), (.52, -.62, -.52), (.02, -.25, -.95))):
        o = 'thumb_0%d' % (i+1); p = R[o][0]; q = R['thumb_0%d' % (i+2)][0] if i < 2 else so(p, me(p, R['thumb_02'][0])); u = un(me(q, p)); alvo = un(so(so(ve(f, v[0]), ve(n, v[1])), ve(rad, v[2]))); F[o] = qm(entre(u, alvo), R[o][1])
    M.punho = F; M.QH = qi(quadro(f, n)); M.no = tam(me(R['middle_01'][0], R['hand'][0]))+1.6
JUNTAS = {'spine_02': ('pelvis', (22., 22., 12.)), 'spine_04': ('spine_02', (18., 18., 25.)), 'neck_01': ('spine_04', (30., 30., 35.)), 'head': ('neck_01', (34., 34., 45.)), 'clavicle*': ('spine_04', (14., 14., 10.)), 'upperarm*': ('clavicle*', (85., 85., 60.)), 'lowerarm*': ('upperarm*', (65., 65., 50.)), 'hand*': ('lowerarm*', (50., 50., 30.)), 'thigh*': ('pelvis', (70., 70., 35.)), 'calf*': ('thigh*', (70., 70., 15.)), 'foot*': ('calf*', (30., 30., 20.)), 'ball*': ('foot*', (25., 25., 10.))}      # osso: (pai, graus de balanço, balanço e torção em volta da pose viva)
# onde o rosto machuca, de gelatina/src/rosto.js, nas medidas do ELE 2 (corpo em repouso, cm): sempre em cima do osso, nunca ao acaso. (lugar, alcance, quanto incha em cm)
ZONA = dict(nariz=((0, 12.3, 167.4), 2.7, 0.), supE=((2.7, 10.4, 173.9), 2.5, 0.), supD=((-2.7, 10.4, 173.9), 2.5, 0.), macaE=((4.6, 8.6, 168.9), 2.6, .30), macaD=((-4.6, 8.6, 168.9), 2.6, .30), boca=((0, 11.4, 164.3), 2.6, 0.), queixo=((0, 10.4, 161.), 2.4, .08), mandE=((5.6, 5.6, 162.8), 3., .28), mandD=((-5.6, 5.6, 162.8), 3., .28), testa=((0, 10.8, 177.), 3.6, .14))
# quanto cada parte aguenta, em joules somados (gelatina/src/rosto.js, acertado pela folha do Designer): até encher; e em que ponto dela abre
CHEIO = dict(nariz=97., boca=95., supE=115., supD=115.); ABRE = dict(nariz=.30, boca=.50, supE=.60, supD=.60); PARTES = ('nariz', 'boca', 'supE', 'supD')
class Carne:                                             # marca e balanço do rosto: o material só desenha, a conta é aqui
    dor = False                                          # enquanto a cara de dor toca, a pálpebra inchada espera
    def __init__(s, rosto, q='ELE_2'):
        s.f = rosto; s.Z = zonas(q); s.mi = [rosto.create_dynamic_material_instance(i) for i in range(rosto.get_num_materials()) if rosto.get_material(i) and 'Face_Skin' in rosto.get_material(i).get_name()]; s.E = {}; s.v = [None]*6; s.H = FORMA.get(q); s.resiste = {}; s.talho = []; s.desvio = [0., 0.]; s.t = s.nasce = 0.; s.afunda = None; s.mole = A.Mola(8.5, .17, 3); s.dorme = True; s.abriu = {}; s.corre = dict.fromkeys(PARTES, 0.); s.roxo = dict.fromkeys(PARTES, 0.); s.corte = dict.fromkeys(PARTES, 0.); s.lado = [1., 1.]; s.torto = 0.; s.torto_alvo = 0.; s.olho = (0, 0); s.anima = None; s.velho = {}; s.estala = False
        T = U.Transform(); i = rosto.get_bone_index('head'); n = 'head'
        while i >= 0: T = U.MathLibrary.compose_transforms(T, rosto.get_ref_pose_transform(i)); n = str(rosto.get_parent_bone(n)); i = rosto.get_bone_index(n) if n not in ('None', '') else -1
        s.rep = T; U.log('SOCO: rosto com %d peles, cabeca em repouso %s' % (len(s.mi), [round(x, 1) for x in T.translation.to_tuple()]))
    def local(s, P): return U.MathLibrary.transform_location(s.rep, U.MathLibrary.inverse_transform_location(s.f.get_socket_transform('head'), P)).to_tuple()
    def herda(s, v):                                     # o motor trocou a peça do rosto: a cara continua contando a briga
        for k in ('E', 'v', 't', 'nasce', 'abriu', 'corre', 'roxo', 'corte', 'lado', 'torto', 'torto_alvo', 'resiste', 'talho', 'desvio'): setattr(s, k, getattr(v, k))
        s.dorme = v.dorme and not v.E
    def mundo(s, p): return U.MathLibrary.transform_location(s.f.get_socket_transform('head'), U.MathLibrary.inverse_transform_location(s.rep, U.Vector(*p)))
    def raio(s, p):                                      # quanto o ponto está para dentro do rosto, em cm, na forma medida dele
        H = s.H; x, y = p[0], p[1]-H['yc']; i = max(0., min(len(H['r'])-1.001, (p[2]-H['z0'])/H['dz'])); k = (math.degrees(math.atan2(x, y)) % 360)/4; a, b = int(i), int(k) % 90; u, v = i-a, k-int(k); r = H['r']; return A.mi(A.mi(r[a][b], r[a][(b+1) % 90], v), A.mi(r[a+1][b], r[a+1][(b+1) % 90], v), u)-math.hypot(x, y)
    def encosta(s, P, D, F, lado):                       # anda com o punho pelo caminho dele até tocar a pele: o cruzado chega pela lateral, o direto de frente
        if not s.H: return None
        T = lambda v: U.MathLibrary.transform_direction(s.rep, U.MathLibrary.inverse_transform_direction(s.f.get_socket_transform('head'), v)).to_tuple(); d = T(D); f = T(F); p = so(s.local(P), ve(f, 5. if lado else .5)); ant = None
        for i in range(56):
            q = so(p, ve(d, -20.+i*.6)); r = s.raio(q)
            if r >= 0: return s.mundo(q if ant is None else so(q, ve(d, -.6*r/max(.01, r-ant))))
            ant = r
        return None
    def normal(s, p):
        g = [s.raio(so(p, e))-s.raio(me(p, e)) for e in ((.5, 0, 0), (0, .5, 0), (0, 0, .5))]; return un(ve(g, -1))
    def leva(s, P, D, J, E, tipo='direto'):
        p = s.local(P); w = sorted(((math.exp(-(tam(me(p, c))/(2.5+r*.35))**2), n) for n, (c, r, _) in s.Z.items()), reverse=True); soma = max(1., sum(x for x, _ in w[:3])); s.dorme = False
        if E < 4.:                                       # toque: a carne mexe, nada se soma para corte nem para quebrar
            F = J/14.; s.afunda = (s.t, D*(1.5*F), s.Z[w[0][1]][0] if w[0][0] > .12 else p); s.mole.chuta(*(x*70*F for x in D.to_tuple())); return w[0][1] if w[0][0] > .12 else 'cranio'
        for x, n in w[:3]:
            if x >= .12: s.E[n] = s.E.get(n, 0.)+E*x/soma
        if p[1] > 1.:                                    # a marca fica onde a mão pegou; bateu a menos de 2 cm de outra, soma nela
            k = min((q for q in s.v if q), key=lambda q: tam(me(q['p'], p)), default=None); inc = s.Z[w[0][1]][2] if w[0][0] > .12 else .10
            if k and tam(me(k['p'], p)) < 2.: g = E/(k['e']+E); k['p'] = so(ve(k['p'], 1-g), ve(p, g)); k['e'] += E; k['inc'] = max(k['inc'], inc)
            else: k = dict(f=0., i=0., p=p, e=E, inc=inc, r=dict(jab=4.2, direto=6., cruzado=8.5).get(tipo, 6.)); s.v[next((i for i, q in enumerate(s.v) if q is None), min(range(6), key=lambda i: (s.v[i] or dict(e=0))['e']))] = k
        s.soma(w, soma, E, p, D, tipo)
        s.nasce = s.nasce or s.t; F = min(1.2, J/14.); z = s.Z[w[0][1]][0] if w[0][0] > .12 else p; s.afunda = (s.t, D*(1.5*F), z); s.mole.chuta(*(x*70*F for x in D.to_tuple())); s.mole.v[2] += 9*F; return w[0][1] if w[0][0] > .12 else 'cranio'      # nuca e lado da cabeça: balança, mas não marca o rosto
    def pancada(s, n):                                   # o queixo bate o lábio no dente; a maçã incha o olho do mesmo lado
        e = s.E.get(n, 0.)+(.35*sum(s.E.get(k, 0.) for k in ('mandE', 'mandD', 'queixo')) if n == 'boca' else 0.); return min(1., e/CHEIO[n])
    def passou(s, n, c):                                 # cada um nasce com a sua resistência em cada lugar; cada pancada gasta um pouco dela. Sem dado a cada soco
        if n not in s.resiste: s.resiste[n] = max(.18, min(1.9, -math.log(max(.001, random.random()))))
        s.resiste[n] += math.log(1-min(.95, c)); return s.resiste[n] <= 0
    def soma(s, w, soma, E, p, D, tipo='direto'):
        perto = {n: x/soma for x, n in w}; ant = s.pancada('nariz'); d = U.MathLibrary.transform_direction(s.rep, U.MathLibrary.inverse_transform_direction(s.f.get_socket_transform('head'), D))
        for n in PARTES:
            if n in s.abriu: s.corre[n] = min(1., s.corre[n]+.05*perto[n])      # bateu de novo onde já sangra: solta mais
            elif perto[n] > .34 and s.passou(n, min(1.2, E/62.)*dict(nariz=.75, boca=.42, supE=.62, supD=.62)[n]*perto[n]*dict(jab=.85, direto=1., cruzado=1.25 if n[:3] == 'sup' else .9).get(tipo, 1.)):
                s.abriu[n] = s.t; i = dict(nariz=0, boca=1).get(n)
                if n[:3] == 'sup': j = int(n == 'supD'); s.desvio[j] = max(-.5, min(.8, (abs(p[0])-abs(s.Z[n][0][0]))*.6))      # o talho abre no pedaço da sobrancelha que levou
                if i is not None: s.lado[i] = 1. if p[0] > 0 else -1.
                U.log('SOCO: abriu %s aos %.0f J' % (n, s.E.get(n, 0.)))
        for n, q in dict(macaE=.34, macaD=.34, testa=.16, queixo=.12).items():      # osso logo embaixo da pele: abre no ponto da batida
            if perto.get(n, 0) < .30: continue
            ja = next((t for t in s.talho if t['n'] == n), None)
            if ja: ja['alvo'] = min(1., ja['alvo']+.12*E/60.); ja['corre'] = min(1., ja['corre']+.04); continue
            if len(s.talho) < 2 and s.passou(n, min(1.2, E/62.)*q*perto[n]*dict(jab=.8, direto=1., cruzado=1.35).get(tipo, 1.)):
                N = s.normal(p); T = un(cr(N, (0, 0, 1.))); Z = un(cr(T, N)); a = random.uniform(-.3, .3)+(.95 if tipo == 'cruzado' else .25)*(1 if p[0] > 0 else -1); s.talho.append(dict(n=n, p=p, d=so(ve(T, math.cos(a)), ve(Z, math.sin(a))), l=random.uniform(.55, .8) if tipo != 'cruzado' else random.uniform(.75, 1.1), t=s.t, alvo=.55, a=0., corre=0.)); U.log('SOCO: cortou %s com %s' % (n, tipo))
        lado = perto['nariz'] > .25 and abs(d.x) > .15; en = E*perto['nariz']*(1.25 if tipo == 'cruzado' else 1.)
        if not s.torto_alvo and lado and s.passou('osso', .8/(1+math.exp(-(en/62.-1)*6))): s.torto_alvo = 1. if d.x > 0 else -1.; s.E['nariz'] = max(s.E['nariz'], 80.); s.abriu.setdefault('nariz', s.t); s.estala = True; U.log('SOCO: quebrou o nariz para %s' % ('esquerda' if d.x > 0 else 'direita'))
    def ferida(s, dt, vet):
        ult = max([s.t-t for t in s.abriu.values()]+[0.]); q = lambda n: tuple(n[k] for k in PARTES)
        for n in PARTES:
            p = s.pancada(n); s.roxo[n] += (p**1.15-s.roxo[n])*(1-math.exp(-dt/5.))
            if n not in s.abriu: continue
            c = s.corre[n]; fim = min(1., .45+.55*max(0., p-ABRE[n])/(1-ABRE[n])+(.3 if n == 'nariz' and s.torto_alvo else 0.)); g = s.t-s.abriu[n]
            s.corte[n] += (min(1., .45+.55*max(0., p-ABRE[n])/(1-ABRE[n]))-s.corte[n])*(1-math.exp(-dt/.05))
            if c < fim and g > (.25 if n == 'nariz' else .5): s.corre[n] = min(fim, c+dt*(.13 if c < .4 else .022)*(1.8 if n == 'nariz' and s.torto_alvo else 1.))      # demora meio segundo para encher, desce ligeiro e vai parando
        for i, z in enumerate(s.talho):
            z['a'] += (z['alvo']-z['a'])*(1-math.exp(-dt/.05)); g = s.t-z['t']
            if g > .7: z['corre'] = min(max(z['corre'], .35+.6*z['alvo']), z['corre']+dt*(.10 if z['corre'] < .35 else .02))
            vet['Talho'+'AB'[i]] = U.LinearColor(*z['p'], z['a']); vet['TalhoD'+'AB'[i]] = U.LinearColor(*z['d'], z['l'])
        vet['TalhoC'] = U.LinearColor(*[z['corre'] for z in s.talho]+[0.]*(4-len(s.talho)))
        s.torto += (s.torto_alvo-s.torto)*(1-math.exp(-dt/.018)); V4 = lambda t: U.LinearColor(*t); h = s.f.get_socket_transform('head'); x = U.MathLibrary.transform_direction(h, U.MathLibrary.inverse_transform_direction(s.rep, U.Vector(1, 0, 0)))*s.torto
        vet['FerA'] = V4((max(0., min(1., (ult-60)/600.)), s.corte['boca'], s.corte['supE'], s.corte['supD'])); vet['FerB'] = V4(q(s.corre)); vet['FerR'] = V4(q(s.roxo)); vet['FerL'] = V4((s.lado[0], s.lado[1], s.desvio[0], s.desvio[1])); vet['NarizV'] = V4((x.x, x.y, x.z, 0))
        g = lambda l: min(1., s.roxo['sup'+l]+.45*min(1., s.E.get('maca'+l, 0.)/110.)); o = tuple(2 if g(l) > .72 else 1 if g(l) > .34 else 0 for l in 'ED'); o = (2, 2) if o in ((1, 2), (2, 1)) else o
        if o != s.olho and s.anima and not s.dor:                      # a pálpebra incha em dois graus: troca a animação do rosto no mesmo instante
            a = pega(s.anima+'_e%dd%d' % o)
            if a: s.olho = o; t = s.f.get_position(); s.f.play_animation(a, True); s.f.set_position(t, False); U.log('SOCO: olho inchado %s' % (o,))
    def passo(s, dt):
        if s.dorme: return
        s.t += dt; n = max(1, math.ceil(dt/.004)); [s.mole.passo(dt/n) for _ in range(n)]; vet = {}; FF, II = [0.]*6, [0.]*6; V = lambda t: U.LinearColor(t[0], t[1], t[2], 0)
        for i, k in enumerate(s.v):
            if not k: continue
            e = k['e']; k['f'] += (1-math.exp(-e/30.)-k['f'])*(1-math.exp(-dt*7.)); k['i'] += (min(1., e/130.)*k['inc']-k['i'])*(1-math.exp(-dt/5.)); FF[i], II[i] = k['f'], k['i']; vet['Golpe'+'ABCGHK'[i]] = U.LinearColor(*k['p'], k['r'])      # vermelho já no primeiro soco firme; o inchaço vem depois
        a = 0.
        if s.afunda: t0, d, z = s.afunda; u = s.t-t0; a = (1-math.exp(-u/.007))*math.exp(-u/.055); vet['SocaP'] = V(z); vet['SocaD'] = V((d*a).to_tuple())
        if a < .004 and s.afunda and s.t-s.afunda[0] > .3: s.afunda = None; vet['SocaD'] = V((0, 0, 0))
        vet['Mole'] = V(tuple(max(-1.1, min(1.1, x)) for x in s.mole.x)); vet['GolpeF'], vet['GolpeI'], vet['GolpeF2'], vet['GolpeI2'] = V(FF[:3]), V(II[:3]), V(FF[3:]), V(II[3:]); rx = max(0., min(1., (s.t-s.nasce-6)/30.)); s.ferida(dt, vet); vet = {k: v for k, v in vet.items() if s.velho.get(k) != v.to_tuple()}; s.velho.update({k: v.to_tuple() for k, v in vet.items()})
        for m in s.mi:
            for k, v in vet.items(): m.set_vector_parameter_value('Pele '+k, v)
            m.set_scalar_parameter_value('Pele Roxo', rx)
FORMA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rosto_forma.json')))      # raio do rosto em volta do eixo, medido na malha de cada um
# as medidas de cada rosto (Olho, Nariz, Boca, Queixo, ponta do nariz), as mesmas da pele: os lugares do ELE 2 escorregam para o rosto de cada um
REGUA = dict(ELE_2=(171.85, 166.78, 164.65, 160.3, 13.04), ELE_3=(165.74, 160.73, 159.2, 152.9, 13.27))
def zonas(q):
    a, b = REGUA['ELE_2'], REGUA.get(q, REGUA['ELE_2'])
    def z(v):
        if v >= a[0]: return b[0]+v-a[0]
        for i in range(3):
            if v >= a[i+1]: return b[i+1]+(v-a[i+1])*(b[i]-b[i+1])/(a[i]-a[i+1])
        return b[3]+v-a[3]
    return {n: ((c[0], c[1]+b[4]-a[4], z(c[2])), r, i) for n, (c, r, i) in ZONA.items()}
# o caminho da mão, do Movimento (movimento/soco.json): olho parado, x frente, y esquerda, z cima, em mm; aqui vira (frente, direita, cima) em cm
def curvas():
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'movimento', 'soco.json'), encoding='utf8')); r = {}
    for n, g in d['golpes'].items(): r[n] = dict(t=[q[0] for q in g['errou']['quadros']], p=[(q[1][0]/10, -q[1][1]/10, q[1][2]/10) for q in g['errou']['quadros']], T=g['contato_s'], v=g['velocidade_no_contato_m_s'], ms=[x/1000 for x in g['depois_do_contato']['ms']], anda=[x/10 for x in g['depois_do_contato']['anda_mm']]); TEMPO[n], VOLTA[n] = g['contato_s'], g['volta_s']
    return r
def le(T, V, t):
    if t >= T[-1]: return V[-1]
    i = max(0, next(k for k, x in enumerate(T) if x > t)-1); u = (t-T[i])/(T[i+1]-T[i]); a, b = V[i], V[i+1]; return tuple(A.mi(x, y, max(0, u)) for x, y in zip(a, b)) if isinstance(a, tuple) else A.mi(a, b, max(0, u))
SOBE, SEGURA, TROCA, TOCA, VOLTAG, RESPIRA = .40, 2.4, .6, 3.6, 1.1, 1.2      # os tempos de reage.py
ZERA = ('GolpeA','GolpeB','GolpeC','GolpeF','GolpeI','SocaP','SocaD','Mole','FerA','FerB','FerR','FerL','NarizV','GolpeG','GolpeH','GolpeK','GolpeF2','GolpeI2','TalhoA','TalhoB','TalhoDA','TalhoDB','TalhoC')      # os parâmetros da pancada na pele: zerados quando a pessoa volta nova
GUARDADO = {}
def pega(n):                                              # cada arquivo se carrega uma vez só: carregar no meio do golpe engasga
    if n not in GUARDADO: GUARDADO[n] = U.load_asset(n)
    return GUARDADO[n]
class Alvo:                                              # quem apanha
    guia = (); frouxo = (); ferido = None; fraco = ()                            # bala.py: o que o tiro fez, e o braço que não obedece mais
    tiro = lambda s: bool(s.ferido and s.ferido.n and s.rg and len(s.rg['m'])+(s.rg['m'] == 'c') > 1 or s.ferido and s.ferido.cai is not None)
    def __init__(s, w, a, corpo, rosto, q='ELE_2'):
        s.w, s.a, s.b, s.f = w, a, corpo, rosto; s.q = q; s.rg = None; s.vai = None; s.t = 9.; s.peso = 0.; s.no_chao = None; s.levou = 0.; b = corpo
        b.set_collision_enabled(U.CollisionEnabled.QUERY_AND_PHYSICS); b.set_collision_object_type(U.CollisionChannel.ECC_PHYSICS_BODY); b.set_collision_response_to_all_channels(U.CollisionResponseType.ECR_IGNORE); b.set_collision_response_to_channel(U.CollisionChannel.ECC_WORLD_STATIC, U.CollisionResponseType.ECR_BLOCK)
        n = [str(b.get_bone_name(i)) for i in range(b.get_num_bones())]; s.ossos = [o for o in KG if o in n]
        for o in s.ossos: b.set_mass_override_in_kg(o, KG[o], True)
        s.pa = a.call_method('AddComponentByClass', args=(U.PhysicalAnimationComponent, False, U.Transform(), False)); s.pa.set_skeletal_mesh_component(b); s.musculo(1., 1.)
        [pega('/Game/Gente/Anima/AS_%s_%s' % (q, n)) for n in ('reage_n', 'reage_e', 'reage_d', 'reage_b', 'reage_c', 'reage_pl', 'reage_pr', 'reage_al', 'reage_ar', 'solto', 'dor', 'apagado')+tuple('rosto_e%dd%d' % o for o in ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1), (2, 2)))]
        s.juntas(); rosto.set_tick_group(U.TickingGroup.TG_POST_PHYSICS); rosto.add_tick_prerequisite_component(b); s.carne = Carne(rosto, q); s.sg = Sangue(w, a, corpo); s.pinga = 0.; s.aquece = .5; s.nuca = 1.; b.set_enable_gravity(False); b.set_all_bodies_below_simulate_physics('spine_01', True, True); b.set_all_bodies_below_physics_blend_weight('spine_01', 0., False, True)      # o rosto copia o pescoço depois da física, no mesmo quadro
    def herda(s, v): s.carne.herda(v.carne); s.sg.herda(v.sg); s.levou = v.levou; s.vai = v.vai or ((0., v.rg['m']) if v.rg else None)
    def juntas(s):                                       # o esqueleto de física veio de outro corpo (braço de 23,8 cm): solta as juntas dele e faz uma nova em cada osso, no lugar certo
        I = U.ConstraintInstanceBlueprintLibrary; L, F, LF = U.AngularConstraintMotion.ACM_LIMITED, U.AngularConstraintMotion.ACM_FREE, U.LinearConstraintMotion.LCM_FREE; s.J = {}
        for c in s.b.get_constraints(True): I.set_orientation_drive_slerp(c, False); I.set_angular_velocity_drive_slerp(c, False); I.set_linear_limits(c, LF, LF, LF, 0.); I.set_angular_limits(c, F, 0., F, 0., F, 0.)
        for o, (pai, g) in JUNTAS.items():
            for l in (('_l', '_r') if '*' in o else ('',)):
                a, p = o.replace('*', l), pai.replace('*', l); c = s.a.call_method('AddComponentByClass', args=(U.PhysicsConstraintComponent, True, U.Transform(location=s.b.get_socket_location(a), rotation=s.b.get_socket_rotation(a)), False)); c.set_world_location(s.b.get_socket_location(a), False, True)
                c.set_disable_collision(True); c.set_angular_swing1_limit(L, g[0]); c.set_angular_swing2_limit(L, g[1]); c.set_angular_twist_limit(L, g[2]); c.set_constrained_components(s.b, a, s.b, p); s.J[a] = c
    def solta_braco(s, solta):                           # as juntas foram medidas na pose parada: com a mão no rosto o cotovelo dobra muito mais que aquilo
        L = U.AngularConstraintMotion.ACM_FREE if solta else U.AngularConstraintMotion.ACM_LIMITED
        for o in ('clavicle*', 'upperarm*', 'hand*'):              # o cotovelo nunca solta: bala.py já dá a ele a dobra de gente
            g = JUNTAS[o][1]
            for l in '_l', '_r': c = s.J[o.replace('*', l)]; c.set_angular_swing1_limit(L, g[0]); c.set_angular_swing2_limit(L, g[1]); c.set_angular_twist_limit(L, g[2])
    def toca(s, m, pos):                                 # a reação de reage.py: a pose muda na hora, o músculo é que leva o braço
        a = pega('/Game/Gente/Anima/AS_%s_reage_%s' % (s.q, m))
        if not a: return
        s.b.play_animation(a, False); s.b.set_position(pos, False); s.rg or (s.solta_braco(True), s.musculo(1., s.nuca)); s.rg = dict(m=m, t=pos)
    def reage(s, m):
        r = s.rg
        if r is None: s.toca(m, .02); return
        t = r['t']; sai = SOBE+SEGURA+TROCA+TOCA
        if t > sai: k = 1-suave((t-sai)/VOLTAG); t = SOBE*next(i/40 for i in range(41) if suave(i/40) >= k-.01)
        elif t > SOBE: t = SOBE+(t-SOBE) % RESPIRA
        if (m == 'b') != (r['m'] == 'b'): t = min(t, SOBE*.6)
        s.toca(m, t)
    def onde_doi(s):
        c = s.carne; p = {n: c.E.get(n, 0.)+(60 if n in c.abriu else 0) for n in c.Z}; g = dict(n=p['nariz']+p['boca']+p['queixo']*.5, e=p['supE']+p['macaE']+p['mandE'], d=p['supD']+p['macaD']+p['mandD']); return max(g, key=g.get)
    def reacao(s, dt):
        if s.vai:
            s.vai = (s.vai[0]-dt, s.vai[1])
            if s.vai[0] <= 0: m = s.vai[1]; s.vai = None; s.acorda(); s.reage(m)
        r = s.rg
        if not r or (s.ferido and s.ferido.caido is not None): return
        if s.tiro() and r['t']+dt > SOBE+SEGURA-.1: r['t'] -= RESPIRA; s.b.set_position(r['t'], False)      # quem levou tiro não larga a ferida
        ant = r['t']; r['t'] += dt; s.t = min(s.t, 1.); vira = SOBE+SEGURA-.05
        if ant < vira <= r['t'] and r['m'] != 'b':       # acabou de proteger: a mão vai para onde dói
            m = s.onde_doi()
            if m != r['m']: s.toca(m, r['t'])
        if r['t'] >= SOBE+SEGURA+TROCA+TOCA+VOLTAG-.05: s.rg = None; s.b.play_animation(pega('/Game/Gente/Anima/AS_%s_solto' % s.q), True); s.t = 1.; s.solto = True; s.solta_braco(False)
    def musculo(s, k, nuca, local=True):
        for o in s.ossos:
            p = [v for c, v in MUSCULO.items() if o.startswith(c)]
            if not p: continue
            g = (.36 if o in s.frouxo else 1.)*(.10 if o[:5] in ('upper', 'lower', 'hand_') and (o[-2:] in s.guia or 'f'+o[-2:] in s.guia) else .30 if o[:5] == 'clavi' and o[-2:] in s.guia else .35 if o[:5] in ('upper', 'lower', 'hand_') and o[-2:] in s.fraco else 1.)*k*(nuca if o in ('head', 'neck_01', 'neck_02') else 1.8 if s.rg and o[:5] == 'spine' else 1); d = U.PhysicalAnimationData()
            for c, v in dict(is_local_simulation=local, orientation_strength=p[0][0]*g, angular_velocity_strength=p[0][1]*max(.35, math.sqrt(g))*(2.1 if s.rg and o[:5] in ('upper', 'lower', 'clavi', 'hand_') else 1.5 if s.rg and o[:5] == 'spine' else 1.) if g > 0 else 0., position_strength=0., velocity_strength=0., max_linear_force=0., max_angular_force=0.).items(): d.set_editor_property(c, v)
            s.pa.apply_physical_animation_settings(o, d)
    doi_ = 0.
    def doi(s, seg):                                     # cara de dor na hora do golpe, e ondas de dor enquanto durar
        if s.ferido and s.ferido.morto: return
        ja = s.carne.dor; s.doi_ = max(s.doi_, seg)
        if not ja: s.f.play_animation(pega('/Game/Gente/Anima/AS_%s_dor' % s.q), False); s.carne.dor = True
        s.f.set_position(.05 if ja else 0., False)
    def cara(s, dt):
        if not s.carne.dor or (s.ferido and s.ferido.morto): return
        s.doi_ -= dt; t = s.f.get_position()
        if t >= 7.5 and s.doi_ > 0: s.f.set_position(1.5+(t-7.5) % 2, False)
        elif s.doi_ <= 0 and 1.5 < t < 7.5 and (t-1.5) % 2 < .12: s.f.set_position(7.5, False)      # as ondas são iguais: sai no mesmo ponto da onda
        elif t >= 8.95 and s.doi_ <= 0: s.carne.dor = False; s.carne.olho = (0, 0); s.f.play_animation(pega(s.carne.anima), True); s.f.set_position(max(.0, (s.t*1.) % 1.), False); s.carne.dorme = False
    def acorda(s):
        if s.ferido and s.ferido.caido is not None: return
        if s.aquece > 0: s.aquece = 0.
        elif s.peso <= 0: s.b.set_enable_gravity(False); s.b.set_all_bodies_below_simulate_physics('spine_01', True, True)
        s.peso = 1.; s.t = 0.; s.b.set_all_bodies_below_physics_blend_weight('spine_01', 1., False, True)
    def mira(s, o, v):                                   # raio do olho no corpo; devolve ponto, normal, osso
        r = s.b.line_trace_component(o, o+v*140., False, False, False)
        return (r[0], r[1], str(r[2])) if r else None
    def leva(s, P, D, osso, J, E, tipo):                    # J em kg·m/s, D unitário
        s.doi(min(6., 1.4+E*.05)) if E >= 10. else None; s.acorda(); cab = osso in ('head', 'neck_01', 'neck_02'); braco = osso[:4] in ('hand', 'lowe', 'uppe', 'clav')
        if E >= 12. and not s.tiro() and not (s.ferido and s.ferido.caido is not None): s.vai = (.13, 'b' if osso in ('spine_01', 'spine_02', 'spine_03', 'pelvis') else s.onde_doi() if s.rg and s.rg['m'] != 'b' else 'n')      # ninguém reage antes de um oitavo de segundo
        if braco:                                        # pegou na guarda: a mão bate no próprio rosto, e chega menos da metade
            s.nuca = .5; s.musculo(1., .5); s.levou += J; s.b.add_impulse_at_location(D*(J*100.*.10), P, osso); s.b.add_impulse(D*(J*100.*.30), 'spine_04', False); s.b.add_impulse(D*(J*100.*.28), 'head', False); s.onde = osso
            Q = s.carne.encosta(P, D, D, False) if osso[:4] in ('hand', 'lowe') else None
            if Q: s.onde = s.carne.leva(Q, D, J*.45, E*.4, tipo)
            return False
        s.nuca = .28 if cab else 1.; s.musculo(1., s.nuca); s.levou += J
        if cab: s.b.set_physics_max_angular_velocity_in_degrees(1700., False, 'head'); s.b.add_impulse_at_location(D*(J*100.*.34), P, 'head'); s.b.add_impulse(D*(J*100.*.44), 'head', False); s.b.add_impulse(D*(J*100.*.22), 'spine_04', False)
        else: s.b.add_impulse_at_location(D*(J*100.*.9), P, osso)
        c = s.carne; p = c.local(P) if cab else None
        if cab and E >= 4. and (any(c.corre[n] > .15 and tam(me(c.Z[n][0], p)) < 4.5 for n in PARTES) or any(z['corre'] > .15 and tam(me(z['p'], p)) < 4. for z in c.talho)): s.sg.respingo(P, D, J)      # só voa sangue de onde já sangra
        s.onde = s.carne.leva(P, D, J, E, tipo) if cab else osso      # o tronco vai um pouco atrás da cabeça
        return cab
    def passo(s, dt):
        s.carne.passo(dt); s.sg.passo(dt); s.reacao(dt); s.cara(dt); c = s.carne; mol = max(c.corre['nariz'], c.corre['boca'])
        if mol > .8:                                     # o fio chegou no queixo: junta e pinga, no peito ou no chão
            s.pinga -= dt
            if s.pinga <= 0:
                s.pinga = (.8 if c.torto_alvo else 1.7)*(.6+random.random()*.9); P = c.mundo((random.uniform(-1.6, 1.6)+c.lado[0], 11.2, c.Z['queixo'][0][2]-1.2)); s.sg.gota(P, U.Vector(random.uniform(-6, 6), random.uniform(-3, 9), 0), .42)
                if random.random() < .6: f = U.MathLibrary.transform_direction(s.a.get_actor_transform(), U.Vector(0, 1, 0)); s.sg.pano(P+U.Vector(0, 0, -random.uniform(9, 24))+f*3., f)
        if s.aquece > 0:                                 # a primeira vez o músculo demora a pegar: acorda sem ninguém ver
            s.aquece -= dt
            if s.aquece <= 0: s.b.set_all_bodies_below_simulate_physics('spine_01', False, True)
        if s.peso <= 0 or (s.ferido and s.ferido.caido is not None): return
        s.t += dt
        if s.nuca < 1 and s.t > .10:
            n = min(1., .28+(s.t-.10)/.7)
            if n-s.nuca > .06 or n == 1: s.nuca = n; s.musculo(1., n)
        if s.t > 2.2:
            s.peso = max(0., 1-(s.t-2.2)/.8); s.b.set_all_bodies_below_physics_blend_weight('spine_01', suave(s.peso), False, True)
            if s.peso <= 0: s.b.set_all_bodies_below_simulate_physics('spine_01', False, True)
CURVA = curvas()
PRESSA = .60; RAPIDO = dict(jab=6.6, direto=7.6, cruzado=8.2)      # Victor, 31/12: o golpe da folha estava lento. Mesmo caminho, tocado mais depressa; m/s na carga 0,8
for n in TEMPO: TEMPO[n] *= PRESSA if n in CURVA else .85; VOLTA[n] *= .78
class Soco:
    def __init__(s, w, pc, arma):
        s.w, s.pc, s.ar = w, pc, arma; s.on = False; s.sobe = 0.; s.t = 0.; s.vez = 0; s.fila = None; s.para = 0.; s.esc = 1.; s.tranco = A.Mola(5.2, .5, 3); s.giro = A.Mola(6., .75, 1); s.posto = (0., 0., 0.); s.anda = s.pas = 0.; s.yaw = None; s.vy = 0.; s.ev = []; s.segura = {}; s.real = 0.; s.livre = 0.; s.folego = 1.; s.lanc = []
        s.m = {}
        for l, M in ((-1, arma.e), (1, arma.d)): punho_fechado(M); s.m[l] = dict(l=l, M=M, fase=0, t=0., p=BAIXO[l][0], q=s.vira(BAIXO[l][1], BAIXO[l][2]), avanco=0., cot=0.)
    vira = staticmethod(lambda f, n: quadro(un(f), un(n)))      # giro do punho no espaço da câmera
    # carga (Victor, 31/12): toque encosta, segurar 0,40 s dá o soco cheio, passou de 2 s o braço cansa. O relógio é do golpe, não do clique
    def carga(s, lado): t = s.segura.get(lado); return 0. if t is None else max(0., min(1., ((s.real-t)/(1.2-.2*s.folego)-.08)/.32))
    def solta(s, lado, tipo): c = s.carga(lado); t = s.real-s.segura.pop(lado, s.real); return s.da(lado, tipo, None, c, 1.-.30*suave((t-2.)/1.5))
    def larga(s):                                        # puxou a arma ou morreu o golpe: o ombro volta e nada sai
        s.segura = {}; s.fila = None; s.posto = (0., 0., 0.); s.para = 0.; s.esc = 1.; s.yaw = None; s.vy = 0.
        for m in (s.tranco, s.giro): m.x = [0.]*len(m.x); m.v = [0.]*len(m.v)
        for l, m in s.m.items(): m.update(fase=0, t=0., p=BAIXO[l][0], q=s.vira(BAIXO[l][1], BAIXO[l][2]), avanco=0., cot=0.)
        s.sobe = 0.; U.GameplayStatics.set_global_time_dilation(s.w, 1.)
    def da(s, lado, tipo, alvo, c=.75, cansa=1.):
        m = s.m[lado]
        if s.sobe < .6 or m['fase'] in (1, 2) or s.real < s.livre or any(o['fase'] == 1 for o in s.m.values()): s.fila = (lado, tipo, s.real, c, cansa); return False
        forca = (.35+.80*c**.69)*cansa; s.livre = s.real+.29+.17*c**1.34; s.folego = max(0., s.folego-.06*c*c); s.lanc.append(s.real)
        m.update(fase=1, t=0., forca=forca, c=c, tipo=tipo, alvo=alvo, vel=0., T=TEMPO[tipo]*random.uniform(.96, 1.05)*(1.4-.4*min(1, forca)), p0=m['p'], q0=m['q']); s.fila = None; s.giro.chuta(lado*(-1.1 if tipo == 'jab' else -2.6)*(.25+1.35*c)); s.tranco.chuta(0, lado*(-2.6)*c, -1.6*c); s.som('vento', .25*forca); return True
    def som(s, n, v, tom=1.):
        L = s.__dict__.setdefault('sons', {}); c = random.choice(SOM[n]) if n in SOM else None
        if c and c not in L: L[c] = U.load_asset(c)
        if c and L[c]: U.GameplayStatics.play_sound2d(s.w, L[c], v, tom*(.94+random.random()*.12))
    def passo(s, dtr, olho, vista, alvos, quer):         # dtr: tempo real; quer: guarda alta
        s.real += dtr; s.folego = min(1., s.folego+dtr*.10); s.para -= dtr; s.esc += ((.10 if s.para > 0 else 1.)-s.esc)*(1. if s.para > 0 else min(1, dtr*22)); dt = min(dtr, .05)*max(s.esc, .35); U.GameplayStatics.set_global_time_dilation(s.w, max(.05, s.esc)); s.t += dt; s.on = quer
        s.sobe += ((1. if quer else 0.)-s.sobe)*(1-math.exp(-dt*11)); vis = s.sobe > .03; s.ar.luz.set_intensity(A.LUZ[1]*1.4*s.sobe)
        for n in ('braco', 'roupa'): s.ar.a[n].set_actor_hidden_in_game(not vis)
        for a in alvos: a.passo(dt)
        if not vis: return
        if s.fila and s.real-s.fila[2] < .25 and s.sobe >= .6: s.da(s.fila[0], s.fila[1], None, s.fila[3], s.fila[4])
        rot = U.Rotator(roll=0, pitch=vista.pitch, yaw=vista.yaw); F, Rr, C_ = (f(rot) for f in (U.MathLibrary.get_forward_vector, U.MathLibrary.get_right_vector, U.MathLibrary.get_up_vector)); mundo = lambda p: olho+F*p[0]+Rr*p[1]+C_*p[2]; cam = lambda P: ((P-olho).dot(F), (P-olho).dot(Rr), (P-olho).dot(C_))
        s.tranco.passo(dt); s.giro.passo(dt); v = U.GameplayStatics.get_player_pawn(s.w, 0).get_velocity().length(); s.pas += v*dt/74*math.pi; s.anda += (min(1, v/130)-s.anda)*(1-math.exp(-dt*7))
        for l, m in s.m.items():
            g = GUARDA[l]; b = BAIXO[l]; k = suave(s.sobe); ca = 1-s.folego; s.res = getattr(s, 'res', 0.)+dt*(1.9+2.6*ca)*.5; re = math.sin(s.res+l)*(.35+.9*ca)-3.5*ca; G = so(tuple(A.mi(x, y, k) for x, y in zip(b[0], g[0])), (re*.6, math.cos(s.pas)*.8*s.anda, re+abs(math.sin(s.pas))*1.*s.anda)); Q = mistura(s.vira(b[1], b[2]), s.vira(g[1], g[2]), k); o = s.m[-l]
            cg = s.carga(l); cg = cg**1.4; G = so(G, (-9.*cg+.10*cg*math.sin(s.real*61), l*2.6*cg, -2.2*cg))      # segurando: o punho recua e o braço treme de leve
            if o['fase'] in (1, 2): G = so(G, ve((-6.5, -l*2.6, 6.), .12+.88*o.get('c', .75)))      # a outra mão protege o queixo
            alv, cot = 0., 0.
            if m['fase'] == 0: w = min(1, dt*14); m['p'] = so(ve(m['p'], 1-w), ve(G, w)); m['q'] = mistura(m['q'], Q, w)
            else:
                m['t'] += dt; tp = m['tipo']; gan = tp == 'cruzado'
                if m['fase'] == 1:
                    u = min(1, m['t']/m['T']); h = None; quem = None
                    for a in alvos:
                        r = a.mira(olho, F)
                        if r and (h is None or (r[0]-olho).length() < (h[0]-olho).length()): h, quem = r, a
                    perto = h and (h[0]-olho).length() < ALCANCE; P = cam(h[0]) if perto else (ALCANCE-8, 0., 0.); d = un(me(P, (-10., l*20., -13.)))
                    if gan: d = un((.54, -l*.84, .03)); P = so(P, (3.5, l*5.5, 0)) if perto else P
                    c = quem.carne.encosta(h[0], F*d[0]+Rr*d[1]+C_*d[2], F, gan) if perto and h[2] in ('head', 'neck_01', 'neck_02') else None      # onde a mão encosta de verdade no rosto
                    if c: h = (c, h[1], 'head'); P = cam(c)
                    fa = m.get('fa'); dm = un(so(ve(d, .15), ve(fa, .85))) if fa and pt(fa, d) > .5 else d; nm = (.1, l*.75, .65) if gan else (0, l*.45, .90); lad = un(cr(dm, nm)); lad = lad if lad[1]*l < 0 else ve(lad, -1)      # lad: para o lado do polegar
                    fim = me(me(P, ve(dm, m['M'].no-.6)), ve(lad, .9)); e = -.10*math.sin(u/.16*math.pi) if u < .16 else ((u-.16)/.84)**2.2; pos = so(ve(m['p0'], 1-max(e, 0)), ve(fim, max(e, 0)))
                    if e < 0: pos = so(pos, (e*30, 0, 0))
                    cv = CURVA.get(tp)
                    if cv: C0, CT, CC = cv['p'][0], le(cv['t'], cv['p'], cv['T']), le(cv['t'], cv['p'], u*cv['T']); e = min(1, tam(me(CC, C0))/tam(me(CT, C0))); pos = so(so(m['p0'], me(CC, C0)), ve(me(me(fim, m['p0']), me(CT, C0)), e))      # caminho de gente, puxado para onde ele mirou
                    if gan: pos = so(pos, ve((-2., l*20., 3.), math.sin(max(e, 0)*math.pi)))
                    q1 = s.vira(un(so(dm, ve(lad, -.09))), nm); m['vel'] = max(m['vel']*.5, tam(me(pos, m['p']))/max(dt, .001)/100) if u < 1 else m['vel']; m['p'] = pos; m['q'] = mistura(m['q0'], q1, suave(min(1, u*1.15))); m['d'] = d; alv = suave(max(e, 0)); cot = alv if gan else .35*alv
                    if u >= 1:
                        m.update(fase=2, t=0., pf=pos, pegou=bool(perto)); vel = RAPIDO[tp]*(1. if not cv else max(.90, min(1.06, tam(me(fim, m['p0']))/tam(me(le(cv['t'], cv['p'], cv['T']), cv['p'][0])))))*random.uniform(.96, 1.05); vel *= m['forca']      # de perto o braço não chega na velocidade cheia
                        if perto:
                            mf = MASSA[tp]*(.45+.55*m['c']**.54); cab = h[2] in ('head', 'neck_01', 'neck_02'); mt = 6.4 if cab else 32.; J = mf*vel*mt/(mf+mt); D = F*d[0]+Rr*d[1]+C_*d[2]; quem.leva(h[0], D, h[2], J, .5*mf*mt/(mf+mt)*vel*vel, tp); fo = m['forca']; s.para = (.028+.027*min(1, J/16))*min(1, max(0, fo-.25)*1.6); s.tranco.chuta(-9*d[0]*fo, 8*d[1]*fo, -5.5*fo); s.som('carne', min(1, (.45+J/25)*min(1, .25+.75*fo)), 1.18-.012*J if cab else .72); J > 14 and cab and s.som('osso', .35); quem.carne.estala and s.som('osso', .9, 1.25); quem.carne.estala = False; s.ev.append(dict(punho=(round(m['M'].fe), round(m['M'].ru)), forca=round(fo, 2), E=round(.5*mf*mt/(mf+mt)*vel*vel, 1), onde=quem.onde, t=round(s.t, 3), tipo=tp, osso=h[2], vel=round(vel, 1), J=round(J, 1), ponto=[round(x, 1) for x in h[0].to_tuple()]))
                            U.log('SOCO: %s em %s, %.1f m/s, %.1f kg.m/s' % (tp, h[2], vel, J))
                        else: s.giro.chuta(-l*1.2)
                elif m['fase'] == 2:
                    a = .045 if m['pegou'] else .02; m['p'] = so(m['pf'], ve(m['d'], ((6. if m['tipo'] == 'cruzado' else 3.) if m['pegou'] else 4.5)*math.sin(min(1, m['t']/a)*1.57)) if not (m['pegou'] and m['tipo'] in CURVA) else ve(m['d'], min(4.4, le(CURVA[m['tipo']]['ms'], CURVA[m['tipo']]['anda'], m['t'])))); alv = 1.; cot = 1. if gan else .35
                    if m['t'] > a: m.update(fase=3, t=0., pf=m['p'], qf=m['q'])
                else:
                    u = min(1, m['t']/(VOLTA[tp]*(1.5 if m['c'] > .8 and not m['pegou'] else 1.)));      # cheio no vento abre a guarda
                    e = suave(u); m['p'] = so(so(ve(m['pf'], 1-e), ve(G, e)), (0, 0, -3.5*math.sin(u*math.pi))); m['q'] = mistura(m['qf'], Q, e); alv = 1-e; cot = (1. if gan else .35)*(1-e)
                    if u >= 1: m['fase'] = 0
            m['avanco'], m['cot'] = alv, cot
        # corpo: tomba um terço do olhar; o ombro de quem bate vai junto e o outro recua
        pitch = (vista.pitch+180) % 360-180; tomba = pitch*.35; Qc = U.MathLibrary.compose_rotators(U.Rotator(0, 0, -90), U.Rotator(pitch=tomba, yaw=vista.yaw, roll=0)); T = U.Transform(location=U.Vector(0, 0, 0), rotation=Qc); T.translation = olho-U.MathLibrary.transform_direction(T, U.Vector(*OLHO))
        for n in ('braco', 'roupa'): s.ar.a[n].set_actor_transform(T, False, True)
        a = math.radians(pitch-tomba); C = base((0, math.cos(a), math.sin(a)), (-1, 0, 0), (0, -math.sin(a), math.cos(a))); tr = s.tranco.x
        for l, m in s.m.items():
            M = m['M']; W = so(OLHO, qv(C, so(m['p'], (tr[0]*.12, tr[1]*.12, tr[2]*.12)))); gh = qm(qm(C, m['q']), M.QH); S = OMBRO[0 if l > 0 else 1]; kc = .30+.95*m.get('c', .75); ko = .30+.95*s.m[-l].get('c', .75); x = 10.5*kc*m['avanco']-5.5*ko*s.m[-l]['avanco']; S = so(S, (S[0]*(-.18)*kc*m['avanco'], x, 3.4*kc*m['avanco'])); c = m['cot']
            M.solto = m['fase'] != 0; M.gmax = .45; M.braco(S, W, gh, (-l*(.35+1.1*c), -.15, -1.+.95*c), dt); m['fa'] = qv(qi(C), un(me(W, M.C))); M.gmax = 2.2; M.dedos(M.punho, gh)
    def camera(s): L = lambda v, a: max(-a, min(a, v)); return (L(s.tranco.x[2]*.35, 5.), L(s.giro.x[0]*7.+s.tranco.x[1]*.25, 7.), L(s.tranco.x[1]*.5, 3.))      # graus: cima, lado, tomba
