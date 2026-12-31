"""Quem leva: tronco, pescoço e cabeça como três peças com peso, mola e limite. O soco vem do soco.json.
python reacao.py [foto] -> ../reacao.json e ../fotos/reacao.jpg.  Eixos de quem LEVA: x para a frente do rosto, y esquerda dele, z cima. Metros aqui dentro."""
import sys
from comum import *
from soco import bate, G
from scipy.spatial.transform import Rotation as Ro
SO = json.load(open(os.path.join(SAI, 'soco.json')))['golpes']; X_ = lambda v: np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
QUADRIL_C7 = np.array([0, 0, .50]); TR_CG = np.array([.02, 0, .27]); C7_NUCA = np.array([.012, 0, .115]); NUCA_CG = np.array([.020, 0, .060])
MT, IT = 32., np.diag([1.3, 1.2, .5]); MC, IC = 4.6, np.diag([.017, .020, .016])       # tronco com braços; cabeça
K0 = np.array([260, 260, 160, 44, 46, 30, 19, 20, 14.]); C0 = np.array([34, 34, 16, 1.3, 1.4, .75, .28, .32, .24]); LIM = np.radians([25, 25, 30, 32, 34, 30, 14, 22, 42])
ALVO = dict(queixo=np.array([.075, 0, -.085]), bochecha=np.array([.062, .048, -.030]))                       # a partir do centro da cabeça
def jac(ponto):                          # ponto da cabeça -> velocidade, para (tronco, pescoço de baixo, pescoço de cima)
    c = NUCA_CG + ponto; b = C7_NUCA + c; a = QUADRIL_C7 + b; return np.hstack([-X_(a), -X_(b), -X_(c)])
Jc = jac(np.zeros(3)); Jt = np.hstack([-X_(TR_CG), np.zeros((3, 6))]); U = np.eye(3); Wt = np.hstack([U, 0*U, 0*U]); Wc = np.hstack([U, U, U])
MM = MT*Jt.T@Jt + Wt.T@IT@Wt + MC*Jc.T@Jc + Wc.T@IC@Wc + np.diag([0]*3 + [.004]*3 + [.0006]*3); MI = np.linalg.inv(MM)
def soco_em(golpe, alvo, tenso, corpo=False, dura=.9):
    g = SO[golpe]; d = np.array(g['eixo_do_golpe']) * [-1, -1, 1]; d = nor(d*[1, 1, 0] + [0, 0, -.12]) if corpo else d; lado = -G[golpe]['lado']         # a esquerda de quem bate cai na direita de quem leva
    p = None if corpo else ALVO[alvo]*[1, lado, 1]; Jp = np.hstack([-X_(alvo), np.zeros((3, 6))]) if corpo else jac(p)
    meff = 1/float(d@(Jp@MI@Jp.T)@d); _, F, dt_, imp, _, h = bate(G[golpe], g['velocidade_no_contato_m_s'], meff); F = F[::10]*(.72 if corpo else 1); imp *= .72 if corpo else 1; h = 1e-4      # a barriga cede e devolve pouco
    q = np.zeros(9); v = np.zeros(9); T = []; tom = np.array([1.]*3 + [3. if tenso else 1.]*6)
    for n in range(int(dura/h)):
        t = n*h; ref = 1 + 1.6*macio(t, .060, .160)             # o músculo só responde depois: 60 ms
        exc = np.sign(q)*np.maximum(np.abs(q) - LIM, 0); to = -K0*tom*ref*q - C0*np.sqrt(tom)*np.where(t > .06, 2.6*ref, 1)*v - 900*exc*np.where(np.arange(9) < 3, 3, .6)
        if n < len(F): to = to + Jp.T@(d*F[n])
        v = v + MI@to*h; q = q + v*h; T.append(np.r_[t, q, v])
    T = np.array(T); w = T[:, 10:13] + T[:, 13:16] + T[:, 16:19]; ang = lambda a: gr(np.stack([a[:, 2], -a[:, 1], a[:, 0]], 1))            # guinada, arfagem, rolagem
    return dict(T=T, tr=ang(T[:, 1:4]), pe=ang(T[:, 4:7]), ca=ang(T[:, 7:10]), tot=ang(T[:, 1:4] + T[:, 4:7] + T[:, 7:10]), w=np.linalg.norm(w, axis=1), imp=imp, d=d, p=p, dv=np.linalg.norm(T[:, 10:]@Jc.T, axis=1).max(), meff=meff, enc=dt_)
CORPO = dict(boca_do_estomago=np.array([.115, 0, .30]), figado=np.array([.085, -.095, .27]))                 # a partir do quadril
if __name__ == '__main__':
    S = {(g, a, k): soco_em(g, a, k == 'viu') for g in SO for a in ALVO for k in ('nao_viu', 'viu')}; B = {(g, a): soco_em(g, CORPO[a], False, True) for g in SO for a in CORPO}
    casos = {}
    for (g, a, k), r in S.items():
        i = r['w'].argmax(); pk = np.linalg.norm(r['tot'], axis=1).argmax(); c = casos.setdefault(a, {}).setdefault(g, {})
        c[k] = dict(impulso_N_s=round(r['imp'], 1), impulso_unreal=int(round(r['imp']*100, -1)), direcao=num(r['d'], 3), ponto_da_cabeca_cm=num(r['p']*100), giro_maior_rad_s=round(float(r['w'].max()), 1), giro_em_ms=int(i/10), cabeca_sai_a_m_s=round(float(r['dv']), 2), maior_angulo=dict(ms=int(pk/10), guinada_arfagem_rolagem=num(r['tot'][pk])),
                    quadros=[[round(n/60, 3), num(r['tr'][int(n/60*1e4)]), num(r['pe'][int(n/60*1e4)]), num(r['ca'][int(n/60*1e4)])] for n in range(0, 37)])
        print(a, g, k, {x: y for x, y in c[k].items() if x != 'quadros'}, 'massa que o punho sente', round(r['meff'], 2), 'volta 600ms', np.abs(r['tot'][6000]).max().round(1))
    corpo = {}
    for (g, a), r in B.items(): corpo.setdefault(a, {})[g] = dict(impulso_N_s=round(r['imp'], 1), impulso_unreal=int(round(r['imp']*100, -1)), direcao=num(r['d'], 3), tronco_so_da_pancada_graus=num(r['tr'][np.linalg.norm(r['tr'], axis=1).argmax()])); print(a, g, corpo[a][g])
    J = dict(
      leia="Quem LEVA. Eixos dele: x para a frente do rosto, y esquerda dele, z cima. Ângulos em graus: guinada + vira para a esquerda dele, arfagem + queixo sobe, rolagem + orelha direita desce. É EMPURRÃO: aplique o impulso no ponto, no corpo físico, e deixe a física virar a cabeça. `quadros` (t, tronco, pescoço de baixo, pescoço de cima, um somado ao outro) serve para CONFERIR a regulagem, não para tocar por cima.",
      unreal="AddImpulseAtLocation no osso head. 1 N·s = 100 kg·cm/s: use `impulso_unreal`. Y troca de sinal. Aplique em 3 partes, 25%, 50% e 25%, ao longo de 18 ms (subpassos ligados). Se o impulso vier da velocidade real do punho: impulso = tabela x (velocidade real / velocidade da tabela).",
      corpo_fisico=dict(cabeca_kg=MC, tronco_com_bracos_kg=MT, inercia_da_cabeca_kg_m2=dict(rolagem=.017, arfagem=.020, guinada=.016), mola_do_pescoco_N_m_por_rad=dict(baixo=dict(rolagem=44, arfagem=46, guinada=30), cima=dict(rolagem=19, arfagem=20, guinada=14)), amortecimento_N_m_s=dict(baixo=[1.3, 1.4, .75], cima=[.28, .32, .24]), limites_graus=dict(baixo=[32, 34, 30], cima=[14, 22, 42]), viu_o_soco="mola do pescoço x3 e queixo 8 graus para baixo", musculo="não responde antes de 60 ms; de 60 a 160 ms a mola sobe até 2,6 vezes e traz a cabeça de volta"),
      cabeca=casos, corpo=corpo,
      corpo_depois_da_pancada=dict(porque="O tronco pesa: a pancada quase não o move. O que se vê é o músculo se fechando, atrasado. Estes são alvos para o músculo (animação física), não impulso.",
        boca_do_estomago=[["0 a 90 ms", "nada, só a roupa e a pele afundam"], ["90 a 280 ms", "tronco dobra 24 graus à frente (direto) ou 13 (jab), ombros 30 mm à frente, os dois cotovelos descem 80 mm, queixo sobe 6"], ["280 ms a 1,2 s", "fica dobrado, boca aberta, sem respirar"], ["1,2 a 3 s", "volta aos poucos, puxando ar com barulho; guarda baixa 60 mm"]],
        figado=[["0 a 400 ms", "quase nada: ele até continua o que fazia"], ["400 ms a 1 s", "dobra 20 à frente e 14 para a direita dele, cotovelo direito cola na costela"], ["depois de 1 s", "direto forte: um joelho cede, ele desce acordado, a mão no lado. Quem decide a queda é a física, com a perna direita a 35% da força"]]),
      moles_do_rosto=dict(osso="testa, olhos e nariz: junto com a cabeça", pele_de_baixo=dict(frequencia_Hz=9, amortecimento=.18, atraso_ms=12, maior_desvio_mm=dict(jab=7, direto=11), regra="anda para o lado contrário do giro, passa do ponto e volta em 3 ou 4 ondas"), cabelo=dict(frequencia_Hz=4, amortecimento=.25), olho="fecha em 40 ms, reabre entre 150 e 300; tonto, um abre antes do outro"),
      quem_cai=dict(conta="use o maior giro da cabeça em rad/s, medido no jogo", balanca=15, tonto=22, apaga="abaixo de 30 nunca; de 30 a 55 a chance vai de 0 a 90%; não viu o soco, some 6", apagou="desligue TODO músculo em 30 ms, do pescoço para as pernas, e solte. Não se apara, não levanta a mão", tonto_faz="joelho a 45% da força por 0,4 s, um passo atrás ou para o lado do giro, guarda cai 90 mm por 0,8 s", aviso="números do jogo, para regular jogando"),
      os_pes="Jab não tira o pé do chão. Direto no queixo: peso vai para o calcanhar aos 80 ms e um passo atrás de 25 a 35 cm entre 180 e 420 ms, se o centro do corpo passar do calcanhar.",
      quando_e_voce=dict(camera="gira junto com a cabeça: 40% do ângulo, no máximo 14 de guinada, 9 de arfagem e 7 de rolagem; volta em 0,35 s. Opção de acessibilidade multiplica por 0 a 1.", nunca="não trave o mouse por mais de 0,15 s"))
    json.dump(J, open(os.path.join(SAI, 'reacao.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    if 'foto' in sys.argv:
        tar, nomes = [], []
        for (g, a, k) in (('jab', 'queixo', 'nao_viu'), ('direto', 'queixo', 'nao_viu'), ('direto', 'queixo', 'viu'), ('jab', 'bochecha', 'nao_viu'), ('direto', 'bochecha', 'nao_viu')):
            r = S[g, a, k]
            for ms in (0, 20, 40, 80, 130, 250):
                q = r['T'][ms*10, 1:10]; R1, R2, R3 = [Ro.from_rotvec(x).as_matrix() for x in (q[:3], q[3:6], q[6:9])]; c7 = R1@QUADRIL_C7*1000; A = R1@R2; nuca = c7 + A@C7_NUCA*1000; H = A@R3; cg = nuca + H@NUCA_CG*1000; h = lambda p: cg + H@np.array(p, float); t = lambda p: R1@np.array(p, float)
                pr = [(h((-12, 0, 32)), h((-8, 0, 12)), 84, 80, (.72, .50, .40)), (h((14, 0, -20)), h((50, 0, -78)), 58, 27, (.72, .50, .40)), (h((84, 0, 12)), h((98, 0, -18)), 9, 13, (.60, .36, .28)), (h((68, 31, 22)), h((72, 31, 22)), 12, 12, (.12, .10, .10)), (h((68, -31, 22)), h((72, -31, 22)), 12, 12, (.12, .10, .10)), (h((-14, 80, 0)), h((-10, 80, -22)), 13, 10, (.60, .36, .28)), (h((-14, -80, 0)), h((-10, -80, -22)), 13, 10, (.60, .36, .28)), (h((72, 18, -52)), h((72, -18, -52)), 6, 6, (.45, .16, .15)),
                      (nuca + H@np.array([0, 0, -10.]), c7, 54, 60, (.72, .50, .40)), (t((0, 175, 470)), t((0, -175, 470)), 62, 62, PANO), (t((0, 0, 420)), t((0, 0, 150)), 150, 135, PANO)]
                tar.append((pr, (900, -620, 700), (145, -4, 0), 250, 210, 34.)); nomes.append(f"{g} {a}{'' if k == 'nao_viu' else ', viu'} {ms} ms")
        folha(tar, nomes, 6, 'reacao.jpg')
