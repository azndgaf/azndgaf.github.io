"""Em que bloco cai cada pedaço do conjunto. Bloco = pasta em unreal/prontos/base."""
import math, numpy as np
from shapely.geometry import LineString
A = math.radians(14); C, S = math.cos(A), math.sin(A); W = lambda u, v: (C*u-S*v, S*u+C*v); Q0, PER = 47.75, 36.2
FUNDOS = [Q0+PER*(k+.5) for k in range(6)]          # linha dos quintais: divide uma rua de dentro da outra
LIMITES = [LineString([W(20, v), W(330, v)]) for v in FUNDOS]+[LineString([(-214, -90), (-214, 360)]), LineString([(-125, -90), (-125, 360)]), LineString([(68, -90), (68, 360)]), LineString([(-214, 71), (68, 71)]), LineString([(-214, 124), (-28, 124)]), LineString([(-28, 71), (-28, 175)]), LineString([(212.5, -90), (212.5, 360)]), LineString([(68, 78.5), (212.5, 78.5)]), LineString([(212.5, 143), (345, 143)])]
def bloco(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); u = x*C+y*S; v = -x*S+y*C; k = np.clip(np.floor((v-Q0)/PER+.5), 0, 6).astype(int); r = np.array([f'conjunto-rua-{i+1}' for i in range(7)], object)[k]
    e = anel_(x, y); r = np.where(e, r, np.where(x < -214, 'avenida-1', np.where(x < -125, np.where((y > 71) & (y < 124), 'conjunto-entrada', np.where(y <= 71, 'estacao', 'mata-1')), np.where((x < 68) & (y > 71) & (y < np.where(x < -28, 124, 100.5)), 'conjunto-entrada', np.where(y < 78.5, np.where(x < 160, 'conjunto-blocos-a', 'mata-2'), np.where((u > 150), 'mata-2', np.where(x < -28, 'mata-1', 'conjunto-blocos-b')))))))
    r = np.where(~e & (x > 160) & (x <= 212.5) & (y > 78) & (y < 143) & (u > 200), 'campo', r)
    return np.where(x > 212.5, np.where(y > 143, 'favelinha', np.where(y > 78, 'campo', 'mata-2')), r)
def anel_(x, y):
    import shapely; from shapely.geometry import Polygon
    global _an
    if '_an' not in globals():
        import conjunto_chao as c; from shapely.ops import unary_union; _an = unary_union([c.anel]+[c.flat(c.RUAS[n][0], 4.7) for n in ('Rua do Meio', 'Volta de Cima', 'Rua da Escola')]).buffer(1).buffer(-1).difference(shapely.box(-400, -100, 68, 124))
    return shapely.contains_xy(_an, x, y)
