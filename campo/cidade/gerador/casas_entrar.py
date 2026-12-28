#!/usr/bin/env python3
"""Casas em que se entra: porta, caminho do portão, janelas e a caixa interna de cada casa da rua (rua-casas-fase2.json).
python3 casas_entrar.py -> ../dados/casas-entrar.json"""
import json, math, sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon, LineString, Point
from shapely import contains_xy
D = json.load(open('../dados/rua-casas-fase2.json')); C = .15; P = .05; ERR = []
r2 = lambda v: [round(float(q), 2) for q in v]
def caixa(c, a, n):
    """maior retângulo que encosta na fachada e cabe na casa; devolve origem, eixos, células"""
    pol = Polygon(c).buffer(0); pol = max(pol.geoms, key=lambda g: g.area) if pol.geom_type != 'Polygon' else pol; q = np.array(pol.exterior.coords); best = None
    for i in range(len(q)-1):
        e = q[i+1]-q[i]; L = np.hypot(*e)
        if L < 2: continue
        t = e/L; m = np.array([-t[1], t[0]]); m = m if m@n > 0 else -m
        if m@n < .9: continue
        if not contains_xy(pol, *((q[i]+q[i+1])/2+m*.1)): continue                 # fachada olha para a rua
        X = np.array([m[1], -m[0]]); o = q[i]                                       # X = y vetor m: mesma mão do criaInterior
        s = (q-o)@X; S = np.arange(s.min(), s.max(), P); V = np.arange(P, 14, P); g = contains_xy(pol, o[0]+S[:, None]*X[0]+V[None]*m[0], o[1]+S[:, None]*X[1]+V[None]*m[1])
        dep = np.where(g.all(1), len(V), g.argmin(1))
        for a0 in range(len(S)):
            mi = 999
            for b0 in range(a0, len(S)):
                mi = min(mi, dep[b0])
                if mi < 40: break
                w = (b0-a0)*P-.04; d = mi*P-.04; nx, nz = int(w/C+1e-6), int(d/C+1e-6)
                if nx < 17: continue
                nota = nx*nz-abs((q[i]-a)@n)*160
                if best is None or nota > best[0]: best = (nota, o+X*(S[a0]+.04)+m*.04, X, m, nx, nz, i)
    return best, pol

# ---------- plantas nossas, no formato de interiores/js/planta.js (quadradinho de 15 cm; frente em z = 0) ----------
def porta(id, ex, i, a, b, de, para, **k): return dict(id=id, ex=ex, i=i, a=a, b=b, de=de, para=para, h=14, **k)
def jan(id, ex, i, a, b, sala, dentro, y0=6, y1=14, est='correr'): return dict(id=id, ex=ex, i=i, a=a, b=b, y0=y0, y1=y1, sala=sala, dentro=dentro, est=est)
def terrea(nome, nx, nz, ny, xs, a, m, xb, pe):
    """casa antiga: sala e quarto na frente, copa no meio com claraboia, cozinha e quarto atrás. pe = centro da porta"""
    F = nz-1; b = a+2+m
    return dict(nome=nome, nx=nx, ny=ny, nz=nz, salas=dict(sala=[1, 1, xs, a], quarto=[xs+2, 1, nx-2, a], banho=[1, a+2, xb, b], copa=[xb+2, a+2, nx-2, b], cozinha=[1, b+2, xs, F-1], casal=[xs+2, b+2, nx-2, F-1]), fora=[],
      portas=[porta('entrada', 'z', 0, pe-3, pe+2, 'fora', 'sala', fecha=1), porta('quarto', 'x', xs+1, a-8, a-3, 'sala', 'quarto'), porta('vao', 'z', a+1, xb+4, xb+10, 'sala', 'copa', vao=1), porta('banho', 'x', xb+1, a+5, a+9, 'copa', 'banho'), porta('cozinha', 'z', b+1, xs-8, xs-3, 'copa', 'cozinha'), porta('casal', 'z', b+1, nx-10, nx-5, 'copa', 'casal'), porta('quintal', 'z', F, 2, 7, 'cozinha', 'fora')],
      janelas=[jan('j_sala', 'z', 0, *((pe+5, xs-2) if pe < xs/2 else (3, pe-6)), 'sala', 1), jan('j_quarto', 'z', 0, xs+5, nx-6, 'quarto', 1), jan('j_cozinha', 'z', F, 10, xs-2, 'cozinha', -1, 7, 14, 'vitro'), jan('j_casal', 'z', F, xs+5, nx-6, 'casal', -1)],
      claraboia=[dict(sala='copa', ret=[xb+8, a+2+m//2-3, xb+15, a+2+m//2+3]), dict(sala='banho', ret=[3, a+4, 6, a+7])])
def sobrado(nome, pe):
    nx, nz = 34, 81
    t = dict(nome=nome+'-terreo', nx=nx, ny=18, nz=nz, salas=dict(sala=[1, 1, 32, 30], escada=[1, 32, 6, 58], lavabo=[8, 32, 16, 44], despensa=[8, 46, 16, 58], passagem=[18, 32, 32, 58], cozinha=[1, 60, 32, 79]), fora=[],
      portas=[porta('entrada', 'z', 0, pe-3, pe+3, 'fora', 'sala', fecha=1), porta('v_escada', 'z', 31, 1, 6, 'sala', 'escada', vao=1), porta('v_pass', 'z', 31, 20, 30, 'sala', 'passagem', vao=1), porta('lavabo', 'x', 17, 35, 39, 'passagem', 'lavabo'), porta('despensa', 'z', 59, 10, 14, 'cozinha', 'despensa'), porta('v_coz', 'z', 59, 19, 31, 'passagem', 'cozinha', vao=1), porta('quintal', 'z', 80, 18, 31, 'cozinha', 'fora')],
      janelas=[jan('j_sala', 'z', 0, *((pe+6, 30) if pe < 17 else (3, pe-6)), 'sala', 1, 3, 15), jan('j_pass', 'x', 33, 40, 53, 'passagem', -1, 10, 15), jan('j_coz', 'z', 80, 3, 14, 'cozinha', -1, 7, 14)], escada=dict(sala='escada', sobe='z crescente', degraus=16, espelho_m=.178, piso_m=.27, largura_m=.9))
    c = dict(nome=nome+'-cima', nx=nx, ny=18, nz=nz, salas=dict(quarto=[1, 1, 32, 28], escada=[1, 30, 6, 58], corredor=[8, 30, 14, 58], escritorio=[16, 30, 32, 58], patamar=[1, 60, 14, 66], banho=[1, 68, 14, 79], casal=[16, 60, 32, 79]), fora=[],
      portas=[porta('quarto', 'z', 29, 9, 13, 'corredor', 'quarto'), porta('v_chega', 'z', 59, 1, 6, 'escada', 'patamar', vao=1), porta('v_corr', 'z', 59, 8, 14, 'patamar', 'corredor', vao=1), porta('escritorio', 'x', 15, 40, 45, 'corredor', 'escritorio'), porta('banho', 'z', 67, 8, 12, 'patamar', 'banho'), porta('casal', 'x', 15, 61, 65, 'patamar', 'casal')],
      janelas=[jan('j_quarto', 'z', 0, 5, 16, 'quarto', 1), jan('j_quarto2', 'z', 0, 19, 29, 'quarto', 1), jan('j_escritorio', 'x', 33, 38, 50, 'escritorio', -1), jan('j_banho', 'z', 80, 4, 10, 'banho', -1, 10, 14, 'vitro'), jan('j_casal', 'z', 80, 18, 30, 'casal', -1)], piso_acima_do_terreo_m=2.85)
    return [t, c]
def espelha(p):
    q = json.loads(json.dumps(p)); N = p['nx']-1
    for l in [*q['salas'].values(), *q['fora'], *[c['ret'] for c in q.get('claraboia', [])]]: l[0], l[2] = N-l[2], N-l[0]
    for v in q['portas']+q['janelas']:
        if v['ex'] == 'z': v['a'], v['b'] = N-v['b'], N-v['a']
        else:
            v['i'] = N-v['i']
            if 'dentro' in v: v['dentro'] *= -1
    return q
def confere(id, p):
    nx, nz = p['nx'], p['nz']; g = np.full((nx, nz), '', object); viz = {}
    for n, (a, b, c, d) in p['salas'].items():
        if a < 1 or b < 1 or c > nx-2 or d > nz-2 or (g[a:c+1, b:d+1] != '').any(): ERR.append((id, p['nome'], 'cômodo sobreposto ou fora', n))
        g[a:c+1, b:d+1] = n
    lado = lambda x, z: g[x, z] if 0 <= x < nx and 0 <= z < nz else 'fora'
    for v in p['portas']+p['janelas']:
        for q in range(v['a'], v['b']+1):
            x, z = (q, v['i']) if v['ex'] == 'z' else (v['i'], q); dx, dz = (0, 1) if v['ex'] == 'z' else (1, 0)
            s = {lado(x-dx, z-dz), lado(x+dx, z+dz)}; quer = {v['de'], v['para']} if 'de' in v else {v['sala'], 'fora'}
            if lado(x, z) != '' or s != quer: ERR.append((id, p['nome'], v['id'], 'vão não liga', s)); break
        if 'de' in v: viz.setdefault(v['de'], set()).add(v['para']); viz.setdefault(v['para'], set()).add(v['de'])
    vai = {'fora' if 'fora' in viz else 'escada'}
    for _ in range(9): vai |= {y for x in vai for y in viz.get(x, ())}
    if set(p['salas'])-vai: ERR.append((id, p['nome'], 'sem acesso', set(p['salas'])-vai))
PRIMEIRAS = dict(d25=('sobrado reformado', 'um casal e uma criança; quarto da frente é da criança, escritório de quem trabalha em casa', 8125), d22=('casa de vila antiga', 'senhora aposentada que mora ali há quarenta anos e aluga o quarto da frente', 8122), d31=('casa dos anos 30 bem cuidada', 'dois amigos que dividem o aluguel; a copa virou sala de música', 8131))
JAN = dict(sobrado=(1.5, 1.2, .95), terrea=(1.3, 1.2, 1.0))
if __name__ == '__main__':
    S = []
    for l in D['casas']:
        a, b = (np.array(v, float) for v in l['frente']); u = (b-a)/np.hypot(*(b-a)); n = np.array([-u[1], u[0]]); lote = Polygon(l['contorno']).buffer(0); n = n if (np.mean(l['contorno'], 0)-a)@n > 0 else -n
        id = l['id']; cs = [q for q in (caixa(c, a, n) for c in l['casa']['contornos']) if q[0] and (q[0][1]-a)@n < 14.5]; ped = next((p for p in l['portoes'] if p['papel'] == 'pedestre'), l['portoes'][0])
        base = dict(id=id, testada_m=l['testada_m'], recuo_m=l['recuo_m'], fachada=l['casa']['estilo'], andares=l['casa']['andares'])
        if not cs: S.append(dict(base, entra=False, porque='a frente é quebrada em diagonal e não cabe planta reta de pelo menos 2,5 m')); continue
        (_, o, X, m, nx, nz, _), pol = max(cs, key=lambda q: q[0][0]); W = lambda x, z: o+X*x+m*z; gm = (np.array(ped['de'])+ped['ate'])/2; gx = float((gm-o)@X)
        k = 1 if (o-a)@n < 1.6 else 2; y0 = round(max(ped['base_y'], *l['piso_y']), 2); piso = round(y0+.17*k, 2); casa = pol
        arv = [Point(t['em']).buffer(.35) for t in l['arvores'] if t['onde'] == 'frente']; larg = nx*C
        pls = None
        if id in PRIMEIRAS:
            nz = min(nz, 70 if l['casa']['andares'] == 1 else 81); lat0 = [float(LineString([W(q, nz*C/2), W(q, nz*C/2)+X*q2*30]).intersection(lote).length) for q, q2 in ((0, -1), (nx*C, 1))]; esp = lat0[0] > lat0[1] if id == 'd25' else gx > larg/2   # no sobrado a janela de lado manda
            pls = sobrado(id, 25 if (gx > larg/2) != esp else 9) if id == 'd25' else [terrea(id, nx, nz, 19 if id == 'd31' else 18, 22 if nx > 44 else 20, *((21, 14, 9) if nz < 60 else (25, 19, 9)), 6)]
            if id == 'd25': nx, nz = pls[0]['nx'], pls[0]['nz']
            if esp: pls = [espelha(p) for p in pls]
            for p in pls: confere(id, p)
            e = pls[0]['portas'][0]; dx = (e['a']+e['b']+1)/2*C; lp = (e['b']-e['a']+1)*C
        # caminho: do portão à soleira sem atravessar casa nem árvore
        varanda = id == 'd31'                                                       # o volume miúdo da frente é a varanda aberta: atravessa-se
        def rota(dx):
            fim, pe, por = W(dx, -.05), W(dx, -.55), gm+n*.5
            for meio in ([], [W(gx, -.6)], [gm+n*.6+u*float((pe-gm)@u)]):
                r = [gm, *meio, fim]; g = LineString(r)
                if (varanda or casa.buffer(-.12).intersection(g).length < .05) and not any(t.intersects(g) for t in arv) and lote.buffer(.35).contains(g): return r
        if not pls:
            lp = .9; ds = sorted(np.arange(.75, larg-.7, C), key=lambda q: abs(q-gx)); dx = next((round(float(q)/C)*C for q in ds if rota(q)), None)
            if dx is None: S.append(dict(base, entra=False, porque='o corpo da casa tapa a passagem do portão até a fachada de planta reta')); continue
        r = rota(dx)
        if r is None: ERR.append((id, 'caminho não passa')); r = [gm, W(dx, -.05)]
        if pls: js = [dict(andar=i, de=round(v['a']*C, 2), ate=round((v['b']+1)*C, 2), peitoril=round(v['y0']*C, 2), topo=round(v['y1']*C, 2)) for i, p in enumerate(pls) for v in p['janelas'] if v['ex'] == 'z' and v['i'] == 0]
        else:
            w, h, pt = JAN['sobrado' if l['casa']['andares'] > 1 else 'terrea']; js = []
            for an in range(l['casa']['andares']):
                vaos = [(.45, larg-.45)] if an else [(.45, dx-lp/2-.35), (dx+lp/2+.35, larg-.45)]
                for v0, v1 in vaos:
                    if v1-v0 < .8: continue
                    q = max(1, int((v1-v0+.6)/(w+.6))); ww = min(w, v1-v0)
                    for j in range(q): c_ = v0+(v1-v0)*(j+.5)/q; js.append(dict(andar=an, de=round(c_-ww/2, 2), ate=round(c_+ww/2, 2), peitoril=pt, topo=round(pt+h, 2)))
        lat = [round(float(LineString([W(q, nz*C/2), W(q, nz*C/2)+X*s*30]).intersection(lote).length), 2) for q, s in ((0, -1), (nx*C, 1))]
        if pls and id == 'd25' and lat[1 if not esp else 0] < 1.5: ERR.append((id, 'janela de lado sem 1,5 m livre', lat))
        pd = 2.7 if l['casa']['andares'] > 1 else min(2.85, round(l['casa']['altura_m']-.35, 2))
        S.append(dict(base, entra=True, **(dict(primeira=list(PRIMEIRAS).index(id)+1, tipo=PRIMEIRAS[id][0], quem=PRIMEIRAS[id][1], semente=PRIMEIRAS[id][2]) if pls else {}),
          portao=dict(em=r2(gm), larg=ped['larg'], alt=ped['alt'], y=ped['base_y'], tipo=ped['tipo'], abre='desliza' if 'desliz' in ped['tipo'] else 'para dentro'), caminho=[r2(q) for q in r], caminho_m=round(LineString(r).length, 2), caminho_larg_m=1.0,
          degraus=dict(quantos=k, espelho_m=.17, piso_m=.3, onde='encostados na soleira' if LineString(r).length > .7 else 'para dentro, depois da porta: não sobra recuo', de_y=y0, ate_y=piso), porta=dict(em=r2(W(dx, 0)), x=round(dx, 2), larg=round(lp, 2), alt=2.1, piso_y=piso), janelas=js,
          interior=dict(origem=[*r2(o)[:1], piso, r2(o)[1]], rumo=round(math.atan2(m[0], m[1]), 4), nx=nx, nz=nz, larg_m=round(nx*C, 2), fundo_m=round(nz*C, 2), pe_direito_m=pd, lateral_livre_m=dict(x0=lat[0], x1=lat[1])), **({'aviso': 'o volume pequeno da frente é varanda aberta, com telhado e pilar; o caminho passa por ela'} if varanda else {}), **({'aviso': 'o anexo de 1,2 m ao lado é térreo, área de serviço com telha translúcida; a janela da passagem dá para ele e a do escritório passa por cima'} if id == 'd25' else {}), **(dict(plantas=pls) if pls else {})))
    ok = [s for s in S if s['entra']]; F = lambda k: [round(float(f([c[k] for c in D['casas']])), 1) for f in (min, np.median, max)]
    tab = dict(ordem='menor, do meio, maior', testada_m=F('testada_m'), recuo_m=F('recuo_m'), fundo_m=F('fundo_m'), pista_m=6.5, calcada_m=[1.4, 1.9], altura_da_casa_m=[round(float(f([c['casa']['altura_m'] for c in D['casas']])), 1) for f in (min, np.median, max)], terreas=sum(c['casa']['andares'] == 1 for c in D['casas']), sobrados=sum(c['casa']['andares'] == 2 for c in D['casas']),
      com_garagem=sum(any(p['papel'] == 'garagem' for p in c['portoes']) for c in D['casas']), portao_garagem_larg_m=[2.4, 4.8], portao_pedestre_larg_m=.9, arvores_de_calcada=sum(m['tipo'] == 'arvore' for m in D['mobilia']), postes=sum(m['tipo'] == 'poste' for m in D['mobilia']), arvores_no_terreno=sum(len(c['arvores']) for c in D['casas']))
    json.dump(dict(formato='casa-entra-1', sobre='Complemento de rua-casas-fase2.json (mesmos ids e eixos): por onde se entra em cada casa e a caixa reta que cabe dentro. interior: origem no canto da frente, x ao longo da fachada, z para dentro, rumo pronto para criaInterior. porta.x e janelas são metros ao longo dessa mesma fachada, a partir da origem; peitoril e topo contam do piso do andar.',
      licenca='Terreno e volume: GeoSampa, Prefeitura de São Paulo, CC BY-SA 4.0; este arquivo segue a mesma licença.', privacidade='Porta, janela, degrau, planta e morador são invenção nossa e não descrevem as casas que existem ali.', medido=['terreno, contorno e altura da casa, recuo'], nosso=['portão, caminho, degrau, porta, janela, planta, morador'], resumo=tab, casas=S), open('../dados/casas-entrar.json', 'w'), ensure_ascii=False, indent=1)
    print(len(ok), 'entram;', [(s['id'], s['porque'][:30]) for s in S if not s['entra']], '\nERROS', ERR, '\n', tab); [print(s['id'], 'caminho', s['caminho_m'], 'caixa', s['interior']['larg_m'], s['interior']['fundo_m'], 'porta x', s['porta']['x'], 'jan', len(s['janelas']), 'lat', s['interior']['lateral_livre_m']) for s in ok]
    # ---------- prancha: a frente de cada casa e as plantas das três primeiras ----------
    f = lambda t: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', t); K = 34; im = Image.new('RGB', (2000, 1700), '#f4f2ec'); d = ImageDraw.Draw(im); px = 30
    COR = dict(sala='#f3dfb8', quarto='#cfe0ee', casal='#cfe0ee', escritorio='#dcd6ee', cozinha='#f0cdb9', copa='#efe6c9', banho='#c6e4df', lavabo='#c6e4df', escada='#d8d8d4', corredor='#ebe9e2', passagem='#ebe9e2', patamar='#ebe9e2', despensa='#e2dccd')
    d.text((30, 14), 'Casas em que se entra primeiro: plantas nossas, quadradinho de 15 cm. A rua fica embaixo.', fill='#111', font=f(24))
    for s in sorted((s for s in S if 'plantas' in s), key=lambda s: s['primeira']):
        for p in s['plantas']:
            Hh = 560; T = lambda x, z: (px+(p['nx']-x)*C*K, 60+Hh-120-z*C*K+0)   # vista de cima com a rua embaixo: x cresce para a esquerda
            R = lambda x0, z0, x1, z1, **k: d.rectangle([T(x1, z1), T(x0, z0)], **k); R(0, 0, p['nx'], p['nz'], fill='#3b3a38')
            for nome, (a0, b0, c0, d0) in p['salas'].items(): R(a0, b0, c0+1, d0+1, fill=COR[nome])
            for v in p['portas']+p['janelas']:
                q = (v['a'], v['i'], v['b']+1, v['i']+1) if v['ex'] == 'z' else (v['i'], v['a'], v['i']+1, v['b']+1); R(*q, fill='#fff' if 'de' in v else '#59b4e8')
            for c in p.get('claraboia', []): r = c['ret']; R(r[0], r[1], r[2]+1, r[3]+1, outline='#d08a00', width=2)
            for nome, (a0, b0, c0, d0) in p['salas'].items(): x, z = T((a0+c0+1)/2, (b0+d0+1)/2); t = nome if c0-a0 > 9 else nome[:3]; d.text((x-len(t)*4, z-14), t, fill='#111', font=f(13)); d.text((x-18, z+2), '%.1fx%.1f' % ((c0-a0+1)*C, (d0-b0+1)*C), fill='#555', font=f(11)) if c0-a0 > 5 else 0
            d.text((px, 60+Hh-112), '%s  %.2f x %.2f m' % (p['nome'], p['nx']*C, p['nz']*C), fill='#111', font=f(15)); px += int(p['nx']*C*K)+60
    ox, oy = 30, 700; d.text((ox, oy-48), 'Do portão à porta (azul: caminho; vermelho: porta; laranja: caixa interna). Contorno da casa: GeoSampa / Prefeitura de São Paulo, CC BY-SA 4.0; o resto é nosso.', fill='#111', font=f(18)); K2 = 17; cx = ox; cy = oy
    for s in S:
        l = next(c for c in D['casas'] if c['id'] == s['id']); a, b = (np.array(v, float) for v in l['frente']); u = (b-a)/np.hypot(*(b-a)); n = np.array([-u[1], u[0]]); n = n if (np.mean(l['contorno'], 0)-a)@n > 0 else -n; sg = 1 if (u[0]*n[1]-u[1]*n[0]) < 0 else -1
        larg = l['testada_m']*K2+34; alt = 440
        if cx+larg > 1980: cx = ox; cy += alt+50
        ce = Image.new('RGB', (int(larg), alt), '#dfe5d2'); e = ImageDraw.Draw(ce); Q = lambda q: (lambda s_, v: ((s_ if sg > 0 else l['testada_m']-s_)*K2+17, alt-30-v*K2))(float((np.array(q)-a)@u), float((np.array(q)-a)@n)); e.rectangle([0, alt-30, larg, alt], fill='#cfcdc6')
        for c in l['casa']['contornos']: e.polygon([Q(q) for q in c], fill=l['casa']['cor'], outline='#444')
        for q in l['muro']['trechos']: e.line([Q(q['de']), Q(q['ate'])], fill='#222', width=5)
        for q in l['arvores']: x, y = Q(q['em']); e.ellipse([x-6, y-6, x+6, y+6], fill='#2f7a35')
        if s['entra']:
            I = s['interior']; o = np.array([I['origem'][0], I['origem'][2]]); m = np.array([math.sin(I['rumo']), math.cos(I['rumo'])]); X = np.array([m[1], -m[0]]); W = lambda x, z: o+X*x+m*z; w, z = I['larg_m'], I['fundo_m']
            e.line([Q(q) for q in (W(0, 0), W(w, 0), W(w, z), W(0, z), W(0, 0))], fill='#e07b00', width=3); e.line([Q(q) for q in s['caminho']], fill='#1f6fd0', width=4); [e.line([Q(W(j['de'], .1)), Q(W(j['ate'], .1))], fill='#59b4e8', width=5) for j in s['janelas'] if j['andar'] == 0]; p = s['porta']; e.line([Q(W(p['x']-p['larg']/2, .1)), Q(W(p['x']+p['larg']/2, .1))], fill='#d0342c', width=7)
        im.paste(ce, (int(cx), cy)); d.text((cx, cy+alt+4), s['id']+('' if s['entra'] else ' não'), fill='#111', font=f(16)); cx += larg+14
    im.crop((0, 0, 2000, min(1700, cy+alt+40))).save('../dados/planta-casas-entrar.png')
