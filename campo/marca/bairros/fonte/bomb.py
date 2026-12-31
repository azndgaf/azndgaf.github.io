# BOMB: letra gorda nossa. Corpo soprado, uma cola na outra, e um X no lugar de cada buraco.
import math,shapely,numpy as np
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
from shapely import affinity
def arco(cx,cy,rx,ry,a0,a1,n=18): return [(cx+rx*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# (largura, tracos do corpo, cortes, X)  corpo de 0 a 600 de altura, engordado depois
Bm={
'A':(330,[[(0,0),(120,600),(210,600),(330,0)],[(60,170),(270,170)]],[[(165,-160),(165,20)]],[(165,330)]),
'B':(270,[[(0,0),(0,600),(170,600),(240,480),(150,320),(0,320)],[(0,300),(180,300),(280,160),(180,0),(0,0)]],[[(410,322),(262,310)]],[(125,466),(135,148)]),
'C':(290,[arco(170,300,170,300,48,312)],[[(420,300),(215,300)]],[]),
'D':(290,[[(0,0),(0,600),(130,600),(290,430),(290,170),(130,0),(0,0)]],[],[(135,300)]),
'E':(270,[[(0,0),(0,600)],[(0,600),(270,600)],[(0,300),(230,300)],[(0,0),(280,0)]],[[(420,452),(150,446)],[(420,152),(150,152)]],[]),
'F':(260,[[(0,-20),(0,600)],[(0,600),(270,600)],[(0,300),(210,300)]],[[(420,452),(150,446)]],[]),
'G':(310,[arco(170,300,170,300,50,300),[(255,40),(310,130),(310,260),(200,260)]],[[(480,425),(200,408)],[(205,262),(318,252),(318,150)]],[]),
'H':(310,[[(0,0),(0,600)],[(310,0),(310,600)],[(0,300),(310,300)]],[[(155,770),(155,440)],[(155,-170),(155,150)]],[]),
'I':(0,[[(0,0),(0,600)]],[],[]),
'J':(230,[[(230,600),(230,150),(120,0),(0,70)]],[],[]),
'K':(300,[[(0,0),(0,600)],[(290,600),(60,300),(310,0)]],[[(150,780),(130,470)],[(430,300),(230,300)],[(160,-170),(135,120)]],[]),
'L':(250,[[(0,600),(0,0),(260,0)]],[],[]),
'M':(440,[[(0,0),(30,600),(220,250),(410,600),(440,0)]],[[(220,780),(220,520)],[(150,-170),(150,130)],[(290,-170),(290,130)]],[]),
'N':(350,[[(0,0),(0,600),(350,0),(350,600)]],[[(268,790),(236,640),(130,330)],[(82,-180),(114,-20),(222,280)]],[]),
'O':(330,[arco(165,300,165,300,90,450,28)],[],[(165,300)]),
'P':(280,[[(0,-20),(0,600),(160,600),(280,450),(170,270),(0,270)]],[],[(130,436)]),
'Q':(330,[arco(165,300,165,300,90,450,28),[(230,130),(370,-60)]],[],[(160,330)]),
'R':(300,[[(0,0),(0,600),(160,600),(270,460),(170,300),(0,300)],[(130,280),(310,0)]],[[(150,-170),(135,110)]],[(125,452)]),
'S':(270,[[(270,560),(150,610),(20,530),(40,370),(230,270),(260,100),(130,-10),(0,50)]],[[(440,400),(190,430)],[(-170,215),(85,205)]],[]),
'T':(330,[[(165,-20),(165,600)],[(0,590),(330,610)]],[],[]),
'U':(310,[[(0,600),(0,170),(100,0),(210,0),(310,170),(310,600)]],[[(155,780),(155,250)]],[]),
'V':(320,[[(0,600),(160,0),(320,600)]],[[(160,780),(160,330)]],[]),
'W':(440,[[(0,600),(80,0),(220,380),(360,0),(440,600)]],[[(150,780),(150,450)],[(290,780),(290,450)],[(220,-170),(220,120)]],[]),
'X':(310,[[(0,600),(310,0)],[(310,600),(0,0)]],[[(155,780),(155,500)],[(155,-170),(155,100)],[(-160,300),(50,300)],[(470,300),(260,300)]],[]),
'Y':(320,[[(0,600),(160,290),(320,600)],[(160,290),(160,-20)]],[[(160,780),(160,480)]],[]),
'Z':(280,[[(0,600),(270,600),(10,0),(290,0)]],[[(-160,380),(110,440)],[(440,190),(180,165)]],[])}
AC={'Ú':('U',[(120,890),(230,990)]),'Á':('A',[(120,890),(230,990)]),'É':('E',[(90,890),(200,990)]),'Ó':('O',[(120,890),(230,990)]),'Ã':('A',[(60,900),(130,960),(200,900),(280,960)]),'Õ':('O',[(60,900),(130,960),(200,900),(280,960)]),'Ç':('C',[(180,-170),(150,-240)])}
def letra(ch,r=165,i=0,giro=0,so=1.):
    bc,ac=AC.get(ch,(ch,None)); l,tr,co,xs=Bm[bc]
    g=unary_union([LineString(t).buffer(r,quad_segs=24) for t in tr]); g=g.buffer(70,quad_segs=16).buffer(-140,quad_segs=16).buffer(70,quad_segs=16)
    if hasattr(g,'geoms'): g=max(g.geoms,key=lambda q:q.area)
    from shapely.geometry import Polygon
    g=Polygon(g.exterior)              # o buraco some: vira X
    G=[g]+([LineString(ac).buffer(62,quad_segs=16)] if ac else []); cor=[LineString(c) for c in co]; X=[]
    for x,y in xs: X.append(LineString([(x-46,y-54),(x+46,y+54)])); X.append(LineString([(x-46,y+54),(x+46,y-54)]))
    def w(q):       # soprado: barriga embaixo, cabeca menor
        cx=l/2; f=lambda x,y:(cx+(x-cx)*(1.10-.16*(y/600)+.03*math.sin(i*2.1)),y+(14*math.sin((x-cx)/140+i))); return shapely.transform(q,lambda A:np.array([f(a,b) for a,b in A]))
    out=[affinity.rotate(w(q),giro,origin=(l/2,300)) for q in G+cor+X]; n=len(G); return out[:n],out[n:n+len(cor)],out[n+len(cor):],l
def palavra(txt,r=165,cola=.60,sem=0):
    import random; R=random.Random(sem); x=r; S=[]
    for i,ch in enumerate(txt.upper()):
        if ch==' ': x+=300; continue
        G,c,X,l=letra(ch,r,i+sem,R.uniform(-4.5,4.5)); dy=(26 if i%2 else -18)+R.uniform(-10,10); m=lambda q:affinity.translate(q,x,dy); S.append(([m(q) for q in G],[m(q) for q in c],[m(q) for q in X])); x+=l+2*r*cola+r*.18
    return S,x
def caminho(q):
    f=lambda cs:'M'+'L'.join(f'{a:.0f} {-b:.0f}' for a,b in cs)
    return ''.join(f(p.exterior.coords)+'Z' for p in getattr(q,'geoms',[q])) if q.geom_type.endswith('Polygon') else f(q.coords)
def svg(txt,miolo='#f4f1e8',linha='#111',fora=None,brilho='#fff',esp=34,sombra=None,sem=0,r=165):
    S,L=palavra(txt,r,sem=sem); tudo=unary_union([g for G,_,_ in S for g in G]); o=[]
    if sombra: o.append(''.join(f'<path d="{caminho(tudo.buffer(esp))}" fill="{sombra}" transform="translate({k*6} {k*5})"/>' for k in range(14,0,-2)))
    if fora: o.append(f'<path d="{caminho(tudo.buffer(esp+38,quad_segs=16))}" fill="{fora}"/>')
    o.append(f'<path d="{caminho(tudo.buffer(esp*.75,quad_segs=16))}" fill="{linha}"/>')
    for G,c,X in S[::-1]:
        for g in G[::-1]: o.append(f'<path d="{caminho(g)}" fill="{miolo}" stroke="{linha}" stroke-width="{esp}" stroke-linejoin="round"/>')
        for q in c:
            q=q.intersection(G[0]); 
            if not q.is_empty and q.geom_type=='LineString': o.append(f'<path d="{caminho(q)}" fill="none" stroke="{linha}" stroke-width="{esp*.86}" stroke-linecap="round"/>')
        for q in X: o.append(f'<path class="x" d="{caminho(q)}" fill="none" stroke="{linha}" stroke-width="{esp*.92}" stroke-linecap="round"/>')
        if brilho:
            b=G[0].buffer(-46); x0,y0,x1,y1=b.bounds; a=LineString(list(b.exterior.coords)); cs=[p for p in a.coords if p[0]<x0+(x1-x0)*.34 and p[1]>y0+(y1-y0)*.70]
            if len(cs)>3: cs=sorted(cs,key=lambda p:p[0]+p[1]*.6); o.append(f'<path d="{caminho(LineString(cs[len(cs)//5:]).simplify(3))}" fill="none" stroke="{brilho}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>')
    return ''.join(o),L,tudo
if __name__=='__main__':
    o=[]; y=0
    for t,h,k in (('ABCDEFGHI',.17,{}),('JKLMNOPQR',.17,{}),('STUVWXYZ',.17,{}),('GRAJAÚ',.30,dict(miolo='#f0b400',linha='#111',fora='#f4f1e8',brilho='#fff6d0')),('HEDIONDO',.24,dict(miolo='#d9dde0',linha='#16181c',fora='#c8202a',sombra='#16181c'))):
        d,L,_=svg(t,**k); y+=1130*h; o.append(f'<g transform="translate(50 {y}) scale({h})">{d}</g>'); y+=330*h
    open('b.html','w').write(f'<body style="margin:0;background:#8d877b"><svg width="1300" height="{y}">'+''.join(o)+'</svg>'); print(y)
