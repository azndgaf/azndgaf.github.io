# A loja por dentro, segunda mão. Parte do que estava entregue e troca por peça. python3 dentro.py ANTES SAIDA ATE(1 salão, 2 prateleira)
import sys, os, json, shutil, glob; from g import *; import copy
DE, PA, ATE = sys.argv[1], sys.argv[2], int(sys.argv[3]); J = json.load(open(DE + '/loja.json')); os.makedirs(PA, exist_ok=True)
for f in os.listdir(DE): os.path.isfile(DE + '/' + f) and not f.startswith('foto') and not os.path.exists(PA + '/' + f) and shutil.copy(DE + '/' + f, PA + '/' + f)
ARQ = {os.path.basename(f)[:-5]: Arq(f) for f in glob.glob(DE + '/*.gltf')}; SM = {s['malha']: s for s in J['soltos']}
def caixa_col(n, x0, x1, y0, y1, z0, z1, ang=0, eixo=None): m = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); m = m if eixo is None else np.array(eixo) + np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]]) @ (m - eixo); c = jogo([m[0], m[1], (z0 + z1) / 2]); h = [(x1 - x0) / 2, (z1 - z0) / 2, (y1 - y0) / 2]; J['colisao'].append(dict(nome=n, centro=[round(float(v), 4) for v in c], meio=[round(v, 4) for v in h], giro_graus=round(float(np.degrees(ang)), 2), unreal=dict(centro_cm=[round(float(c[i]) * 100, 2) for i in (0, 2, 1)], meio_cm=[round(h[i] * 100, 1) for i in (0, 2, 1)], yaw=round(float(-np.degrees(ang)), 2))))
def nova_malha(arq, nome, massa, mat):
    n = ARQ[arq].no(nome); P = np.concatenate([p['P'] for p in n['ps']]); s = dict(malha=nome, arquivo=arq + '.gltf', id=nome, massa_kg=massa, material=mat, medida_m=[round(float(v), 4) for v in np.ptp(P, 0)], centro_da_caixa_m=[round(float(v), 4) for v in (P.min(0) + P.max(0)) / 2], triangulos=sum(len(p['I']) for p in n['ps']), unidades=[]); J['soltos'].append(s); SM[nome] = s; return s
def assenta(s, x, y, z, yaw=0, tomba=0, deita=0): R = roda(yaw, tomba, deita); h = np.abs(R[1]) @ np.array(s['medida_m']) / 2; u = unidade(s, jogo([x, y, z + h]), R); s['unidades'].append(u); return u
if ATE >= 1:
    import salao_novo as SL; from fisica import derrama; a = Arq(); a.mat = {'M_fa_salao': mat_atlas('M_fa_salao', 'salao')}; J['cor_de_vertice'] = ['M_fa_ladrilho', 'M_fa_azulejo', 'M_fa_rejunte', 'M_fa_salao']; piv = {'pas_do_ventilador': (SL.VX, SL.VY, SL.VZ)}; fx = SL.Cena(); fx.nos = {k: v for k, v in SL.K.nos.items() if k not in SL.SOLTAS}; fx.junta(a, piv); ARQ['salao'] = a
    b = Arq(); b.mat = dict(a.mat); so = SL.Cena(); so.nos = {k: v for k, v in SL.K.nos.items() if k in SL.SOLTAS}; so.junta(b, solto=SL.SOLTAS); ARQ['solto_salao'] = b
    for k in SL.SOLTAS: s = nova_malha('solto_salao', k, *SL.INFO[k]); [assenta(s, *o) for o in SL.OND[k]]
    for k, x, y, z, g in SL.PAPELAO: s = SM[k]; z = {0: .0005, 1: .0005 + SM['caixa_papelao_44']['medida_m'][1] + .001, 9: 2.066}[z]; assenta(s, x, y, z, g)
    p = jogo(piv['pas_do_ventilador']); J['portas'].append(dict(objeto='pas_do_ventilador', arquivo='salao.gltf', tipo='ventilador', pivo=[round(float(v), 4) for v in p], gira_rpm=170, nota='ventilador de teto, eixo vertical; de noite para', unreal=dict(pivo_cm=[round(float(p[i]) * 100, 2) for i in (0, 2, 1)])))
    for c in [('ilha base', SL.IX - .4, SL.IX + .4, SL.IY0, SL.IY1, 0, .22), ('ilha meio', SL.IX - .24, SL.IX + .24, SL.IY0, SL.IY1, .22, .50), ('ilha alto', SL.IX - .12, SL.IX + .12, SL.IY0, SL.IY1, .50, .78), ('expositor', SL.EX - .215, SL.EX + .215, SL.EY - .155, SL.EY + .155, 0, .11), ('longarina assento', SL.LX - .74, SL.LX + .74, SL.LY - .19, SL.LY + .25, .36, .45), ('longarina encosto', SL.LX - .74, SL.LX + .74, SL.LY - .33, SL.LY - .19, .45, .85)]: caixa_col(*c)
    for i, (x, y, g, _) in enumerate(SL.CEST): hw, hd = SL.CW / 2, SL.CD / 2; [caixa_col(f'cestao {i + 1} {n}', x + a0, x + a1, y + b0, y + b1, z0, z1, g, (x, y)) for n, a0, a1, b0, b1, z0, z1 in (('fundo', -hw, hw, -hd, hd, .36, .40), ('lado 1', -hw - .01, -hw, -hd, hd, .4, .8), ('lado 2', hw, hw + .01, -hd, hd, .4, .8), ('lado 3', -hw, hw, -hd - .01, -hd, .4, .8), ('lado 4', -hw, hw, hd, hd + .01, .4, .8))]
    CX = [(0, [('C_sabonete', 72)]), (1, [('C_gastura', 9), ('C_brisa', 12), ('C_curativo', 9), ('C_dental', 9), ('C_noite', 6), ('C_garganta', 10), ('C_pelemansa', 6)])]
    import prateleira as PR
if ATE >= 2: PR.enche(J, SM, ARQ, assenta)
if ATE >= 1: PR.ilha(SM, SL, assenta); derrama(SM, SL, caixas=CX, unidade=unidade)
SM_ = {s['malha']: s for s in J['soltos']}
for k, a in ARQ.items():
    for n in a.nos:
        if n['nome'] in SM_ and k.startswith('solto'): SM_[n['nome']]['triangulos'] = sum(len(p['I']) for p in n['ps'])
fixo = {k: a.tri() for k, a in ARQ.items() if not k.startswith('solto')}; J['triangulos'] = dict(fixo=sum(fixo.values()), fixo_por_arquivo=fixo, solto_guardado=sum(a.tri() for k, a in ARQ.items() if k.startswith('solto')), solto_na_tela=sum(s['triangulos'] * len(s['unidades']) for s in J['soltos']))
[a.grava(PA + '/' + k + '.gltf') for k, a in ARQ.items()]; json.dump(J, open(PA + '/loja.json', 'w'), ensure_ascii=False, separators=(',', ':')); print(J['triangulos'], 'unidades', sum(len(s['unidades']) for s in J['soltos']))
