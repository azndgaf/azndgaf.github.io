"""Meio-Fio: letra de título da interface. Desenho nosso, traço único, alta e reta como o pixo reto e legível como placa. Sai em woff2 e ttf."""
import os,sys
from shapely.geometry import LineString,Polygon,box
from shapely.ops import unary_union
from shapely.affinity import translate,scale
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
AQUI=os.path.dirname(os.path.abspath(__file__)); SAI=os.path.join(AQUI,'../../interface/fontes'); U=70; T=1.12; W=3.5
O=[(1,10),(0,9),(0,1),(1,0),(2.5,0),(W,1),(W,9),(2.5,10),(1,10)]
C=[(W,7.5),(W,9),(2.5,10),(1,10),(0,9),(0,1),(1,0),(2.5,0),(W,1),(W,2.5)]
P=[(0,0),(0,10),(2.5,10),(W,9),(W,5.6),(2.5,4.6),(0,4.6)]
G={'A':[[(0,0),(0,7.2),(1.75,10.2),(W,7.2),(W,0)],[(0,3.3),(W,3.3)]],'B':[[(0,0),(0,10),(2.4,10),(3.3,9.1),(3.3,6.5),(2.4,5.6),(0,5.6)],[(2.3,5.6),(W,4.5),(W,1),(2.5,0),(0,0)]],'C':[C],
'D':[[(0,0),(0,10),(2,10),(W,8.3),(W,1.7),(2,0),(0,0)]],'E':[[(3.1,10),(0,10),(0,0),(3.1,0)],[(0,5.3),(2.6,5.3)]],'F':[[(3.1,10),(0,10),(0,0)],[(0,5.3),(2.6,5.3)]],'G':[C[:-1]+[(W,4.7),(1.9,4.7)]],'H':[[(0,0),(0,10)],[(W,0),(W,10)],[(0,5.3),(W,5.3)]],
'I':[[(0,0),(0,10)]],'J':[[(2.5,10),(2.5,1),(1.6,0),(.9,0),(0,1),(0,2.5)]],'K':[[(0,0),(0,10)],[(3.4,10.4),(.1,4.3)],[(1.0,6.0),(3.5,-.4)]],'L':[[(0,10),(0,0),(2.9,0)]],'M':[[(0,0),(0,10),(2.3,4.4),(4.6,10),(4.6,0)]],'N':[[(0,0),(0,10),(W,0),(W,10)]],
'O':[O],'P':[P],'Q':[O,[(1.9,2.3),(3.9,-1)]],'R':[P,[(1.7,4.6),(3.5,-.4)]],'S':[[(W,7.6),(W,9),(2.5,10),(1,10),(0,9),(0,6.6),(.8,5.7),(2.7,4.4),(W,3.5),(W,1),(2.5,0),(1,0),(0,1),(0,2.4)]],
'T':[[(0,10),(3.7,10)],[(1.85,10),(1.85,0)]],'U':[[(0,10),(0,1),(1,0),(2.5,0),(W,1),(W,10)]],'V':[[(0,10),(0,2.9),(1.75,-.2),(W,2.9),(W,10)]],'W':[[(0,10),(0,0),(2.3,5.6),(4.6,0),(4.6,10)]],'X':[[(0,10.4),(3.5,-.4)],[(3.5,10.4),(0,-.4)]],
'Y':[[(0,10),(0,7),(1.75,4.4),(W,7),(W,10)],[(1.75,4.6),(1.75,0)]],'Z':[[(0,10),(3.4,10),(0,0),(3.4,0)]],
'0':[O],'1':[[(.55,7.9),(2.0,10),(2.0,0)]],'2':[[(0,7.6),(0,9),(1,10),(2.5,10),(W,9),(W,6.7),(0,1.5),(0,0),(W,0)]],'3':[[(0,7.7),(0,9),(1,10),(2.4,10),(3.4,9),(3.4,6.5),(2.4,5.5),(1.1,5.5)],[(2.3,5.5),(W,4.4),(W,1),(2.5,0),(1,0),(0,1),(0,2.3)]],
'4':[[(2.6,0),(2.6,10),(0,3.5),(0,2.5),(3.7,2.5)]],'5':[[(3.2,10),(0,10),(0,5.9),(2.5,5.9),(W,4.9),(W,1),(2.5,0),(1,0),(0,1),(0,2.3)]],'6':[[(3.4,7.8),(3.4,9),(2.5,10),(1,10),(0,9),(0,1),(1,0),(2.5,0),(W,1),(W,4.8),(2.5,5.8),(0,5.8)]],
'7':[[(0,10),(W,10),(W,8.4),(1.2,0)]],'8':[[(1,5.5),(.1,6.5),(.1,9),(1,10),(2.5,10),(3.4,9),(3.4,6.5),(2.5,5.5),(1,5.5)],[(1,5.5),(0,4.5),(0,1),(1,0),(2.5,0),(W,1),(W,4.5),(2.5,5.5)]],'9':[[(.1,2.2),(.1,1),(1,0),(2.5,0),(W,1),(W,9),(2.5,10),(1,10),(0,9),(0,5.2),(1,4.2),(W,4.2)]],
'-':[[(0,4.6),(2.2,4.6)]],'–':[[(0,4.6),(3.6,4.6)]],'+':[[(0,4.8),(3.6,4.8)],[(1.8,6.6),(1.8,3)]],'_':[[(0,-.2),(3.4,-.2)]],'−':[[(0,4.8),(3.4,4.8)]],'/':[[(0,-.6),(2.6,10.6)]],'×':[[(0,6.2),(3.2,2.6)],[(0,2.6),(3.2,6.2)]],'(':[[(1.2,10.8),(0,9),(0,1),(1.2,-.8)]],')':[[(0,10.8),(1.2,9),(1.2,1),(0,-.8)]],
'!':[[(0,10),(0,3.2)]],'?':[[(0,7.6),(0,9),(1,10),(2.3,10),(3.3,9),(3.3,6.8),(1.6,4.8),(1.6,3.2)]],'%':[[(0,6.4),(0,9.5),(1.5,9.5),(1.5,6.4),(0,6.4)],[(3,.5),(3,3.6),(4.5,3.6),(4.5,.5),(3,.5)],[(.6,0),(3.9,10)]],
"'":[[(0,10),(0,7.6)]],'"':[[(0,10),(0,7.6)],[(1.7,10),(1.7,7.6)]],'º':[[(0,10),(0,7.6),(1.5,7.6),(1.5,10),(0,10)]],'ª':[[(0,7.2),(0,10),(1.5,10),(1.5,7.2)],[(0,8.3),(1.5,8.3)]],'→':[[(0,4.6),(4.6,4.6)],[(2.6,7),(4.8,4.6),(2.6,2.2)]],'|':[[(0,-.8),(0,10.8)]]}
G['&']=[[(3.7,-.3),(.4,7.4),(.4,9),(1.2,10),(2.1,10),(2.9,9),(2.9,7.4),(0,3.2),(0,1),(1,0),(2,0),(3.7,3)]]
G['$']=G['S']+[[(1.75,11.2),(1.75,10)],[(1.75,0),(1.75,-1.2)]]
PT={'.':[(0,0)],',':[(0,0)],':':[(0,0),(0,5.6)],'·':[(0,4.1)],'!':[(0,0)],'?':[(1.6,0)],'…':[(0,0),(2.2,0),(4.4,0)]}
AC={'´':[(1.3,11.9),(2.5,13.7)],'`':[(2.2,11.9),(1.0,13.7)],'^':[(.5,11.9),(1.75,13.6),(3.0,11.9)],'~':[(.2,12.1),(1.15,13.1),(2.35,12.1),(3.3,13.1)]}
def traco(p,t=T):
    f=p[0]==p[-1]; l=LineString(p); g=l.buffer(t/2,cap_style=2,join_style=2,mitre_limit=3.2)
    if f: g=unary_union([g,LineString([p[-2],p[0],p[1]]).buffer(t/2,cap_style=2,join_style=2,mitre_limit=3.2)])
    return g
def forma(ch):
    g=[traco(p) for p in G.get(ch,[])]+[box(x-T*.56,y-T/2,x+T*.56,y+T*.62) for x,y in PT.get(ch,[])]
    if ch==',': g.append(Polygon([(-T*.1,-T/2),(T*.56,-T/2),(T*.0,-2.1),(-T*.56,-2.1)]))
    u=unary_union(g); lim=(-1.6,11.2) if ch in '()/|$KXQR' else (-.72,10.72)
    return u.intersection(box(-9,min(lim[0],-2.2 if ch==',' else 9),20,lim[1]))
ACENTO=dict(zip('ÁÉÍÓÚ','AEIOU'))|{}
def comp(ch):
    base,ac={**{c:(b,'´') for c,b in zip('ÁÉÍÓÚ','AEIOU')},**{'À':('A','`'),'Â':('A','^'),'Ê':('E','^'),'Ô':('O','^'),'Ã':('A','~'),'Õ':('O','~'),'Ñ':('N','~')}}[ch]; g=forma(base); a=traco(AC[ac],T*.86); cx=(g.bounds[0]+g.bounds[2])/2; return unary_union([g,translate(a,cx-1.75,0)])
letras={c:forma(c) for c in {**G,**PT}}; letras.update({c:comp(c) for c in 'ÁÉÍÓÚÀÂÊÔÃÕÑ'}); letras['Ç']=unary_union([letras['C'],Polygon([(1.5,-.3),(2.3,-.3),(1.7,-2.4),(.7,-2.4)])]); 
def glifo(g):
    p=TTGlyphPen(None)
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type!='Polygon' or q.area<.02: continue
        for i,r in enumerate([q.exterior]+list(q.interiors)):
            c=[(round(x*U),round(y*U)) for x,y in r.simplify(.004).coords[:-1]]; ccw=r.is_ccw
            if (i==0 and ccw) or (i>0 and not ccw): c=c[::-1]
            p.moveTo(c[0]); [p.lineTo(z) for z in c[1:]]; p.closePath()
    return p.glyph()
def gera():
    ordem=['.notdef','space','nbsp']; cmap={32:'space',160:'nbsp'}; gl={'.notdef':TTGlyphPen(None).glyph(),'space':TTGlyphPen(None).glyph(),'nbsp':TTGlyphPen(None).glyph()}; mt={'.notdef':(300,0),'space':(int(2.5*U),0),'nbsp':(int(2.5*U),0)}; L=.62
    for c,g in letras.items():
        n='u%04X'%ord(c); x0,_,x1,_=g.bounds; a=L; 
        if c in '0123456789': adv=W+T+2*L; g=translate(g,(adv-(x1-x0))/2-x0 if c in '1' else L-x0)
        else: adv=x1-x0+2*a; g=translate(g,a-x0)
        gl[n]=glifo(g); mt[n]=(round(adv*U),0); ordem.append(n); cmap[ord(c)]=n
        lo=c.lower()
        if len(lo)==1 and lo!=c: cmap[ord(lo)]=n
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(ordem); fb.setupCharacterMap(cmap); fb.setupGlyf(gl); gs=fb.font['glyf']; fb.setupHorizontalMetrics({k:(v[0],gs[k].xMin if hasattr(gs[k],'xMin') else 0) for k,v in mt.items()}); fb.setupHorizontalHeader(ascent=960,descent=-170)
    fb.setupNameTable(dict(copyright='Asen Studios, 2026. Desenho original.',familyName='Meio-Fio',styleName='Regular',uniqueFontIdentifier='MeioFio-1',fullName='Meio-Fio',version='Version 1.0',psName='MeioFio-Regular',licenseDescription='SIL Open Font License 1.1',licenseInfoURL='https://openfontlicense.org')); fb.setupOS2(sTypoAscender=960,sTypoDescender=-170,usWinAscent=1000,usWinDescent=180,sCapHeight=740,sxHeight=740,usWeightClass=700); fb.setupPost()
    # par que abre buraco
    k={('A','V'):-.5,('V','A'):-.5,('L','T'):-1,('L','Y'):-.8,('L','V'):-.7,('T','A'):-.5,('P','A'):-.7,('F','A'):-.6,('T','.'):-1,('P','.'):-1.2,('F','.'):-1,('Y','A'):-.4,('L','Ç'):0}
    from fontTools.feaLib.builder import addOpenTypeFeaturesFromString as fea
    fea(fb.font,'feature kern {\n'+'\n'.join(f"pos u{ord(a):04X} u{ord(b):04X} {round(v*U)};" for (a,b),v in k.items() if v)+'\n} kern;'); os.makedirs(SAI,exist_ok=True); fb.save(SAI+'/meio-fio.ttf'); f=TTFont(SAI+'/meio-fio.ttf'); f.flavor='woff2'; f.save(SAI+'/meio-fio.woff2')
gera(); print(len(letras),'letras',os.path.getsize(SAI+'/meio-fio.woff2'),'bytes')
