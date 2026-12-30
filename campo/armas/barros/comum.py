"""Ferramentas de volume da G9 para as outras armas. Casca de fora, em milímetros de jogo; boca em +x."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'gecko-g9/fonte'))
import formas as F, numpy as np
from formas import curvo, smax, smin, suave, perfil, d2, caixa, cilx, corte
def oficina():
    S = {}
    def parte(nome, lim, h=.4):
        def g(fn): S[nome] = (lim, h, fn); return fn
        return g
    def malha(n, det=False, h=None): F.S = S; return F.malha(n, det, h)
    return S, parte, malha
def tubo(X, Y, Z, x0, x1, z, r, k=.4, y=0): return smax(cilx(Y, Z, y, z, r), smax(x0 - X, X - x1, .1), k)
def menos(a, b, k=.3): return smax(a, -b, k)
def furo_y(X, Z, x, z, r): return np.hypot(X - x, Z - z) - r
def paraf(X, Y, Z, x, z, r, y, an, lado=1): # cabeça com fenda, de um lado
    a = smax(furo_y(X, Z, x, z, r), smax(lado * Y - y, y - 3 - lado * Y, .1), .25); return smax(a, -smax(np.abs((X - x) * np.cos(an) + (Z - z) * np.sin(an)) - .35, y - .8 - lado * Y, .05), .08)
