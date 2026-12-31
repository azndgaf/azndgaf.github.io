# Brás, 31/12: cartaz de oferta no canetão. Ponta chanfrada de verdade: o traço engrossa e afina conforme o lado para onde a mão vai
import math,random,re
import numpy as np
from shapely.geometry import MultiPoint,LineString
from shapely.ops import unary_union
NIB=math.radians(38)
# letra de cartazista: corpo pesado, perna que sai, um traço por vez. (curva, largura da ponta)
TR=[('M196 82C195 112 193 146 189 182',25),('M176 88C222 62 266 74 256 104C250 122 226 127 204 129',25),('M204 129C262 122 278 152 258 172C240 188 204 186 180 181',25),
 ('M296 80C295 112 293 146 289 182',25),('M276 88C320 62 362 74 354 106C349 126 322 134 302 136',25),('M308 134C324 148 342 166 364 186',25),
 ('M378 186C388 150 402 112 418 76',25),('M416 78C424 112 434 150 444 186',25),('M386 150C402 145 420 144 438 145',20),
 ('M530 92C512 68 468 74 474 104C480 132 534 122 532 152C529 188 482 190 458 168',25),('M440 42C434 49 427 56 420 63',19)]
def amostra(d,n=46):
    v=[float(q) for q in re.findall(r'-?\d+\.?\d*',d)]; P=[np.array(v[i:i+2]) for i in range(0,len(v),2)]; o=[]
    for s in range(0,len(P)-1,3):
        a,b,c,e=P[s:s+4]
        for t in np.linspace(0,1,n)[(1 if s else 0):]: o.append((1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*e)
    return np.array(o)
def ponta(d,w,mn=3.1):
    p=amostra(d); h=np.array([math.cos(NIB),-math.sin(NIB)])*w/2; g=unary_union([MultiPoint([a-h,a+h,b-h,b+h]).convex_hull for a,b in zip(p[:-1],p[1:])]).buffer(mn,join_style=1).simplify(.18); return p,h,g
def cam(g):
    gs=getattr(g,'geoms',[g]); return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords)+'Z' for q in gs for r in [q.exterior,*q.interiors])
def bras():
    r=random.Random(8); s=''; me=''; som=[]; ti=''
    for i,(d,w) in enumerate(TR):
        p,h,g=ponta(d,w); som.append(g); me+=f'<mask id="bk{i}" maskUnits="userSpaceOnUse" x="140" y="20" width="420" height="200"><path class="r" pathLength="1" d="{d}" fill="none" stroke="#fff" stroke-width="{w+16}"/></mask>'
        fi=''.join('<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in (p+h*q)[a:b])+f'" stroke="{c}" stroke-width="{e:.1f}" opacity="{o:.2f}"/>' for q in np.linspace(-.92,.92,9) for a,b,c,e,o in [(lambda a:(a,a+r.randint(14,len(p)),*( ('#ff6a5e',r.uniform(.5,1.2),r.uniform(.25,.6)) if r.random()<.5 else ('#8d0410',r.uniform(.6,1.6),r.uniform(.2,.42)) )))(r.randint(0,len(p)//2))])
        ti+=f'<g mask="url(#bk{i})"><g style="mix-blend-mode:multiply"><path d="{cam(g)}" fill="#e3121f" fill-opacity=".93" fill-rule="evenodd"/></g><g fill="none" stroke-linecap="round">{fi}</g></g>'
    S=unary_union(som); fora=S.buffer(10,join_style=1).buffer(-5.5,join_style=1)
    s+=f'<defs>{me}<clipPath id="bpap"><path d="M146 34L570 27L575 128L571 213L352 218L149 215L144 120Z"/></clipPath></defs>'
    s+='<g transform="translate(-60 0)"><g class="cz"><path d="M146 34L570 27L575 128L571 213L352 218L149 215L144 120Z" fill="#0008" transform="translate(4 7)" filter="url(#borra)"/><path d="M146 34L570 27L575 128L571 213L352 218L149 215L144 120Z" fill="#ffe01c"/><g clip-path="url(#bpap)"><path d="M349 20L352 220" stroke="#b98a00" stroke-width="1.200" opacity=".5"/><path d="M350.500 20L353.500 220" stroke="#fff7b0" stroke-width="1.600" opacity=".7"/><path d="M140 126L580 122" stroke="#c79a00" stroke-width="1" opacity=".4"/><path d="M524 222L580 172V222Z" fill="#fff4a0" opacity=".55"/><rect x="140" y="20" width="440" height="205" fill="url(#papel)"/></g>'
    from shapely.affinity import translate
    som2=translate(fora,5,5.5).difference(fora).buffer(-1.5).buffer(1.5); som2=unary_union([q for q in getattr(som2,'geoms',[som2]) if q.area>26])
    s+=f'<path class="sm" d="{cam(som2)}" fill="#17306f" fill-rule="evenodd"/>{ti}'
    for d,w,c in(('M190 201C290 196 400 193 514 197',9,'#17306f'),('M514 197C450 203 330 206 236 209',6,'#17306f')): p,h,g=ponta(d,w,1.6); i=len(TR)+(w==6); s+=f'<mask id="bk{i}" maskUnits="userSpaceOnUse" x="140" y="180" width="420" height="40"><path class="r" pathLength="1" d="{d}" fill="none" stroke="#fff" stroke-width="18"/></mask><g mask="url(#bk{i})"><path d="{cam(g)}" fill="{c}"/></g>'
    s+=''.join(f'<path class="rk" pathLength="1" d="{d}" stroke="#17306f" stroke-width="5" stroke-linecap="round" fill="none"/>' for d in('M168 66L178 78','M184 54L190 68','M160 84L172 90'))
    s+='<g fill="#efe3bd" opacity=".93"><path class="fc" d="M132 44L172 18L182 32L142 58Z"/><path class="fc" d="M544 14L586 36L579 51L537 29Z"/></g></g>'
    # o canetao: ponta no (0,0)
    s+='<g class="pn2"><g transform="rotate(38)"><g transform="translate(6 10)" opacity=".28" filter="url(#borra)"><rect x="-13" y="-132" width="26" height="120" rx="6"/></g><path d="M-6 -1L6 -9V-20H-6Z" fill="#a50d17"/><path d="M-8 -18H8L11 -32H-11Z" fill="#2b2b2e"/><rect x="-13.500" y="-128" width="27" height="98" rx="4" fill="#e3121f"/><rect x="-13.500" y="-128" width="8" height="98" rx="4" fill="#fff" opacity=".28"/><rect x="6" y="-128" width="7.500" height="98" rx="3" fill="#000" opacity=".2"/><rect x="-13.500" y="-104" width="27" height="46" fill="#f5f1e6"/><path d="M-8 -92H8M-8 -84H8M-8 -76H3" stroke="#e3121f" stroke-width="3"/><rect x="-11" y="-138" width="22" height="12" rx="3" fill="#2b2b2e"/></g></g>'
    return s+'</g>'
