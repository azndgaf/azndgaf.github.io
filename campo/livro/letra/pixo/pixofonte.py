# A letra de pixo aprovada (31/12), como fonte. Maiuscula e minuscula sao a mesma letra riscada duas vezes, com mao diferente.
import numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
import pixo; P=pixo.P
P.update({'W':(470,[[(0,1030),(70,-30)],[(58,-30),(235,660)],[(235,660),(412,-30)],[(400,-30),(470,1030)],['t',(0,1030),(-85,970)],['t',(470,1030),(555,972)]]),'Y':(350,[[(0,1030),(180,440)],[(350,1030),(168,440)],[(175,470),(172,-40)],['t',(0,1030),(-85,972)],['t',(350,1030),(435,975)]]),
'0':(330,[[(170,1035),(15,620),(160,-20)],[(150,1035),(320,600),(172,-20)],[(90,380),(240,620)]]),'2':(330,[[(-10,800),(150,1020),(310,770),(10,10)],[(-10,10),(350,68)]]),'3':(320,[[(-10,950),(310,1000)],[(300,995),(110,590)],[(100,600),(310,300),(140,-20),(-15,150)]]),'4':(350,[[(230,1030),(0,330)],[(-20,320),(380,372)],[(255,620),(250,-40)]]),'5':(320,[[(320,1000),(30,950)],[(40,970),(20,560)],[(20,570),(310,400),(290,180),(130,-20),(-20,130)]]),'6':(330,[[(280,1030),(20,480),(30,190),(160,-20),(320,200),(300,430),(30,380)]]),'7':(330,[[(-20,940),(340,1000)],[(330,995),(90,-40)]]),'8':(320,[[(160,1030),(10,790),(310,250),(155,-20),(0,240),(300,800),(150,1030)]]),'9':(330,[[(40,-30),(300,520),(300,800),(160,1020),(10,800),(30,580),(300,640)]]),
'.':(30,[[(15,70),(15,-10)]]),',':(50,[[(40,70),(5,-120)]]),':':(30,[[(15,520),(15,440)],[(15,70),(15,-10)]]),'!':(40,[[(20,1030),(16,300)],[(18,70),(18,-10)]]),'?':(300,[[(-10,800),(140,1020),(290,790),(130,500),(130,280)],[(130,70),(130,-10)]]),'-':(200,[[(0,440),(200,480)]]),'“':(150,[[(20,1050),(0,880)],[(150,1050),(130,880)]]),'”':(150,[[(20,1050),(0,880)],[(150,1050),(130,880)]]),"'":(20,[[(20,1050),(0,880)]]),'(':(110,[[(110,1080),(0,700),(0,300),(110,-80)]]),')':(110,[[(0,1080),(110,700),(110,300),(0,-80)]])})
AC={'´':lambda l:[[(l*.45,1130),(l*.80,1330)]],'`':lambda l:[[(l*.15,1330),(l*.5,1130)]],'^':lambda l:[[(l*.12,1130),(l*.5,1290)],[(l*.48,1290),(l*.9,1130)]],'~':lambda l:[[(l*.12,1130),(l*.38,1225)],[(l*.36,1225),(l*.62,1140)],[(l*.60,1140),(l*.88,1250)]],'¸':lambda l:[[(l*.55,-40),(l*.4,-190)]]}
CO={'Á':'A´','À':'A`','Â':'A^','Ã':'A~','É':'E´','Ê':'E^','Í':'I´','Ó':'O´','Ô':'O^','Õ':'O~','Ú':'U´','Ç':'C¸'}; F=.72; LX=.84; W=88; ESP=128; G={}; cm={32:'space'}
def faz(ch,sem):
    b,a=(CO[ch][0],CO[ch][1]) if ch in CO else (ch,None); l,rs=P[b]; r=np.random.default_rng(sem); S=[]
    for q in rs+(AC[a](l) if a else []):
        t=q[0]=='t'; q=q[1:] if t else q
        for x,y in zip(q[:-1],q[1:]): po,_=pixo.risco(((x[0]*LX,x[1]),(y[0]*LX,y[1])),W*(.8 if t else 1),r,passa=0 if t else W*.2); S.append(Polygon(po).buffer(0))
    g=unary_union(S).buffer(1.5).buffer(-1.5).simplify(1.1); return g,l*LX
for i,ch in enumerate([c for c in P if len(c)==1 and c!='"']+list(CO)):
    for low in((0,1) if ch.isalpha() else (0,)): n=f'g{ord(ch):04X}'+('.b' if low else ''); G[n]=faz(ch,i*7+low*500+3); cm[ord(ch.lower() if low else ch)]=n
cm[ord('"')]=cm[ord('“')]; cm[0x2019]=cm[ord("'")]; cm[0x2013]=cm[ord('-')]; gl={}; me={'.notdef':(250,0),'space':(170,0)}
def pena(g):
    p=TTGlyphPen(None)
    for q in getattr(g,'geoms',[g]):
        if q.is_empty: continue
        for r,ext in [(q.exterior,1)]+[(i,0) for i in q.interiors]:
            c=[(round((x+ESP/2)*F),round(y*F)) for x,y in list(r.coords)[:-1]]; ar=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(c,c[1:]+c[:1])); c=c if (ar<0)==bool(ext) else c[::-1]; p.moveTo(c[0]); [p.lineTo(v) for v in c[1:]]; p.closePath()
    return p.glyph()
gl['.notdef']=TTGlyphPen(None).glyph(); gl['space']=TTGlyphPen(None).glyph()
for n,(g,l) in G.items(): gl[n]=pena(g); me[n]=(round((l+ESP)*F),0)
fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(list(gl)); fb.setupCharacterMap(cm); fb.setupGlyf(gl); fb.setupHorizontalMetrics(me); fb.setupHorizontalHeader(ascent=930,descent=-180); fb.setupNameTable(dict(familyName='Empena Pixo',styleName='Regular',psName='EmpenaPixo-Regular',fullName='Empena Pixo',version='Version 3.0',copyright='Copyright 2026 Asen Studios',licenseDescription='SIL Open Font License 1.1',licenseInfoURL='https://openfontlicense.org')); fb.setupOS2(sTypoAscender=930,sTypoDescender=-180,usWinAscent=1020,usWinDescent=220,sCapHeight=720,sxHeight=720); fb.setupPost(); fb.save('empena-pixo.ttf'); f=TTFont('empena-pixo.ttf'); f.flavor='woff2'; f.save('empena-pixo.woff2'); print(len(G))
