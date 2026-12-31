# Tradução de primeira-pessoa/fonte/src/coice.js, da Direção (30/12, 21h52), sem mudar nenhum número. Metros, segundos e radianos.
import math
ARMAS = dict(
    v9=dict(J=3.5, m=.90, h=.093, I=.018, tempo=(.018, .062), partes=(.22, .96, -.18), ombro=0, macio=1.),
    revolver=dict(J=2.8, m=.95, h=.108, I=.017, tempo=(), partes=(1.,), ombro=0, macio=1.35),
    doze=dict(J=14.6, m=3.3, h=.085, I=.52, tempo=(), partes=(1.,), ombro=1, macio=.5),
    fuzil=dict(J=7.2, m=3.9, h=.050, I=.50, tempo=(.028, .070), partes=(.55, .60, -.15), ombro=1, macio=.4))
P2 = math.pi*2
def mola(x, v, f, z, dt): return v+(-((P2*f)**2)*x-2*z*P2*f*v)*dt
class Coice:
    def __init__(s, nome='v9'):
        s.a = ARMAS[nome]; s.th = s.om = s.el = s.elv = s.x = s.v = s.y = s.vy = s.fo = s.fov = s.fx = s.fxv = s.tr = s.trv = s.musc = s.ordem = s.t = s.estica = s.bate = 0.; s.fila = []; s.aperto = .35; s.maos = 2
    def tiro(s, maos=2):
        s.maos = maos; t = s.t
        for i, p in enumerate(s.a['partes']): s.fila.append((t+(s.a['tempo'][i-1] if i else 0.), 'J', p))
        s.fila += [(t+.032, 'M', .30), (t+.058, 'M', .75), (t+.110, 'M', .55), (t+.20, 'M', .12)]
    def soco(s, p):
        a = s.a; d = 2/s.maos; g = a['J']*p
        if a['ombro']: s.v += g/9; s.om += g*a['h']/a['I']; s.trv += g/15; s.elv += g*.011
        else: I = a['I']*(2.45 if s.maos == 1 else 4.); M = 2.5 if s.maos == 1 else 3.9; s.om += g*a['h']/I; s.v += g/M; s.vy += g*.036*d; s.elv += g*.16*d**.6; s.trv += g/34
        s.fov += g*a['macio']*.95; s.fxv += g*a['macio']*.072; s.bate = abs(p)
    def passo(s, dt, aperto, maos=2):
        s.maos = maos; s.aperto += (aperto-s.aperto)*(1-math.exp(-dt*16)); s.t += dt; s.bate = 0.; fica = []
        for z in s.fila:
            if z[0] > s.t: fica.append(z)
            elif z[1] == 'J': s.soco(z[2])
            else: s.ordem = max(s.ordem, z[2])
        s.fila = fica; s.ordem *= math.exp(-dt*14); s.musc += (s.ordem-s.musc)*(1-math.exp(-dt/(.014 if s.ordem > s.musc else .120)))
        g, m, o = s.aperto, s.musc, s.a['ombro']; k = .74 if maos == 1 else 1.
        s.om = mola(s.th, s.om, (1.7+1.1*g+.8*m if o else 2.9+2.7*g+1.*m)*k, .50+.16*g+.12*m, dt); s.th += s.om*dt
        s.elv = mola(s.el, s.elv, 1.9+.7*m, .74, dt); s.el += s.elv*dt
        s.v = mola(s.x, s.v, 3.4 if o else 2.6+.9*g+.6*m, .66, dt); s.x += s.v*dt; s.vy = mola(s.y, s.vy, 1.8, .70, dt); s.y += s.vy*dt
        s.fov = mola(s.fo, s.fov, 11+7*g, .42+.2*g, dt); s.fo += s.fov*dt; s.fxv = mola(s.fx, s.fxv, 12+6*g, .5, dt); s.fx += s.fxv*dt
        s.trv = mola(s.tr, s.trv, 1.5, .72, dt); s.tr += s.trv*dt; s.estica = max(0., min(1., abs(s.th)*6+abs(s.x)*9))
    @property
    def giro(s): return s.th+s.el*.14                    # quanto o cano subiu
if __name__ == '__main__':                               # confere com o que a Direção mediu: 4,9 firme; 6,6 mole; 10,7 com uma mão
    for n, ap, mm in (('duas firmes', .78, 2), ('duas moles', .15, 2), ('uma', .78, 1), ('uma mole', .30, 1)):
        c = Coice(); [c.passo(.002, ap, mm) for _ in range(500)]; c.tiro(mm); L = []
        for i in range(400): c.passo(.002, ap, mm); L.append((math.degrees(c.giro), i*2, c.x*1000))
        a = max(L); b = min(L); print(n, 'sobe %.1f graus aos %d ms, volta ate %.1f, recua %.0f mm, aos 400 ms %.1f' % (a[0], a[1], b[0], max(z[2] for z in L), L[200][0]))
