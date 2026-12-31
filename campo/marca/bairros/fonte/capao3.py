# Capão, 31/12: o bomb sendo feito. 1 risco fino, 2 spray gordo em vai e volta enchendo letra por letra, 3 degradê laranja embaixo, 4 traço grosso por cima, 5 filete branco, brilho, X e escorrido
import math,random,bomb
from shapely.ops import unary_union
from shapely.geometry import LineString,box
from shapely import affinity
ESP=36
def zig(reg,ang,passo,r):
    q=affinity.rotate(reg,-ang,origin=(0,0)); x0,y0,x1,y1=q.bounds; P=[]; y=y0+passo*.3; k=0
    while y<y1+passo*.2:
        c=q.intersection(box(x0-9,min(y,y1-4)-14,x1+9,min(y,y1-4)+14))
        if not c.is_empty: a,_,b,_=c.bounds; a-=r.uniform(-6,26); b+=r.uniform(-6,26); P+= [(a,y+r.uniform(-9,9)),(b,y+passo*.5+r.uniform(-9,9))] if k%2==0 else [(b,y+r.uniform(-9,9)),(a,y+passo*.5+r.uniform(-9,9))]; k+=1
        y+=passo
    return [affinity.rotate(LineString([p,p2]),ang,origin=(0,0)).coords[0] for p,p2 in zip(P,P[1:]+[P[0]])]
def liso(P):   # vai e volta com canto arredondado, como a mao faz
    d=f'M{P[0][0]:.0f} {-P[0][1]:.0f}'
    for i in range(1,len(P)-1): m=((P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2); e=.86; a=(P[i-1][0]+(P[i][0]-P[i-1][0])*e,P[i-1][1]+(P[i][1]-P[i-1][1])*e); b=(P[i][0]+(P[i+1][0]-P[i][0])*(1-e),P[i][1]+(P[i+1][1]-P[i][1])*(1-e)); d+=f'L{a[0]:.0f} {-a[1]:.0f}Q{P[i][0]:.0f} {-P[i][1]:.0f} {b[0]:.0f} {-b[1]:.0f}'
    return d+f'L{P[-1][0]:.0f} {-P[-1][1]:.0f}'
def capao():
    r=random.Random(5); S,L=bomb.palavra('CAPÃO',165,sem=2); C=bomb.caminho; tudo=unary_union([g for G,_,_ in S for g in G]); x0,y0,x1,y1=tudo.buffer(ESP+38).bounds; k=min(174/(y1-y0),470/(x1-x0)); T=f'translate({300-(x0+x1)/2*k:.1f} {208+y0*k:.1f}) scale({k:.4f})'
    vis=[]; cima=None
    for G,_,_ in S:
        g=unary_union(G); vis.append([q if cima is None else q.difference(cima) for q in G]); cima=g if cima is None else cima.union(g)
    pol=lambda q:[p for p in getattr(q,'geoms',[q]) if p.geom_type=='Polygon' and p.area>900]
    aneis=[[p for q in v for p in pol(q)] for v in vis]
    fio=lambda cls,w,cor='#15161a':''.join(f'<path class="{cls}" pathLength="1" data-l="{i}" d="{C(p)}" fill="none" stroke="{cor}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>' for i,a in enumerate(aneis) for p in a)
    ench=''.join(f'<path class="z1" pathLength="1" data-l="{i}" d="{liso(zig(p,64+r.uniform(-7,7),124,r))}" fill="none" stroke="#ffc914" stroke-width="{104 if p.area>30000 else 70}" stroke-linecap="round" stroke-linejoin="round"/>' for i,a in enumerate(aneis) for p in a)
    faixa=tudo.intersection(box(x0,y0,x1,y0+(y1-y0)*.36)); lar=f'<path class="z2" pathLength="1" d="{liso(zig(faixa,88,150,r))}" fill="none" stroke="#ff7a1a" stroke-width="112" stroke-linecap="round" stroke-linejoin="round"/>'
    ext=unary_union([tudo.buffer(ESP*.75+19,quad_segs=16)]); fora=''.join(f'<path class="fw" pathLength="1" d="{C(LineString(p.exterior.coords))}" fill="none" stroke="#f7f4ea" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/>' for p in getattr(ext,'geoms',[ext]))
    det=''; xs=''; br=''
    for i,(G,c,X) in enumerate(S):
        so=unary_union([g for H,_,_ in S[:i] for g in H]) if i else None
        for q in c:
            q=q.intersection(G[0]); q=q if so is None else q.difference(so)
            for l in getattr(q,'geoms',[q]):
                if l.geom_type=='LineString' and l.length>20: det+=f'<path class="dt" pathLength="1" d="{C(l)}" fill="none" stroke="#15161a" stroke-width="31" stroke-linecap="round"/>'
        xs+=''.join(f'<path class="x" pathLength="1" d="{C(q)}" fill="none" stroke="#15161a" stroke-width="33" stroke-linecap="round"/>' for q in X)
        b=G[0].buffer(-48); a0,b0,a1,b1=b.bounds; cs=[p for p in b.exterior.coords if p[0]<a0+(a1-a0)*.34 and p[1]>b0+(b1-b0)*.70]
        if len(cs)>3: cs=sorted(cs,key=lambda p:p[0]+p[1]*.6); br+=f'<path class="bh" pathLength="1" d="{C(LineString(cs[len(cs)//5:]).simplify(3))}" fill="none" stroke="#fffbe6" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>'
    base=tudo.buffer(ESP*.4); esc=''
    for fx,h,w,cor in((.13,150,13,'#15161a'),(.37,96,11,'#ff7a1a'),(.52,190,13,'#15161a'),(.71,120,11,'#15161a'),(.90,84,12,'#ff7a1a')):
        X=x0+(x1-x0)*fx; c=base.intersection(LineString([(X,y0-99),(X,y1)])); yb=c.bounds[1] if not c.is_empty else y0; esc+=f'<path class="ec" style="transform-origin:{X:.0f}px {-yb-14:.0f}px" d="M{X-w} {-yb-14:.0f}h{2*w}v{h}a{w} {w*1.35:.0f} 0 0 1 {-2*w} 0z" fill="{cor}"/>'
    g=lambda c,ex='':f'<g transform="{T}" {ex}>{c}</g>'
    vz='<path d="M41 1h1v1h-1z" fill="#000" fill-opacity=".02"/>'   # filtro sem nada dentro pinta a caixa toda no Chrome
    s=f'<clipPath id="cpf"><path transform="{T}" d="{C(tudo.buffer(30,quad_segs=12))}"/></clipPath>'
    s+=f'<g class="fwg">{g(fora)}</g><g filter="url(#sprl)" class="rs">{vz}{g(fio("r1",27))}</g>'
    s+=f'<g class="ench"><g filter="url(#sprA)" clip-path="url(#cpf)">{vz}{g(ench)}</g><g class="cheio">{g(f"<path d={chr(34)}{C(tudo)}{chr(34)} fill={chr(34)}#ffc914{chr(34)}/>")}</g><g filter="url(#sprL)" clip-path="url(#cpf)">{vz}{g(lar)}</g></g>'
    s+=f'<g>{g(esc)}</g><g filter="url(#sprt)">{vz}{g(fio("r3",ESP+4)+det+xs)}</g>{g(br)}<circle class="nv" r="26" fill="url(#nevoab)"/>'
    return s
def sp(i,cor,b,a,n,c,f): return f'<filter id="{i}" filterUnits="userSpaceOnUse" x="40" y="0" width="520" height="250" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="2" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0" result="na"/><feGaussianBlur in="SourceAlpha" stdDeviation="{b}" result="b"/><feComposite in="b" in2="na" operator="arithmetic" k1="{n}" k2="{a}" k3="0" k4="{c}" result="m"/><feFlood flood-color="{cor}"/><feComposite in2="m" operator="in"/></filter>'
DEF=sp('sprA','#ffc914',2.6,1.5,1.9,-.62,.85)+sp('sprL','#ff7a1a',4.6,.7,2.1,-.55,.85)+sp('sprl','#f2eee2',1.1,1.3,1.7,-.42,.9)+sp('sprt','#15161a',.55,2.2,1.4,-.75,.9)+'<radialGradient id="nevoab"><stop offset="0" stop-color="#ffd84a" stop-opacity=".75"/><stop offset=".35" stop-color="#ffd84a" stop-opacity=".32"/><stop offset="1" stop-color="#ffd84a" stop-opacity="0"/></radialGradient>'
