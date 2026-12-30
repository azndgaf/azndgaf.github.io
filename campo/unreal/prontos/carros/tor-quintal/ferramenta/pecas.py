import numpy as np, os, pickle, time, sys
from sdf import *
CX = '/tmp/tq/cache'; os.makedirs(CX, exist_ok=True); REFAZ = os.environ.get('REFAZ', '').split(','); P = []; FATOR = float(os.environ.get('FATOR', .33))
I4 = np.eye(4)
FT = dict(porta_f_forro=.155, porta_t_forro=.16, tapete_e=.17, tapete_d=.10, retrovisor_interno=.6, motor_ventoinha=.45, calota=.17, roda_aro=.18, farol_mascara=.21, farol_caneco_alto=.22, farol_caneco_baixo=.21, farol_caneco_seta=.2, carpete=.2, pinca_freio=.2, difusor_lamina_larga=.3, difusor_lamina_curta=.3, banco_t_assento=.23, banco_t_encosto=.22, volante=.45, banco_e_assento=.42, radio=.42, volante_emblema=.9, difusor_aro=.36, painel_cima=.30, painel_baixo=.29, quadro_vidro=.5)
def T_(x, y, z): M = np.eye(4); M[:3, 3] = x, y, z; return M
def R_(eixo, g): M = np.eye(4); a = np.radians(g); c, s = np.cos(a), np.sin(a); i, j = dict(x=(1, 2), y=(2, 0), z=(0, 1))[eixo]; M[i, i] = c; M[i, j] = -s; M[j, i] = s; M[j, j] = c; return M
ESC = dict(quadro_fundo=2.0, radio=1.9, radio_volume=1.6, radio_grave=1.5, radio_fita=1.5, radio_caixa=.35, radio_porta_fita=.8, radio_eixo=.6, clima_ac=1.8, clima_recircula=1.8, alerta=1.6, luz_moldura=1.5, bilhete=1.3, desenho=1.3, cambio_pomo=1.5, volante=1.1, pedal_embreagem_braco=.4, pedal_freio_braco=.4, pedal_acelerador_braco=.4, difusor_caixa=.5, difusor_vertical=.6, coluna=.8, tapete_e=2.1, tapete_d=1.3, carpete=.85, forro_teto_e=.6, forro_teto_d=.6, lateral_t=.8, lateral_f=.8, soleira=1.2, tampao=.8, bola_croche=3.2, pedrinhas=2, farelo_espuma=2, nota_fiscal=2.6, quebra_sol_e=.8, quebra_sol_d=.8, retrovisor_espelho=.6, porta_f_macaneta=1.7, porta_f_bojo=1.4, porta_f_manivela=1.4, porta_f_manivela_pomo=1.6, porta_t_forro=.8)
def esc_(n): return .45 if n.startswith('banco_') and n[8:] in ('trilho', 'pes', 'fivela_haste') else .75 if n.startswith('banco_') and n[8:] in ('saia', 'alavanca', 'cinto', 'hastes') else ESC.get(n, 2. if n.startswith('radio_') else 1.)
def reg(nome, m, mat, atlas, M=None, inst=None, pai=None, **k): k.setdefault('escala', esc_(nome)); P.append(dict(nome=nome, V=m[0], F=m[1], N=m[2], mat=mat, atlas=atlas, M=I4 if M is None else M, inst=inst, pai=pai, **k)); return P[-1]
def peca(nome, f, lo, hi, vox, alvo, mat, atlas, M=None, inst=None, pai=None, tira=None, **k):
    a = f'{CX}/{nome}.pkl'; t = time.time()
    if os.path.exists(a) and nome not in REFAZ and REFAZ != ['tudo'] and not any(r.endswith('*') and nome.startswith(r[:-1]) for r in REFAZ): m = pickle.load(open(a, 'rb'))
    else: m = malha(f, lo, hi, vox, max(110, alvo * FT.get(nome, FATOR)), tira); pickle.dump(m, open(a, 'wb')); print(f'{nome:26s}{len(m[1]):7d} {time.time() - t:5.1f}s', flush=True)
    return reg(nome, m, mat, atlas, M, inst, pai, sdf=f, **k)
