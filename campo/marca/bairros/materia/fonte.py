# Matéria dos letreiros (Interiores). python3 fonte.py [bairro...] -> <bairro>.svg: o miolo do <svg viewBox="0 0 600 230">, com os próprios defs e as MESMAS classes da animação.
# A letra sai do contorno da fonte do letreiro (../pagina/fontes.css): dá para pôr chanfro, tijolo e azulejo dentro dela.
import re,base64,io,math,random,sys,os; from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,box,LineString,Point,MultiPolygon; from shapely.ops import unary_union; from shapely import affinity as AF
A=os.path.dirname(os.path.abspath(__file__))+'/'; CSS=open(A+'../pagina/fontes.css').read(); _F={}
def fonte(n):
    if n not in _F: b=next(x for x in re.findall(r'@font-face\{(.*?)\}',CSS,re.S) if re.search(r'font-family:\s*["\']?'+n+r'\b',x)); _F[n]=TTFont(io.BytesIO(base64.b64decode(re.search(r'base64,([A-Za-z0-9+/=]+)',b).group(1))))
    return _F[n]
def glifo(n,c,s):   # contorno em polígono, origem na linha de base, y para baixo
    f=fonte(n); gs=f.getGlyphSet(); g=f.getBestCmap()[ord(c)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); k=s/f['head'].unitsPerEm; C=[]; at=None; N=5
    for op,a in p.value:
        if op=='moveTo': C.append([a[0]]); at=a[0]
        elif op=='lineTo': C[-1].append(a[0]); at=a[0]
        elif op=='curveTo': p0,(p1,p2,p3)=at,a; C[-1]+=[tuple((1-t)**3*p0[i]+3*(1-t)**2*t*p1[i]+3*(1-t)*t*t*p2[i]+t**3*p3[i] for i in(0,1)) for t in[j/N for j in range(1,N+1)]]; at=p3
        elif op=='qCurveTo':
            q=list(a); 
            for i in range(len(q)-1):
                c1=q[i]; e=q[i+1] if i==len(q)-2 else tuple((q[i][j]+q[i+1][j])/2 for j in(0,1)); C[-1]+=[tuple((1-t)**2*at[j]+2*(1-t)*t*c1[j]+t*t*e[j] for j in(0,1)) for t in[m/N for m in range(1,N+1)]]; at=e
    o=Polygon()
    for q in sorted((Polygon(x).buffer(0) for x in C if len(x)>2),key=lambda q:-q.area): o=o.difference(q) if o.contains(q.representative_point()) else o.union(q)
    return AF.scale(o,k,-k,origin=(0,0)),gs[g].width*k
def palavra(n,t,s,x,y,ls=0,larg=None):   # letras já no lugar, centradas em x
    L=[];a=0
    for c in t: g,w=glifo(n,c,s); L.append((g,a)); a+=w+ls
    a-=ls; k=1 if larg is None else larg/a; return [AF.translate(AF.scale(g,k,1,origin=(0,0)),x-a*k/2+q*k,y) for g,q in L]
gs_=lambda p:[g for g in getattr(p,'geoms',[p]) if g.geom_type=='Polygon' and not g.is_empty]
def d(p,c=1): return ''.join('M'+'L'.join(f'{x:.{c}f} {y:.{c}f}' for x,y in r.coords[:-1])+'Z' for g in gs_(p) for r in[g.exterior,*g.interiors])
P=lambda p,ex='',c=1:f'<path fill-rule="evenodd" d="{p if isinstance(p,str) else d(p,c)}" {ex}/>'
def mis(a,b,t): f=lambda h:[int(h[i:i+2],16) for i in(1,3,5)]; return '#'+''.join(f'{int(max(0,min(255,x+(y-x)*t))):02x}' for x,y in zip(f(a),f(b)))
def chanfro(p,e,claro,meio,escuro,luz=(-.45,-.9),n=9):   # borda facetada: cada aresta com o tom do lado para onde olha
    T={}; p=p.simplify(.12); l=math.hypot(*luz)
    for g in gs_(p):
        for r in[g.exterior,*g.interiors]:
            q=r.coords; s=1 if r.is_ccw else -1; s*=1 if r is g.exterior or True else 1
            for (x0,y0),(x1,y1) in zip(q,q[1:]):
                w=math.hypot(x1-x0,y1-y0)
                if w<.05: continue
                nx,ny=(y1-y0)/w,-(x1-x0)/w
                if p.contains(Point((x0+x1)/2+nx*.3,(y0+y1)/2+ny*.3)): nx,ny=-nx,-ny
                k=(nx*luz[0]+ny*luz[1])/l; T.setdefault(round((k+1)/2*(n-1)),[]).append(LineString([(x0,y0),(x1,y1)]).buffer(e,cap_style=2,join_style=2))
    o='';
    for k,v in sorted(T.items()): t=k/(n-1); o+=P(unary_union(v).intersection(p),f'fill="{mis(escuro,meio,t*2) if t<.5 else mis(meio,claro,t*2-1)}"')
    return o
lg=lambda i,*s,v=(0,0,0,1),ex='':f'<linearGradient id="{i}" x1="{v[0]}" y1="{v[1]}" x2="{v[2]}" y2="{v[3]}" {ex}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in s)+'</linearGradient>'
rg=lambda i,*s,ex='':f'<radialGradient id="{i}" {ex}>'+''.join(f'<stop offset="{o}" stop-color="{c}"'+(f' stop-opacity="{a[0]}"' if a else '')+'/>' for o,c,*a in s)+'</radialGradient>'
def grao(i,f='.55 .5',oc=3,s=3,forca=.5,cor=(0,0,0),corte=-.1): return f'<filter id="{i}" x="0" y="0" width="1" height="1" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="{f}" numOctaves="{oc}" seed="{s}"/><feColorMatrix values="0 0 0 0 {cor[0]} 0 0 0 0 {cor[1]} 0 0 0 0 {cor[2]} {forca} 0 0 0 {corte}"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
bl=lambda i,s:f'<filter id="{i}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{s}"/></filter>'
G=lambda n,c,ex='':f'<g data-nome="{n}" {ex}>{c}</g>'
def torto(x,y,w,h,r,e): return Polygon([(x+r.uniform(-e,e),y+r.uniform(-e,e)),(x+w*r.uniform(.3,.7),y+r.uniform(-e,e)*.7),(x+w+r.uniform(-e,e),y+r.uniform(-e,e)),(x+w+r.uniform(-e,e),y+h+r.uniform(-e,e)),(x+w*r.uniform(.3,.7),y+h+r.uniform(-e,e)*.7),(x+r.uniform(-e,e),y+h+r.uniform(-e,e))])
B={}
def b(f): B[f.__name__]=f; return f
@b
def mooca():   # nome pintado a pincel em cima do azulejo da cantina; o rabisco é a toalha xadrez
    r=random.Random(8); L=unary_union(palavra('Oleo','Mooca',112,300,139)); S=36; X0,Y0=300-5*S,37; az='';jt='';bri='';de='';falta={(0,0),(9,3),(9,2),(0,3),(1,3)}; pan=[]
    for i in range(10):
        for j in range(4):
            if (i,j) in falta: continue
            x,y=X0+i*S,Y0+j*S; q=box(x+.7,y+.7,x+S-.7,y+S-.7).buffer(-1.2).buffer(1.2); pan.append(box(x,y,x+S,y+S)); c=mis('#efe6cf','#d8caa8',r.random()**1.5); az+=P(q,f'fill="{c}"'); c_=x+S/2; e=y+S/2
            if (i+j)%2==0: de+=f'M{c_} {e-13}q5 6 0 12q-5 -6 0 -12zM{c_} {e+13}q5 -6 0 -12q-5 6 0 12zM{c_-13} {e}q6 5 12 0q-6 -5 -12 0zM{c_+13} {e}q-6 5 -12 0q6 -5 12 0z'
            else: de+=f'M{x+1} {y+1}h8a8 8 0 0 1 -8 8zM{x+S-1} {y+1}v8a8 8 0 0 1 -8 -8zM{x+S-1} {y+S-1}h-8a8 8 0 0 1 8 -8zM{x+1} {y+S-1}v-8a8 8 0 0 1 8 8z'
            k=r.uniform(-3,3); bri+=f'M{x+4} {y+5}h{S-14+k:.1f}q3 0 3 2.200h{-(S-15+k):.1f}q-3 0 -3.500 5h-1.600q-.900 -5 .100 -7.200z'
    pan=unary_union(pan); base=pan.buffer(3.2,join_style=2); lin=''.join(f'M{X0+i*S} {Y0-2}v{4*S+4}' for i in range(11))+''.join(f'M{X0-2} {Y0+j*S}h{10*S+4}' for j in range(5)); tri=''.join(f'M{x} {y}l{a} {c}l{e} {f}l{g} {h}' for x,y,a,c,e,f,g,h in((408,46,9,8,-3,9,6,8),(168,122,10,5,4,9,9,3),(470,96,-9,7,2,8,-7,9)))
    toa='M160 170C258 153 356 150 450 160C420 163 330 172 262 206C250 192 214 176 160 170Z'
    pt='<pattern id="mk_x" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(-7) skewX(-14)"><rect width="13" height="13" fill="#f4ecdb"/><rect width="6.500" height="13" fill="#b3202b" opacity=".62"/><rect width="13" height="6.500" fill="#b3202b" opacity=".62"/><path d="M0 1.600h13M0 3.200h13M0 4.800h13M1.600 0v13M3.200 0v13M4.800 0v13" stroke="#fff" stroke-width=".35" opacity=".35"/></pattern>'
    df=f'<clipPath id="mk_p"><path d="{d(pan)}"/></clipPath>'+pt+lg('mk_t',(0,'#b32233'),(.5,'#8d1424'),(1,'#6b0d1b'))+lg('mk_d',(0,'#000',0),(.12,'#000',.30),(.2,'#fff',.22),(.34,'#000',.05),(.46,'#000',.34),(.53,'#fff',.25),(.7,'#000',.08),(.82,'#000',.30),(.9,'#fff',.18),(1,'#000',.1),v=(0,0,1,.12))+grao('mk_g','.09 .5',3,5,.95,(.24,.03,.05),-.36)+grao('mk_s','.03 .05',4,9,.95,(.42,.30,.14),-.46)+f'<clipPath id="mk_l"><path clip-rule="evenodd" d="{d(L)}"/></clipPath><clipPath id="mk_c"><path d="{toa}"/></clipPath>'+bl('mk_b',2.2)
    par=G('azulejo',P(base,'fill="#7d7365"')+P(base.buffer(-1),'fill="#a59a86"')+az+f'<path d="{de}" fill="#5f7f9a" opacity=".50"/>'+f'<g filter="url(#mk_s)">{P(pan)}</g>'+f'<path d="{tri}" fill="none" stroke="#6b5e49" stroke-width=".8" opacity=".8"/>')
    let=G('letra a pincel',P(AF.translate(L,4.6,4.2),'fill="#d79a2b"')+P(AF.translate(L,2,2).buffer(.6),'fill="#4a0a14" opacity=".55"')+P(L,'fill="url(#mk_t)"')+f'<g clip-path="url(#mk_l)"><g filter="url(#mk_g)"><rect x="100" y="20" width="400" height="170"/></g>{P(L.difference(AF.translate(L.buffer(-1.2),2.0,2.4)).intersection(L.buffer(-2.4)),chr(102)+"ill=\"#f0c9b4\" opacity=\".75\"")}</g>')
    return '<defs>'+df+'</defs><g transform="rotate(-4 300 120)"><clipPath id="cm"><path class="wp" d="M60 0H620V240H20Z"/></clipPath><g clip-path="url(#cm)">'+par+let+G('esmalte por cima',f'<g clip-path="url(#mk_p)"><path d="{lin}" stroke="#4b4034" stroke-width="1.1" opacity=".42" fill="none"/></g><path d="{bri}" fill="#fff" opacity=".34"/>')+'</g>'+G('toalha',f'<path d="{toa}" fill="#000" opacity=".5" transform="translate(2 5)" filter="url(#mk_b)"/><path d="{toa}" fill="url(#mk_x)"/><path d="{toa}" fill="url(#mk_d)"/><path d="{toa}" fill="none" stroke="#fff8ea" stroke-width="2.2" stroke-linejoin="round"/><path d="{toa}" fill="none" stroke="#a01c28" stroke-width=".8" stroke-dasharray="2.200 1.800" stroke-linejoin="round"/>','class="rb"')+'</g>'
@b
def liberdade():   # poste de ferro esmaltado, globo de vidro leitoso, letra de papel dobrado, plaquinhas esmaltadas
    r=random.Random(3); ps='M300 112V26M300 40C318 20 344 28 346 46M300 40C282 20 256 28 254 46'; tb=lambda c,w,dx=0,ex='':f'<path class="ps" pathLength="1" d="{ps}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" transform="translate({dx} 0)" {ex}/>'
    df=rg('lb_o',(0,'#f4ead2'),(.55,'#d8ccb2'),(.86,'#a59a84'),(1,'#857a66'),ex='cx=".42" cy=".36" r=".68"')+rg('lb_a',(0,'#fffdf2'),(.5,'#fff0c4'),(.82,'#ffd07a'),(1,'#e79a45'),ex='cx=".5" cy=".56" r=".56"')+rg('lb_h',(.25,'#ffdc9a',.75),(.55,'#ffb85c',.26),(1,'#ff9a3c',0))+lg('lb_c',(0,'#4a0a0e'),(.25,'#e23b40'),(.4,'#ff9a8c'),(.55,'#b5141b'),(1,'#3f070a'),v=(0,0,1,0))+lg('lb_p',(0,'#fffcf4'),(.6,'#f8f0df'),(1,'#e4d6ba'))+lg('lb_e',(0,'#e5393f'),(.45,'#c4171f'),(1,'#8a0d14'))+grao('lb_f','.07 .16',4,7,1.2,(.60,.48,.30),-.58)+bl('lb_b',1.4)
    def gl(x,y,R):
        cap=f'M{x-R*.42:.1f} {y-R*.86:.1f}L{x-R*.62:.1f} {y-R*.72:.1f}H{x+R*.62:.1f}L{x+R*.42:.1f} {y-R*.86:.1f}V{y-R-2.5:.1f}Q{x} {y-R-7.5:.1f} {x-R*.42:.1f} {y-R-2.5:.1f}Z'
        return f'<g class="ltn" style="transform-origin:{x}px {y-R-12}px"><path d="M{x} {y-R-12}v9" stroke="url(#lb_c)" stroke-width="4"/><circle class="hl" cx="{x}" cy="{y}" r="{R*2.5}" fill="url(#lb_h)"/><circle cx="{x}" cy="{y}" r="{R}" fill="url(#lb_o)"/><circle class="ac" cx="{x}" cy="{y}" r="{R}" fill="url(#lb_a)"/><path d="M{x-R*.66:.1f} {y-R*.22:.1f}a{R*.72:.1f} {R*.72:.1f} 0 0 1 {R*.44:.1f} {-R*.46:.1f}" stroke="#fff" stroke-width="{R*.13:.1f}" stroke-linecap="round" fill="none" opacity=".9"/><path d="M{x-R*.4:.1f} {y+R*.86:.1f}a{R} {R} 0 0 0 {R*.8:.1f} 0" stroke="#9a4d14" stroke-width="1" fill="none" opacity=".5"/><path d="{cap}" fill="url(#lb_c)"/><path d="M{x-R*.62:.1f} {y-R*.72:.1f}H{x+R*.62:.1f}" stroke="#e9b85a" stroke-width="1.300"/></g>'
    let=''
    for i,g in enumerate(palavra('Dela','LIBERDADE',50,300,166)):
        x0,y0,x1,y1=g.bounds; m=x0+(x1-x0)*(.42+.2*r.random()); esc=g.intersection(Polygon([(m,y0-2),(x1+3,y0-2),(x1+3,y1+2),(m-7,y1+2)])); let+=G('papel',P(AF.translate(g,1.6,2.6),'fill="#4c3b28" opacity=".75"')+P(AF.translate(g,.7,1.1),'fill="#a8957a"')+P(g,'fill="url(#lb_p)"')+P(esc,'fill="#8a744f" opacity=".13"')+f'<path d="M{m:.1f} {y0:.1f}L{m-6.600:.1f} {y1:.1f}" stroke="#fff" stroke-width=".7" opacity=".0"/><g filter="url(#lb_f)">{P(g)}</g>'+P(g.difference(AF.translate(g,.7,.9)),'fill="#fff" opacity=".9"'),'class="q"')
    J=[glifo('DelaJ',c,17)[0] for c in 'リベルダーデ']; pl=''
    for i,g in enumerate(J): x=300+(i-2.5)*29; q=box(x-11.5,179,x+11.5,205).buffer(1.6); bx=g.bounds; g=AF.translate(g,x-(bx[0]+bx[2])/2,192-(bx[1]+bx[3])/2); lasca=torto(x+r.choice((-12.5,8.5)),r.choice((178,201)),4.5,4,r,1.4); pl+=G('plaquinha esmaltada',P(AF.translate(q,1,1.8),'fill="#2a0406" opacity=".7"')+P(q,'fill="url(#lb_e)"')+P(q.buffer(-1.6).difference(q.buffer(-2.3)),'fill="#f3dcc0" opacity=".8"')+P(g,'fill="#fff4e0"')+P(lasca.intersection(q),'fill="#3a2a24"')+P(Polygon([(x-13,178),(x+4,178),(x-5,207),(x-13,207)]).intersection(q),'fill="#fff" opacity=".13"'),'class="q"')
    return '<defs>'+df+'</defs>'+G('poste esmaltado',tb('#3f060a',7.4)+tb('#c4171f',5.2)+tb('#ff8f84',1.3,-1.2,'opacity=".85"'))+gl(254,73,14)+gl(346,73,14)+gl(300,93,16)+let+pl
@b
def centro():   # latão fundido: chanfro com luz de cima, face escovada, pátina no canto e verdete na base
    r=random.Random(12); L=palavra('Limelight','CENTRO',74,300,190,2); T=unary_union(L); fa=T.buffer(-1.55); BR=('#fff3c4','#c8923a','#4e3010')
    df=lg('ce_f',(0,'#f6dc97'),(.2,'#dcb05a'),(.38,'#fff0bd'),(.48,'#d09a3f'),(.57,'#a87729'),(.72,'#d8a850'),(.9,'#f2d082'),(1,'#bd8a37'))+grao('ce_e','.012 .55',2,4,.7,(.30,.17,.03),-.27)+grao('ce_p','.05 .06',4,21,2.0,(.20,.11,.03),-1.14)+grao('ce_v','.08 .10',4,6,3.2,(.24,.47,.38),-1.62)+f'<clipPath id="cx"><path clip-rule="evenodd" d="{d(T)}"/></clipPath>'+lg('ce_m',(0,'#fff',0),(.6,'#fff',.0),(1,'#fff',1))+f'<mask id="ce_k" maskUnits="userSpaceOnUse" x="120" y="120" width="360" height="90"><rect x="120" y="120" width="360" height="90" fill="url(#ce_m)"/></mask>'
    ra=''
    for j,a in enumerate(range(180,361,10)):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); R=(165,100) if j%2==0 else (150,91); x,y=300+R[0]*c,128+R[1]*s; w=2.0 if j%2==0 else 1.05; l=math.hypot(x-300,y-128); nx,ny=-(y-128)/l*w,(x-300)/l*w; s1=(nx*-.45+ny*-.9); cl,es=('#ffe9ae','#8a5b1f'); A_,B_=(cl,es) if s1>0 else (es,cl)
        ra+=f'<g class="rl" data-a="{a}"><path d="M300 128L{x:.1f} {y:.1f}L{x+nx:.1f} {y+ny:.1f}Z" fill="{A_}"/><path d="M300 128L{x:.1f} {y:.1f}L{x-nx:.1f} {y-ny:.1f}Z" fill="{B_}"/>'+(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.700" fill="#7a5119"/><circle cx="{x-.4:.1f}" cy="{y-.6:.1f}" r="1.700" fill="#ffe7a6"/>' if j%2==0 else '')+'</g>'
    ri=''.join(f'M{x:.1f} {y:.1f}l{r.uniform(5,22):.1f} {r.uniform(-1.2,1.2):.1f}' for x,y in((r.uniform(130,460),r.uniform(136,190)) for _ in range(46)))
    bar=lambda y,h:f'<g class="ln"><path d="M142 {y}H458V{y+h}H142Z" fill="#6d4716"/><path d="M142 {y}H458V{y+h*.45:.1f}H142Z" fill="#f7dc94"/><path d="M142 {y+h*.45:.1f}H458V{y+h*.75:.1f}H142Z" fill="#c08a35"/></g>'
    return '<defs>'+df+'</defs>'+G('raios facetados',ra,'class="lq"')+G('letra de latão',P(AF.translate(T,1.4,2.6),'fill="#24160a" opacity=".85"')+chanfro(T,1.55,*BR)+P(fa,'fill="url(#ce_f)"')+f'<g clip-path="url(#cx)"><g filter="url(#ce_e)"><rect x="120" y="120" width="360" height="80"/></g><path d="{ri}" stroke="#fff6d2" stroke-width=".45" opacity=".55" fill="none"/><g filter="url(#ce_p)">{P(T)}</g><g mask="url(#ce_k)"><g filter="url(#ce_v)">{P(T)}</g></g></g>','class="nm"')+'<g clip-path="url(#cx)"><path class="fx" d="M60 100h34l-30 110h-34z" fill="#fff" opacity=".75"/></g>'+G('friso',bar(200.6,3)+bar(205.6,2))
@b
def morumbi():   # canjiquinha: lasca de pedra uma a uma, luz rasante; letra de metal afastada da parede
    r=random.Random(19); X0,X1=108,492; y=62.; som='';cor='';top='';bai=''; pal=['#8d7a5e','#75664f','#a18d6d','#5f564a','#87745a','#6b6257','#9a8059','#54504a','#7d6b52']
    while y<174:
        h=r.choice((6.4,8.2,10.4,13)); h=min(h,178-y); x=X0+r.uniform(-5,3)
        while x<X1-2:
            w=r.uniform(16,58); w=min(w,X1+r.uniform(-4,4)-x) if x+w>X1-12 else w; q=torto(x+.7,y+.6,max(1,w-1.3),max(.8,h-1.1),r,.55 if w>5 and h>3 else .1).buffer(0); c=r.choice(pal); f=r.uniform(-.18,.22); c=mis(c,'#d9c39a' if f>0 else '#1a1612',abs(f)); cor+=P(q,f'fill="{c}"'); bai+=d(q.difference(AF.translate(q,0,-1.5))); top+=d(q.difference(AF.translate(q,0,.8))) if r.random()<.8 else ''; x+=w
        y+=h
    base=box(X0-1,61.6,X1+1,178); L=palavra('Mont','MORUMBI',42,0,0); C=(148,197,247,296,348,403,446); hz='';lm=''
    df=grao('mo_g','.22 .4',4,8,.95,(.05,.04,.03),-.36)+grao('mo_c','.3 .5',3,2,.9,(1,.93,.78),-.46)+bl('mo_h',7)+bl('mo_j',2.4)+lg('mo_l',(0,'#fff8e4'),(.5,'#e6d6b4'),(1,'#b39d74'))+lg('mo_s',(0,'#000',.05),(.55,'#000',.18),(1,'#000',.55))+rg('mo_z',(0,'#ffcf83',.85),(.5,'#ffb85a',.32),(1,'#ff9a30',0))+f'<clipPath id="mo_k"><path d="{d(base)}"/></clipPath>'
    for x,g in zip(C,L):
        bx=g.bounds; g=AF.translate(g,x-(bx[0]+bx[2])/2,133); gg=g.buffer(.35); hz+=f'<g class="hz"><g clip-path="url(#mo_k)"><ellipse cx="{x}" cy="119" rx="40" ry="38" fill="url(#mo_z)" style="mix-blend-mode:soft-light"/><ellipse cx="{x}" cy="119" rx="34" ry="30" fill="url(#mo_z)" opacity=".42"/></g>{P(g.buffer(2.2),"fill=\"#ffd391\" filter=\"url(#mo_h)\"")}{P(g.buffer(1.2),"fill=\"#fff0c8\" filter=\"url(#mo_j)\"")}</g>'; lm+=f'<g class="lm">{P(AF.translate(gg,1.1,1.5),"fill=\"#4d3c22\"")}{P(gg,"fill=\"url(#mo_l)\"")}{P(gg.difference(AF.translate(gg,.5,.6)),"fill=\"#fffdf2\"")}</g>'
    capim=''
    for cx,n in((116,11),(140,6),(470,7),(487,12)):
        for k in range(n): a=math.radians(-90+(k-(n-1)/2)*11+r.uniform(-5,5)); l=r.uniform(13,27); ex,ey=cx+math.cos(a)*l,179+math.sin(a)*l; capim+=f'<path d="M{cx-1} 180Q{cx+math.cos(a)*l*.35-1:.1f} {179+math.sin(a)*l*.8:.1f} {ex:.1f} {ey+3:.1f}Q{cx+math.cos(a)*l*.35+1:.1f} {181+math.sin(a)*l*.7:.1f} {cx+1} 180Z" fill="{r.choice(["#4f6b3c","#6d8a4e","#39502e","#86a05e"])}"/>'
    return '<defs>'+df+'</defs>'+G('pedra',P(base,'fill="#0f0c0a"')+cor+f'<path d="{bai}" fill="#120d09" opacity=".6"/><path d="{top}" fill="#fff0cf" opacity=".34"/><g clip-path="url(#mo_k)"><g filter="url(#mo_g)">{P(base)}</g><g filter="url(#mo_c)">{P(base)}</g></g><rect x="105" y="61" width="390" height="117.500" fill="url(#mo_s)"/>'+G('capim',capim),'class="pe"')+hz+lm
def bloco(x0,y0,x1,y1,r,h=5.6,w=11.5,cor=('#b9603c','#cf7a50','#9c4a2e')):   # tijolo baiano: fiada, junta, um tom por bloco
    o=f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1-x0:.1f}" height="{y1-y0:.1f}" fill="#8f8474"/>'; y=y1; j=0; ri=''
    while y>y0+.5:
        t=max(y0,y-h); x=x0-(w/2 if j%2 else 0)
        while x<x1: a,b_=max(x0,x+.45),min(x1,x+w-.45); (b_-a>.8 and y-t>1) and (o:=o+f'<rect x="{a:.1f}" y="{t+.45:.1f}" width="{b_-a:.1f}" height="{y-t-.9:.1f}" fill="{mis(r.choice(cor),r.choice(("#e6a077","#5e2a1a")),r.uniform(0,.22))}"/>',ri:=ri+f'M{a+.4:.1f} {(t+y)/2:.1f}H{b_-.4:.1f}'); x+=w
        y-=h; j+=1
    return o+f'<path d="{ri}" stroke="#5e2a1a" stroke-width=".4" opacity=".55"/>'
@b
def paraisopolis():   # casa de verdade: bloco, coluna, laje que avança, reboco pela metade, ferro esperando o andar de cima
    r=random.Random(41); W=34; X0=300-6*W; H=[54,70,60,80,66,86,74,94,80,100,86,106]; pin=[None,'#4f8d86','#d0a14a',None,'#b7788a','#4f76a3',None,'#8a9f62','#d08a55',None,'#5a958c','#d9c08a']; LT=palavra('Bungee','PARAISOPOLIS',33,0,0); LT[6]=palavra('Bungee','Ó',33,0,0)[0]; o=''
    df=grao('pa_g','.10 .16',4,5,1.25,(.16,.11,.07),-.62)+lg('pa_c',(0,'#7fb0e6'),(.3,'#3f82cf'),(1,'#173f77'),v=(0,0,1,0))+lg('pa_l',(0,'#fff',.10),(.18,'#fff',0),(.75,'#000',0),(1,'#000',.36),v=(0,0,1,0))+lg('pa_s',(0,'#000',.42),(1,'#000',0))+rg('pa_z',(0,'#ffd77a',.55),(1,'#ffb040',0))
    assert len(LT)==12
    for i,c in enumerate('PARAISÓPOLIS'):
        x=X0+i*W; h=H[i]; b0=188; t=b0-h; cor=pin[i]; s=''; w=W
        if i in(3,7,10): s+=f'<path d="M{x+7} {t-3}l1.200 -11.500h15.600l1.200 11.500z" fill="url(#pa_c)"/><path d="M{x+7.4} {t-14.500}q8.600 -4.500 17.200 0v1.800h-17.200z" fill="#8fbdee"/><path d="M{x+7.6} {t-8.500}h16.800" stroke="#143a6c" stroke-width=".8" opacity=".6"/>'
        elif i in(1,5,8): s+=f'<path d="M{x+3} {t}V{t-11}M{x+w-4} {t}V{t-14}" stroke="#6a4a34" stroke-width="1.5"/>'+f'<path d="M{x-2} {t-9.500}L{x+w+1} {t-14.500}l.4 2.800L{x-1.6} {t-6.700}z" fill="#8b9296"/>'+''.join(f'<path d="M{x-1+k*4.2:.1f} {t-9.600-k*.63:.1f}l.4 2.800" stroke="#4c5256" stroke-width=".9"/>' for k in range(8))
        elif i in(2,6,11): s+=''.join(f'<path d="M{x+a} {t}v{-q}" stroke="#7a4a33" stroke-width="1"/>' for a,q in((3,11),(5.6,12.5),(w-6,10.5),(w-3.4,12)))+(f'<path d="M{x+16} {t}v-19M{x+10} {t-16}h12M{x+11.500} {t-13}h9M{x+13} {t-10}h6" stroke="#c9cdd0" stroke-width=".8" fill="none"/>' if i==11 else '')
        elif i==9: s+=f'<path d="M{x+2} {t}v-10M{x+w-3} {t}v-10" stroke="#8b9296" stroke-width="1.200"/><path d="M{x+2} {t-9.500}q14 3 {w-5} 0" stroke="#ddd" stroke-width=".5" fill="none"/><path d="M{x+6} {t-9}h6l.6 7h-6.300zM{x+15} {t-8.200}h4.500l.4 8h-5z" fill="#e9e3d6"/><path d="M{x+22} {t-8.500}h6l-.4 6h-5.400z" fill="#c65563"/>'
        # parede
        if cor is None: s+=bloco(x,t,x+w,b0,r)+f'<path d="M{x} {t}h3.400v{h}h-3.400zM{x+w-2.600:.1f} {t}h2.600v{h}h-2.600z" fill="#a09686"/>'
        else:
            nu=torto(x+r.choice((0,12)),b0-r.uniform(11,17),r.uniform(15,22),19,r,2.4).union(torto(x+r.uniform(2,14),t+2,r.uniform(6,11),r.uniform(5,8),r,1.6)).intersection(box(x,t,x+w,b0)); s+=bloco(x,t,x+w,b0,r)+P(box(x,t,x+w,b0).difference(nu),f'fill="{cor}"')+P(nu.buffer(1.1).difference(nu).intersection(box(x,t,x+w,b0)),f'fill="{mis(cor,"#e8dfce",.55)}"')
        ly=t+36 if h>=76 else None
        if ly: s+=f'<path d="M{x} {ly}h{w}v3h{-w}z" fill="#8f8678"/><path d="M{x} {ly+3}h{w}v2h{-w}z" fill="#000" opacity=".3"/>'
        s+=f'<g filter="url(#pa_g)"><rect x="{x}" y="{t}" width="{w}" height="{h}"/></g><rect x="{x}" y="{t}" width="{w}" height="{h}" fill="url(#pa_l)"/>'
        # janela de ferro com grade
        jx,jy,jw,jh=x+(8 if i%2 else 12),t+10,13,13; s+=f'<circle cx="{jx+6.500}" cy="{jy+7}" r="15" fill="url(#pa_z)"/><path d="M{jx-1.600} {jy-1.600}h{jw+3.200}v{jh+3.200}h{-jw-3.200}z" fill="#d8d0c0"/><rect class="jl" x="{jx}" y="{jy}" width="{jw}" height="{jh}" fill="#ffe08a"/><path d="M{jx} {jy}h{jw}v{3.4 if i%3 else 6}h{-jw}z" fill="{("#c9574b","#7a5a3a","#4f7f8a")[i%3]}" opacity=".55"/><path d="M{jx+2.600} {jy}v{jh}M{jx+5.200} {jy}v{jh}M{jx+7.800} {jy}v{jh}M{jx+10.400} {jy}v{jh}M{jx} {jy+4.300}h{jw}M{jx} {jy+8.600}h{jw}" stroke="#3b3a3a" stroke-width=".62"/><path d="M{jx-2.600} {jy+jh+1.400}h{jw+5.200}v1.800h{-jw-5.200}z" fill="#efe7d6"/><path d="M{jx-1} {jy+jh+3.200}l.6 {r.uniform(4,9):.1f}h1.200l.3 {-r.uniform(3,6):.1f}zM{jx+jw-1} {jy+jh+3.200}l.4 {r.uniform(4,10):.1f}h1.200v-6z" fill="#1c120b" opacity=".35"/>'
        # laje que avança
        s+=f'<path d="M{x-2.200} {t+3}h{w+4.400}v2.600h{-w-4.400}z" fill="#000" opacity=".34"/><path d="M{x-2.200} {t-1.200}h{w+4.400}v4.400h{-w-4.400}z" fill="#9b9182"/><path d="M{x-2.200} {t-1.200}h{w+4.400}v1.100h{-w-4.400}z" fill="#d8cfbd"/>'
        g=LT[i]; bx=g.bounds; g=AF.translate(g,x+w/2-(bx[0]+bx[2])/2,b0-6.5); s+=P(g.buffer(2.1,join_style=1),'fill="#1a1413"')+P(g,'fill="#fff4da"')+P(g.difference(AF.translate(g,-.9,-1.1)),'fill="#cdb68c"')
        o+=G('casa',s,'class="cs"')
    return '<defs>'+df+'</defs>'+o
@b
def heliopolis():   # letra erguida em bloco e laje; sol de fim de tarde atrás da poeira; pipa de seda com vareta
    r=random.Random(23); L=palavra('Luckiest','HELIÓPOLIS',62,300,182,1); ra=''
    for a in range(0,360,20): l=r.uniform(96,108) if a%40==0 else r.uniform(84,92); w=5.2 if a%40==0 else 3.4; ra+=f'<path d="M{300-w*.55:.1f} 80L{300-w*1.7:.1f} {138-l:.1f}Q300 {138-l-3.5:.1f} {300+w*1.7:.1f} {138-l+r.uniform(-1.5,1.5):.1f}L{300+w*.55:.1f} 80Z" transform="rotate({a+r.uniform(-1.6,1.6):.1f} 300 138)"/>'
    df=rg('he_s',(0,'#fff4c0'),(.45,'#ffd35a'),(.8,'#ff9f2e'),(1,'#f2701f'),ex='cx=".5" cy=".42" r=".62"')+rg('he_h',(.3,'#ffc870',.42),(.7,'#ffa24a',.10),(1,'#ff9a3c',0))+rg('he_r',(.35,'#ffc447'),(1,'#f26a1e'),ex='gradientUnits="userSpaceOnUse" cx="300" cy="138" r="110"')+grao('he_g','.35 .35',3,3,1.5,(.80,.30,.06),-.80)+grao('he_m','.10 .16',4,9,1.1,(.14,.07,.03),-.56)+lg('he_l',(0,'#ffd27a',.75),(.35,'#ff9a3a',.18),(.6,'#000',0),(1,'#1a0a06',.38))+lg('he_a',(0,'#ff6a72'),(1,'#d11f36'),v=(0,0,1,1))+lg('he_b',(0,'#fffaf0'),(1,'#e4d6bf'),v=(0,0,1,1))
    let=''
    for i,g in enumerate(L):
        x0,y0,x1,y1=g.bounds; k=f'he_k{i}'; df+=f'<clipPath id="{k}"><path clip-rule="evenodd" d="{d(g)}"/></clipPath>'; borda=g.difference(g.buffer(-1.9)); laje=g.intersection(box(x0-2,y1-42.5 if i!=4 else y0,x1+2,y1-37.5 if i!=4 else y0+3)); c=[None,None,'#4f8f88',None,'#d9a547',None,None,'#5b7fae',None,None][i]
        reb='' if c is None else P(torto(x0-3,y0+9,(x1-x0)+6,(y1-y0)*.52,r,3.2),f'fill="{c}"')
        let+=G('letra de bloco',P(g.buffer(4.2,join_style=1),'fill="#1d1512"')+P(AF.translate(g.buffer(1.9,join_style=1),0,1.2),'fill="#5d5448"')+P(g.buffer(1.9,join_style=1),'fill="#b7ab97"')+f'<g clip-path="url(#{k})">'+bloco(x0,y0,x1,y1,r,6.4,13)+reb+P(laje,'fill="#c9bfae"')+P(AF.translate(laje,0,3.2).difference(laje),'fill="#000" opacity=".35"')+f'<g filter="url(#he_m)">{P(g)}</g>{P(g,"fill=\"url(#he_l)\"")}</g>'+P(borda.difference(AF.translate(g.buffer(-1.0),0,1.6)).intersection(box(x0,y0,x1,y1-14)),'fill="#ffe2a6" opacity=".85"'),'class="q"')
    fio=lambda q,w:f'<path class="fi" pathLength="1" d="{q}" stroke="#15130f" stroke-width="{w}" fill="none"/>'
    pipa='<path d="M0 -17L13 0L0 19L-13 0Z" fill="url(#he_b)"/><path d="M0 -17L-13 0L0 0ZM0 0L13 0L0 19Z" fill="url(#he_a)"/><path d="M0 -17L0 19" stroke="#7a5426" stroke-width="1.100"/><path d="M-13 0Q0 -5 13 0" stroke="#7a5426" stroke-width=".9" fill="none"/><path d="M0 -17L13 0L0 19L-13 0Z" fill="none" stroke="#fff" stroke-width=".6" opacity=".7"/><path d="M0 -17L-13 0L0 0Z" fill="#fff" opacity=".18"/><path d="M0 19q7 9 0 18t0 18t0 16" stroke="#f3ead6" stroke-width=".8" fill="none"/>'+''.join(f'<path d="M{x} {y}l{-4.6 if k%2 else 4.6} -2.400l.6 4.400z" fill="{c}"/>' for k,(x,y,c) in enumerate(((2.8,25,'#ffd35a'),(2.4,32,'#e8344a'),(-1.8,40,'#fff'),(-2.6,47,'#4f9bd9'),(1.6,56,'#ffd35a'),(2.6,63,'#e8344a'))))
    return '<defs>'+df+'</defs><clipPath id="ho"><rect x="0" y="0" width="600" height="138"/></clipPath><g clip-path="url(#ho)">'+G('sol',f'<circle cx="300" cy="138" r="140" fill="url(#he_h)"/><g class="ro" style="transform-origin:300px 138px" fill="url(#he_r)">{ra}</g><circle cx="300" cy="138" r="53" fill="url(#he_s)"/><g filter="url(#he_g)"><circle cx="300" cy="138" r="53"/></g>','class="so"')+'</g>'+fio('M60 70Q300 116 548 52',2)+fio('M60 60Q300 100 548 40',1.5)+G('pipa',pipa,'class="pi"')+let
@b
def diadema():   # chapa grossa cortada a maçarico: carepa azulada, borda viva, calor colorindo a base onde a solda passou
    r=random.Random(5); T=unary_union(palavra('Stencil','DIADEMA',92,300,152,3)); fa=T.buffer(-1.2)
    df=lg('di_f',(0,'#bcc5cb'),(.3,'#8b969d'),(.55,'#6d7880'),(.8,'#838d94'),(1,'#a0a8ad'))+lg('di_c',(0,'#c9a227',0),(.35,'#b8964a',.38),(.58,'#8d5a45',.42),(.76,'#5c4f7e',.45),(.92,'#41698f',.5),(1,'#8fb4c8',.25))+grao('di_e','.05 .30',4,4,1.1,(.05,.07,.09),-.50)+grao('di_r','.045 .06',5,17,3.4,(.42,.20,.08),-1.98)+grao('di_b','.03 .03',3,8,1.5,(.85,.92,1),-.82)+f'<clipPath id="di_k"><path clip-rule="evenodd" d="{d(T)}"/></clipPath>'
    ri=''.join(f'M{x:.1f} {y:.1f}l{r.uniform(6,30):.1f} {r.uniform(-5,5):.1f}' for x,y in((r.uniform(155,430),r.uniform(82,150)) for _ in range(34))); con=''.join(f'M{x:.1f} 169.600q2.100 2.400 0 4.800' for x in[161+i*2.6 for i in range(107)])
    return '<defs>'+df+'</defs>'+G('chapa',P(AF.translate(T,2.2,3.2),'fill="#0d0f11"')+P(AF.translate(T,1.1,1.6),'fill="#2b3035"')+chanfro(T,1.2,'#f4fafd','#8b959c','#20262b')+P(fa,'fill="url(#di_f)"')+f'<g clip-path="url(#di_k)"><g filter="url(#di_b)">{P(T)}</g><g filter="url(#di_e)">{P(T)}</g><rect x="150" y="126" width="300" height="27" fill="url(#di_c)" style="mix-blend-mode:hard-light"/><g filter="url(#di_r)">{P(T)}</g><path d="{ri}" stroke="#e9f1f5" stroke-width=".5" opacity=".6" fill="none"/></g>','class="nm"')+'<path class="so" pathLength="1" d="M160 172H440" stroke="#ffb03a" stroke-width="5" stroke-linecap="round"/>'+f'<path class="so" pathLength="1" d="M160 170.800H440" stroke="#ffb03a" stroke-width="1.200" opacity=".6"/><g class="nm"><path d="{con}" stroke="#1d1613" stroke-width=".8" opacity=".55" fill="none"/></g><g class="fa"></g><g class="po"><circle cx="0" cy="172" r="17" fill="url(#lampada)"/><circle cx="0" cy="172" r="3.4" fill="#fff"/></g>'
@b
def ipiranga():   # letra de bronze dourado do monumento; balaústre de pedra torneado, com limo na base
    r=random.Random(2); T=unary_union(palavra('Cinzel','IPIRANGA',62,300,118,2)); df=lg('ip_f',(0,'#fbe9b4'),(.4,'#dcb767'),(.55,'#a87c33'),(1,'#e2c07a'))+lg('ip_b',(0,'#8b8168'),(.22,'#e9dfc4'),(.42,'#fffaf0'),(.7,'#b9ad90'),(1,'#5f5742'),v=(0,0,1,0))+lg('ip_v',(0,'#fffaf0'),(.35,'#e6dbbf'),(1,'#9c907a'))+lg('ip_s',(0,'#1b140a',.55),(1,'#1b140a',0))+grao('ip_g','.08 .14',4,6,1.2,(.24,.22,.12),-.58)
    L=''
    for g in palavra('Cinzel','IPIRANGA',62,300,118,2): L+=G('bronze',P(AF.translate(g,1.2,2.2),'fill="#241706" opacity=".85"')+chanfro(g,1.35,'#fff6d0','#c99a48','#5a3a12')+P(g.buffer(-1.35),'fill="url(#ip_f)"')+f'<g filter="url(#ip_g)">{P(g)}</g>','class="q"')
    viga=lambda y,h:f'<g class="vg"><path d="M116 {y}H484V{y+h}H116Z" fill="url(#ip_v)"/><path d="M116 {y}H484v1H116Z" fill="#fff"/><path d="M120 {y+h}H480v3H120Z" fill="url(#ip_s)"/><g filter="url(#ip_g)"><path d="M116 {y}H484V{y+h}H116Z"/></g></g>'
    bl_=''.join(f'<g class="bl" style="transform-origin:{X}px 178px"><path d="M{X-5} 140h10v3.500c0 3 -2 4 -2 6.500c0 4.500 4.500 6 4.500 11.500c0 5 -3.500 6.500 -3.500 9.500v7h-8v-7c0 -3 -3.500 -4.500 -3.500 -9.500c0 -5.500 4.500 -7 4.500 -11.500c0 -2.500 -2 -3.500 -2 -6.500z" fill="url(#ip_b)"/><path d="M{X-3.200} 149.500h6.400M{X-3.800} 171.500h7.600" stroke="#5f5742" stroke-width=".9" opacity=".7"/><path d="M{X-5} 140h10v2.600h-10z" fill="#1b140a" opacity=".35"/><path d="M{X-4} {r.uniform(172,175):.1f}h8V178h-8z" fill="#5a6238" opacity=".45"/></g>' for X in range(130,480,17))
    return '<defs>'+df+'</defs>'+L+G('balaustrada',bl_+viga(133.5,7)+viga(177.5,9))
@b
def interlagos():   # farol de largada com lente, letra pintada na chapa com borracha de pneu, zebra gasta
    r=random.Random(14); df=rg('in_a',(0,'#fff0d8'),(.25,'#ff8a6a'),(.6,'#ff2418'),(1,'#a80a06'),ex='cx=".45" cy=".42" r=".6"')+rg('in_h',(0,'#ff3a28',.7),(1,'#ff2a1a',0))+rg('in_o',(0,'#5a2320'),(1,'#1c0a09'))+lg('in_c',(0,'#4a4d52'),(.2,'#24262a'),(1,'#0c0d0f'))+lg('in_l',(0,'#fff27a'),(.45,'#ffd60a'),(1,'#e09a00'))+grao('in_b','.02 .5',3,4,2.4,(.08,.07,.06),-1.36)+grao('in_g','.25 .3',3,9,1.6,(.06,.05,.05),-.72)
    F=''
    for i in range(5):
        x=236+i*32; F+=f'<g><rect x="{x-14}" y="35" width="28" height="31" rx="3.500" fill="url(#in_c)"/><path d="M{x-14} 38.500q0 -3.500 3.500 -3.500h21q3.500 0 3.500 3.500" stroke="#7d8288" stroke-width=".9" fill="none"/><circle cx="{x}" cy="51" r="10.500" fill="url(#in_o)" stroke="#08080a" stroke-width="1.400"/><g class="lz"><circle cx="{x}" cy="51" r="23" fill="url(#in_h)"/><circle cx="{x}" cy="51" r="9.800" fill="url(#in_a)"/></g><path d="M{x-6} 45.500q6 -4 12 0M{x-8} 51q8 -3 16 0M{x-6.500} 56.500q6.500 -2.500 13 0" stroke="#fff" stroke-width=".6" opacity=".28" fill="none"/><path d="M{x-11.500} 49Q{x-10} 38 {x} 38T{x+11.500} 49L{x+9} 46Q{x} 39.500 {x-9} 46Z" fill="#0b0c0e"/></g>'
    T=unary_union(palavra('Racing','INTERLAGOS',76,300,142,0,372)); T=AF.skew(T,xs=-10,origin=(300,142)); bx=T.bounds; fq=T.difference(AF.translate(T.buffer(-1.1),1.0,1.4))
    nm=P(AF.translate(T.buffer(1.4),2.6,3.2),'fill="#0b0b0d" opacity=".9"')+P(AF.translate(T,1.4,1.8),'fill="#7a4a00"')+P(T,'fill="url(#in_l)"')+P(fq,'fill="#fffbd0" opacity=".9"')+f'<g filter="url(#in_b)">{P(T)}</g>'
    xq=''.join(f'<rect x="{392+i*8}" y="{160+j*8}" width="8" height="8" fill="{mis("#f7f5ef","#c9c4b8",r.random()) if (i+j)%2 else mis("#16161a","#2c2c32",r.random())}"/>' for i in range(12) for j in range(2))+'<g filter="url(#in_g)"><rect x="392" y="160" width="96" height="16"/></g>'
    return '<defs>'+df+'</defs>'+G('largada',f'<path d="M222 33.500H378" stroke="#3a3d42" stroke-width="3"/>'+F)+G('letra',nm,'class="nm"')+'<path class="ps" pathLength="1" d="M110 164.800H470" stroke="#0c0d0f" stroke-width="4.600" opacity=".8" fill="none"/><path class="ps" pathLength="1" d="M110 164H470" stroke="#f1eee6" stroke-width="2.600" fill="none"/>'+G('bandeira',xq,'class="xq"')
@b
def baixada():   # letra de placa de quiosque, descascada de maresia; sol impresso; onda com espuma
    r=random.Random(31); T=unary_union(palavra('Shrik','Baixada',84,300,142)); on=lambda y,a,l:f'M-120 {y}'+''.join(f'q{l/4} {-a} {l/2} 0t{l/2} 0' for _ in range(int(860/l)+2))+'V260H-120Z'; cr=lambda y,a,l:f'M-120 {y}'+''.join(f'q{l/4} {-a} {l/2} 0t{l/2} 0' for _ in range(int(860/l)+2))
    df=rg('ba_s',(0,'#fff0b0'),(.35,'#ffc04a'),(.75,'#ff7a4a'),(1,'#f0465a'),ex='cx=".5" cy=".2" r=".85"')+rg('ba_h',(.4,'#ffa25a',.40),(1,'#ff7a5a',0))+lg('ba_t',(0,'#fffdf4'),(.6,'#fbeccb'),(1,'#e6c795'))+lg('ba_1',(0,'#53c0c4'),(.25,'#1f8ea6'),(1,'#0f5a78'),ex='gradientUnits="userSpaceOnUse"',v=(0,166,0,206))+lg('ba_3',(0,'#1c6c8a'),(1,'#08263a'),ex='gradientUnits="userSpaceOnUse"',v=(0,186,0,208))+grao('ba_m','.09 .12',5,8,3.0,(.60,.66,.60),-1.86)+grao('ba_g','.4 .4',3,5,1.4,(.75,.2,.15),-.80)
    esp=lambda y,n,s:''.join(f'<circle cx="{-110+k*830/n+r.uniform(-4,4):.1f}" cy="{y+r.uniform(-2.6,4.5):.1f}" r="{r.uniform(.5,s):.1f}"/>' for k in range(n))
    return '<defs>'+df+'</defs><clipPath id="mr"><rect x="110" y="0" width="380" height="206" rx="3"/></clipPath><clipPath id="hz"><rect x="0" y="0" width="600" height="168"/></clipPath><g clip-path="url(#hz)">'+G('sol','<circle cx="300" cy="104" r="96" fill="url(#ba_h)"/><circle cx="300" cy="104" r="62" fill="url(#ba_s)"/><g filter="url(#ba_g)"><circle cx="300" cy="104" r="62"/></g><path d="M236 128h128M242 138h116M252 148h96" stroke="#ffe3a8" stroke-width="1.600" opacity=".55"/>','class="sl"')+'</g>'+G('letra de quiosque',P(AF.translate(T.buffer(4.4),1.6,3),'fill="#061a27" opacity=".8"')+P(T.buffer(4.4),'fill="#0f3b52"')+P(T.buffer(4.4).difference(AF.translate(T.buffer(4.1),.4,1)),'fill="#5fa9b8" opacity=".8"')+P(T,'fill="url(#ba_t)"')+f'<g filter="url(#ba_m)">{P(T)}</g>'+P(T.difference(AF.translate(T,-1,-1.3)),'fill="#b98d52" opacity=".55"'),'class="nm"')+G('mar',f'<g class="o1"><path d="{on(172,7,60)}" fill="url(#ba_1)"/><path d="{cr(172.8,7,60)}" stroke="#bff0ea" stroke-width="1.300" fill="none" opacity=".85"/></g><g class="o2"><path d="{on(182,6,48)}" fill="#f6f1e2"/><path d="{on(185.5,6,48)}" fill="#cfe6e2"/><g fill="#fff">{esp(181,70,1.9)}</g></g><g class="o3"><path d="{on(191,6,54)}" fill="url(#ba_3)"/><path d="{cr(191.8,6,54)}" stroke="#7fc6cf" stroke-width="1" fill="none" opacity=".7"/><g fill="#e6f5f2" opacity=".8">{esp(194,46,1.2)}</g></g>','class="mar" clip-path="url(#mr)"')
if __name__=='__main__':
    for n in sys.argv[1:] or B: s=B[n](); open(A+n+'.svg','w').write(s); print(n,len(s)>>10,'KB')
