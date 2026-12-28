#!/usr/bin/env python3
"""Mapa de chão da Paulista e da Augusta, trecho a trecho e lote a lote.
python3 chao.py -> ../dados/chao-paulista.json, chao-augusta.json, chao-*-a.png, chao-*-b.png, planta-chao.jpg"""
import json, math, os, random, subprocess, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
P = .25; TMP = os.environ.get('TMPCHAO', '/tmp/chao'); os.makedirs(TMP, exist_ok=True); ERR = []; SEM = 0
# id: (nome, peça da Obra hoje, cor, albedo, junta, som do passo, atrito seco, atrito molhado, como envelhece)
TIPOS = {
 'asfalto_novo': ('asfalto novo, escuro e liso', 'asfalto', '#38393b', .07, None, 'asfalto', .9, .6, 'clareia em uns 3 anos'),
 'asfalto_velho': ('asfalto velho, cinza, com a pedra à mostra', 'asfalto', '#6b6a67', .15, None, 'asfalto', .95, .65, 'perde o fino e fica áspero'),
 'asfalto_recapeado': ('recape de uma faixa só, com emenda reta', 'asfalto', '#4a4a4b', .10, None, 'asfalto', .92, .62, 'a emenda abre e enche de areia'),
 'asfalto_jacare': ('asfalto trincado em jacaré', 'asfalto', '#5d5c59', .13, None, 'asfalto', .88, .55, 'solta em placa e vira buraco'),
 'asfalto_vala': ('faixa de vala fechada, mais escura e afundada', 'asfalto', '#434345', .09, None, 'asfalto', .9, .58, 'afunda 1 a 3 cm e empoça'),
 'concreto_pista': ('placa de concreto com junta, no ponto de ônibus', 'concreto', '#a19d94', .32, [5, 3.5], 'concreto', .85, .6, 'mancha de óleo e pneu'),
 'sarjeta': ('sarjeta de concreto, 30 cm', 'concreto', '#8b877e', .25, [3, .3], 'concreto', .8, .4, 'terra, folha e limo'),
 'concreto': ('concreto moldado no lugar, liso', 'grafite', '#8d8d8c', .27, [4, 3], 'concreto', .85, .55, 'escurece e ganha chiclete'),
 'concreto_ranhurado': ('concreto grosso com ranhura, na entrada de carro', 'concreto', '#94918a', .28, [2, 2], 'concreto', .95, .75, 'marca de pneu'),
 'cimento': ('cimento desempenado', 'concreto', '#a39e94', .33, [1.5, 1.5], 'concreto', .8, .5, 'trinca fina e remendo'),
 'cimento_cru': ('cimento cru de obra, áspero, com respingo', 'remendo', '#b0aa9e', .38, None, 'concreto_aspero', .95, .8, 'esfarela na borda'),
 'placa_concreto': ('placa pré-moldada de concreto', 'concreto', '#a7a49b', .35, [.5, .5], 'placa', .85, .6, 'placa solta que balança'),
 'intertravado': ('bloco de concreto 20 x 10 cm, cinza-escuro', 'grafite', '#6d6c6a', .16, [.2, .1], 'bloco', .9, .7, 'afunda na trilha, mato na junta'),
 'ladrilho_9': ('ladrilho hidráulico de nove quadrados, 20 cm', 'ladrilho', '#9b978c', .30, [.2, .2], 'ladrilho', .75, .5, 'relevo gasto na trilha'),
 'ladrilho_paulista': ('ladrilho paulista de desenho geométrico, 20 cm, preto e branco', 'ladrilho', '#8f8d88', .28, [.2, .2], 'ladrilho', .7, .4, 'o preto vira cinza'),
 'mosaico_onda': ('mosaico português, desenho em onda', 'mosaico', '#a8a49a', .35, [.05, .05], 'pedra', .7, .35, 'pedra solta e buraco com areia'),
 'mosaico_faixa': ('mosaico português, faixas largas', 'mosaico', '#b0aca2', .37, [.05, .05], 'pedra', .7, .35, 'pedra solta e buraco com areia'),
 'mosaico_losango': ('mosaico português, losangos', 'mosaico', '#9d998f', .32, [.05, .05], 'pedra', .7, .35, 'pedra solta e buraco com areia'),
 'granito_claro': ('placa de granito cinza flameado, 60 x 60', 'granito', '#a9a7a3', .36, [.6, .6], 'pedra', .75, .5, 'quase não muda'),
 'granito_escuro': ('placa de granito escuro, 60 x 40', 'granito', '#5d5c5e', .13, [.6, .4], 'pedra', .75, .45, 'risco claro de carrinho'),
 'miracema': ('pedra miracema, filete irregular cinza-rosado', 'concreto', '#94877c', .25, [.4, .15], 'pedra', .85, .6, 'lasca na camada'),
 'caquinho': ('caco de cerâmica vermelho, com preto e amarelo', 'caquinho', '#8f4f40', .15, None, 'ceramica', .65, .35, 'caco que falta mostra cimento'),
 'granilite': ('granilite de entrada, com filete de latão', 'concreto', '#b9b2a6', .42, [1.2, 1.2], 'pedra', .6, .35, 'fosco na trilha'),
 'tatil_claro': ('piso tátil de concreto claro, 40 cm', 'tatil', '#c4c2bb', .50, [.4, .4], 'concreto', .9, .7, 'relevo gasto, chiclete aparece'),
 'tatil_amarelo': ('piso tátil amarelo', 'tatil', '#c49a2c', .38, [.25, .25], 'concreto', .9, .7, 'desbota e solta'),
 'paralelepipedo': ('paralelepípedo de granito', 'granito', '#77736c', .18, [.2, .12], 'pedra', .8, .5, 'afunda, areia na junta'),
 'terra_canteiro': ('terra de canteiro, com raiz e folha', 'remendo', '#5f4a37', .10, None, 'terra', .7, .45, 'compacta'),
}
TI = {k: i+1 for i, k in enumerate(TIPOS)}
# recuo de cada prédio da Paulista (da calçada até a parede): é aqui que o piso muda de dono
RECUO = {'m1490': [('miracema', 1)], 'm1510': [('placa_concreto', .6)], 'm1636': [('granito_escuro', 1)], 'm1682': [('mosaico_faixa', .55), ('granito_claro', .45)], 'm1728': [('granito_claro', 1)], 'm1754': [('mosaico_losango', 1)], 'm1499': [('granilite', .5), ('intertravado', .5)], 'm1471': [('ladrilho_9', 1)], 'm1745': [('mosaico_faixa', .4), ('miracema', .3), ('cimento', .3)]}
# Augusta: do número maior para o menor, na ordem em que se desce. (tipo, parte da frente, tom, idade)
AUG = {'p1712': [('intertravado', .62, -.1, .45), ('granilite', .16, .2, .5), ('ladrilho_9', .22, 0, .6)], 'p1680': [('ladrilho_paulista', .55, .1, .6), ('granilite', .2, -.2, .65), ('ladrilho_paulista', .25, -.45, .85)], 'p1638': [('cimento', .7, .15, .5), ('caquinho', .3, -.1, .8)],
 'o1': [('mosaico_onda', .72, 0, .75), ('cimento', .28, .35, .2)], 'o2': [('mosaico_faixa', .38, -.2, .7), ('granito_escuro', .24, 0, .35), ('mosaico_faixa', .38, .15, .8)], 'p1594': [('ladrilho_9', 1, -.2, .75)], 'p1562': [('placa_concreto', .4, .1, .55), ('concreto_ranhurado', .14, 0, .5), ('placa_concreto', .2, -.35, .7), ('intertravado', .26, .1, .3)],
 'i1693': [('miracema', .5, 0, .55), ('granilite', .13, .1, .5), ('miracema', .37, .35, .35)], 'i1655': [('intertravado', .42, .15, .3), ('concreto_ranhurado', .12, -.2, .4), ('intertravado', .2, -.35, .6), ('placa_concreto', .26, 0, .45)], 'i1619': [('granito_claro', 1, .1, .1)], 'i1603': [('ladrilho_9', 1, .1, .9)], 'i1593': [('caquinho', 1, 0, .85)], 'i1585': [('mosaico_losango', 1, -.15, .7)], 'i1577': [('cimento_cru', .35, .1, .3), ('concreto_ranhurado', .4, -.3, .65), ('cimento', .25, -.2, .7)], 'i1563': [('ladrilho_paulista', 1, -.2, .8)], 'i1559': [('cimento', .6, -.1, .6), ('cimento_cru', .4, .25, .15)],
 'p1522': [('miracema', .7, -.15, .5), ('granito_escuro', .3, .1, .3)], 'p1508': [('mosaico_onda', .36, .1, .7), ('granito_claro', .2, -.1, .3), ('mosaico_onda', .3, -.25, .85), ('cimento', .14, .3, .15)], 'p1492': [('ladrilho_paulista', .6, .15, .55), ('ladrilho_9', .4, -.1, .7)], 'p1470': [('caquinho', .45, .15, .75), ('cimento', .55, -.2, .6)], 'p1448': [('placa_concreto', .6, .05, .5), ('concreto_ranhurado', .18, -.15, .55), ('placa_concreto', .22, -.3, .7)],
 'i1509': [('ladrilho_9', .3, 0, .65), ('mosaico_faixa', .24, -.1, .7), ('concreto_ranhurado', .09, 0, .5), ('intertravado', .37, 0, .25)], 'i1475': [('mosaico_losango', .33, .15, .6), ('granilite', .32, 0, .45), ('mosaico_losango', .35, -.2, .75)], 'i1459': [('cimento', .55, .2, .35), ('ladrilho_9', .45, -.3, .8)], 'i1449': [('granito_escuro', .7, .1, .3), ('granito_claro', .3, 0, .25)]}
CASA = {'ladrilho': 'ladrilho_9', 'concreto': 'cimento', 'granito': 'granito_claro', 'mosaico': 'mosaico_losango', 'remendo': 'cimento', 'caquinho': 'caquinho', 'grafite': 'concreto', 'tatil': 'tatil_amarelo'}
SUJA = dict(boteco=.22, bar=.2, lanchonete=.16, padaria=.1, restaurante=.1, mercado=.1, cafe=.05, farmacia=.02)
r2 = lambda v: round(float(v), 2)
class Mapa:
    def __init__(s, nome, arq, x0, z0, nx, nz):
        s.nome, s.x0, s.z0, s.nx, s.nz, s.arq = nome, x0, z0, nx, nz, arq; b = f'{TMP}/{nome}'; os.path.exists(b+'.bin') and SEM or subprocess.run(['node', 'chao_campos.mjs', arq, b, *map(str, (x0, z0, nx, nz, P))], check=True)
        A = np.fromfile(b+'.bin', np.float32).reshape(nz, nx, 5); s.R, s.S, s.Dd, s.L, s.lote = (A[..., i] for i in range(5)); s.J = json.load(open(b+'.json')); s.pe = []; s.em = []; s.rem = []; s.tam = []; s.est = []; s.rnd = random.Random(nome+str(SEM))
        s.ruas = {r['id']: (i, r) for i, r in enumerate(s.J['ruas'])}; s.T = np.zeros((nz, nx), np.uint8); s.tom = np.zeros((nz, nx)); s.id = np.full((nz, nx), .5)
    def xz(s, rua, sv, d, lado):
        r = s.ruas[rua][1]; e = r['eixo'][int(max(0, min(len(r['eixo'])-1, round(sv))))]; m = e[5] if lado > 0 else e[4]; return r2(e[0]+e[3]*lado*(m+d)+e[2]*(sv-round(sv))), r2(e[1]-e[2]*lado*(m+d)+e[3]*(sv-round(sv)))
    def peca(s, rua, lado, s0, s1, d0, d1, tipo, tom=0, idade=.5, camada='calcada', lote=None, base='nosso', **k):
        if s1-s0 < .15: return
        s.pe.append(dict(id='%s%d' % (s.nome[0], len(s.pe)), camada=camada, rua=rua, lado=lado, lote=lote, s=[r2(s0), r2(s1)], d=[r2(d0), r2(d1)], tipo=tipo, tom=r2(tom), idade=r2(idade), base=base, **k))
        i = s.ruas[rua][0]; m = (s.R == i) & (s.S >= s0) & (s.S < s1) & (s.Dd >= d0) & (s.Dd < d1) & ((s.L == lado) if lado else True); s.T[m] = TI[tipo]; s.tom[m] = tom; s.id[m] = idade
    def emenda(s, rua, lado, sv, d, a, b):
        R = s.rnd; k = R.choice(['corte seco, com fresta e mato', 'filete de cimento torto', 'junta com areia preta', 'um invade o outro por uns 10 cm']); s.em.append(dict(rua=rua, lado=lado, s=r2(sv), d=[r2(d[0]), r2(d[1])], de=a, para=b, junta_mm=R.randint(6, 28), degrau_mm=R.choice([0, 0, 4, 6, 8, 10, 14, 18]) * R.choice([1, -1]), como=k))
    def remendo(s, rua, lado, sv, d, w, h, tipo, tom, quem, giro=0):
        x, z = s.xz(rua, sv, d, lado or 1); s.rem.append(dict(x=x, z=z, rua=rua, s=r2(sv), d=r2(d), ao_longo=r2(w), na_largura=r2(h), giro=giro, tipo=tipo, tom=r2(tom), idade=r2(s.rnd.uniform(.05, .6)), quem=quem, borda_mm=s.rnd.randint(-15, 12)))
        i = s.ruas[rua][0]; m = (s.R == i) & (abs(s.S-sv) < w/2) & (abs(s.Dd-d) < h/2) & ((s.L == lado) if lado else True); s.T[m] = TI[tipo]; s.tom[m] = tom; s.id[m] = s.rem[-1]['idade']
    def fecha(s):
        """umidade, sujeira e uso: conta a partir do lugar"""
        R = np.random.default_rng(7); zz, xx = np.mgrid[0:s.nz, 0:s.nx]; X = s.x0+(xx+.5)*P; Z = s.z0+(zz+.5)*P; calc = s.Dd >= 0; D = s.Dd
        def ruido(e): g = R.random((int(s.nz*P/e)+3, int(s.nx*P/e)+3)); return np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((s.nx, s.nz), Image.BICUBIC))/255.
        n1, n2, n3 = ruido(6), ruido(1.6), ruido(13); par = np.full(D.shape, 9.)       # distância até a parede
        dentro = (s.lote >= 0) & (s.T == 0)
        from scipy.ndimage import distance_transform_edt as edt
        par = edt(~dentro)*P if dentro.any() else par; F = np.where(par < 40, D+par, 10); meio = np.clip(D/np.maximum(F, .5), 0, 1)
        uso = np.where(calc, np.exp(-((meio-.5)/.3)**2)*np.where(F > 5, .9, .8), 0.); sujo = np.where(calc, .30+.38*np.exp(-par/.35)+.25*np.exp(-np.maximum(D, 0)/.35), .32+.5*np.exp(-np.maximum(-D, 0)/.5)); umi = np.where(calc, .12+.28*np.exp(-par/.5), .12+.45*np.exp(-np.maximum(-D, 0)/.45))
        pis = ~calc; mp = [r['me']+r['md'] for r in s.J['ruas']]
        for i, r in enumerate(s.J['ruas']):                                             # trilha de pneu: duas por faixa
            nf = max(1, (r['faixas'] or 2)/2); lw = (r['me']+r['md'])/2/nf; u = (-D % lw)/lw; k = pis & (s.R == i); uso[k] = (.25+.65*np.maximum(np.exp(-((u-.25)/.1)**2), np.exp(-((u-.75)/.1)**2)))[k]; sujo[k] += (.18*np.exp(-((u-.5)/.12)**2))[k]    # óleo pinga no meio da faixa
        def bola(x, z, r, v, c): g = np.exp(-((X-x)**2+(Z-z)**2)/r**2)*v; c += np.where(calc, g, g*.4)
        for m in s.J['mobilia']:
            q = (m['x'], m['z']); t = m['tipo']
            if t == 'arvore': bola(*q, 2.4, .22, umi); bola(*q, 2.2, .22, sujo)
            elif t == 'ponto': bola(*q, 4, .35, uso); bola(*q, 3, .25, sujo)
            elif t in ('lixeira', 'cacamba'): bola(*q, 1.1, .4, sujo); bola(*q, .8, .2, umi)
            elif t in ('banca', 'camelo'): bola(*q, 3, .25, uso); bola(*q, 2, .2, sujo)
            elif t == 'poste': bola(*q, .6, .35, sujo); bola(*q, .5, .3, umi)
        for r in s.J['ruas']:
            for l in r['lotes']:
                t = l.get('terreo') or []; tot = sum(q['larg'] for q in t)
                if not tot: continue
                a, b = np.array(l['frente'][0], float), np.array(l['frente'][1], float); u0 = .5*(np.hypot(*(b-a))-tot)
                for q in t:
                    c = a+(b-a)/np.hypot(*(b-a))*(u0+q['larg']/2); u0 += q['larg']
                    if q['tipo'] in ('loja', 'portaria', 'galeria'): bola(*c, 1.8, .4, uso)
                    if q.get('ramo') in SUJA: bola(*c, 2.4, SUJA[q['ramo']], sujo); bola(*c, 2.2, SUJA[q['ramo']]*.9, umi)
        uso = np.clip(uso, 0, 1); lisa = np.where(calc, uso, 0); sujo = np.clip(sujo*(.65+.7*n1)*(1-.35*lisa)+.12*(n2-.5), 0, 1); umi = np.clip(umi*(.6+.8*n2)+.12*(n3-.5), 0, 1); idade = np.clip(s.id+.10*(n1-.5)+np.where(calc, .06, 0)*(n2-.5), 0, 1); vale = s.T > 0
        s.c = dict(idade=idade, umidade=umi, sujeira=sujo, uso=uso); q8 = lambda v: np.where(vale, np.clip(v*255, 0, 255), 0).astype(np.uint8)
        Image.fromarray(np.dstack([q8(idade), q8(umi), q8(sujo)])).save(f'../dados/chao-{s.nome}-a.png'); Image.fromarray(np.dstack([q8(uso), np.where(vale, s.T*8, 0).astype(np.uint8), q8(s.tom*.5+.5)])).save(f'../dados/chao-{s.nome}-b.png')
        for p in s.pe:                                                                 # a média da peça, para quem não usa o mapa
            m = (s.R == s.ruas[p['rua']][0]) & (s.S >= p['s'][0]) & (s.S < p['s'][1]) & (s.Dd >= p['d'][0]) & (s.Dd < p['d'][1]) & ((s.L == p['lado']) if p['lado'] else True) & vale; p.update({k: r2(v[m].mean()) if m.any() else None for k, v in (('umidade', umi), ('sujeira', sujo), ('uso', uso))})
        s.var = r2((lambda v: (np.percentile(v, 90)-np.percentile(v, 10))/np.median(v))((1+.12*s.tom[s.T == TI['concreto']])*(1-.10*(idade[s.T == TI['concreto']]-.5)))) if (s.T == TI['concreto']).any() else None
    def confere(s):
        """regra do pedido: nenhum trecho de 20 m com um chão só; nada que se repita em 50 m"""
        s.nota = {}
        for rid, (i, r) in s.ruas.items():
            if r['disco'] or r['comp'] < 40: continue
            for lado in (1, -1):
                for cam, dd in (('calcada', 1.6), ('calcada2', 8.0 if s.nome == 'paulista' and rid == 'paulista' else 1.0), ('pista', -2.2)):   # na pista vale a meia largura toda: basta uma faixa mudar
                    q = []
                    for sv in np.arange(1, r['comp']-1, 1.):
                        x, z = s.xz(rid, sv, dd, lado); a, b = int((x-s.x0)/P), int((z-s.z0)/P)
                        q.append((int(s.T[b, a]), round(float(s.tom[b, a])*5), round(float(s.id[b, a])*5)) if 0 <= a < s.nx and 0 <= b < s.nz and s.T[b, a] and s.R[b, a] == i and (s.L[b, a] == lado) and (s.Dd[b, a] >= 0) == (dd > 0) else None)
                    if dd < 0:
                        q = []
                        for sv in np.arange(1, r['comp']-1, 1.):
                            f = []
                            for dq in ((-1.8, -5.2, -8.6, -12) if (r['me'] > 10) else (-1.8, -5.2) if r['me'] > 7 else (-1.8, -3.4)):
                                x, z = s.xz(rid, sv, dq, lado); a, b = int((x-s.x0)/P), int((z-s.z0)/P)
                                if 0 <= a < s.nx and 0 <= b < s.nz and s.T[b, a] and s.R[b, a] == i: f.append((int(s.T[b, a]), round(float(s.tom[b, a])*5)))
                            q.append(tuple(f) or None)
                    maior = n = 0; ant = None
                    for v in q: n = n+1 if v is not None and v == ant else (1 if v is not None else 0); ant = v; maior = max(maior, n)
                    rep = 0
                    for o in range(10, 51):
                        for k in range(0, len(q)-o-24, 4):
                            a, b = q[k:k+24], q[k+o:k+o+24]; ok = [(u, w) for u, w in zip(a, b) if u and w]
                            if len(ok) > 18 and len(set(a)) > 1: rep = max(rep, sum(u == w for u, w in ok)/len(ok))
                    s.nota[f'{rid} {"+" if lado > 0 else "-"} {cam}'] = dict(maior_trecho_igual_m=maior, repete=r2(rep), chaos=len({v[0] for v in q if v}))
                    if maior > 20: ERR.append((s.nome, rid, lado, cam, 'trecho igual de %d m' % maior))
                    if rep > .7: ERR.append((s.nome, rid, lado, cam, 'repete', r2(rep)))
    def grava(s, sobre, **k):
        c = dict(formato='chao-1', de=s.arq.replace('../../', 'campo/'), sobre=sobre, licenca='Rua, lote, árvore e poste: GeoSampa / Prefeitura de São Paulo (CC BY-SA 4.0) e © colaboradores do OpenStreetMap (ODbL). O tipo de piso de cada lote é escolha nossa por época e uso do prédio, não levantamento.',
          como_ler=dict(eixo='s: metros ao longo do eixo da rua, como em criaChao().em(); d: metros a partir da guia, positivo na calçada e negativo na pista; lado: sinal de `lat` no criaChao (0 = os dois). x e z já nos eixos do jogo.', ordem='pinte pecas na ordem da lista: a de baixo cobre a de cima. Depois remendos, tampas e estragos.', tom='de -1 a 1; 1 clareia o albedo em 12%, -1 escurece 12%', numeros='idade, umidade, sujeira e uso de 0 a 1. Uso alto alisa e limpa a calçada; na pista é a trilha do pneu.', umidade='é a mancha de sempre, com tempo seco. Na chuva some com a do jogo.', emenda='degrau_mm positivo: sobe para quem anda no sentido de s'),
          mapa=dict(a=f'chao-{s.nome}-a.png', b=f'chao-{s.nome}-b.png', x0=s.x0, z0=s.z0, passo_m=P, largura=s.nx, altura=s.nz, linha='z cresce para baixo na imagem', a_canais='R idade, G umidade, B sujeira', b_canais='R uso, G tipo x 8 (número em tipos[].n; leia sem filtro), B tom (0,5 = neutro)', variacao_do_concreto=s.var, vazio='G de b = 0: fora do mapa, deixe como está'),
          tipos=[dict(n=TI[t], id=t, nome=v[0], peca_da_obra_hoje=v[1], cor=v[2], albedo=v[3], junta_m=v[4], som=v[5], atrito_seco=v[6], atrito_molhado=v[7], envelhece=v[8]) for t, v in TIPOS.items()], **k, conferido=s.nota, pecas=s.pe, emendas=s.em, remendos=s.rem, tampas=s.tam, estragos=s.est)
        open(f'../dados/chao-{s.nome}.json', 'w').write('{\n'+',\n'.join(f'{json.dumps(a)}: '+(('[\n'+',\n'.join(json.dumps(q, ensure_ascii=False) for q in b)+'\n]') if isinstance(b, list) and b and isinstance(b[0], dict) else json.dumps(b, ensure_ascii=False)) for a, b in c.items())+'\n}\n')
TAMPA = [('telefonia', .7, .45), ('energia', .6, .6), ('esgoto', .62, .62), ('agua', .2, .2), ('gas', .15, .15)]
def comum(M, rua, lado, s0, s1, prof, tipo_rem, dens):
    """tampas, remendo de concessionária e estrago num pedaço de calçada"""
    R = M.rnd; L = s1-s0; usados = []
    def lugar(w):
        for _ in range(40):
            v = R.uniform(s0+w, s1-w) if s1-s0 > 2*w else (s0+s1)/2
            if all(abs(v-q) > w+.5 for q in usados): usados.append(v); return v
        return R.uniform(s0, s1)
    for _ in range(int(L/10*dens['tampa']+R.random())):
        t = R.choices(TAMPA, [4, 2, 2, 3, 1])[0]; v = lugar(t[1]/2); d = R.uniform(.5, max(.7, min(prof-.4, 4.5))); x, z = M.xz(rua, v, d, lado); M.tam.append(dict(x=x, z=z, rua=rua, s=r2(v), d=r2(d), modelo=t[0], redonda=t[0] == 'esgoto', larg=t[1], comp=t[2], desnivel_mm=R.choice([-12, -6, -3, 0, 0, 2, 5]), gasto=r2(R.uniform(.2, .95)), balanca=R.random() < .12))
        if R.random() < .3: M.remendo(rua, lado, v, d, t[1]+.45, t[2]+.45, tipo_rem, R.choice([.45, -.3, .3]), {'telefonia': 'telefonia', 'energia': 'energia', 'esgoto': 'esgoto', 'agua': 'água', 'gas': 'gás'}[t[0]])
    for _ in range(int(L/10*dens['remendo']+R.random())): w = R.uniform(.6, 1.8); M.remendo(rua, lado, lugar(w/2), R.uniform(.5, max(.6, prof-.6)), w, min(prof*.8, R.uniform(.5, 1.6)), tipo_rem, R.choice([.5, .35, -.25, -.4]), R.choice(['água', 'água', 'gás', 'telefonia', 'energia']))
def paulista():
    M = Mapa('paulista', '../../obra/dados/masp.json', -112, -34, 1248, 272); R = M.rnd; O = json.load(open(M.arq)); MI = json.load(open('../dados/miudeza-masp.json'))
    r = 'paulista'; vaos = {-1: [(-112, -52.5), (-52.5, 45), (45, 127), (127, 200)], 1: [(-112, -52.5), (-52.5, 127), (127, 200)]}   # -1 = lado do MASP (z > 0)
    # pista: faixa a faixa
    for lado in (1, -1):
        for f, (d0, d1) in enumerate(((-3.45, -.3), (-6.9, -3.45), (-10.35, -6.9), (-13.8, -10.35))):
            v = -R.uniform(0, 14); ant = None
            while v < 312:
                L = R.uniform(14, 48); t = R.choices(['asfalto_velho', 'asfalto_recapeado', 'asfalto_novo', 'asfalto_jacare'], [7, 4, 1, .8 if f < 2 else .2])[0]; L = min(L, 12) if t == 'asfalto_jacare' else L; to = R.choice([-.5, -.2, .1, .4])
                while (t, to) == ant or t == ant and ant[0] and t == ant[0] and abs(to-ant[1]) < .3: to = R.choice([-.4, -.2, 0, .2, .4]); t = R.choice(['asfalto_velho', 'asfalto_recapeado'])
                M.peca(r, lado, max(0, v), min(312, v+L), d0, d1, t, to, dict(asfalto_velho=.7, asfalto_recapeado=.35, asfalto_novo=.1, asfalto_jacare=.9)[t]+R.uniform(-.08, .08), 'pista'); f and f < 3 and R.random() < .3 and M.peca(r, lado, max(0, v), min(312, v+L), d0-3.45, d1, t, to, .6, 'pista'); ant = (t, to); v += L
        M.peca(r, lado, 0, 312, -.3, 0, 'sarjeta', 0, .6, 'pista')
        v = R.uniform(5, 20)
        while v < 300: L = R.uniform(9, 26); M.remendo(r, lado, v+L/2, -R.choice([1.5, 4.8, 8.3]), L, .7, 'asfalto_vala', R.choice([-.3, .1]), R.choice(['água', 'gás', 'telefonia'])); v += L+R.uniform(12, 34)
        for _ in range(16): M.remendo(r, lado, R.uniform(3, 309), -R.uniform(.9, 12.8), R.uniform(.8, 3.4), R.uniform(.7, 2.2), R.choice(['asfalto_novo', 'asfalto_recapeado']), R.choice([-.3, 0, .3]), R.choice(['tapa-buraco', 'água', 'esgoto']), R.choice([0, 0, 3, -4]))
    for m in M.J['mobilia']:
        if m['tipo'] == 'ponto': M.peca(r, m['lado'], m['s']-13, m['s']+13, -3.45, -.3, 'concreto_pista', 0, .4, 'pista', base='nosso: a placa de concreto no ponto é típica de corredor; não confirmei neste')
    garag = {}
    for q in M.J['ruas'][0]['lotes']:
        t = q['terreo'] or []; tot = sum(e['larg'] for e in t); u = .5*(q['s1']-q['s0']-tot)
        for e in t:
            if e['tipo'] == 'garagem': garag.setdefault(q['lado'], []).append((q['s0']+u, q['s0']+u+e['larg']))
            u += e['larg']
    for lado, vs in vaos.items():
        for x0, x1 in vs:
            a, b = x0+112, x1+112; viz = []
            for d0, d1 in ((.14, 2.7), (2.7, 5.6), (6.0, 10.2)):
                v = a; ant = 9; viz2 = []
                while v < b-.1:
                    L = R.choice([4, 4, 8, 8, 12]); L = b-v if b-v-L < 3 else L; novo = R.random() < .34; ruim = [ant]+[q[2] for q in viz if q[0] < v+L and q[1] > v]; ops = [q for q in (-.75, -.5, -.25, 0, .25, .5, .8) if all(abs(q-w) > .2 for w in ruim)] or [.8 if ant < 0 else -.75]; to = R.choice(ops if not novo else [q for q in ops if q >= .25] or ops)
                    M.peca(r, lado, v, v+L, d0, d1, 'concreto', to, R.uniform(.08, .3) if novo else R.uniform(.45, .7), base='tipo medido em foto livre; divisão dos panos, tom e idade nossos', junta_a_cada_m=4, pano='refeito depois' if novo else 'da reforma de 2008'); viz2.append((v, v+L, to)); M.emenda(r, lado, v, (d0, d1), 'concreto', 'concreto') if v > a and novo else 0; ant = to; v += L
                viz = viz2
            M.peca(r, lado, a+(9.5 if x0 > -112 else 0), b-(9.5 if x1 < 200 else 0), 5.6, 6.0, 'tatil_claro', .1, .5, base='medido em foto livre')
            for g0, g1 in garag.get(lado, []):
                if a < g0 < b: M.peca(r, lado, g0-.4, g1+.4, .14, 10.2, 'concreto_ranhurado', -.3, .5, lote='garagem')
            comum(M, r, lado, a+(8 if x0 > -112 else 0), b-(8 if x1 < 200 else 0), 10.2, 'cimento', dict(tampa=0, remendo=.9))
    for q in M.J['ruas'][0]['lotes']:
        if q['id'] in RECUO:
            v = q['s0']-1; W = q['s1']-q['s0']+2
            for t, f in RECUO[q['id']]: M.peca(r, q['lado'], v, v+W*f, 10.2, q['d'], t, R.choice([-.2, .1, .25]), .3 if t.startswith('granito') else .6, 'recuo', q['id']); v += W*f
            M.em.append(dict(rua=r, lado=q['lado'], s=[r2(q['s0']), r2(q['s1'])], d=10.2, de='concreto', para=RECUO[q['id']][0][0], junta_mm=R.randint(8, 20), degrau_mm=R.choice([0, 5, 10, 20]), como='divisa do lote, ao longo da rua'))
    for c in MI['coisas']:                                                             # o que já estava medido e publicado: posição igual
        if c['tipo'] in ('tampa_ret', 'tampa_redonda'): M.tam.append(dict(x=c['x'], z=c['z'], giro=c['giro'], modelo=R.choice(['telefonia', 'telefonia', 'energia']) if c['tipo'] == 'tampa_ret' else 'esgoto', redonda=c['tipo'] != 'tampa_ret', larg=c['tam'][0], comp=c['tam'][1], desnivel_mm=R.choice([-10, -5, -2, 0, 0, 3]), gasto=r2(R.uniform(.2, .95)), balanca=R.random() < .08, de='miudeza-masp.json'))
    for k in range(int(125/3.1)):                                                      # o resto do trecho, na mesma contagem
        for lado in (1, -1):
            sv = 187+k*3.1+R.uniform(-1, 1)
            if not any(a+120 < sv < b+104 for a, b in vaos[lado]) or sv > 311: continue
            t = R.choices(TAMPA, [5, 2, 3, 1, .5])[0]; d = R.uniform(1.2, 8.6); x, z = M.xz(r, sv, d, lado); M.tam.append(dict(x=x, z=z, rua=r, s=r2(sv), d=r2(d), modelo=t[0], redonda=t[0] == 'esgoto', larg=t[1], comp=t[2], desnivel_mm=R.choice([-10, -5, 0, 0, 3]), gasto=r2(R.uniform(.2, .95)), balanca=False))
    for i, tr in enumerate(M.J['ruas'][1:]): travessa(M, tr['id'], [('concreto', 9), ('cimento', 7), ('mosaico_faixa', 8), ('intertravado', 10), ('miracema', 7), ('cimento', 6), ('ladrilho_9', 9)][i:]+[('placa_concreto', 8), ('concreto', 6)], perto=lambda sv, tr=tr: abs(tr['eixo'][int(max(0, min(sv, tr['comp'])))][1]) < 24)
    estragos(M, 1.0); M.confere(); M.fim = lambda: (M.fecha(), M.grava('Chão da Avenida Paulista em volta do MASP, dos dois lados. A calçada pública é um concreto só, desde a reforma de 2008: aqui ela varia por pano concretado, idade, remendo, tampa, sujeira e trilha. O piso que muda de verdade é o do recuo de cada prédio, da linha de 10,2 m até a parede.', real=dict(calcada='concreto moldado no lugar, cinza médio, junta a cada 4 m, faixa tátil clara. Visto em três fotos livres; ver calcada-inventario.json', nao_usar='mosaico português na faixa pública: é a Paulista de antes de 2008', vao='o piso debaixo do MASP ficou fora do mapa: não achei fonte aberta que confirme o material'))); return M
def travessa(M, rid, ciclo, perto=lambda s: False, lotes=False):   # perto da avenida a esquina é do piso dela
    i, r = M.ruas[rid]; R = M.rnd; W = {1: r['md'], -1: r['me']}
    for lado in (1, -1):
        v = -R.uniform(0, 8); ant = None
        while v < r['comp']:
            L = R.uniform(9, 18); t = R.choice([q for q in ('asfalto_velho', 'asfalto_velho', 'asfalto_recapeado', 'asfalto_jacare', 'asfalto_novo') if q != ant])
            M.peca(rid, lado, max(0, v), min(r['comp'], v+L), -W[lado]-.1, -.3, t, R.choice([-.4, -.1, .2]), dict(asfalto_velho=.75, asfalto_recapeado=.4, asfalto_novo=.12, asfalto_jacare=.9)[t], 'pista')
            ant = t; v += L
        M.peca(rid, lado, 0, r['comp'], -.3, 0, 'sarjeta', -.2, .75, 'pista'); v = 0; k = lado > 0 and 3 or 0; ant = None
        ocup = sorted((l['s0'], l['s1']) for l in r['lotes'] if l['lado'] == lado) if lotes else []
        while v < r['comp']-.2:
            t, L = ciclo[k % len(ciclo)]; L *= R.uniform(.75, 1.25); k += R.choice([1, 1, 2]); t = ciclo[(k+1) % len(ciclo)][0] if t == ant and not perto(v+L/2) else t
            if perto(v+L/2): t = 'concreto'
            M.peca(rid, lado, v, min(r['comp'], v+L), .14, 12, t, R.choice([-.35, -.1, .1, .35]), R.uniform(.3, .85)); M.emenda(rid, lado, v, (.14, 3.2), ant, t) if ant else 0
            ant = t; v += L
        for l in r['lotes'] if lotes else []:
            if l['lado'] == lado and l.get('piso') and not l['id'].startswith('mur'): M.peca(rid, lado, l['s0'], l['s1'], .14, 3, CASA[l['piso']], R.choice([-.3, -.1, .1, .3]), .25+.6*(l.get('estado') or .4), lote=l['id'], base='piso da casa: Obra'); M.emenda(rid, lado, l['s0'], (.14, 1.8), ant, CASA[l['piso']]); ant = CASA[l['piso']]
        comum(M, rid, lado, 1, r['comp']-1, 2.6, 'cimento_cru', dict(tampa=1.6, remendo=1.0))
def augusta():
    M = Mapa('augusta', '../../obra/dados/augusta.json', 540, 24, 312, 1072); R = M.rnd; r = 'augusta'; T = M.ruas[r][1]; O = json.load(open(M.arq)); esq = [(-1, 1.5), (147, 162.5), (252.5, 267)]
    for lado, faixas in ((1, ((-3.6, -.3), (-7.6, -3.6))), (-1, ((-3.6, -.3), (-7.6, -3.6)))):
        for d0, d1 in faixas:
            v = -R.uniform(0, 9); ant = None
            while v < T['comp']:
                L = R.uniform(8, 19); t = R.choice([q for q in ('asfalto_velho', 'asfalto_velho', 'asfalto_recapeado', 'asfalto_recapeado', 'asfalto_jacare', 'asfalto_novo') if q != ant]); M.peca(r, lado, max(0, v), min(T['comp'], v+L), d0, d1, t, R.choice([-.4, -.15, .1, .35]), dict(asfalto_velho=.75, asfalto_recapeado=.4, asfalto_novo=.12, asfalto_jacare=.92)[t], 'pista'); ant = t; v += L
        M.peca(r, lado, 0, T['comp'], -.3, 0, 'sarjeta', -.1, .7, 'pista')
        v = 6.
        while v < 270: L = R.uniform(10, 30); M.remendo(r, lado, v+L/2, -R.choice([1.1, 2.6, 4.4]), L, .65, 'asfalto_vala', R.choice([-.3, 0, .2]), R.choice(['água', 'gás', 'telefonia'])); v += L+R.uniform(8, 24)
        for q in T['lotes']:
            if q['lado'] == lado and R.random() < .75: M.remendo(r, lado, (q['s0']+q['s1'])/2+R.uniform(-2, 2), -1.9, .55, 3.4, R.choice(['asfalto_novo', 'asfalto_vala']), R.choice([-.2, .2]), 'ligação de água do prédio')
        for _ in range(12): M.remendo(r, lado, R.uniform(4, 272), -R.uniform(.8, 6), R.uniform(.6, 2.6), R.uniform(.6, 1.8), R.choice(['asfalto_novo', 'asfalto_recapeado']), R.choice([-.3, .3]), 'tapa-buraco', R.choice([0, 4, -6]))
    for m in M.J['mobilia']:
        if m['tipo'] == 'ponto' and m['rua'] == r: M.peca(r, m['lado'], m['s']-7, m['s']+7, -3.2, -.3, 'concreto_pista', -.1, .5, 'pista', base='nosso: não confirmei neste ponto')
    for lado in (1, -1):
        M.peca(r, lado, 0, T['comp'], .14, 9, 'cimento', 0, .6); ls = sorted((l for l in T['lotes'] if l['lado'] == lado), key=lambda l: l['s0']); ant = None
        for l in ls:
            if l['id'] not in AUG: ERR.append(('augusta', l['id'], 'sem piso')); continue
            v = max(0, l['s0']); W = l['s1']-v; S = AUG[l['id']]
            a, b = np.array(l['frente'][0]), np.array(l['frente'][1])
            for t, f, to, ida in S: M.peca(r, lado, v, v+W*f, .14, 9, t, to, ida, lote=l['id']); M.emenda(r, lado, v, (.14, 2.4), ant, t) if ant else 0; ant = t; v += W*f
            if l['s1']-l['s0'] > 9 and R.random() < .6: g = R.uniform(.35, .6); M.peca(r, lado, l['s0'], l['s1'], .14, .14+g, R.choice(['cimento', 'cimento_cru']), R.choice([-.4, .3]), R.uniform(.2, .8), lote=l['id'], faixa='serviço, junto da guia, refeita para passar cabo')
            comum(M, r, lado, max(.5, l['s0']), l['s1'], 2.5, R.choice(['cimento', 'cimento_cru']), dict(tampa=2.2, remendo=1.3))
        for a, b in esq:                                                               # esquina: rampa nova da Prefeitura
            for c in ((b, b+3.4), (a-3.4, a)): M.peca(r, lado, max(0, c[0]), max(0, c[1]), .14, 4, 'concreto', .35, .15, lote='esquina', base='rampa de concreto é o padrão da Prefeitura; posição nossa') if c[1] > .5 else 0; M.peca(r, lado, max(0, c[0]+1), max(0, c[1]-1), .3, .7, 'tatil_amarelo', -.1, .4, lote='esquina') if c[1] > 1.5 else 0
    travessa(M, 'luis-coelho', [('cimento', 8), ('ladrilho_paulista', 9), ('intertravado', 10), ('caquinho', 6), ('placa_concreto', 9), ('ladrilho_9', 8)], lotes=True); travessa(M, 'antonio-carlos', [('miracema', 8), ('cimento', 7), ('ladrilho_9', 9), ('mosaico_faixa', 8), ('intertravado', 9)])
    estragos(M, 2.2); M.confere(); M.fim = lambda: (M.fecha(), M.grava('Chão da Rua Augusta, da Paulista à Antônio Carlos, lote a lote, com a Luís Coelho e a Antônio Carlos. Em São Paulo cada dono faz a sua calçada: o piso muda na divisa.', real=dict(calcada='a única foto livre perto daqui, duas quadras abaixo, mostra bloco de concreto cinza-escuro de 20 x 10 cm (2017). O resto da variedade é tipologia por época e uso do prédio, pedida pelo Victor, e não retrato de cada porta'), casas='o mapa em imagem vai até x = 618. A rua de casas continua nas peças, em s'))
    return M
def estragos(M, k):
    R = M.rnd; add = lambda t, x, z, **o: M.est.append(dict(tipo=t, x=r2(x), z=r2(z), **o)); mob = M.J['mobilia']; X = lambda m: (M.x0 < m['x'] < M.x0+M.nx*P and M.z0 < m['z'] < M.z0+M.nz*P)
    for m in mob:
        if not X(m): continue
        t = m['tipo']; x, z = m['x'], m['z']
        if t == 'arvore' and m['d'] < 8 and R.random() < .3*k: add('raiz_levanta', x, z, raio=r2(R.uniform(.8, 1.7)), sobe_mm=R.randint(25, 90))
        if t in ('arvore', 'poste') and R.random() < .35: add('coco_de_pombo', x+R.uniform(-.8, .8), z+R.uniform(-.8, .8), raio=r2(R.uniform(.4, 1.1)), quanto=r2(R.uniform(.3, 1)))
        if t == 'ponto': add('oleo', *M.xz(m['rua'], m['s'], -1.7, m['lado']), raio=1.6, quanto=.8); add('bituca', x, z, raio=2.4, quanto=1)
        if t in ('lixeira', 'camelo', 'banca'): add('bituca', x, z, raio=1.4, quanto=.7); add('mancha_de_gordura', x, z, raio=.8, quanto=r2(R.uniform(.3, .8)))
    for p in list(M.pe):
        if p['camada'] == 'pista' or p['d'][1]-p['d'][0] < 1: continue
        L = p['s'][1]-p['s'][0]; pr = min(p['d'][1], 10 if M.nome == 'paulista' else 2.3); t = p['tipo']
        def pt(): sv = R.uniform(*p['s']); d = R.uniform(p['d'][0]+.2, max(p['d'][0]+.3, pr-.2)); return M.xz(p['rua'], sv, d, p['lado'])
        if t in ('placa_concreto', 'ladrilho_9', 'ladrilho_paulista', 'intertravado', 'granito_claro', 'miracema') and p['idade'] > .4:
            for _ in range(int(L/7+R.random())): add('placa_solta', *pt(), espirra=True, sobe_mm=R.randint(3, 14))
        if t.startswith('mosaico') or t == 'caquinho':
            for _ in range(int(L/5+R.random())): add('falta_peca', *pt(), raio=r2(R.uniform(.1, .45)), aparece=R.choice(['areia', 'cimento']))
        if p['idade'] > .55 and R.random() < .28*k: sv = R.choice(p['s']); add('mato_na_fresta', *M.xz(p['rua'], sv, R.uniform(.2, pr), p['lado']), comp=r2(R.uniform(.3, 1.6)))
        if t == 'cimento_cru': add('cimento_respingado', *pt(), raio=1.2)
        if p['idade'] > .7 and R.random() < .10*k: add('buraco', *pt(), raio=r2(R.uniform(.25, .6)), fundo_mm=R.randint(30, 120), cavalete=R.random() < .45)
    for r in M.J['ruas']:
        if r['disco']: continue
        for _ in range(int(r['comp']/22*k)): sv = R.uniform(8, r['comp']-4); add('oleo', *M.xz(r['id'], sv, -R.uniform(1, 2.6), R.choice([1, -1])), raio=r2(R.uniform(.2, .6)), quanto=r2(R.uniform(.3, 1)))
        for _ in range(int(r['comp']/45)): sv = R.uniform(10, r['comp']-10); add('freada', *M.xz(r['id'], sv, -R.uniform(1.5, 5), R.choice([1, -1])), comp=r2(R.uniform(3, 11)), giro=round(math.degrees(math.atan2(r['eixo'][int(sv)][2], r['eixo'][int(sv)][3]))+R.uniform(-5, 5)))
        for _ in range(int(r['comp']/30*k)): sv = R.uniform(4, r['comp']-4); add('poca', *M.xz(r['id'], sv, -R.uniform(.15, .7), R.choice([1, -1])), raio=r2(R.uniform(.5, 1.8)), fundo_mm=R.randint(6, 25), so_na_chuva=R.random() < .8)
    M.est = [e for e in M.est if M.x0 < e['x'] < M.x0+M.nx*P+80 and M.z0 < e['z'] < M.z0+M.nz*P]
def cor(M):
    h = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], float); base = np.array([[205, 203, 196]]+[h(v[2]) for v in TIPOS.values()])[M.T]; c = M.c; f = (1+.12*M.tom)*(1-.38*c['sujeira'])*(1-.22*c['umidade'])*(1+.10*(.5-c['idade'])); q = base*np.where(M.T > 0, f, 1)[..., None]*1.15; return Image.fromarray(np.clip(q, 0, 255).astype(np.uint8))
if __name__ == '__main__':
    def ate(f):                                                                        # troca o sorteio até a regra dos 20 m e a da repetição valerem em toda rua
        global SEM
        for SEM in range(60):
            ERR.clear(); M = f()
            if not ERR: break
        print(M.nome, 'sorteio', SEM, 'ERROS', list(ERR)); M.fim(); return M
    A, B = ate(paulista), ate(augusta)
    for M in (A, B): print(M.nome, len(M.pe), 'peças', len(M.em), 'emendas', len(M.rem), 'remendos', len(M.tam), 'tampas', len(M.est), 'estragos'); [print('  ', k, v) for k, v in M.nota.items()]
    F = lambda n: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', n); K = 6; pa = cor(A).resize((int(312*K), int(68*K)), Image.LANCZOS); au = cor(B).transpose(Image.ROTATE_90).crop((0, 155, 1072, 253)); au = au.resize((int(268*K*1.165), int(98*P*K*1.165*2)), Image.LANCZOS)
    im = Image.new('RGB', (1920, 1430), '#f4f2ec'); d = ImageDraw.Draw(im); d.text((24, 12), 'Mapa de chão: tipo, tom, idade, umidade e sujeira juntos. Cor aproximada, sem a trama do material.', fill='#111', font=F(22)); d.text((24, 48), 'Avenida Paulista (MASP embaixo, Trianon em cima)', fill='#111', font=F(17)); im.paste(pa, (24, 76)); y = 76+pa.height+18; d.text((24, y), 'Rua Augusta, da Paulista (esquerda) à Antônio Carlos (direita). Largura dobrada para se ler.', fill='#111', font=F(17)); im.paste(au, (24, y+26)); y += 26+au.height+22
    ks = list(TIPOS); d.text((24, y), 'Tipos', fill='#111', font=F(17)); y += 28
    for i, k in enumerate(ks): cx, cy = 24+(i % 4)*475, y+(i//4)*38; d.rectangle([cx, cy, cx+40, cy+26], fill=TIPOS[k][2], outline='#222'); d.text((cx+50, cy+4), '%d  %s' % (TI[k], TIPOS[k][0][:46]), fill='#111', font=F(14))
    y += (len(ks)//4+1)*38+14; d.text((24, y), 'Rua, lote, árvore e poste: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0, e © colaboradores do OpenStreetMap, ODbL. Piso de cada lote: criação nossa por época e uso.', fill='#333', font=F(14)); im.crop((0, 0, 1920, y+30)).save('../dados/planta-chao.jpg', quality=90)
