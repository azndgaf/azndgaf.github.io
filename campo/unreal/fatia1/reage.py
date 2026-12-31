# Reação de quem apanha: escreve, em cima da pose parada de cada um, uma sequência com as mãos subindo ao rosto, o peso indo para trás e a mão na ferida.
# Só os alvos são escritos aqui; quem leva o braço até lá, no jogo, é o músculo da física. Roda uma vez no editor.
import math, unreal as X
from rosto_vivo import qm, qi, qv, qe, qt, ve, som, dif, dot, AP, LOC, WLD, E
FPS = 30; SOBE, SEGURA, TROCA, TOCA, VOLTA = .40, 2.4, .6, 3.6, 1.1      # segundos: sobe a guarda, segura, uma mão desce, a outra fica na ferida, volta à pose parada
FIM = SOBE+SEGURA+TROCA+TOCA+VOLTA
cr = lambda a, b: (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]); esc = lambda a, k: tuple(x*k for x in a); tam = lambda a: math.sqrt(dot(a, a)); un = lambda a: esc(a, 1/max(tam(a), 1e-6)); mi = lambda a, b, k: tuple(x+(y-x)*k for x, y in zip(a, b)); sv = lambda t: 0 if t <= 0 else 1 if t >= 1 else t*t*(3-2*t)
def quadro(f, n):                                        # giro que leva x a f e z a n
    x = un(f); y = un(cr(n, x)); z = cr(x, y); m = [[x[i], y[i], z[i]] for i in range(3)]; t = m[0][0]+m[1][1]+m[2][2]
    if t > 0: s = math.sqrt(t+1)*2; return ((m[2][1]-m[1][2])/s, (m[0][2]-m[2][0])/s, (m[1][0]-m[0][1])/s, s/4)
    i = max(range(3), key=lambda k: m[k][k]); j, k = (i+1) % 3, (i+2) % 3; s = math.sqrt(max(1e-9, 1+m[i][i]-m[j][j]-m[k][k]))*2; q = [0, 0, 0, 0]; q[i] = s/4; q[j] = (m[j][i]+m[i][j])/s; q[k] = (m[k][i]+m[i][k])/s; q[3] = (m[k][j]-m[j][k])/s; return tuple(q)
def slerp(a, b, k):
    d = sum(x*y for x, y in zip(a, b)); b = b if d >= 0 else esc(b, -1); d = min(1, abs(d))
    if d > .9995: r = mi(a, b, k)
    else: o = math.acos(d); r = tuple((math.sin((1-k)*o)*x+math.sin(k*o)*y)/math.sin(o) for x, y in zip(a, b))
    n = math.sqrt(sum(x*x for x in r)); return tuple(x/n for x in r)
def junta2(A, B, C, alvo, polo):                         # dois ossos: devolve o cotovelo (ou joelho) e a ponta, sem esticar
    a, b = tam(dif(B, A)), tam(dif(C, B)); v = dif(alvo, A); d = min(tam(v), (a+b)*.985); u = un(v); x = (d*d+a*a-b*b)/(2*d); h = math.sqrt(max(a*a-x*x, 0)); p = dif(polo, A); p = un(dif(p, esc(u, dot(p, u)))); return som(som(A, esc(u, x)), esc(p, h)), som(A, esc(u, d))
def leva_osso(q, u0, n0, u1, n1): return qm(qm(quadro(u1, n1), qi(quadro(u0, n0))), q)
PAI = dict(pelvis='root', spine_01='pelvis', spine_02='spine_01', spine_03='spine_02', spine_04='spine_03', spine_05='spine_04', neck_01='spine_05', neck_02='neck_01', head='neck_02', clavicle_l='spine_05', clavicle_r='spine_05', upperarm_l='clavicle_l', upperarm_r='clavicle_r', lowerarm_l='upperarm_l', lowerarm_r='upperarm_r', hand_l='lowerarm_l', hand_r='lowerarm_r', thigh_l='pelvis', thigh_r='pelvis', calf_l='thigh_l', calf_r='thigh_r', foot_l='calf_l', foot_r='calf_r')
# mão: (nós dos dedos em relação à ponta do nariz, para onde os dedos apontam, para onde a palma olha, cotovelo em relação ao ombro). x é para fora
COBRE = ((6.6, 5.2, 1.0), (-.28, -.10, .95), (-.42, -.90, -.05), (1., 17., -26.))
LADO = dict(n=((1.8, 3.6, -1.0), (-.62, -.12, .77), (-.12, -.99, .05), (6., 14., -27.)), f=((6.6, -1.6, 4.2), (-.42, -.20, .88), (-.62, -.78, 0), (7., 12., -25.)))      # nariz e boca; sobrancelha e maçã
MEIA = ((5., 17., -25.), (-.35, .45, .82), (-.35, .80, -.45), (6., 5., -28.))          # a outra mão, meio erguida, palma para quem bate
BARRIGA = ((-3., None, None), (-1., .10, .05), (0., -1., .1), (7., 3., -28.))
# tiro. c: as duas mãos no peito; pl/pr: a mão do lado ferido na coxa, o peso na outra perna, o outro braço aberto para equilibrar; al/ar: braço ferido pendurado, a outra mão segura ele
TIRO = dict(c=(-15., -16., (0, -4.5, -3.5)), pl=(-27., -20., (-6.5, -7., -6.5)), pr=(-27., -20., (6.5, -7., -6.5)), al=(-9., -12., (1.5, -4., -2.5)), ar=(-9., -12., (-1.5, -4., -2.5)))      # quanto dobra a coluna, o pescoço, e para onde vai o quadril
ABERTO = ((30., 10., -30.), (.55, .45, -.70), (-.10, -.35, -.93), (12., -6., -22.))
MORTO = ((13., 3., -56.), (.04, .22, -.97), (-.93, .30, .05), (8., -9., -28.))
SOLTO = ((9.5, 5.5, -60.), (.02, .16, -.98), (-.93, .30, .05), (9., -9., -28.))      # braço caído ao lado: nós dos dedos em relação ao ombro
DEDOS = {d+'_0%d' % i+l: (d+'_metacarpal'+l if i == 1 else d+'_0%d' % (i-1)+l) for l in ('_l', '_r') for d in ('index', 'middle', 'ring', 'pinky') for i in (1, 2, 3)}
DEDOS.update({'thumb_0%d' % i+l: ('hand'+l if i == 1 else 'thumb_0%d' % (i-1)+l) for l in ('_l', '_r') for i in (1, 2, 3)})
CURVA = dict(index=(16, 40, 60), middle=(19, 45, 68), ring=(22, 50, 74), pinky=(24, 54, 78))
def faz(q, body, nariz, modo):
    src = E.load_asset('/Game/Gente/Anima/AS_%s_corpo' % q); op = X.AnimPoseEvaluationOptions(); op.optional_skeletal_mesh = body.get_skeletal_mesh_asset(); op.should_retarget = True; p = AP.get_anim_pose_at_frame(src, 0, op); W = {b: AP.get_bone_pose(p, b, WLD) for b in list(PAI)+['root']+[d+l for l in ('_l', '_r') for d in ('middle_01', 'index_01', 'pinky_01', 'index_03')]+list(DEDOS)+list(DEDOS.values())}
    P0 = {b: ve(t.translation) for b, t in W.items()}; Q0 = {b: qt(t.rotation) for b, t in W.items()}; L0 = {b: (qv(qi(Q0[a]), dif(P0[b], P0[a])), qm(qi(Q0[a]), Q0[b])) for b, a in PAI.items()}; no_cab = qv(qi(Q0['head']), dif(nariz, P0['head']))
    N = int(FIM*FPS); K = {b: ([], []) for b in PAI}; bar = modo == 'b'; tiro = TIRO.get(modo); fer = 1 if modo[-1] == 'l' else -1; DD = {}
    for o, a in DEDOS.items():                           # dedos juntos e meio dobrados, para a palma
        l = o[-2:]; d, i = o[:-2].rsplit('_', 1); i = int(i); f0 = un(dif(P0['middle_01'+l], P0['hand'+l])); cu = dif(P0['index_03'+l], P0['index_01'+l]); p0 = un(dif(cu, esc(f0, dot(cu, f0)))); eixo = un(cr(f0, p0)); g1 = un(dif(P0[d+'_02'+l], P0[d+'_01'+l])); atual = math.degrees(math.atan2(dot(g1, p0), dot(g1, f0))); lado = math.asin(max(-1, min(1, dot(g1, eixo)))); junta_ = quadro(un(dif(g1, esc(eixo, dot(g1, eixo)*.75))), eixo); G = qm(junta_, qi(quadro(g1, un(dif(eixo, esc(g1, dot(eixo, g1)))))))
        if d == 'thumb':                                  # polegar encosta na mão, não fica esticado para fora
            al = un(som(som(esc(g1, .45), esc(f0, .75)), esc(p0, .30))); q_ = (*cr(g1, al), 1+dot(g1, al)); n_ = math.sqrt(sum(x*x for x in q_)); G = tuple(x/n_ for x in q_)
        novo = {i: qm(G, Q0['thumb_0%d%s' % (i, l)]) for i in (1, 2, 3)} if d == 'thumb' else {i: qm(qe(eixo, math.radians(CURVA[d][i-1]*.75-atual*.6)), qm(G, Q0['%s_0%d%s' % (d, i, l)])) for i in (1, 2, 3)}; DD[o] = (qm(qi(Q0[a]), Q0[o]), qm(qi(Q0[a] if i == 1 else novo[i-1]), novo[i])); K[o] = ([], [])
    ANT, FIMB = {}, {}
    for f in range(N+1):
        t = f/FPS; sai = SOBE+SEGURA+TROCA+TOCA; k = sv(t/SOBE) if t < SOBE else 1-sv((t-sai)/VOLTA); kc = sv(t/(SOBE*1.25)) if t < SOBE*1.25 else 1-sv((t-sai)/VOLTA); m = sv((t-SOBE-SEGURA)/TROCA); res = math.sin((t-SOBE)/1.2*2*math.pi)*(1 if t > SOBE else 0)*k      # respira duas vezes enquanto segura
        P, Q = dict(P0), dict(Q0); g = math.radians
        P['pelvis'] = som(P0['pelvis'], esc(tiro[2] if tiro else (0, -5.5, -3.2) if not bar else (0, -8., -4.5), kc)); Q['pelvis'] = qm(qe((1, 0, 0), g(-3 if not bar else -8)*kc), Q0['pelvis']); lomb = (tiro[0] if tiro else 7.-3*m if not bar else -30.)*kc+res*(1.1 if tiro else .6); tuck = (tiro[1] if tiro else -15.+6*m if not bar else -12.)*kc
        for i, b in enumerate(('spine_01', 'spine_02', 'spine_03', 'spine_04', 'spine_05')): a = PAI[b]; P[b] = som(P[a], qv(Q[a], L0[b][0])); Q[b] = qm(qe((1, 0, 0), g(lomb*(i+1)/5)), Q0[b])
        for i, b in enumerate(('neck_01', 'neck_02', 'head')): a = PAI[b]; P[b] = som(P[a], qv(Q[a], L0[b][0])); Q[b] = qm(qe((1, 0, 0), g(lomb*(1-.5*(i+1)/3)+tuck*(i+1)/3)), Q0[b])
        nz = som(P['head'], qv(Q['head'], no_cab))
        for l, s in (('_l', 1), ('_r', -1)):
            e = lambda v: (v[0]*s, v[1], v[2]); c, u, lo, h = 'clavicle'+l, 'upperarm'+l, 'lowerarm'+l, 'hand'+l; P[c] = som(P['spine_05'], qv(Q['spine_05'], L0[c][0])); base = qm(Q['spine_05'], L0[c][1]); Q[c] = qm(qe((0, 1, 0), g(-9*s)*k), base); P[u] = som(P[c], qv(Q[c], L0[u][0]))
            def alvo(T): return som(nz, e(T[0])), un(e(T[1])), un(e(T[2])), som(P[u], e(T[3]))
            if bar: A = (e((-2., P['spine_02'][1]+16.5, P['spine_02'][2]+(8 if s > 0 else 3))), un(e(BARRIGA[1])), BARRIGA[2], som(P[u], e(BARRIGA[3])))
            elif tiro:                                   # y e z saem do osso, então servem em qualquer corpo
                solto_ = lambda T: (som(P[u], e(T[0])), un(e(T[1])), un(e(T[2])), som(P[u], e(T[3])))
                if modo == 'c': A = (e((-1.5 if s < 0 else -3.5, P['spine_04'][1]+(17.5 if s < 0 else 20.), P['spine_04'][2]+(6. if s < 0 else 1.)))), un(e((-.86, .05, .42))), (0., -1., .05), som(P[u], e((9., 9., -26.)))
                elif modo[0] == 'p': th = som(P['pelvis'], qv(Q['pelvis'], L0['thigh'+modo[-2:].replace('p', '_')][0])); A = (som(th, (1.5*s, 15.5, -13.)), un(e((-.30, .12, -.95))), (0., -.97, -.25), som(P[u], e((12., 4., -24.)))) if s == fer else solto_(ABERTO)
                else: ob = som(P['spine_05'], qv(Q['spine_05'], L0['clavicle_l' if fer > 0 else 'clavicle_r'][0])); A = solto_(MORTO) if s == fer else (som(ob, (18.5*fer, 7.5, -17.)), un((.93*fer, -.30, -.10)), un((.25*fer, -.96, 0.)), som(P[u], e((3., 17., -24.))))
            else:
                A = alvo(COBRE); toca = (modo == 'n' and s < 0) or (modo == 'e' and s > 0) or (modo == 'd' and s < 0); B = alvo(LADO['n' if modo == 'n' else 'f'] if toca else MEIA); A = tuple(mi(x, y, m) for x, y in zip(A, B))
            volta = t > sai; A = A if not volta else (som(P[u], e(SOLTO[0])), un(e(SOLTO[1])), un(e(SOLTO[2])), som(P[u], e(SOLTO[3]))); Lq = (Q[u], Q[lo], Q[h])
            no, dd, pal, cot = A; f0 = un(dif(P0['middle_01'+l], P0[h])); cu = dif(P0['index_03'+l], P0['index_01'+l]); p0 = un(dif(cu, esc(f0, dot(cu, f0)))); comp = tam(dif(P0['middle_01'+l], P0[h])); pu = dif(no, esc(un(dd), comp)); C, D = junta2(P[u], som(P[u], dif(P0[lo], P0[u])), som(P[u], dif(P0[h], P0[u])), pu, cot)
            u0, f_0 = un(dif(P0[lo], P0[u])), un(dif(P0[h], P0[lo])); n0 = un(cr(u0, f_0)); u1, f1 = un(dif(C, P[u])), un(dif(D, C)); n1 = un(cr(u1, f1)); qu = leva_osso(Q0[u], u0, n0, u1, n1); ql = leva_osso(Q0[lo], f_0, n0, f1, n1); qh = leva_osso(Q0[h], f0, p0, un(dd), un(dif(pal, esc(un(dd), dot(pal, un(dd))))))
            if volta:                                    # na volta o braço desce solto para o lado do corpo, não para as costas
                kk = sv((t-sai)/VOLTA); alvoL = (qm(qi(Q[c]), qu), qm(qi(qu), ql), qm(qi(ql), qh)); FL = ANT[l]; loc = [slerp(x, y, kk) for x, y in zip(FL, alvoL)]; Q[u] = qm(Q[c], loc[0]); P[lo] = som(P[u], qv(Q[u], L0[lo][0])); Q[lo] = qm(Q[u], loc[1]); P[h] = som(P[lo], qv(Q[lo], L0[h][0])); Q[h] = qm(Q[lo], loc[2]); qu, ql, qh, k_ = Q[u], Q[lo], Q[h], 1.; FIMB[l] = alvoL
            else: k_ = k
            Q[u] = slerp(qm(Q[c], L0[u][1]), qu, k_); P[lo] = som(P[u], qv(Q[u], L0[lo][0])); Q[lo] = slerp(qm(Q[u], L0[lo][1]), ql, k_); P[h] = som(P[lo], qv(Q[lo], L0[h][0])); Q[h] = slerp(qm(Q[lo], L0[h][1]), qh, k_)
            if not volta: ANT[l] = (qm(qi(Q[c]), Q[u]), qm(qi(Q[u]), Q[lo]), qm(qi(Q[lo]), Q[h]))
            a, b, c = 'thigh'+l, 'calf'+l, 'foot'+l; P[a] = som(P['pelvis'], qv(Q['pelvis'], L0[a][0])); J, Z = junta2(P[a], som(P[a], dif(P0[b], P0[a])), som(P[a], dif(P0[c], P0[a])), P0[c], som(P0[b], (0, 40, 0))); n0 = (1., 0, 0); Q[a] = leva_osso(Q0[a], un(dif(P0[b], P0[a])), n0, un(dif(J, P[a])), n0); P[b] = som(P[a], qv(Q[a], L0[b][0])); Q[b] = leva_osso(Q0[b], un(dif(P0[c], P0[b])), n0, un(dif(Z, J)), n0); P[c] = som(P[b], qv(Q[b], L0[c][0])); Q[c] = Q0[c]
        for o, (x, y) in DD.items(): K[o][0].append(X.Vector(*qv(qi(Q0[DEDOS[o]]), dif(P0[o], P0[DEDOS[o]])))); K[o][1].append(X.Quat(*slerp(x, y, 1. if t > SOBE else k)))
        for b, a in PAI.items(): K[b][0].append(X.Vector(*qv(qi(Q[a]), dif(P[b], P[a])))); K[b][1].append(X.Quat(*qm(qi(Q[a]), Q[b])))
    dst = '/Game/Gente/Anima/AS_%s_reage_%s' % (q, modo); co = E.load_asset(dst) if E.does_asset_exist(dst) else E.duplicate_asset(src.get_path_name().split('.')[0], dst); k = co.controller if hasattr(co, 'controller') else co.get_editor_property('controller'); LS = {str(b): AP.get_bone_pose(p, b, LOC) for b in AP.get_bone_names(p)}; um = X.Vector(1, 1, 1); k.open_bracket(X.Text('reage'), False); k.set_number_of_frames(X.FrameNumber(N), False)
    for b, tr in LS.items():
        if b in K: v, r = K[b]
        else: v, r = [tr.translation]*(N+1), [tr.rotation]*(N+1)
        k.add_bone_curve(b, False); k.set_bone_track_keys(b, v, r, [tr.scale3d]*(N+1), False)
    k.close_bracket(False)
    if modo == 'n':                                      # a pose parada nova: a mesma respiração, com os braços soltos ao lado
        d2 = '/Game/Gente/Anima/AS_%s_solto' % q; c2 = E.load_asset(d2) if E.does_asset_exist(d2) else E.duplicate_asset(src.get_path_name().split('.')[0], d2); k = c2.controller if hasattr(c2, 'controller') else c2.get_editor_property('controller'); nq = X.AnimationLibrary.get_num_frames(src); k.open_bracket(X.Text('solto'), False)
        fix = {o: DD[o][1] for o in DD}
        for l in ('_l', '_r'): fix.update({'upperarm'+l: FIMB[l][0], 'lowerarm'+l: FIMB[l][1], 'hand'+l: FIMB[l][2]})
        for o, r in fix.items(): k.add_bone_curve(o, False); k.set_bone_track_keys(o, [LS[o].translation]*(nq+1), [X.Quat(*r)]*(nq+1), [LS[o].scale3d]*(nq+1), False)
        k.close_bracket(False); E.save_loaded_asset(c2)
    return [modo, E.save_loaded_asset(co), round(X.AnimationLibrary.get_sequence_length(co), 2)]
