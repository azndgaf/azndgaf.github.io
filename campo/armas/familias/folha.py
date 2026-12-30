#!/usr/bin/env python3
"""Folha das famílias. Lê dados/*.json e grava familias.svg. Boca do cano à esquerda, centímetros de jogo, y para cima."""
import json, math, re, sys
from pathlib import Path
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
A = Path(__file__).resolve().parent; D = A.parent / 'dados'
# ---------- matéria: topo, meio, baixo do degradê; brilho da quina de cima
MAT = dict(aco=('#6d737b','#33373d','#15171a',.5), aco2=('#565b62','#292c31','#121316',.4), inox=('#e3e5e6','#a4a8ab','#5f6366',.75), pol=('#45484b','#2b2d2f','#1b1c1e',.28), pol2=('#54585a','#393c3e','#262829',.25), areia=('#b9a88a','#94836a','#6b5d49',.4), verde=('#6f7659','#4d533e','#33382a',.3),
 nogueira=('#a5673a','#74401f','#452210',.45), mel=('#cd9350','#a4662f','#6b3d19',.5), escura=('#6d4028','#472616','#2a150c',.4), latao=('#f0d489','#b98f3c','#73541d',.7), bronze=('#c39a5f','#8d6632','#533815',.6), couro=('#8a5a36','#643d22','#3f2514',.3), borracha=('#3b3c3e','#262729','#171819',.18),
 vermelho=('#c9473a','#9c2b22','#641711',.4), amarelo=('#f2c74b','#d39c1f','#8d640d',.45), azul=('#5b83a5','#355a7b','#1d374f',.4), vidro=('#7fa283','#3f6a4b','#1f3b2a',.8), osso=('#efe5cd','#d3c29c','#95835f',.5), branco=('#fbf9f3','#e8e3d7','#bdb6a6',.6), furo=('#0d0e0f','#0a0b0c','#17191b',0))
K = []
def pontos(p):
    """geometria a partir de texto: M L H V Q C Z, absoluto"""
    o = []; pts = []; t = re.findall(r'[MLHVQCZ]|-?\d*\.?\d+', p); i = 0; c = None; x = y = 0
    def n(k):
        nonlocal i; r = [float(v) for v in t[i:i + k]]; i += k; return r
    while i < len(t):
        if t[i] in 'MLHVQCZ': c = t[i]; i += 1
        if c == 'Z': o.append(pts); pts = []; continue
        if c == 'M': x, y = n(2); pts = [(x, y)]; c = 'L'
        elif c == 'L': x, y = n(2); pts.append((x, y))
        elif c == 'H': x = n(1)[0]; pts.append((x, y))
        elif c == 'V': y = n(1)[0]; pts.append((x, y))
        elif c == 'Q': a = n(4); pts += [((1-s)**2*x+2*s*(1-s)*a[0]+s*s*a[2], (1-s)**2*y+2*s*(1-s)*a[1]+s*s*a[3]) for s in [k/14 for k in range(1, 15)]]; x, y = a[2:]
        elif c == 'C': a = n(6); pts += [((1-s)**3*x+3*s*(1-s)**2*a[0]+3*s*s*(1-s)*a[2]+s**3*a[4], (1-s)**3*y+3*s*(1-s)**2*a[1]+3*s*s*(1-s)*a[3]+s**3*a[5]) for s in [k/18 for k in range(1, 19)]]; x, y = a[4:]
    return o + ([pts] if len(pts) > 1 else [])
def G(p):
    if not isinstance(p, str): return p
    o = pontos(p); g = Polygon(o[0]).buffer(0)
    for h in o[1:]: g = g.difference(Polygon(h).buffer(0))
    return g
def b(x, y, x2, y2, r=0): g = box(x, y, x2, y2); return g.buffer(-r).buffer(r, 12) if r else g
def C(x, y, r): return Point(x, y).buffer(r, 32)
def E(x, y, rx, ry): return affinity.scale(C(x, y, 1), rx, ry)
def tubo(w, *c, reto=False): return LineString(c).buffer(w / 2, 12, cap_style=2 if reto else 1, join_style=1)
def curva(w, p, reto=True): return LineString(pontos(p)[0]).buffer(w / 2, 12, cap_style=2 if reto else 1)
def menos(a, *l): return G(a).difference(unary_union([G(x) for x in l]))
def mais(*l): return unary_union([G(x) for x in l])
def redondo(g, r): return G(g).buffer(-r, 12).buffer(2 * r, 12).buffer(-r, 12)
def pc(m, g, e=.16): K.append(('p', m, G(g), e))
def furo(g): K.append(('f', 'furo', G(g), 0))
def ln(w, *c): K.append(('l', w, c, 0))
def rans(x, n, p, y0, y1, inc=0, w=.2):
    for i in range(n): ln(w, (x + i * p, y0), (x + i * p + inc, y1))
def paraf(x, y, r=.34, a=.6, m='aco'): pc(m, C(x, y, r), .06); ln(.09, (x - r * .7 * math.cos(a), y - r * .7 * math.sin(a)), (x + r * .7 * math.cos(a), y + r * .7 * math.sin(a)))
def veio(*ls):
    for l in ls: K.append(('v', .12, pontos('M' + l)[0], 0))
def aro(m, x, y, x2, y2, e=.5, r=1.3): pc(m, b(x, y, x2, y2 + 1, r).difference(b(x + e, y + e, x2 - e, y2 + 2, max(r - e, .2))).intersection(box(x - 1, y - 1, x2 + 1, y2)), .08)
def gat(m, x, y, h): pc(m, f'M{x} {y}L{x+1.1} {y}Q{x+1.2} {y-h*.5} {x+.1} {y-h}L{x-.35} {y-h+.1}Q{x+.35} {y-h*.5} {x} {y}Z', .06)
def luneta(x, y, c, r=1.35):
    pc('pol', f'M{x} {y-r*1.7}L{x+c*.16} {y-r*1.7}L{x+c*.27} {y-r}H{x+c*.76}L{x+c*.83} {y-r*1.4}H{x+c}V{y+r*1.4}H{x+c*.83}L{x+c*.76} {y+r}H{x+c*.27}L{x+c*.16} {y+r*1.7}H{x}Z')
    pc('pol2', b(x+c*.46, y-r*1.25, x+c*.6, y+r*1.25, .2)); pc('pol2', b(x+c*.49, y+r, x+c*.57, y+r*2, .2)); ln(.12, (x+c*.05, y-r*1.65), (x+c*.05, y+r*1.65)); rans(x+c*.86, 7, c*.017, y-r*1.3, y+r*1.3, w=.12)
    for q in (.34, .69): pc('aco', b(x+c*q-.7, y-r*2.1, x+c*q+.7, y+r*1.15, .15)); paraf(x+c*q, y-r*1.4, .3)
F = {}; ATUAL = None
def desenho(n):
    def f(fn): K.clear(); fn(); F[n] = list(K); return fn
    return f
def grade_pontos(x0, y0, x1, y1, dentro, p=.42, r=.1):
    g = G(dentro); j = 0; y = y0
    while y < y1:
        x = x0 + (j % 2) * p / 2
        while x < x1:
            if g.contains(Point(x, y)): K.append(('f', 'pt', C(x, y, r), 0))
            x += p
        y += p * .8; j += 1

@desenho('pistola_polimero')
def _():
    sys.path.insert(0, str(A.parent / 'gecko-g9/fonte')); import formas as f
    q = lambda p: Polygon([((97 - x) / 10, (z + 112) / 10) for x, z in p]); furo(b(1, 8.6, 17.6, 9.9))
    pc('pol2', b(5.9, .15, 18.6, 1.2, .3).intersection(G('M13.2 1.3L18.9 1.7L18.8 0H12.9Z')).union(G('M13 1.1L18.6 1.4Q19 .9 18.7 .2L13 0Q12.6 .5 13 1.1Z')))
    pc('pol', q(f.CORPO).union(q(f.GF).difference(q(f.GV)))); pc('aco', q(f.TRI), .05)
    pc('aco', 'M0 9.95V11.8Q.1 12.4 .6 12.5H17.7Q18.4 12.4 18.5 11.6V9.95Z'); pc('inox', b(7.2, 11.45, 10.6, 12.42)); pc('aco2', b(1, 12.4, 1.1, 12.4).union(G('M.5 12.5L.7 13.1H1.05L1.35 12.5Z'))); pc('aco2', 'M16.4 12.5L16.5 12.8L17.3 13.2H17.7L17.8 12.5Z')
    for x0, n in ((13.9, 7), (1.2, 3)):
        for i in range(n): x = x0 + i * .55; ln(.2, (x, 10.4), (x - .32, 11.1), (x, 11.8))
    ln(.1, (0, 9.86), (18.6, 9.86)); rans(1.4, 3, 1.2, 8.8, 9.3, w=.3); grade_pontos(12, 1.5, 18.6, 7.2, 'M13.6 6.4Q16 7.2 16.9 6.2L18 1.9L13.9 1.6L12.7 5.2Z')
    paraf(8.9, 8.85, .2); paraf(11.7, 8.55, .24); pc('aco2', b(12.6, 9.2, 14.9, 9.6, .15), .05)
@desenho('pistola_aco')
def _():
    pc('aco2', b(-.35, 10.95, .3, 12.75, .1)); pc('aco', 'M4.4 10.6H20.9Q22.7 10.5 22.9 9.9Q21 9.7 20 8.7Q19.3 7.9 19.4 7.1L20.8 1Q20.9 .5 20.4 .5H15.6Q15.3 .5 15.2 .9L13.5 7.7L13.1 8.3H5.4L4.4 9Z')
    pc('aco2', 'M15.1 .55L20.6 .55L20.5 .05H15.1Z', .05); aro('aco', 6.3, 5.6, 13.6, 8.6, .42, 1.5); pc('inox', 'M10.9 8.5H12.6V6.6Q12 6.2 11 6.3Q11.6 7.4 10.9 8.5Z', .06); furo(C(12.1, 7.3, .2))
    pc('inox', 'M20.3 10.4L20.9 12.1L22.4 12.9L22.8 12.4L21.7 11.4L21.6 10.2Z', .08); pc('aco', 'M0 10.55V12.4Q0 13.2 .9 13.2H20.2Q21 13.1 21 12.3V10.55Z')
    furo('M7.6 12.2H11.4V13.05H8Z'); pc('inox', b(7.8, 12.35, 11.3, 13.05), .05); pc('aco2', 'M.9 13.2L1.2 13.75H1.9L2.2 13.2Z', .05); pc('aco2', 'M18.6 13.2L18.8 13.8H19.9L20 13.2Z', .05)
    rans(16.4, 11, .38, 10.8, 12.9, w=.13); ln(.1, (0, 10.5), (21, 10.5)); pc('aco2', 'M8 10.2Q8.4 9.7 9 9.9L12.6 10.1Q13.4 9.8 13.8 10.2Q13.4 10.5 12.6 10.5H8.4Z', .06); pc('aco2', 'M17.4 10.2L20.2 10.4Q20.4 9.8 19.4 9.5L17.6 9.6Z', .06)
    pc('nogueira', 'M14.5 8.2Q15.4 8.9 16.8 8.7L18.5 8.4L20 1.6Q19.9 1.1 19.4 1.1H16.4Q16 1.1 15.9 1.5Z'); veio('15.5 7.6Q17 6 16.9 1.6', '16.9 8.2Q18.2 5 18.3 1.5', '14.9 7Q15.9 4.6 16.3 2'); paraf(16.5, 7.7); paraf(17.8, 2.1); pc('aco2', C(14.5, 7.9, .32), .06)
@desenho('pistola_bolso')
def _():
    pc('aco', 'M2.6 7.1L13 7.1Q13.9 6.9 13.7 6.6Q12.4 6.1 12.4 5.2L13.3 .7Q13.3 .3 12.9 .3H9.3L8.3 4.4L7.8 5.6L.3 5.9Q0 6.6 .3 7.1Z'); aro('aco', 3.1, 3.4, 8.4, 5.9, .32, 1.1); gat('inox', 6.2, 5.8, 1.7); pc('aco2', b(9.2, 0, 13.2, .45, .15), .05)
    pc('inox', 'M0 6.9V8.2Q.1 8.9 .8 8.95L12.6 8.95Q13.2 8.8 13.2 8.1V6.9Z'); furo(b(5, 8.1, 7.6, 8.8)); rans(9.8, 8, .38, 7.1, 8.7, w=.13); ln(.08, (0, 6.86), (13.2, 6.86)); pc('inox', E(13.1, 7.9, .5, .55), .06); pc('aco2', 'M.6 8.95L.8 9.25H1.3L1.4 8.95Z', .04)
    pc('osso', 'M9 5.2Q10.6 5.9 11.9 5.2L12.7 1.1Q12.6 .8 12.3 .8H10Z'); paraf(10.9, 3.1, .26); pc('aco2', C(9.3, 6.3, .3), .05)
@desenho('pistola_grande')
def _():
    pc('aco', 'M2.4 11.4H25.6L27.3 11.1Q27.7 10.7 27 10.4Q24.8 9.8 24.3 8.2L25.8 1.2Q25.8 .7 25.2 .7H18.9L17 8.6L16.2 9.6H9.4L8.2 10.2H2.4Z'); aro('aco', 9.6, 5.9, 17.4, 9.8, .55, 1.4); gat('inox', 14.4, 9.7, 2.8); pc('aco2', b(18.6, 0, 25.9, .8, .2))
    pc('inox', 'M0 12L4.6 16.3H15.4V14.7H20.6L21.4 16.3H24.4Q26.2 15.6 26.2 13.6V11.4H.4Q0 11.5 0 12Z'); pc('aco2', b(8.6, 14.7, 20.6, 16.25, .3)); furo(b(14.4, 14.9, 20.4, 15.7)); pc('latao', b(14.8, 15, 18.4, 15.55, .1), .05); pc('aco2', 'M4.9 16.3L5.4 17H6.2L6.5 16.3Z', .05); pc('aco2', 'M22 16.3L22.2 17.1H23.8L24 16.3Z', .05)
    ln(.13, (.5, 11.4), (26.2, 11.4)); rans(21.6, 9, .5, 11.8, 14.4, .3, .17); ln(.14, (5, 12.3), (19, 12.3)); pc('inox', 'M25.4 14.2L27.2 16.2L27.9 15.6L26.6 13.4Z', .08); pc('aco2', 'M21 11.3L24.6 11.3L24.9 10.5L21.4 10.5Z', .06)
    pc('borracha', 'M18 8.7Q21 9.6 23.6 8.6L25.1 1.6Q25 1.1 24.6 1.1H20Z'); grade_pontos(18, 1.6, 25, 8.4, 'M19 8Q21 8.6 23 8L24.2 2H20.5Z', .5, .11); paraf(21.8, 4.9)
def rev(cano, r, cor, mad, cabo, sub=False, nerv=False, cx=0):
    X = cano; Y = 10.2; T = Y + r
    pc(cor, f'M{X+4.8} 9L{X+6.6} 9.4Q{X+8.6} 9 {X+9} 7.6Q{X+8.6} 6.4 {X+9.2} 4.6Q{X+9.8} 2.6 {X+10.6+cabo} 1L{X+7.4+cabo} -.2Q{X+6.8} 2.4 {X+6} 4.4Q{X+5.8} 5.4 {X+5.2} 5.8H{X-.2}L{X-.6} 7V{T}H{X+5}Q{X+6.6} {T-.1} {X+7.4} {T-1.2}L{X+8.4} 9.4Z')
    if sub: pc(cor, f'M.9 {Y-r-.95}Q.5 {Y-r-.5} .9 {Y-r}H{X}V{Y-r-1.05}Z'); pc('inox', b(1.6, Y-r-.75, X-.6, Y-r-.3, .15), .05)
    else: pc('inox', b(X-2.4, Y-r-.65, X, Y-r-.2, .2), .05)
    pc(cor, b(0, Y-r, X+.4, Y+r-.25, .12)); pc(cor, b(.3, Y+r-.4, X+4.6, Y+r+.12))
    if nerv:
        for i in range(int((X-1.5)/2.9)): furo(b(1.8+i*2.9, Y+r-.42, 3.6+i*2.9, Y+r-.12, .1))
    pc(cor, f'M.4 {T+.1}Q1 {T+1} 1.5 {T+1.05}H1.8L2.2 {T+.1}Z', .05); pc(cor, f'M{X+4} {T+.1}V{T+.5}H{X+5}V{T}Z', .04)
    furo(b(X+.35, 6.4, X+5, 10.6, .2)); pc(cor, b(X+.5, 6.2+cx, X+4.7, 10.7, .45), .2)
    for y in (7.2, 8.45, 9.7): pc('aco2' if cor != 'inox' else 'inox', b(X+.8, y-.3, X+3.3, y+.3, .28), .05); ln(.1, (X+.9, y+.3), (X+3.1, y+.3)); furo(E(X+4.1, y, .14, .2))
    pc(cor, b(X+4.75, 6.2, X+5.1, 10.8, .08), .06); aro(cor, X+.2, 2.9, X+6, 6, .38, 1.4); gat('inox', X+3.2, 5.9, 2.3)
    K.insert(0, ('p', cor, G(f'M{X+6} 8.6L{X+6.6} 10.6Q{X+7.2} 11.7 {X+8.7} 12Q{X+9.2} 11.8 {X+8.8} 11.4Q{X+7.9} 10.9 {X+7.9} 9.8L{X+8.2} 8.2Z'), .08)); pc('aco2', E(X+6.2, 8, .5, .32), .05)
    pc(mad, f'M{X+6.4} 6.2Q{X+7.4} 6.9 {X+8.6} 6.6Q{X+8.4} 5.4 {X+9.1} 3.8Q{X+9.8} 2 {X+10.8+cabo} .7Q{X+10.6+cabo} -.6 {X+9+cabo} -.8Q{X+7.4+cabo} -.9 {X+6.9+cabo} -.1Q{X+6.8} 2 {X+6.1} 3.9Q{X+5.8} 5.4 {X+6.4} 6.2Z')
    if mad != 'borracha': veio(f'{X+7.2} 6.1Q{X+7.6} 3 {X+8.4+cabo} -.3', f'{X+8} 6.3Q{X+8} 4 {X+9.6+cabo} .2'); paraf(X+8.1, 3.2, .3, m='latao')
    paraf(X+6.6, 7.1, .24); paraf(X+1.2, 5.95, .2)
@desenho('revolver_curto')
def _(): rev(4.8, .95, 'aco', 'nogueira', .2)
@desenho('revolver_medio')
def _(): rev(10.4, .95, 'aco', 'nogueira', 1.4)
@desenho('revolver_grande')
def _(): rev(18, 1.15, 'inox', 'escura', 2.2, True, True)
@desenho('sub_caixa')
def _():
    pc('aco', b(0, 14.3, 4, 15.9, .15)); rans(.6, 3, .8, 14.3, 15.9, w=.14); pc('aco', curva(.6, 'M30 12.8L36 12.8Q39.6 12.8 39.7 9.4L39.7 7.4')); pc('aco', 'M38.8 18.2L40.4 18.2L40.6 7.2L39 7.2Z')
    pc('aco', curva(.6, 'M30 17L39.4 17')); pc('aco2', b(16.1, -7, 20, 5.2, .25)); ln(.2, (17, -6.2), (17, 4)); ln(.2, (19, -6.2), (19, 4)); pc('pol', b(15.8, -7.8, 20.3, -6.6, .3))
    pc('aco', 'M4 12.2H30.4Q31 12.2 31 12.8V17.6Q31 18.4 30.2 18.4H4.8Q4 18.4 4 17.6Z'); pc('pol', 'M14.8 12.2H21.4L21 4.8H15.2Z'); aro('aco', 8.2, 8.6, 15.4, 12.2, .5, 1.3); gat('inox', 12.2, 12.1, 2.5)
    furo(b(12.6, 14.4, 18.4, 16.6, .25)); pc('aco2', b(13, 14.8, 18, 16.2, .15), .08); ln(.18, (4.4, 13.3), (30.6, 13.3)); ln(.22, (20, 18), (29, 18)); pc('aco2', b(9.4, 18.3, 11.4, 19.5, .4)); pc('aco2', 'M4.6 18.4V19.6H5.4V18.4Z', .06); pc('aco2', b(28.6, 18.4, 29.8, 19.7, .1), .06)
    grade_pontos(15, 5, 21, 11.6, 'M15.7 11.4H20.6L20.3 5.4H15.9Z', .55, .12); paraf(24, 14.8); paraf(28.6, 14.8)
@desenho('sub_tubo')
def _():
    pc('aco', curva(.62, 'M44 15.8L68 15.8Q69.4 15.8 69.4 14.4L69.4 5.6')); pc('aco', curva(.62, 'M44 13L58 12.2L69.6 5.8')); pc('aco', 'M68.6 16.6H70.4L70.8 5H69Z')
    pc('aco', b(0, 14.1, 9, 15.5, .1)); pc('aco', b(6, 13.3, 20.6, 16.3, .4))
    for i in range(5): furo(E(8.6+i*2.6, 14.8, .78, .52)); 
    pc('aco', b(20, 12.8, 45, 16.8, .5)); pc('aco2', b(44, 13, 46.4, 16.6, .3)); rans(44.6, 5, .36, 13.1, 16.5, w=.12); pc('aco2', b(21.4, 9.8, 26.8, 13, .2)); pc('aco2', b(22, -4.6, 25.8, 10, .15)); ln(.2, (23, -4), (23, 9.4)); ln(.2, (24.8, -4), (24.8, 9.4)); pc('aco2', b(21.7, -5.2, 26.1, -4.3, .2))
    furo(b(23.4, 14.8, 30, 16.1, .3)); pc('inox', b(24, 14.95, 27.4, 15.95, .2), .08); ln(.24, (31, 15.9), (43, 15.9)); pc('aco2', C(32.6, 15.9, .7), .1); aro('aco', 30.4, 8.8, 37, 12.8, .45, 1.3); gat('inox', 34, 12.7, 2.6)
    pc('nogueira', 'M36.4 12.9H41.6Q41.8 9 44.2 5.6Q42.6 4.4 39.8 4.8Q37.4 9 36.4 12.9Z'); veio('38 12Q38.8 8 41.4 5.2', '39.8 12.2Q40.4 8.6 42.8 5.8'); paraf(39.6, 9.4); pc('aco2', 'M1 15.5L1.3 17.6H2.2L2.8 15.5Z', .08); pc('aco2', 'M37.6 16.8V18H39.4V16.8Z', .08)
@desenho('sub_moderna')
def _():
    pc('aco', b(0, 14.6, 7, 16, .12)); pc('aco2', b(1, 14.4, 2.6, 16.2, .1)); pc('pol', 'M41 17.6H58Q62.6 17.6 63 16.4L63.4 6.2Q63.2 5.6 62 5.6Q60.6 5.8 60 7.4L58 11.6Q57 12.8 54 12.9L41 13.4ZM45 16.2H57.6Q59.4 16.1 59.8 15L60.4 11.6Q59.4 13.8 56.6 14.3L45 14.7Z')
    pc('aco', curva(4.2, 'M20.6 12.6Q20.6 4 17 -4.6')); ln(.22, (19.8, 11), (19.6, 6), (18.4, .6), (17, -3.6)); pc('pol', 'M14.7 -3.2L19.3 -5L18.7 -6.6L14.1 -4.8Z')
    pc('pol', 'M5.6 13.2Q5.6 12 7 11.8L18 11.4V17.8H8Q5.8 17.6 5.6 16Z'); pc('aco', 'M17.4 11.6H24.4L25 12.4H41.6V17.9H17.4Z'); pc('pol', 'M25 12.6H40.4Q40.6 12 39.6 11.6L35.6 11Q35.8 7.4 38 3.6Q36.6 2.4 33.4 2.8Q31.2 7.2 30.6 11.2L25 11.6Z'); aro('pol', 25, 7.4, 31.6, 11.6, .55, 1.4); gat('inox', 28.4, 11.4, 2.5)
    pc('aco2', b(7, 17.7, 40.6, 18.5)); 
    for i in range(22): furo(b(7.8+i*1.5, 18.05, 8.5+i*1.5, 18.6))
    pc('aco2', 'M8 18.5L8.4 21.4H9.6L10 18.5Z', .08); pc('aco2', 'M37 18.5V20.6L38 21.2H39L39.4 18.5Z', .08); furo(b(22.6, 14.3, 28.6, 16.4, .3)); pc('inox', b(23, 14.6, 28.2, 16.1, .2), .08)
    for i in range(4): furo(E(8.6+i*2.7, 15.8, .85, .4)); 
    grade_pontos(31, 3.4, 38, 11, 'M32 10.6H35Q35.2 7 36.8 3.8H34Q32.4 7.4 32 10.6Z', .55, .12); paraf(33.4, 13.6); paraf(39.4, 14.2); ln(.2, (18, 13.2), (41, 13.2)); rans(8.4, 5, 1.9, 12.4, 14.2, w=.2)
def coronha_tradicional(x, y, w='nogueira', c=36, q=0): # cabo inglês com punho
    pc(w, f'M{x} {y}Q{x+4} {y-.2} {x+6.4} {y-1.9}Q{x+8.4} {y-2.7} {x+11} {y-2.4}Q{x+22} {y-2.7} {x+c} {y-3.9}L{x+c+.5} {y-16.6}L{x+c-1.6} {y-16.8}Q{x+22} {y-11.6} {x+13} {y-9.4}Q{x+8} {y-9.2} {x+5} {y-6.2}Q{x+3} {y-4.8} {x} {y-4.8}Z', .2)
    pc('borracha' if q == 0 else 'aco2', f'M{x+c} {y-3.9}H{x+c+1.6}Q{x+c+1.2} {y-10} {x+c+2} {y-16.4}L{x+c+.5} {y-16.6}Z', .08)
    veio(f'{x+9} {y-3.6}Q{x+22} {y-4.6} {x+c-1} {y-5.8}', f'{x+8} {y-5.2}Q{x+20} {y-6.6} {x+c-1} {y-8.8}', f'{x+12} {y-7.6}Q{x+24} {y-8.8} {x+c-1} {y-12.8}', f'{x+22} {y-10.6}Q{x+28} {y-11.8} {x+c-1} {y-15}')
@desenho('esp_bombeio')
def _():
    coronha_tradicional(72, 18.4); pc('aco', b(0, 17, 56, 18.9, .12)); pc('aco', b(4, 14.4, 52, 16.2, .25)); pc('aco2', b(2.8, 14.2, 5.2, 16.4, .3)); pc('aco2', b(3.6, 14.4, 5, 19, .2)); pc('latao', C(1.4, 19.2, .32), .06)
    pc('aco', 'M50 13.4H71Q73 13.6 73.4 14.6L72.6 18.6L69 19H50Z'); furo(b(54, 16.2, 62, 18.2, .5)); pc('inox', b(54.4, 16.5, 61.6, 17.9, .4), .1); aro('aco', 61.6, 8.8, 69.8, 13.6, .5, 1.5); gat('inox', 66, 13.4, 2.9); paraf(65, 14.6); paraf(70, 15.2)
    pc('nogueira', 'M14 13.6Q14.6 13 16 13H32Q33.6 13 34 13.6V16.4Q33.6 17 32 17H16Q14.4 17 14 16.4Z'); 
    for i in range(12): ln(.24, (15.4+i*1.5, 13.4), (15.4+i*1.5, 16.6))
    for i in range(6): K.append(('l', .1, [(77.5+i*.7, 11.4-i*.1), (79.4+i*.7, 14-i*.1)], 0)); K.append(('l', .1, [(79.4+i*.7, 11-i*.1), (77.8+i*.7, 14-i*.1)], 0))
@desenho('esp_dupla')
def _():
    coronha_tradicional(74, 18, 'mel'); pc('aco2', b(0, 16.3, 68, 18, .1)); pc('aco', b(0, 17, 68, 18.7, .1)); pc('aco2', b(0, 18.6, 68, 18.95)); pc('latao', C(.8, 19.1, .26), .05)
    pc('mel', 'M42 16.6L44 14.6Q46 14 50 13.9L68 13.2V17H42.4Z'); veio('44 15.6Q54 15 67 14.6', '48 16.2Q58 16 67 16'); 
    pc('inox', 'M67.6 13.2Q69 12.8 74.6 13L75.4 13.6L75 18.4Q71 19 67.6 18.9Z'); pc('aco', 'M74 18.4L79 19.6Q79.6 19.3 79.2 18.9L75.4 17.6Z', .07); aro('aco', 69.4, 8.4, 77.6, 13.2, .42, 1.6); gat('inox', 72, 13, 2.7); gat('inox', 74.6, 13, 2.7)
    veio('68.6 16.8Q70.4 18.2 71 15.6Q72 13.8 74 16.4', '69 14.2Q70.8 13.4 71 15.6'); paraf(69.8, 14.2)
    for i in range(7): K.append(('l', .1, [(80+i*.7, 10.8-i*.08), (81.8+i*.7, 13.4)], 0)); K.append(('l', .1, [(81.8+i*.7, 10.6-i*.08), (80.2+i*.7, 13.4)], 0))
@desenho('esp_auto')
def _():
    pc('aco', b(0, 15.6, 30, 17.5, .12)); pc('aco2', b(0, 15.3, 3.4, 17.8, .3)); pc('aco', b(16, 18.2, 32, 19.6, .3)); pc('aco2', 'M14.4 15.4V19.8L16.6 20H18V15.4Z'); pc('aco2', 'M4.4 17.4L4.8 21.6H6L6.6 17.4Z', .08)
    pc('pol', 'M20 14.4Q20.4 13.6 22 13.4L41 13V17.6H20Z'); pc('pol', b(21, 17.8, 38, 20.2, .5)); [furo(E(24.4+i*4, 19, 1.3, .5)) for i in range(4)]; pc('aco2', b(46.6, -3.6, 54.6, 13.4, .3)); 
    for i in range(4): ln(.28, (47.2, 1+i*3), (54, .4+i*3))
    pc('pol', b(46.2, -4.8, 55, -3.2, .3)); pc('aco', 'M40 13H70.6L71.6 14.6V19H40Z'); pc('aco', 'M42 18.8V20.4Q43 21 45 21H67Q70 20.8 71 18.8Z'); rans(56, 5, 2.6, 19.4, 20.8, w=.2); furo(b(47, 17, 56.4, 19.2, .3)); pc('inox', b(47.6, 17.3, 55.8, 18.8, .2), .08); pc('aco2', b(50, 19.2, 51.6, 20.4, .3), .1)
    aro('aco', 57, 8.8, 64.6, 13, .5, 1.3); gat('inox', 61, 13, 2.8); pc('pol', 'M64.4 13.1H69.8Q70.4 9 73.4 4.2Q71.4 2.8 68.4 3.4Q65.4 8.6 64.4 13.1Z'); grade_pontos(65, 4, 73, 12, 'M65.8 11.8H69Q69.6 8.4 72 4.8H69Q66.4 9 65.8 11.8Z', .55, .12)
    pc('pol', 'M71 18.6L76 18Q90 18 103.6 17.4L104.2 5.2Q103 4.6 101.8 5Q96 9.6 88 11.6L71.4 14ZM77 16.8L99.6 16.2L100.2 8.6Q95 12 88 13.4L77 15Z'); pc('borracha', 'M103.5 17.4H105L105.6 5H104.1Z', .08); ln(.24, (41, 15.6), (58, 15.6)); pc('aco2', 'M57 16.4L64 15.4L64 14.6L57 15.4Z', .05); paraf(67, 15)
@desenho('fuzil_madeira')
def _():
    pc('aco', b(0, 19.3, 38, 20.7, .1)); pc('aco2', 'M0 19L3 19.05V21L.8 21Z'); pc('aco2', 'M5.4 18.9V21.2L6.2 24.8H8L8.8 21.2V18.9Z'); furo(E(7.1, 23.4, .4, .7)); pc('inox', b(4, 18.2, 22, 18.7), .05); pc('aco', b(16, 22, 38, 23.8, .3)); pc('aco2', 'M15 19V21.4L18.6 24.2H20.4V19Z')
    pc('mel', 'M22.4 21.4H36.4V24.2Q30 24.8 23.4 24.2Q22.2 23.4 22.4 21.4Z'); pc('mel', 'M21.6 17.6Q24 16.8 27 17Q32 17.4 38.4 16.8V21.2H21.8Z'); veio('23 18.4Q30 18.8 38 18', '23 19.8Q30 20.4 38 19.6', '24 23.2Q30 23.9 36 23.2'); pc('aco2', b(20.6, 17.2, 22.4, 21.6, .15))
    pc('aco', 'M37.6 21V25.2L39 25.4L45 24.2V21Z'); pc('aco2', 'M39 25.3L46.4 24.4V24L39 24.6Z', .05)
    pc('aco', curva(7, 'M46.4 17.6Q45.6 6 35.4 -1.6')); 
    for d in (-1.7, 0, 1.7): ln(.32, *pontos(f'M{46.4+d} {16-d*.2}Q{45.6+d} {6-d*.6} {35.8+d} {-1-d*.9}')[0])
    pc('aco', 'M38.6 16.6H66.4L67.4 18.4V22H38.6Z'); pc('aco', 'M44.6 21.8V24.2Q45.4 24.9 47 24.9H63Q66.4 24.7 67 21.8Z'); rans(50, 6, 2.3, 23, 24.7, w=.24); furo('M46 20.4H55.4V22.8L53 23H46Z'); pc('inox', b(46.4, 20.9, 54.8, 22.5, .2), .1); pc('inox', b(49.6, 21.6, 51.4, 23.2, .5), .1)
    pc('aco2', 'M52 20.2L63.4 18.8Q64 18.3 63.4 17.9L52 19.4Z', .07); aro('aco', 51.4, 12.6, 60.4, 16.8, .4, 1.4); pc('aco2', 'M50 16.8V13.6L51 13.6L51.6 16.8Z', .06); gat('inox', 56.4, 16.7, 2.9); paraf(62.4, 20.4, .4); paraf(48, 17.8); paraf(58, 17.6)
    pc('nogueira', 'M60 16.8H65Q65.6 12.4 69 7.2Q67.6 5.8 65 6.2Q61.4 11.4 60 16.8Z'); veio('61.6 16Q62.8 11.4 66 6.8', '63.4 16Q64.2 12 67.2 7.4')
    pc('mel', 'M66.6 21.4Q68.6 21.4 70 20.8Q80 19.2 92 17.8L92.6 5.4L90.8 5.2Q80 10.6 72 14.2Q69 15.8 66.8 16.8Z', .2); pc('aco2', 'M92 17.9L93 17.7L93.6 5.4L92.5 5.2Z', .06); veio('69 19.4Q80 17.6 91.6 16', '69 18Q80 15 91.8 12.6', '72 15.6Q82 11.8 92 8.8')
@desenho('fuzil_polimero')
def _():
    pc('aco', b(0, 19.3, 30, 20.5, .1)); pc('aco2', b(0, 18.8, 4.4, 21, .25)); [furo(b(1+i*1.1, 19.5, 1.5+i*1.1, 20.6, .1)) for i in range(3)]; pc('aco2', 'M12.4 18.8V21L14.2 25.2H15.6L16.6 21V18.8Z'); pc('pol', 'M18 18Q18.2 17 19.4 16.9L42 16.2V23.2H19.6Q18.2 23 18 22Z')
    for i in range(7): furo(E(21.2+i*2.9, 21.8, .9, .34))
    for i in range(14): ln(.2, (19.6+i*1.6, 17), (19.6+i*1.6, 20.8))
    pc('aco2', b(41, 16, 43, 23.4, .3)); pc('aco', curva(6.6, 'M49.4 17Q49.2 7 45.6 -.4')); ln(.26, (47.6, 14), (47, 8), (44.6, 1)); ln(.26, (51, 14), (50.4, 7), (47.8, 0)); pc('pol', 'M42.1 .9L48.6 -1.3L48.1 -3L41.4 -.7Z')
    pc('aco', 'M42.6 16.2H45.4V14H53.4L54 16.4H64Q66 16.6 66.8 18V20H42.6Z'); pc('aco', 'M42.6 19.8V23.2H64.6Q66.6 22.8 66.8 19.8Z'); pc('aco', 'M45 23V24.6L47.6 27H60.6Q63 26.8 64 23ZM48.4 24.2L49.6 25.6H59.6Q60.8 25.4 61.4 24.2Z'); furo(b(47.6, 20.2, 55.4, 22.4, .25)); pc('inox', b(48, 20.5, 55, 22, .2), .08); pc('aco2', 'M56 20.6L59 20.6L59.6 22.4H56.4Z', .1); pc('aco2', b(62, 23, 66, 23.8, .3), .06)
    ln(.2, (42.8, 19.7), (66.6, 19.7)); aro('aco', 53.6, 12, 61, 16.6, .45, 1.2); gat('inox', 57.4, 16.4, 2.7); pc('pol', 'M60.2 16.6H65.6Q66 12.4 69 7.8Q67.4 6.4 64.4 6.8Q61.4 11.6 60.2 16.6Z'); grade_pontos(61, 7, 69, 16, 'M61.8 15.4H64.8Q65.4 11.6 67.4 8.2H65Q62.4 12 61.8 15.4Z', .55, .12)
    pc('aco', b(66, 19.4, 80, 22.2, .3)); rans(68, 4, 2.2, 19.6, 20.4, w=.4); pc('pol', 'M72.6 23Q73 23.8 74 23.8H88.4Q89.6 23.8 89.8 22.6L90.4 9Q90.2 8 88.6 8.2Q87.2 8.8 86.4 10.4L82.6 17.2Q81.8 18.4 79 18.6L72.6 18.8ZM82.6 20.4H87L87.4 13.4L84 19.4Z'); pc('borracha', 'M89.7 23.2H91L91.6 8.6L90.3 8.4Z', .08); paraf(44.4, 18, .36); paraf(64, 18.2, .36); paraf(60.4, 17.6)
@desenho('fuzil_curto')
def _():
    pc('aco', b(0, 17, 18, 18.5, .1)); pc('aco2', b(0, 16.5, 5, 19, .3)); [furo(b(1+i*1.3, 17.3, 1.6+i*1.3, 18.7, .1)) for i in range(3)]; pc('verde', curva(2, 'M20 16Q19.4 11 20.4 7.6', False)); pc('aco', curva(6.6, 'M56.4 14Q56 6 52.6 -1')); ln(.26, (54.6, 11), (54, 6), (51.6, .4)); ln(.26, (58, 11), (57.4, 5), (54.6, -.4))
    pc('verde', 'M12.6 17Q13 15.4 15 15L30 14.2H32.4Q31.4 9.4 32.4 6.6Q33 5.2 35 5.2H40.6Q43.4 5.2 45 7.6L47.4 12.6Q48 13.6 50 13.6H62Q66 13.4 69 10.4L74.6 5.6Q76.6 5 77 6.4L77.6 20.4Q77.4 21.8 75.6 21.8H20Q13.4 21.4 12.6 17ZM34.6 13.4L38.4 13.4Q39 10 38 7.4H35.4Q34 8.4 34.6 13.4Z', .22)
    pc('borracha', 'M77 6.4L78.2 6.2Q78.8 14 78.6 21L77.5 21.4Z', .08); gat('inox', 37.2, 13.3, 3); pc('aco', b(18, 21.6, 58, 22.9, .3)); pc('aco2', 'M26 22.8L29 25.2V23H46V25.2L49 22.8Z'); luneta(22, 26.8, 28, 1.5); furo(b(52, 17, 60.4, 19.4, .4)); pc('inox', b(52.4, 17.3, 60, 19, .3), .1); ln(.24, (14, 17.6), (50, 17.6)); paraf(47, 15.4, .4); paraf(70, 17.6, .4); grade_pontos(41, 6, 48, 13, 'M41 12.8H46L43.4 7.4L41 6.6Z', .55, .12)
@desenho('prec_ferrolho')
def _():
    pc('aco', b(0, 19.6, 70, 21.1, .1)); pc('aco2', b(0, 19, 6.4, 21.7, .3)); [furo(b(1.2+i*1.7, 19.5, 2+i*1.7, 21.3, .15)) for i in range(3)]
    pc('verde', 'M34 19.2Q34.4 17.4 37 17L62 15.6L72 15.4H82Q86 15 87.4 12.4Q88.4 9.6 91 7Q93.6 6 95.4 7.6Q95.6 10.6 97.4 11.4Q106 10 116 7.4Q117.2 7.2 117.4 8.4L117.8 21.2H98Q95.6 21 94 19Q92 17.6 90 19.4H34ZM91.6 11.4Q90.6 13.6 92 15.4Q95 17 97.4 15.6Q97.8 13.8 95.4 12.8Q94 11.6 91.6 11.4Z', .22)
    pc('borracha', 'M117.4 8H119.2V21H117.8Z', .1); pc('aco', b(64, 19, 88, 22, .4)); furo(b(69.6, 20.2, 77, 21.7, .3)); pc('inox', b(70, 20.4, 90, 21.5, .4), .1); pc('inox', curva(.8, 'M85 20.8Q87.6 18.6 88 16.4')); pc('aco', C(88.2, 15.6, 1.15)); pc('aco2', b(69, 12, 76.6, 15.6, .3)); aro('aco', 76, 10.8, 84.6, 15.4, .5, 1.5); gat('inox', 80.6, 15.2, 2.8); luneta(62, 26, 30, 1.6)
    paraf(68, 17.4, .4); pc('aco', curva(.9, 'M41 17L36.4 2')); pc('aco2', curva(.9, 'M41.6 17L45.6 2')); pc('borracha', b(34.8, 1, 38, 2.4, .4)); pc('borracha', b(44, 1, 47.2, 2.4, .4)); pc('aco2', b(39.4, 15.8, 43, 17.4, .2)); pc('verde', b(99, 21, 111, 22.8, .7))
@desenho('prec_auto')
def _():
    pc('aco', b(0, 19.5, 50, 20.9, .1)); pc('aco2', b(0, 19, 9, 21.4, .3)); [furo(b(1.6+i*1.4, 19.6, 2.3+i*1.4, 21, .15)) for i in range(4)]; pc('aco2', 'M24 19V21.4L25 25.2H26.6L27.4 21.4V19Z'); pc('aco', b(33, 22, 48, 23.4, .3)); pc('aco2', 'M31.4 19V22L34 23.8H35.4V19Z')
    pc('mel', 'M36.4 17.8Q37 16.9 39 16.8L58 16.2V23.2Q48 24.6 38 23.6Q36.4 23 36.4 21Z'); [furo(E(41+i*4.4, 21.8, 1.5, .5)) for i in range(4)]; veio('38 18.6Q48 18.4 57.6 17.8', '38 19.8Q48 20 57.6 19.4'); pc('aco2', b(64.4, 7.6, 74.4, 16.6, .4)); ln(.3, (65.4, 13.6), (73.6, 13.2)); ln(.3, (65.2, 10.8), (73.6, 10.4))
    pc('aco', 'M57.4 16.2H84L85.4 18V22H57.4Z'); pc('aco', 'M60 21.8V23.8Q61 24.6 63 24.6H80Q84 24.2 85 21.8Z'); rans(70, 5, 2.4, 23, 24.4, w=.22); furo(b(64.4, 20.2, 73.4, 22.6, .3)); pc('inox', b(65, 20.6, 73, 22.2, .2), .1); aro('aco', 76, 12, 84, 16.4, .45, 1.4); gat('inox', 80, 16.3, 2.8); luneta(58, 29, 31, 1.5); pc('aco2', 'M70 23.6V26.6H79V23.6Z')
    pc('mel', 'M84.6 21.4Q92 20.6 100 20.4L118 18.6L118.6 5.4Q117.4 4.8 116 5.2Q106 9.4 97 11.8Q96 8 93.4 4.4Q90.4 4 88.6 5.6Q89.4 11 84.8 16.4ZM94.6 17.8Q104 17.4 113.6 15.8L114 9.4Q105 13 95.2 14.8Z', .2); pc('mel', 'M99 20.4Q100 23 102 23.2H110Q112 23 112 19.4Z'); pc('borracha', 'M118 18.6H119.6L120.2 5.4H118.6Z', .1); veio('87 19.4Q100 18.9 117.4 17.2', '100 21.6Q106 21.9 111 21.2'); paraf(60, 18); paraf(82, 18.6)
@desenho('carabina_alavanca')
def _():
    coronha_tradicional(66, 18.8, 'nogueira', 33, 1); pc('aco', b(0, 17.2, 56, 18.7, .1)); pc('aco', b(1.2, 15.2, 54, 16.7, .2)); pc('aco2', b(8, 14.9, 9.8, 19, .2)); pc('nogueira', 'M27 15Q27.6 14.4 29 14.4L52 13.8V18.2H27.4Z'); pc('aco2', b(26, 14.4, 27.6, 18.6, .2)); veio('29 15.6Q40 15.4 51.6 15', '29 17Q40 17.2 51.6 16.8')
    pc('latao', 'M51.4 13.4H64Q66.6 13.6 67.6 14.8L67 18.6Q64 19.2 61 19.2H51.4Z', .2); furo(b(54, 17.4, 60.4, 19, .2)); pc('aco2', b(54.4, 17.6, 60, 18.7, .1), .06); pc('aco2', E(58.4, 15.4, 1.8, .85), .1)
    pc('aco', curva(.72, 'M57 13.6L58.2 10Q59 8.8 60.6 8.8H63Q64.6 9 65.4 10.8L66 12.4L67 9.6Q67.8 7.2 70 6.6L77 5.2Q79.6 5 79.2 7.2Q78.6 9 75.6 10L70 11.6L66.4 13.4')); gat('inox', 61.6, 13.4, 2.9); pc('inox', 'M65.4 18.6L67 21L68.6 21.4L68.8 20.6L67.8 19.8L68 18Z', .08)
    pc('aco2', 'M2 18.7L2.4 20.2H3.2L4.4 18.7Z', .06); pc('latao', C(2.6, 20, .3), .05); pc('aco2', 'M46 18.7L50 20H51V18.7Z', .06); paraf(53, 14.6); paraf(64.6, 15.6); pc('aco2', C(66.2, 13.6, .4))
@desenho('carabina_curta')
def _():
    pc('aco', b(0, 17.4, 26, 18.8, .1)); pc('aco2', b(0, 17, 3, 19.2, .3)); pc('pol', 'M13 16Q13.4 15 15 14.9L37 14.4V20.8H15Q13.2 20.6 13 19Z'); [furo(redondo(b(16+i*4, 18.4, 18.8+i*4, 19.6), .3)) for i in range(5)]; rans(15, 13, 1.6, 15.4, 17.2, w=.22); pc('aco2', b(13.6, 20.6, 52, 21.4)); [furo(b(14.4+i*1.5, 21, 15.1+i*1.5, 21.6)) for i in range(25)]
    pc('pol2', 'M46.8 1.6H53L52.8 -2.8H46.6Z'); pc('aco', 'M36.4 14.4H57.4L58.6 15.8V20.8H36.4Z'); furo(b(41, 17.6, 47.6, 19.6, .3)); pc('inox', b(41.4, 17.9, 47.2, 19.2, .2), .08); aro('pol', 38.6, 9.8, 46.6, 14.6, .55, 1.4); gat('inox', 42.8, 14.4, 2.8); pc('pol', 'M45.6 14.6H53Q53.4 8 54.4 1.8H46.8Q46.6 8 45.6 14.6Z'); grade_pontos(46, 2, 54, 14, 'M47.2 12.8H51.8L52.8 3H48Z', .55, .12)
    pc('aco', b(58, 17, 70, 19.4, .3)); pc('pol', 'M64 20.8Q64.4 21.4 65.4 21.4H78Q79.4 21.2 79.6 20L80 8.4Q79.6 7.6 78.2 7.8Q77 8.4 76.4 9.8L73.6 15.4Q73 16.2 71 16.2H64ZM73 18.6H76.6L77 12.4L74.4 17.4Z'); pc('borracha', 'M79.5 20.8H80.8L81.2 8.2L80 8Z', .08); pc('aco2', 'M15 21.4L15.4 24H16.8L17.2 21.4Z', .07); pc('aco2', 'M48.6 21.4V24.2H50.6V21.4Z', .07); paraf(38.4, 16); paraf(55.4, 16.4)
@desenho('velha_colecao')
def _():
    pc('nogueira', 'M12 17Q12.6 15.8 15 15.8L56 14.8Q62 14.4 66 13.2Q72 11.4 75 12.2Q92 11 108 7.6L108.8 -5.4L106.4 -5.8Q92 1.4 80 5.4Q76.4 6.6 73.4 6.8Q71.6 9.4 66 10.4Q60 11.4 54 11.6L52 15L56 18.4H12Z', .24); pc('nogueira', 'M50 17.6Q62 18.6 68 16.4Q73.4 13.6 78 12.2L72 9.6L52 13Z', .2)
    pc('bronze', 'M0 14.4Q3 16 6 16.2L56 16V19.4L6 18.9Q3 19 0 20.6Z', .2); pc('bronze', b(5.4, 15.8, 6.6, 19.2, .2)); [pc('latao', b(x, 15.2, x+1.6, 19.6, .3)) for x in (18, 34)]; pc('inox', b(14, 14.2, 50, 14.7, .2), .05); pc('latao', 'M108 7.6L109.6 7.8L110.4 -5.6L108.7 -5.5Z', .1)
    pc('inox', 'M52 13.6Q56 12.8 66 13.4Q68.4 14 67.6 15.6Q64 17.4 54 16.6Q51.6 15.4 52 13.6Z'); veio('54 15.6Q58 14 62 15.4Q64 16 66 14.8'); pc('inox', 'M62 15.6Q63.6 18 62.4 19.6L60.6 20.6L60.8 21.8L63 21.6Q65.4 20 65.2 17.4L64.8 15Z', .12); pc('inox', 'M61.4 20.6L58.8 21.4L59 22.6L61.6 22.2Z', .08); pc('inox', 'M56.4 16.2L57 19.4L58.8 20.2L58.6 18.6L58.4 16.4Z', .1); paraf(63.6, 15, .4); paraf(55, 14.8)
    pc('latao', curva(.55, 'M54 11.6Q55 6.8 60 6.8Q64.4 7 65.4 10.2Q68 7.4 71 7.2')); gat('inox', 60, 10.8, 2.8); veio('16 16.8Q34 17 50 16.4', '78 10.6Q92 9.4 107 5.6', '78 8.4Q92 6 107.4 1', '84 5.4Q96 2 107.6 -2.6')
@desenho('curiosa')
def _():
    pc('inox', b(0, 8.6, 15.4, 9.9, .06)); pc('aco2', b(0, 8.4, .8, 10.1, .1)); pc('nogueira', 'M5 6.8Q5.4 6 7 6L16 5.8Q18.4 5.6 19.4 3.8Q20.4 1.4 22.6 -1.6Q24.6 -1.8 26 -.4Q24.4 3 24.2 5.4Q24 8.4 21.4 9.4H5Z', .18); veio('7 7Q14 7.2 18 6.6Q21 5.4 23.6 -.6', '8 8.2Q16 8.6 20.4 7.8'); [pc('borracha', G(f'M{x} 5.6H{x+2.6}L{x+2.4} 10.2H{x+.2}Z'), .1) for x in (6.4, 12.2)]; [ln(.08, (x, 5.8), (x+.1, 10)) for x in (7.2, 8.1, 13, 13.9)]
    pc('aco', b(14.6, 7.8, 20.4, 10.4, .2)); paraf(15.8, 9.1, .3); paraf(18.8, 8.6, .36, 1.4); pc('inox', curva(.5, 'M19.4 9.8L21 11.6L22.6 11.8', False)); pc('inox', curva(.34, 'M14.6 6Q14.4 3 16.6 2.8Q18.6 2.8 19 4.4')); pc('inox', curva(.42, 'M17 6Q17.4 4.8 16.6 3.9', False)); [ln(.12, (19.6+i*.55, 3.4-i*.95), (23.8+i*.2, 4.2-i*1.05)) for i in range(5)]
# ---------- corpo a corpo
@desenho('martelo')
def _():
    pc('nogueira', 'M8.6 5Q16 5 22 4.6Q30 4 33.4 4.6Q34.4 5.8 33.4 7.2Q30 7.8 22 7.2Q16 6.8 8.6 6.8Z'); veio('10 5.6Q22 5.8 33 5.4', '10 6.3Q22 6.6 33 6.4'); pc('aco', 'M5.2 3.6L5.4 7Q5 10.6 8.4 13.2Q10.4 14.6 12.6 14.6Q12.8 14 12 13.6Q9.2 12.2 9.2 8.4L9.4 3.6Z'); pc('aco', 'M5.8 3.8V1.2H4.8V-1Q7.4 -1.6 9.8 -1V1.2H8.8V3.8Z'); ln(.14, (4.9, .9), (9.7, .9)); pc('inox', b(4.7, -1.3, 9.9, -.8, .2), .06)
@desenho('alavanca')
def _():
    pc('vermelho', curva(2.1, 'M58 5.4L12 6Q5 6.2 4 10Q3.4 14 7.4 15.4')); pc('inox', 'M6.6 16.6Q10 17 11.6 15.4L11 15L8 14.4Z', .1); pc('inox', 'M56 4.3L63.6 5.8V6.3L56 6.5Z', .1); ln(.12, (14, 6.3), (54, 5.8))
@desenho('faca_cozinha')
def _():
    pc('inox', 'M0 4.2Q6 7.6 14 8.2H20.6V3.4Q8 3.4 0 4.2Z', .1); ln(.07, (1, 4.1), (20.4, 4.1)); pc('escura', 'M20.4 8.2H31Q33.4 8.2 33.4 6.4Q33.2 4.2 31.2 4Q28.6 4.4 26.4 5.2Q23.4 5.8 20.4 5.2Z'); pc('inox', b(20.1, 4.9, 21, 8.3, .1), .05); [pc('latao', C(x, 6.8, .3), .05) for x in (23, 26.6, 30.2)]
@desenho('cozinha_pesada')
def _():
    pc('aco', 'M20 12.8Q26 12 30 12.4L42 12.8Q44.6 13 44.6 11Q44.6 9.2 42 9.2L30 9.6Q26 10 20 9.2Z'); furo(E(42.4, 11, 1, .6)); pc('aco', C(12, 11, 11.6), .3); pc('aco', 'M.6 14.6L-1 13.4Q-1.4 11 -1 8.6L.6 7.4Z'); pc('aco2', C(12, 11, 10.3), .01); pc('aco', C(12, 11, 9.7), .01); veio('5 15Q9 19 15 18', '17 5Q20 8 20 12')
@desenho('taco')
def _():
    pc('mel', 'M0 5.4Q.2 2.2 4 2Q26 2 46 3.8Q62 5 82 5V6.8Q62 6.8 46 7.6Q26 9.4 4 9.2Q.2 8.8 0 5.4Z', .22); veio('3 4.2Q30 4 60 5.4', '3 6.6Q30 6.8 62 6.2', '6 7.8Q28 8.2 48 6.8'); pc('borracha', b(62, 4.7, 82, 7.1, .5)); [ln(.16, (63+i*1.7, 4.8), (64+i*1.7, 7)) for i in range(11)]; pc('mel', b(81.6, 3.9, 84, 7.9, .9))
@desenho('esporte_solto')
def _():
    pc('vermelho', 'M0 13Q5 10.4 11 10.2H69Q75 10.4 80 13L79.6 13.8Q74.6 11.6 69 11.4H11Q5.4 11.6 .4 13.8Z', .1); [ (pc('inox', f'M{x-4} 10.3H{x+4}L{x+1.6} 8.6L{x+.8} 6H{x-.8}L{x-1.6} 8.6Z'), pc('osso', C(x, 5.2, 2.9)), pc('inox', C(x, 5.2, 1)), pc('aco2', C(x, 5.2, .5), .05)) for x in (18, 62)]; [pc('inox', C(x, 11, .24), .04) for x in (16, 20, 60, 64)]
@desenho('rua')
def _():
    pc('vidro', 'M0 3.8H1.2Q6 3.9 8.6 3.5Q11 2.6 13 1.4Q14 1 15.4 1H28.6Q29.8 1 29.8 2.2V8.8Q29.8 10 28.6 10H15.4Q14 10 13 9.6Q11 8.4 8.6 7.5Q6 7.1 1.2 7.2H0Z', .22); pc('osso', b(15.4, 1.02, 25.4, 9.98)); pc('vermelho', b(16.2, 3.4, 24.6, 7.6, .4)); pc('latao', 'M-.4 3.5H1.6V7.5H-.4Z'); rans(-.1, 5, .35, 3.6, 7.4, w=.08); K.append(('h', .5, [(3, 6.5), (8.6, 6.8), (13.4, 8.8), (15.2, 9.1)], 0)); K.append(('h', .5, [(25.8, 9.1), (28.6, 9.1)], 0))
@desenho('construcao')
def _():
    pc('nogueira', 'M12 8Q40 8.2 70 7.6Q98 7 106 7.4Q108.4 9 106 10.8Q98 11 70 10.4Q40 10 12 10.2Z'); veio('18 8.8Q60 9 104 8.4', '18 9.6Q60 9.8 104 9.8'); pc('aco', 'M3 1.4Q8.6 .8 14.2 1.4L15 4.4V13.8L14.2 16.8Q8.6 17.4 3 16.8L2.2 13.8V4.4Z', .26); [pc('inox', b(2.6, y, 14.6, y+1.2, .4)) for y in (.2, 16.8)]; pc('nogueira', b(14.6, 7.9, 16, 10.3, .2)); [ln(.2, (88+i*2, 7.4), (88.8+i*2, 10.8)) for i in range(8)]
@desenho('lamina_longa')
def _():
    pc('aco', 'M0 9.6Q3 5.4 9 4.2Q26 2.8 45 4.4V8.8Q20 8.6 10 9.8Q4 10.4 0 9.6Z', .12); pc('inox', 'M.6 9.2Q3.4 5.4 9 4.2Q26 2.8 45 4.4V5.1Q26 3.8 9.6 5.2Q4 6.4 .6 9.2Z', .05); pc('nogueira', 'M44.4 9H52Q56 9 58 10Q60.4 10 60.4 7.6Q60.4 4.4 58.4 3.4Q56.6 3.4 56 4.8Q53 5.4 51 4.6L48 4.2H44.4Z'); [pc('latao', C(x, 7, .4), .06) for x in (47.4, 52, 56.8)]; veio('45 8Q52 8.2 59 8.8')
@desenho('lamina_curta')
def _():
    pc('inox', 'M0 3.6Q3.4 5.8 9.4 5.8V3Q4 2.8 0 3.6Z', .08); ln(.1, (6, 5.2), (8.4, 5.2)); pc('aco2', 'M9 6H18.6Q20.8 5.8 20.8 4Q20.8 2.4 18.8 2.2Q14 2.6 9 2.4Q8.6 4 9 6Z', .1); pc('vermelho', 'M9.8 5.8H18.4Q20.2 5.5 20.2 4Q20.2 2.8 18.6 2.6Q14 3 9.8 2.8Z', .12); [pc('latao', C(x, 4.2, .2), .03) for x in (10.6, 15, 19.2)]
@desenho('haste')
def _():
    pc('inox', 'M0 5Q3 5.6 6 5.7H76V4.3H6Q3 4.4 0 5Z', .1); pc('latao', b(75.4, 3.6, 77.4, 6.4, .3)); pc('nogueira', 'M77 3.7Q82 2.8 87 3.2Q94 3.4 97.6 3Q99.6 5 97.6 7Q94 6.6 87 6.8Q82 7.2 77 6.3Z'); veio('78 4.6Q88 4.4 98 4.4', '78 5.6Q88 5.8 98 5.8'); pc('inox', menos(C(100, 5, 1.7), C(100, 5, 1.1)), .06)
@desenho('absurda')
def _():
    c = [(86-86*math.cos(t), 15+13*math.sin(t)**.8*(1-.18*math.cos(t))) for t in [math.pi*i/90 for i in range(91)]]; g = Polygon(c+[(x, 30-y) for x, y in c[::-1]]).buffer(0)
    pc('branco', g, .5); pc('vermelho', g.intersection(b(30, 0, 44, 30)), .4); pc('amarelo', g.intersection(b(45.6, 0, 50, 30)), .3); pc('azul', g.intersection(b(51.6, 0, 53.4, 30)), .2); ln(.35, (1, 15), (171, 15)); [pc('aco2', G(f'M{x} {15+d}Q{x+5} {15.8+d} {x+10} {15.6+d}Q{x+10.6} {15+d} {x+10} {14.4+d}Q{x+5} {14.2+d} {x} {15+d}Z'), .1) for x, d in ((152, 0), (144, 6), (144, -6))]; veio('62 20Q90 24 130 21', '70 8Q100 5 134 9')
# ---------- página
fam = json.load(open(D/'familias.json')); fogo = json.load(open(D/'fogo.json'))['armas']; corpo = json.load(open(D/'corpo.json'))['armas']
W = 3600; o = []; INK, PAP, CIN, VER = '#1b1c1d', '#efece5', '#7b766c', '#a8261d'
def T(x, y, s, t, f='Barlow Condensed', p=700, c=INK, a='start'): o.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{f}" font-weight="{p}" font-size="{s}" fill="{c}" text-anchor="{a}">{t.replace("&","&amp;")}</text>')
def path(g): return ''.join('M' + 'L'.join(f'{x:.3f} {-y:.3f}' for x, y in a.coords[:-1]) + 'Z' for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' for a in [p.exterior, *p.interiors])
def lim(l): b_ = [g.bounds for t, _, g, _ in l if t in 'pf']; return min(x[0] for x in b_), min(x[1] for x in b_), max(x[2] for x in b_), max(x[3] for x in b_)
def poe(l, x, y, w, k):
    x0, y0, x1, y1 = lim(l); tx, ty = x + (w - (x1-x0)*k)/2 - x0*k, y + y0*k; e1 = 1.6 / k # quina clara com espessura de página
    o.append(f'<ellipse cx="{x+w/2:.0f}" cy="{y+20:.0f}" rx="{(x1-x0)*k*.47:.0f}" ry="7" fill="#000" opacity=".13" filter="url(#s)"/><g transform="translate({tx:.1f} {ty:.1f}) scale({k})">')
    for t, m, g, e in l:
        if t == 'p':
            e = max(e, e1); c = MAT[m]; o.append(f'<path fill="url(#{m})" stroke="#0b0c0d" stroke-width="{1.1/k:.3f}" stroke-opacity=".75" stroke-linejoin="round" d="{path(g)}"/>')
            hi, sh = g.difference(affinity.translate(g, 0, -e)), g.difference(affinity.translate(g, 0, e)); o.append(f'<path fill="#fff" opacity="{c[3]*.62:.2f}" d="{path(hi)}"/><path fill="#000" opacity=".32" d="{path(sh)}"/>')
        elif t == 'f': o.append(f'<path fill="{"#0c0d0e" if m == "furo" else "#000"}" opacity="{1 if m == "furo" else .5}" d="{path(g)}"/>')
        else:
            d = 'M' + 'L'.join(f'{a:.3f} {-c:.3f}' for a, c in g); s = f'fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-width="{max(m, .9/k):.3f}"'
            if t == 'l': o.append(f'<path {s} stroke="#fff" opacity=".22" transform="translate({m*.6:.3f} {m*.3:.3f})" d="{d}"/><path {s} stroke="#050506" opacity=".8" d="{d}"/>')
            else: o.append(f'<path {s} stroke="{"#fff" if t == "h" else "#1d0d05"}" opacity="{.55 if t == "h" else .38}" d="{d}"/>')
    o.append('</g>')
def faixa(tab, ks, y, k):
    lista = fogo if tab == 'fogo' else corpo; B = {n: lim(F[n]) for n in ks}; larg = [(B[n][2]-B[n][0])*k for n in ks]; slot = [max(w, 360) for w in larg]; alt = max((B[n][3]-B[n][1])*k for n in ks); vao = (W-280-sum(slot))/max(1, len(ks)-1); x = 140
    assert vao > 15, (ks, round(vao))
    for n, w in zip(ks, slot):
        q = sum(a['familia'] == n for a in lista); poe(F[n], x, y+alt, w, k); T(x+w/2, y+alt+76, 42, fam[tab][n]['nome'], a='middle'); T(x+w/2, y+alt+114, 30, f'{q} armas', 'Barlow', 400, CIN, 'middle'); x += w+vao
    return y + alt + 180
def titulo(y, t, cm, k): o.append(f'<path stroke="{INK}" stroke-width="3" d="M140 {y}H{W-140}"/>'); T(140, y+58, 46, t, c=VER); x = W-140-cm*k-110; o.append(f'<path stroke="{CIN}" stroke-width="3" fill="none" d="M{x} {y+30}v20M{x} {y+40}h{cm*k}M{x+cm*k} {y+30}v20"/>'); T(x+cm*k+18, y+50, 30, f'{cm} cm', 'Barlow', 400, CIN); return y+100
T(140, 180, 120, 'Famílias de armas'); T(140, 236, 38, f'{len(fogo)} de fogo em {len(fam["fogo"])} famílias, {len(corpo)} de corpo a corpo em {len(fam["corpo"])}. Cada família tem corpo, encaixes e peças próprios.', 'Barlow', 400, CIN)
y = titulo(300, 'Curtas', 10, 27); y = faixa('fogo', ['pistola_polimero','pistola_aco','pistola_bolso','revolver_curto'], y, 27); y = faixa('fogo', ['pistola_grande','curiosa','revolver_medio','revolver_grande'], y, 27)
y = titulo(y+10, 'Longas', 50, 8.8)
for l in (['sub_caixa','sub_tubo','sub_moderna','carabina_curta'], ['fuzil_curto','fuzil_polimero','fuzil_madeira','carabina_alavanca'], ['esp_bombeio','esp_dupla','esp_auto'], ['prec_ferrolho','prec_auto','velha_colecao']): y = faixa('fogo', l, y, 8.8)
y = titulo(y+10, 'Corpo a corpo, uma mão', 20, 14); y = faixa('corpo', ['lamina_curta','faca_cozinha','rua','martelo','cozinha_pesada','lamina_longa'], y, 14)
y = titulo(y+10, 'Corpo a corpo, duas mãos', 50, 4.9); y = faixa('corpo', ['alavanca','taco','esporte_solto','haste','construcao','absurda'], y, 4.9)
H = int(y + 20)
grad = ''.join(f'<linearGradient id="{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".42" stop-color="{b_}"/><stop offset="1" stop-color="{c}"/></linearGradient>' for k, (a, b_, c, _) in MAT.items())
(A/'familias.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>{grad}<filter id="s" x="-20%" y="-300%" width="140%" height="700%"><feGaussianBlur stdDeviation="9"/></filter></defs><rect width="{W}" height="{H}" fill="{PAP}"/>' + ''.join(o) + '</svg>')
