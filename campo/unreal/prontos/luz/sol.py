# posicao do sol em Sao Paulo (-23.557, -46.660), hora de Brasilia. NOAA simplificado
import math, datetime as D
def sol(mes,dia,h,lat=-23.557,lon=-46.660,fuso=-3):
    n=D.date(2026,mes,dia).timetuple().tm_yday; g=2*math.pi/365*(n-1+(h-12)/24)
    eq=229.18*(.000075+.001868*math.cos(g)-.032077*math.sin(g)-.014615*math.cos(2*g)-.040849*math.sin(2*g))
    d=.006918-.399912*math.cos(g)+.070257*math.sin(g)-.006758*math.cos(2*g)+.000907*math.sin(2*g)-.002697*math.cos(3*g)+.00148*math.sin(3*g)
    t=h*60+eq+4*lon-60*fuso; ha=math.radians(t/4-180); la=math.radians(lat)
    al=math.asin(math.sin(la)*math.sin(d)+math.cos(la)*math.cos(d)*math.cos(ha))
    az=math.atan2(-math.sin(ha),math.tan(d)*math.cos(la)-math.sin(la)*math.cos(ha))
    return math.degrees(az)%360, math.degrees(al)
if __name__=='__main__':
    for nome,m,d in(('dezembro',12,29),('marco',3,20),('junho',6,21)):
        print(nome,[(h,)+tuple(round(v) for v in sol(m,d,h)) for h in (5.5,6,7,8,9,10,11,12,13,14,15,16,17,17.5,18,18.5,19,19.5)])
