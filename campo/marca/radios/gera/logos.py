# três rádios. Tudo é forma cheia (shapely), então vira uma cor só sem perder nada
import math,os,subprocess,random
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely import affinity as A
LET='../../letras/'
def letras(t,f,cap=100,esp=0):
    """cada letra vira polígono; y para baixo, linha de base em 0"""
    T=TTFont(LET+f+'.ttf');G=T.getGlyphSet();C=T.getBestCmap();H=T['OS/2'].sCapHeight or 700;k=cap/H;x=0;o=[]
    for ch in t:
        n=C[ord(ch)];p=DecomposingRecordingPen(G);G[n].draw(p);R=[];cur=[]
        for op,a in p.value:
            if op=='moveTo': cur=[a[0]]
            elif op=='lineTo': cur+=[((1-i/6)*cur[-1][0]+i/6*a[0][0],(1-i/6)*cur[-1][1]+i/6*a[0][1]) for i in range(1,7)] if 0 else [a[0]]
            elif op=='curveTo': b=cur[-1];cur+=[tuple((1-s)**3*b[i]+3*(1-s)**2*s*a[0][i]+3*(1-s)*s*s*a[1][i]+s**3*a[2][i] for i in(0,1)) for s in[j/14 for j in range(1,15)]]
            elif op=='qCurveTo':
                q=list(a);b=cur[-1]
                for j in range(len(q)-1):
                    c=q[j];e=q[j+1] if j==len(q)-2 else tuple((q[j][i]+q[j+1][i])/2 for i in(0,1));cur+=[tuple((1-s)**2*b[i]+2*(1-s)*s*c[i]+s*s*e[i] for i in(0,1)) for s in[m/10 for m in range(1,11)]];b=e
            elif op in('closePath','endPath') and len(cur)>2: R.append((Polygon(cur).buffer(0),Polygon(cur).exterior.is_ccw));cur=[]
        g=Polygon();q=sorted(R,key=lambda r:-r[0].area);s0=q[0][1] if q else 1
        g=unary_union([r for r,s in q if s==s0]).difference(unary_union([r for r,s in q if s!=s0])) if q else g
        o.append(A.affine_transform(g,[k,0,0,-k,x,0]));x+=G[n].width*k+esp*cap
    return o,x-esp*cap
def d(g,n=2):
    o=''
    for p in(getattr(g,'geoms',None) or [g]):
        if p.geom_type!='Polygon' or p.is_empty: continue
        for r in[p.exterior,*p.interiors]: o+='M'+'L'.join(f'{x:.{n}f} {y:.{n}f}' for x,y in list(r.coords)[:-1])+'Z'
    return o
P=lambda g,c,ex='':f'<path d="{d(g)}" fill="{c}" fill-rule="evenodd" {ex}/>'
def enquadra(g,x,y,w=None,h=None):
    a,b,c,e=g.bounds;k=min((w or 1e9)/(c-a),(h or 1e9)/(e-b));return A.translate(A.scale(g,k,k,origin=(a,b)),x-a,y-b)
# ---- SUBSOLO: a rua é a laje. O nome fica pendurado embaixo dela, e o S engorda para baixo, onde está o grave
def deforma(g,f):
    from shapely import transform as T
    import numpy as np
    return T(g.segmentize(1.2),lambda c:np.array([f(x,y) for x,y in c])).buffer(0)
def essao():
    l=letras('S','dela-gothic-one-400-normal',100)[0][0];a,b,c,e=l.bounds;cx=(a+c)/2;h=e-b
    def f(x,y): t=(y-b)/h;return (x-cx)*(.62+.78*t**1.5)+4*t,(t**1.28)*h*1.22
    return deforma(l,f)
def subsolo():
    s=essao();b=s.bounds;laje=box(b[0]-6,-17,b[2]+6,2);sim=unary_union([s,laje])
    L,w=letras('SUBSOLO','dela-gothic-one-400-normal',74,.015);k=[]
    for i,l in enumerate(L):
        yb=l.bounds[1];l=A.translate(l,0,-yb-3);
        if i==3: l=A.rotate(A.translate(l,1.5,9),-5,origin=(l.centroid.x,0)) # a batida que cai atrasada
        k.append(l)
    pal=unary_union(k);b=pal.bounds;laj=box(b[0]-14,-19,b[2]+14,0);cunha=box(k[3].bounds[0]+18,-2,k[3].bounds[2]-18,12)
    return sim,unary_union([pal,laj])
# ---- ZERO A CEM: o zero é o borrachão que o carro deixou girando; ele sai pela tangente
def trilho(p,larg,semente,ranhura=True):
    l=LineString(p);t=l.buffer(larg/2,cap_style=2,join_style=1)
    if ranhura:
        L=l.length;s=0;c=[]
        while s<L:
            q=l.interpolate(s);r=l.interpolate(min(L,s+.5));a=math.atan2(r.y-q.y,r.x-q.x)+math.radians(62);c.append(LineString([(q.x-math.cos(a)*larg*.10,q.y-math.sin(a)*larg*.10),(q.x+math.cos(a)*larg,q.y+math.sin(a)*larg)]).buffer(larg*.075,cap_style=2));s+=larg*.62
        t=t.difference(unary_union(c))
    return t.buffer(0)
def zero(ranhura=True):
    def el(r,ini=0,fim=360): return [(r*.78*math.cos(math.radians(a)),r*1.0*math.sin(math.radians(a))) for a in[ini+(fim-ini)*i/200 for i in range(201)]]
    f=trilho(el(50,90,450.6),15,1,ranhura);i=trilho(el(29,90,450.6),11,2,ranhura)
    return A.skew(unary_union([f,i]),-14,0,origin=(0,0))
def cresce(ranhura=True):
    L,w=letras('ZERO A CEM','encode-sans-expanded-700-normal',60,.02)
    pal=unary_union(L).segmentize(3);b=pal.bounds
    def m(x,y):
        t=(x-b[0])/(b[2]-b[0]);k=.42+.95*t**1.35;X=w*(.60*t+.40*t**2.1)*1.0;return X+(-y)*k*(.10+.42*t),y*k
    g=deforma(pal,m)
    return g
def zeroacem(ranhura=True):
    p=cresce();b=p.bounds;q=[(b[0]-6+i*(b[2]-b[0])/80,17-(i/80)**2*4) for i in range(77)]
    l=LineString(q);t=trilho(q,13,5,ranhura) # a marca do pneu engrossa junto com a palavra
    f=Polygon([(q[0][0],12)]+[(x,7+(1-i/76)*5) for i,(x,_) in enumerate(q)]+[(x,16+8*i/76) for i,(x,_) in reversed(list(enumerate(q)))])
    return zero(ranhura),unary_union([p,trilho([(x,16) for x,_ in q],26,5,ranhura).intersection(f)])
# ---- ÚLTIMA ANTENA: a escada vista de baixo é um A. Só tem degrau da metade para cima, e no fim uma luz
def subida(n=6,luz=7.4,e=8.6,pr=.27):
    H=130;W=47;v=(0,-H)
    def trave(s,l0=12.5,l1=3.6): return Polygon([(s*W,0),(s*(W-l0),0),(s*(4.2),-H+5),(s*(4.2+l1),-H+5)])
    o=[trave(-1),trave(1)];z=.42
    for i in range(n):
        y=-H*z;l=W*(1-z)+2.6*z;o.append(box(-l,y-e/2,l,y+e/2));z+=(.98-z)*pr;e*=.74
    env=Polygon([(-W,0),(W,0),(7.8,-H+5),(-7.8,-H+5)])
    return unary_union(o).intersection(env),Point(0,-H-7).buffer(luz)
def ultima():
    A1,w1=letras('u\u0301ltima'.replace('u\u0301','ú'),'jost-500-normal',58,.16);A2,w2=letras('antena','jost-500-normal',58,.16)
    # o pingo do i vira a luz e sobe
    i=A1[3];gs=sorted(i.geoms,key=lambda g:g.bounds[1]);pingo=gs[0];A1[3]=gs[1];c=pingo.centroid;luz=Point(c.x,c.y-15).buffer(6.4)
    l1=unary_union(A1);l2=A.translate(unary_union(A2),0,76)
    return l1,l2,luz,w1,w2
def doc(w,h,c,f=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}">'+(f'<rect width="{w}" height="{h}" fill="{f}"/>' if f else '')+c+'</svg>'
CO=dict(subsolo=('#E9E1CF','#17150F','#C8452B'),zero=('#F2EFE9','#111013','#D8FF2E'),ultima=('#DDE3F4','#0C1024','#FF3B3B'))
def peca(id,c1,c2,mini=False):
    """(símbolo, palavra): listas de (forma, cor)"""
    if id=='subsolo': s,p=subsolo();return [(s,c1)],[(p,c1)]
    if id=='zero': s,p=zeroacem(not mini);return [(s,c1)],[(p,c1)]
    a,l=subida(3,12,13,.40) if mini else subida();l1,l2,z,_,_=ultima();return [(a,c1),(l,c2)],[(l1,c1),(l2,c1),(z,c2)]
def poe(L,x,y,w=None,h=None):
    u=unary_union([g for g,_ in L]);a,b,c,e=u.bounds;k=min((w or 1e9)/(c-a),(h or 1e9)/(e-b));return f'<g transform="translate({x-a*k:.2f} {y-b*k:.2f}) scale({k:.4f})">'+''.join(P(g,q) for g,q in L)+'</g>',(c-a)*k,(e-b)*k
if __name__=='__main__':
    o='';X=0
    for i,id in enumerate(CO):
        c,f,a=CO[id];s,p=peca(id,c,a);m,_=peca(id,c,a,True);g=f'<rect y="{i*330}" width="1500" height="330" fill="{f}"/>'
        g+=poe(s,60,40+i*330,h=250,w=330)[0]+poe(p,470,70+i*330,w=700,h=190)[0]+poe(m,1290,80+i*330,h=44,w=60)[0]+poe(p,1250,180+i*330,w=190,h=50)[0]+poe(m,1390,90+i*330,h=22,w=30)[0];o+=g
    open('/tmp/l.svg','w').write(doc(1500,990,o));subprocess.run(['rsvg-convert','/tmp/l.svg','-o','/tmp/l.png'],check=True)
