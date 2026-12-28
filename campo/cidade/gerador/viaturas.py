# Pintura de viatura e táxi sobre o Jaçanã (grisalho). Sai: dados/viaturas.json e dados/viaturas-*.png. Rodar em campo/cidade.
# Medidas em metros. lado: u = para a frente do carro (0 no meio dos eixos), v = altura. frente e tras: u = para a esquerda do carro. cima: u = frente, w = esquerda.
import json, math, random
from PIL import Image, ImageDraw, ImageFont, ImageChops
GAB = '../carros/peliculas/gabaritos/grisalho-%s.webp'; F = lambda px, it=0: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold%s.ttf' % ('Oblique' if it else ''), px)
def T(t, u, v, h, cor, larg=None, it=0, **o): return dict(tipo='texto', texto=t, centro=[u, v], altura=h, cor=cor, **({'largura': larg} if larg else {}), italico=bool(it), **o)
def R(tipo, u0, v0, u1, v1, cor, **o): return dict(tipo=tipo, de=[u0, v0], ate=[u1, v1], cor=cor, **o)
def E(u, v, l, a, **o): return dict(tipo='escudo_nosso', centro=[u, v], largura=l, altura=a, nota='lugar e tamanho do oficial; o desenho é do Marca', **o)
VERM, CINZA, PRETO, AMAR = '#c2201a', '#5b6068', '#17181b', '#ffd400'
def solto(u0, v0, u1, v1, cores, sem, g=.115):   # tabuleiro nosso que se desfaz para trás: casa grande alternada, casa vazia às vezes com quadrinhos em diagonal
    r = random.Random(sem); q = []; nx, ny = max(1, round((u1-u0)/g)), max(1, round((v1-v0)/g)); g = min((u1-u0)/nx, (v1-v0)/ny); m = g/2
    for i in range(nx):
        t = (i+.5)/nx; cor = lambda x: cores[min(len(cores)-1, int(x*len(cores)))]; dv = r.choice((0, 0, m/2)) if ny > 1 else 0
        for j in range(ny):
            x, y = u0+i*g, v0+j*g-dv*(j > 0)
            if (i+j) % 2 == 0 and r.random() < .55+.45*t: q.append([x, y, g, cor(t)])
            elif r.random() < .6: q += [[x, y+m, m, cor(t)], [x+m, y, m, cor(t)]][:r.choice((1, 2))]
            elif r.random() < .5: q.append([x+m, y+m*.5, m/2, cor(t)])
    return [[round(z, 3) if not isinstance(z, str) else z for z in k] for k in q]
def quadros(u0, v0, u1, v1, cores, sem, **o): return dict(tipo='quadros_soltos', de=[u0, v0], ate=[u1, v1], lista='[u, v, lado, cor], canto de baixo e de trás', quadros=solto(u0, v0, u1, v1, cores, sem), **o)
def xadrez(u0, v0, u1, v1, lado, a, b, **o): return dict(tipo='xadrez', de=[u0, v0], ate=[u1, v1], quadro=lado, cor=a, cor2=b, **o)
V = {}
V['pm'] = dict(nome='Polícia Militar, patrulha comum', cor_base='#f1f1ee', acabamento='branco sólido de fábrica, para-choque também branco; tudo o mais é adesivo', confianca='alta na lateral; média no capô; baixa na traseira e no teto',
 lado=[quadros(-1.23, .62, -.22, .96, [PRETO, CINZA, CINZA], 11, base='foto'), quadros(-.21, .62, .17, .96, [VERM], 5, base='foto'), E(.45, .75, .42, .36, base='foto'),
  T('POLÍCIA', -.16, .43, .17, PRETO, 1.68, 1, base='foto', nota='atravessa as duas portas; corta no vão'), T('190', 1.03, .87, .075, PRETO, .23, 0, base='foto', nota='com um telefone redondo de 7 cm atrás do número'), T('M-20417', -1.55, .93, .055, PRETO, .30, 1, base='foto', nota='número da frota, no para-lama de trás, acima da tampa do tanque')],
 frente=[dict(tipo='luz', o_que='dois módulos de LED na grade, 12 x 3 cm, vermelho', centros=[[-.28, .67], [.28, .67]], base='edital de outra PM; não visível na foto')],
 cima=[quadros(1.42, -.42, 1.62, .42, [CINZA, PRETO, VERM], 21, base='foto', nota='faixa solta no terço de trás do capô'), dict(tipo='texto', texto='POLÍCIA', centro=[1.86, 0], altura=.17, largura=1.0, cor=PRETO, italico=True, gira=90, base='foto', nota='lê de frente, letra de pé para quem olha o carro chegando'), dict(tipo='texto', texto='20417', centro=[-.75, 0], altura=.30, largura=1.0, cor=PRETO, italico=False, gira=90, base='estimado', nota='no teto, atrás da barra, para helicóptero')],
 tras=[T('POLÍCIA', 0, .60, .11, PRETO, .72, 1, base='estimado'), T('190', -.47, .75, .06, PRETO, .17, 0, base='estimado'), T('M-20417', .47, .75, .05, PRETO, .27, 1, base='estimado'), quadros(-.42, .87, -.08, .93, [PRETO, CINZA], 9, base='estimado'), quadros(.08, .87, .42, .93, [CINZA, VERM], 4, base='estimado')],
 teto=dict(barra=dict(comprimento=1.12, largura=.30, altura=.09, pe=.05, u=.02, cor_cupula='#a3161b', luz='só vermelha; centro da frente com LED branco', base='foto (posição e cor); medida do edital do Ministério da Justiça: 1,00 a 1,30 m por 0,25 a 0,50 m por 5,5 a 11 cm'), antena=dict(altura=.45, u=-1.05, base='foto', nota='haste fina no fim do teto; a segunda, curta, ao lado')),
 quebra_mato='não em sedã. Só em SUV e picape: tubo preto, dois montantes e duas travessas',
 variantes=dict(rodoviaria='mesmo desenho: troque o vermelho por amarelo e o cinza por preto', delegada='POLÍCIA só na porta da frente, 0,85 m', antiga='até 2019: capô e faixa em vermelho, cinza e preto cheios.'))
AZUL = '#1c2f63'
V['gcm'] = dict(nome='Guarda Civil Metropolitana, padrão de 2026', cor_base='#121418', acabamento='preto; a lateral recebe película preta fosca puxando para o azul-marinho (#1b2036)', confianca='alta na lateral e na frente; baixa na traseira',
 lado=[R('chapa', -1.15, .28, .92, .97, '#1b2036', nota='película fosca nas duas portas', base='foto'), T('GCM', .30, .70, .22, '#f2f2ee', .56, 0, base='foto', letra='com serifa grossa'), T('POLICIAMENTO OSTENSIVO', .30, .55, .035, '#f2f2ee', .56, 0, base='foto'), R('faixa', -1.15, .47, .92, .485, AMAR, base='foto'), xadrez(-1.15, .35, .92, .47, .04, '#f2f2ee', AZUL, base='foto', nota='três fileiras; só nas portas'), T('153', 1.05, .86, .07, '#f2f2ee', .2, 0, base='foto de 2025', nota='telefone; na frente, onde o real tem o selo da Prefeitura'), T('G-1086', -1.62, .92, .055, '#f2f2ee', .24, 0, base='estimado')],
 frente=[dict(tipo='luz', o_que='dois LEDs brancos redondos de 3 cm na grade', centros=[[-.30, .68], [.30, .68]], base='foto')],
 cima=[R('faixa', 1.90, -.52, 1.915, .52, AMAR, base='foto', nota='acompanha a curva da borda do capô'), xadrez(1.915, -.52, 2.035, .52, .04, '#f2f2ee', AZUL, base='foto'), E(1.55, 0, .30, .30, base='foto', cor='claro sobre preto')],
 tras=[xadrez(-.62, .52, .62, .60, .04, '#f2f2ee', AZUL, base='estimado'), R('faixa', -.62, .60, .62, .615, AMAR, base='estimado'), T('GCM', -.46, .74, .10, '#f2f2ee', .26, 0, base='estimado'), T('153', .47, .75, .06, '#f2f2ee', .17, 0, base='estimado')],
 teto=dict(barra=dict(comprimento=1.12, largura=.28, altura=.06, pe=.04, u=.05, luz='azul no lado direito do carro, vermelha no esquerdo', base='foto'), antena='bolha preta curta na borda da frente do teto'), quebra_mato='não no padrão novo; a frota branca de 2025 tinha',
 variantes=dict(branca='até 2025: branco, azul-marinho embaixo e na linha da janela, filete amarelo, GCM azul na porta, xadrez na soleira. Ainda roda junto'), sem='não usar o nome do programa municipal que vai na lateral')
V['cet'] = dict(nome='Engenharia de tráfego', cor_base='#f2f2ef', confianca='BAIXA: não achei foto livre nem oficial que abrisse. Só confirmei que a frota tem picape, utilitário e hatch, e que em 2022 a carroceria trazia frases de trânsito. O desenho abaixo é o do Marca, sem prova contra o real',
 lado=[R('faixa', -2.30, .30, 2.25, .48, '#f0b400', base='desenho do Marca'), T('CET', .10, .68, .15, PRETO, .48, 0, base='desenho do Marca'), T('T-532', -1.60, .90, .055, PRETO, .2, 0, base='estimado')],
 frente=[], cima=[dict(tipo='texto', texto='CET', centro=[1.75, 0], altura=.18, largura=.5, cor=PRETO, italico=False, gira=90, base='estimado')], tras=[R('faixa', -.80, .46, .80, .57, '#f0b400', base='estimado'), T('CET', -.45, .74, .08, PRETO, .24, 0, base='estimado')],
 teto=dict(barra=dict(comprimento=1.12, largura=.28, altura=.08, u=.02, luz='âmbar, nunca vermelha: não é polícia', base='regra de trânsito para serviço; não conferida em foto')), quebra_mato='não')
V['taxi_comum'] = dict(nome='Táxi comum', cor_base='#f3f2ee', acabamento='branco; para-choque branco', confianca='alta: desenho cotado do manual da Prefeitura (2011). A norma segue sem revogação na página oficial, mas na rua muitos rodam sem a faixa: é impressão nossa, não contagem',
 lado=[dict(tipo='xadrez_inclinado', de=[-2.05, .84], ate=[2.0, .90], quadro=[.06, .03], angulo=70, cor=PRETO, cor2=AMAR, base='manual', nota='6 cm, duas fileiras inclinadas a 70 graus'), xadrez(-2.05, .80, 2.0, .83, .015, PRETO, AMAR, base='manual', nota='3 cm, quadro de 15 mm; 1 cm de branco entre as duas. A faixa inteira tem 10 cm e segue a linha da cintura'),
  T('TÁXI', .28, .69, .10, PRETO, .36, 0, base='manual', letra='Arial Black; use uma nossa'), T('SP', .60, .69, .10, VERM, .18, 1, base='manual', nota='5 cm depois de TÁXI'), T('Comum', .40, .43, .055, PRETO, .26, 0, base='manual'), T('SMT - 00417', -.62, .43, .055, PRETO, .42, 0, base='manual', nota='número inventado'), T('417', 1.07, .72, .045, PRETO, .1, 0, base='manual', nota='só em táxi de frota')],
 frente=[], cima=[], tras=[xadrez(-.42, .86, -.06, .935, .025, PRETO, AMAR, base='manual', nota='a mesma faixa da lateral, de lanterna a lanterna; 7,5 cm porque a tampa do Jaçanã não tem 10 livres; para no emblema'), xadrez(.06, .86, .42, .935, .025, PRETO, AMAR, base='manual'), T('SMT - 00417', -.47, .74, .036, PRETO, .27, 0, base='manual'), T('Reclamações 156', .47, .74, .025, PRETO, .3, 0, base='manual', nota='Reclamações com 16 mm, 156 com 36 mm')],
 teto=dict(luminoso=dict(largura_base=.24, largura_topo=.215, altura=.10, espessura=.05, u=.05, corpo='#f7f6ef', letra='TÁXI em VERDE (#17913f), 72 mm de altura', aceso='livre: aceso; com passageiro: apagado', base='manual (forma e cor); largura e espessura medidas no desenho, com erro de 1 cm')),
 vidro='selo de tarifa de 10 x 15 cm no vidro de trás do lado esquerdo, por dentro, canto de cima', variantes=dict(comum_radio='igual, com "Comum Rádio" e a marca da cooperativa na porta de trás', autonomo='sem o prefixo do para-lama'))
V['taxi_especial'] = dict(nome='Táxi especial', cor_base='#f3f2ee', confianca='alta: folha oficial de 2012', lado=[R('faixa', -2.10, .845, 2.0, .945, VERM, base='manual', nota='10 cm; embaixo, 1,5 cm de branco e xadrez vermelho e preto de 3 cm; o conjunto tem 14,5 cm'), xadrez(-2.10, .80, 2.0, .83, .03, PRETO, VERM, base='manual'), R('faixa', -1.05, .30, .90, .42, VERM, base='manual', nota='soleira das portas'), T('TÁXI', .22, .66, .10, PRETO, .36, 0, base='manual'), T('SP', .54, .66, .10, VERM, .18, 1, base='manual'), T('Especial', .35, .36, .05, '#ffffff', .28, 0, base='manual'), T('SMT - 00093', -.55, .36, .055, '#ffffff', .42, 0, base='manual')],
 frente=[], cima=[], tras=[R('faixa', -.42, .86, -.06, .935, VERM, base='manual'), R('faixa', .06, .86, .42, .935, VERM, base='manual'), T('SMT - 00093', .24, .897, .036, '#ffffff', .27, 0, base='manual')], teto=V['taxi_comum']['teto'])
V['taxi_preto'] = dict(nome='Táxi preto, luxo e executivo', cor_base='#0e0f11', confianca='média: preto confirmado para o táxi preto e o executivo; no luxo o manual mostra o carro limpo, e a cor da legenda não ficou legível', lado=[], frente=[], cima=[], tras=[],
 teto=dict(luminoso=V['taxi_comum']['teto']['luminoso'], nota='luxo e especial podem rodar sem o luminoso; no ponto, têm de pôr'), regra='nenhuma faixa. Quem denuncia o táxi é só o luminoso e a placa branca com letra vermelha, de carro de aluguel')
# ---------- desenho
LIM = dict(lado=(-2.396, 0), frente=(-1.05, 0), tras=(-1.05, 0), cima=(-2.396, -1.05)); S = 500
def base(v, cor):
    g = Image.open(GAB % ('lado-direito' if v == 'lado' else v)).convert('RGBA'); c = Image.new('RGB', g.size, cor); l = g.convert('RGB').point(lambda p: min(255, int(p*1.32)))
    f = Image.new('RGB', g.size, '#e4e6e8'); f.paste(ImageChops.multiply(l, c) if cor[1] > '8' else Image.blend(ImageChops.multiply(l, c), l.point(lambda p: p//5), .55), (0, 0), g.split()[3]); return f, g
def pinta(v, ficha):
    im, g = base(v, ficha['cor_base']); W, H = im.size; L = Image.new('RGBA', im.size); d = ImageDraw.Draw(L); u0, v0 = LIM[v]; esp = -1 if v == 'tras' else 1
    def p(u, y): return ((u*esp-u0)*S if v != 'tras' else (-u-u0)*S, H-(y-v0)*S)
    def ret(a, b, c, e, cor): x, y = p(a, b); X, Y = p(c, e); d.rectangle([min(x, X), min(y, Y), max(x, X), max(y, Y)], fill=cor)
    for q in ficha.get(v, []):
        t = q['tipo']
        if t in ('faixa', 'chapa'): ret(*q['de'], *q['ate'], q['cor'])
        elif t == 'quadros_soltos':
            for a, b, l, c in q['quadros']: ret(a, b, a+l, b+l, c)
        elif t in ('xadrez', 'xadrez_inclinado'):
            (a, b), (c, e) = q['de'], q['ate']; inc = t != 'xadrez'; lx, ly = q['quadro'] if inc else (q['quadro'],)*2; ret(a, b, c, e, q['cor2'])
            for i in range(int((c-a)/lx+.5)):
                for j in range(int((e-b)/ly+.5)):
                    if (i+j) % 2:
                        k = ly/math.tan(math.radians(70)) if inc else 0; A = a+i*lx+j*k; pts = [p(A, b+j*ly), p(A+lx, b+j*ly), p(A+lx+k, b+j*ly+ly), p(A+k, b+j*ly+ly)]; d.polygon(pts, fill=q['cor'])
        elif t == 'luz':
            for c in q['centros']: x, y = p(*c); d.ellipse([x-9, y-6, x+9, y+6], fill='#ff3b30' if 'vermelho' in q['o_que'] else '#ffffff')
        elif t == 'escudo_nosso':
            x, y = p(*q['centro']); a, b = q['largura']*S/2, q['altura']*S/2; cor = '#f2f2ee' if 'cor' in q else '#30343b'; d.polygon([(x-a, y-b), (x+a, y-b), (x+a, y+b*.2), (x, y+b), (x-a, y+b*.2)], outline=cor, width=4); d.line([x-a, y-b, x+a, y+b*.2], fill=cor, width=2); d.line([x+a, y-b, x-a, y+b*.2], fill=cor, width=2)
        elif t == 'texto':
            f = F(160, q['italico']); bb = f.getbbox(q['texto']); m = Image.new('L', (bb[2]-bb[0], bb[3]-bb[1])); ImageDraw.Draw(m).text((-bb[0], -bb[1]), q['texto'], font=f, fill=255)
            alt = q['altura']*(1.22 if any(c in q['texto'] for c in 'ÍÁÇçõ') else 1); m = m.resize((max(2, round(q.get('largura', q['altura']*len(q['texto'])*.7)*S)), max(2, round(alt*S))), 3)
            if q.get('gira'): m = m.rotate(90, expand=True)
            x, y = p(*q['centro']); L.paste(Image.new('RGBA', m.size, q['cor']), (round(x-m.width/2), round(y-m.height/2)), m)
    if v == 'lado':   # vidro, roda e vão ficam por cima; arco da roda e janela cortam a película
        M = Image.new('L', im.size, 255); dm = ImageDraw.Draw(M)
        for c in (-1.35, 1.35): x, y = p(c, .316); r = .375*S; dm.ellipse([x-r, y-r, x+r, y+r], fill=0)
        L.putalpha(ImageChops.multiply(L.split()[3], M))
    L.putalpha(ImageChops.multiply(L.split()[3], g.split()[3])); som = ImageChops.multiply(L.convert('RGB'), g.convert('RGB').point(lambda q: min(255, int(q*1.38)))); im.paste(Image.blend(som, L.convert('RGB'), .35), (0, 0), L.split()[3])
    return im
def teto(im, v, ficha):   # sobra em cima para a peça do teto
    o = Image.new('RGB', (im.width, im.height+240), '#e4e6e8'); o.paste(im, (0, 240)); d = ImageDraw.Draw(o); t = ficha['teto']; H = o.height; y = H-1.435*S
    if 'barra' in t:
        b = t['barra']; l = b['largura'] if v == 'lado' else b['comprimento']; x = (b['u']+2.396)*S if v == 'lado' else im.width/2; a = b['altura']*S; pe = b.get('pe', .04)*S; w = l*S/2; d.rectangle([x-w*.6, y-pe, x+w*.6, y+4], fill='#222'); lz = b['luz']
        if 'azul' in lz and v != 'lado': e, dd = ('#1f57d6', '#d2232a') if v == 'frente' else ('#d2232a', '#1f57d6'); d.rounded_rectangle([x-w, y-pe-a, x+w, y-pe], 9, fill=dd); d.rounded_rectangle([x-w, y-pe-a, x, y-pe], 9, fill=e)
        else: d.rounded_rectangle([x-w, y-pe-a, x+w, y-pe], 9, fill='#1f57d6' if 'azul' in lz else '#e58a00' if 'mbar' in lz else '#b3181d')
        if isinstance(t.get('antena'), dict) and v == 'lado': X = (t['antena']['u']+2.396)*S; d.line([X, y+30, X-70, y-t['antena']['altura']*S*.97], fill='#222', width=3)
    elif 'luminoso' in t:
        b = t['luminoso']; a = b['altura']*S; x = (b['u']+2.396)*S if v == 'lado' else im.width/2
        if v == 'lado': d.rounded_rectangle([x-12, y-a, x+12, y+4], 4, fill='#f7f6ef', outline='#555', width=2)
        else: w, W = b['largura_topo']*S/2, b['largura_base']*S/2; d.polygon([(x-w, y-a), (x+w, y-a), (x+W, y+2), (x-W, y+2)], fill='#f7f6ef', outline='#555'); d.text((x, y-a/2+1), 'TÁXI', font=F(34), fill='#17913f', anchor='mm')
    return o
def prancha(ids, saida):
    lin = []
    for k in ids:
        f = V[k]; l, a, b, c = teto(pinta('lado', f), 'lado', f), teto(pinta('frente', f), 'frente', f), teto(pinta('tras', f), 'tras', f), pinta('cima', f); c = c.resize((round(c.width*.62), round(c.height*.62)))
        o = Image.new('RGB', (l.width+a.width+60, l.height+max(b.height-60, c.height+60)+60), '#e4e6e8'); d = ImageDraw.Draw(o); d.text((30, 30), f['nome'], font=F(46), fill='#1b1d20'); d.text((30, 92), 'Confiança: '+f['confianca'].split(':')[0].split(';')[0], font=F(26), fill='#555'); o.paste(b, (l.width+40, l.height-60)); o.paste(l, (10, 0)); o.paste(a, (l.width+40, 0)); d.text((30, 30), f['nome'], font=F(46), fill='#1b1d20'); d.text((30, 92), 'Confiança: '+f['confianca'].split(':')[0].split(';')[0], font=F(26), fill='#555'); o.paste(c, (60, l.height+80))
        for t, x, y in (('lado (os dois iguais, texto nunca espelhado)', 560, l.height+18), ('frente', l.width+60, l.height-40), ('traseira', l.width+60, o.height-34), ('de cima: frente à direita', 60, o.height-44)): d.text((x, y), t, font=F(24), fill='#444')
        d.line([40, l.height+32, 40+S, l.height+32], fill='#222', width=5); d.text((40, l.height+38), '1 m', font=F(22), fill='#222'); lin.append(o)
    W = max(o.width for o in lin); I = Image.new('RGB', (W, sum(o.height+16 for o in lin)), 'white'); y = 0
    for o in lin: I.paste(o, (0, y)); y += o.height+16
    I = I.resize((1800, round(I.height*1800/I.width)), 1); I.save('dados/'+saida); print(saida, I.size)
if __name__ == '__main__':
    J = dict(formato='viaturas-1', carro='grisalho (Jaçanã)', eixos=dict(unidade='m', lado='[u, v]: u para a frente do carro, 0 no meio dos eixos; v altura do chão. Vale para os dois lados', frente='[u, v]: u para a esquerda do carro', tras='igual a frente', cima='[u, w]: w para a esquerda', igual_a='campo/carros/peliculas/gabaritos/grisalho.json; no carro .glb, u do lado é z e u da frente é x'),
     medida='PM: duas fotos livres de sedã, perspectiva corrigida pelo diâmetro e pela distância das rodas; as duas concordam em até 6 cm nos quadros, no escudo e no prefixo, e o 190 varia 12 cm em altura. Posição passada para a distância entre eixos do Jaçanã.',
     base='foto = medido ou visto; manual = cota do manual oficial; estimado = nosso, sem prova', regra='nenhum brasão, selo ou logotipo oficial: só lugar e tamanho. Números inventados.',
     diferenca_do_que_esta_no_jogo=dict(pm='a película atual tem traseira preta inteira e faixa em curva: a real é toda branca, com quadros soltos cinza, preto e vermelho nas portas e POLÍCIA grande embaixo', gcm='a atual é azul vivo com xadrez na cintura: a real é preta, GCM grande na porta e xadrez embaixo, com filete amarelo', cet='sem foto para comparar', taxi='a atual usa faixa verde, que não existe no manual: a faixa é só o xadrez preto e amarelo de 10 cm, junto da cintura. Verde é a letra do luminoso'),
     fontes=[dict(o_que='sedã da PM, agosto de 2023', arquivo='ENTREGA DAS VIATURAS 100% ELÉTRICAS PARA A GUARDA MUNICIPAL E POLÍCIA MILITAR (ATIVIDADE DELEGADA) (53108833596).jpg', autor='Governo do Estado de São Paulo', licenca='CC BY 2.0'), dict(o_que='sedã da PM Rodoviária, dezembro de 2023', arquivo='Viatura Polícia Militar Rodoviária.jpg', autor='Lmportella', licenca='CC BY-SA 4.0'), dict(o_que='padrão antigo, 2017', arquivo='Viaturas PMESP.jpg', autor='Governo do Estado de São Paulo', licenca='CC BY 2.0'), dict(o_que='GCM branca, fevereiro de 2025', arquivo='GCM - Viatura em frente ao SmartSampa.jpg', autor='Paulo Pinto/Agência Brasil', licenca='CC BY 3.0'), dict(o_que='GCM preta', onde='notícia da Prefeitura de São Paulo, 20/01/2026, fotos só olhadas'), dict(o_que='táxi', onde='Portaria SMT 130/2011 (anexo) e Comunicado SMT 1/2012, Prefeitura de São Paulo'), dict(o_que='cor do táxi preto', onde='Portaria SMT/SETRAM/DTP 219/2024'), dict(o_que='barra de luz', onde='Ministério da Justiça, edital do pregão 31/2020')], veiculos=V)
    s = json.dumps(J, ensure_ascii=False, separators=(',', ':'))
    for k in V: s = s.replace(f'"{k}":{{"nome"', f'\n"{k}":{{"nome"')
    for k in ('lado', 'frente', 'cima', 'tras', 'teto', 'variantes'): s = s.replace(f'"{k}":[', f'\n "{k}":[').replace(f'"{k}":{{', f'\n "{k}":{{')
    json.loads(s); open('dados/viaturas.json', 'w').write(s); print(len(s)//1024, 'KB'); prancha(['pm', 'gcm'], 'viaturas-policia.png'); prancha(['cet', 'taxi_comum'], 'viaturas-cet-taxi.png'); prancha(['taxi_especial', 'taxi_preto'], 'viaturas-taxi-especial.png')
