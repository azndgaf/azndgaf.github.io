# EMPENA: letra nossa. Regra: rolo de tinta em pe, haste larga e barra fina; tudo que era deitado sobe a ladeira; ponta cortada em lasca.
# Nada tirado de fonte nem de assinatura de ninguem. Maiuscula e minuscula sao dois desenhos da mesma letra, para nada repetir.
import numpy as np,math,sys
from shapely.geometry import Polygon,MultiPoint
from shapely.ops import unary_union
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.t2CharStringPen import T2CharStringPen
W,TH=94.,46.; H=1000
A_={ # letra: (largura, [tracos]) ; x no eixo do rolo
'A':(300,[[(0,0),(150,1000),(300,0)],[(-28,262),(338,372)]]),
'B':(285,[[(20,1000),(20,0)],[(20,1000),(268,792),(52,560),(285,262),(20,0)]]),
'C':(285,[[(285,800),(158,1000),(10,752),(10,240),(150,0),(292,178)]]),
'D':(290,[[(20,1000),(20,0)],[(20,1000),(285,712),(285,288),(20,0)]]),
'E':(270,[[(20,1000),(20,0)],[(20,922),(282,1000)],[(20,492),(236,557)],[(20,24),(288,104)]]),
'F':(262,[[(20,1000),(20,0)],[(20,922),(284,1001)],[(20,492),(236,557)]]),
'G':(295,[[(285,800),(158,1000),(10,752),(10,240),(150,0),(290,212),(290,470)],[(138,424),(330,482)]]),
'H':(290,[[(10,1000),(10,0)],[(285,1000),(285,0)],[(-26,424),(326,530)]]),
'I':(40,[[(20,1000),(20,0)]]),
'J':(235,[[(228,1000),(228,218),(112,0),(-12,176)],[(96,944),(284,1000)]]),
'K':(290,[[(20,1000),(20,0)],[(282,1000),(48,496),(292,0)]]),
'L':(250,[[(20,1000),(20,0)],[(20,24),(276,100)]]),
'M':(390,[[(0,0),(28,1000),(195,400),(362,1000),(390,0)]]),
'N':(290,[[(10,0),(10,1000),(280,0),(280,1000)]]),
'O':(290,[[(145,1000),(5,742),(5,258),(145,0),(285,258),(285,742),(145,1000)]]),
'P':(280,[[(20,1000),(20,0)],[(20,1000),(278,776),(262,574),(20,430)]]),
'Q':(300,[[(145,1000),(5,742),(5,258),(145,0),(285,258),(285,742),(145,1000)],[(196,250),(330,-130)]]),
'R':(292,[[(20,1000),(20,0)],[(20,1000),(276,784),(258,588),(20,452)],[(112,500),(292,0)]]),
'S':(285,[[(285,812),(152,1000),(6,790),(26,626),(262,404),(276,204),(132,0),(-14,166)]]),
'T':(300,[[(150,985),(150,0)],[(-38,918),(342,1032)]]),
'U':(290,[[(5,1000),(5,240),(145,0),(285,240),(285,1000)]]),
'V':(300,[[(0,1000),(150,0),(300,1000)]]),
'W':(410,[[(0,1000),(92,0),(205,610),(318,0),(410,1000)]]),
'X':(300,[[(0,1000),(300,0)],[(300,1000),(0,0)]]),
'Y':(300,[[(0,1000),(150,498),(300,1000)],[(150,498),(150,0)]]),
'Z':(295,[[(-6,918),(288,1004),(6,18),(304,108)]]),
'0':(280,[[(140,1000),(5,742),(5,258),(140,0),(275,258),(275,742),(140,1000)],[(78,392),(204,612)]]),
'1':(140,[[(-14,792),(112,1000),(112,0)]]),
'2':(280,[[(-4,800),(138,1000),(272,770),(262,610),(4,18),(296,106)]]),
'3':(270,[[(0,920),(268,1000),(104,596),(268,318),(132,0),(-10,150)]]),
'4':(300,[[(182,1000),(-6,330),(332,432)],[(216,640),(216,0)]]),
'5':(275,[[(276,1000),(30,926),(26,556),(262,436),(262,220),(124,0),(-10,140)]]),
'6':(280,[[(232,1000),(8,520),(8,238),(140,0),(272,238),(262,452),(20,378)]]),
'7':(280,[[(-14,914),(284,1002),(92,0)]]),
'8':(270,[[(138,1000),(16,800),(262,262),(136,0),(8,250),(258,790),(138,1000)]]),
'9':(280,[[(48,0),(272,480),(272,762),(140,1000),(8,762),(18,548),(260,622)]]),
}
B_={ # segundo desenho
'A':(290,[[(6,0),(34,884),(252,1000),(284,0)],[(-30,360),(322,466)]]),
'E':(280,[[(284,846),(150,1000),(12,768),(12,238),(148,0),(292,152)],[(-28,476),(258,562)]]),
'O':(280,[[(28,888),(252,1000),(276,128),(6,0),(28,888)]]),
'S':(280,[[(282,926),(14,1000),(18,592),(268,446),(256,0),(-14,92)]]),
'R':(290,[[(20,1000),(20,0)],[(-30,922),(270,1010),(262,612),(20,500)],[(96,536),(196,300),(298,0)]]),
'T':(290,[[(145,985),(145,0)],[(-40,850),(24,934),(272,1008),(334,1096)]]),
'N':(285,[[(10,0),(10,1000)],[(-30,842),(268,1010),(276,0)]]),
'M':(400,[[(10,0),(10,1000)],[(-30,850),(204,980),(204,120)],[(204,900),(388,1008),(392,0)]]),
'I':(44,[[(34,1000),(12,0)]]),
'U':(285,[[(5,1000),(5,120),(278,0)],[(280,1000),(280,0)]]),
'D':(285,[[(14,1000),(14,0)],[(-34,922),(282,1012),(270,128),(-34,0)]]),
'C':(275,[[(284,930),(12,1000),(12,92),(290,0)]]),
'P':(280,[[(20,1000),(20,0)],[(-32,920),(274,1010),(264,602),(20,474)]]),
'Z':(290,[[(-14,914),(288,1002),(6,16),(302,106)],[(38,440),(250,560)]]),
'H':(290,[[(10,1000),(10,0)],[(-30,470),(278,596),(284,0)],[(284,1000),(284,700)]]),
'G':(290,[[(286,912),(12,1000),(12,92),(284,0),(284,432),(132,386)]]),
'Q':(290,[[(28,888),(252,1000),(276,128),(6,0),(28,888)],[(190,236),(330,-130)]]),
}
rng=np.random.default_rng(12)
def barra(a,b): return abs(b[1]-a[1])<.62*abs(b[0]-a[0])
def seg(a,b,w,t):
    P=[(a[0]+sx*w/2,a[1]+sy*t/2) for sx in(-1,1) for sy in(-1,1)]+[(b[0]+sx*w/2,b[1]+sy*t/2) for sx in(-1,1) for sy in(-1,1)]; return MultiPoint(P).convex_hull
def traco(a,b,ini,fim,w,t):      # barra deitada: rolo de lado, fino, com a ponta cortada em bico
    s=1 if b[0]>a[0] else -1; m=(b[1]-a[1])/(b[0]-a[0]); h=t/2*math.sqrt(1+m*m); xa=a[0]-s*w/2; xb=b[0]+s*w/2; f=lambda x:a[1]+m*(x-a[0]); ea,eb=(44 if ini else 0),(44 if fim else 0)
    P=[(xa,f(xa)-h),(xb+s*eb*.1,f(xb)-h),(xb+s*eb,f(xb+s*eb)+h),(xa+s*ea*.1,f(xa)+h)] if s>0 else [(xa,f(xa)+h),(xb,f(xb)+h),(xb+s*eb,f(xb+s*eb)-h),(xa,f(xa)-h)]
    if ini and s>0: P[0]=(xa-ea,f(xa-ea)-h)
    return Polygon(P).buffer(0)
def lasca(p,q,w):
    d=np.array(p,float)-np.array(q,float); L=np.hypot(*d)
    if abs(d[1])<1.5*abs(d[0]): return None
    s=1 if d[1]>0 else -1; x,y=p; k=min(1,L/260); u=d[0]/d[1]; g=lambda px,dy:(px+u*dy,y+dy)
    if s>0: return Polygon([g(x-w/2-34*k,66*k),g(x+w/2,TH/2-6),g(x+w/2,-90*k),g(x-w/2,-150*k)]).buffer(0)
    return Polygon([g(x+w/2,-78*k),g(x-w/2,2),g(x-w/2,120*k),g(x+w/2,120*k)]).buffer(0)
def desenha(tr,w=W,t=TH,tremor=0.):
    R=[]
    for l in tr:
        l=[(x+rng.normal(0,tremor),y+rng.normal(0,tremor*1.4)) for x,y in l]
        if tr and len(l)>2 and np.hypot(l[0][0]-l[-1][0],l[0][1]-l[-1][1])<30: l[-1]=l[0]; fe=True
        else: fe=False
        n=len(l)-1
        for z,(a,b) in enumerate(zip(l[:-1],l[1:])): R.append(traco(a,b,z==0 and not fe,z==n-1 and not fe,w,t) if barra(a,b) and n==1 else seg(a,b,w,t))
        if not fe: R+= [v for v in(lasca(l[0],l[1],w),lasca(l[-1],l[-2],w)) if v is not None]
    g=unary_union([r.buffer(0) for r in R]); g=g.buffer(5,join_style=2).buffer(-5,join_style=2); return g.simplify(1.2)
AC={'acute':[[(-10,0),(96,118)]],'grave':[[(-96,118),(10,0)]],'circ':[[(-104,0),(0,112),(104,16)]],'tilde':[[(-124,4),(-40,86),(44,18),(128,104)]],'ced':[[(0,40),(28,-96),(-58,-150)]]}
COMP={'Á':('A','acute'),'À':('A','grave'),'Â':('A','circ'),'Ã':('A','tilde'),'É':('E','acute'),'Ê':('E','circ'),'Í':('I','acute'),'Ó':('O','acute'),'Ô':('O','circ'),'Õ':('O','tilde'),'Ú':('U','acute'),'Ç':('C','ced')}
PT={'.':(70,[[(35,96),(35,0)]]),',':(80,[[(52,96),(30,-120)]]),':':(70,[[(35,560),(35,464)],[(35,96),(35,0)]]),'!':(60,[[(30,1000),(30,300)],[(30,96),(30,0)]]),'?':(270,[[(-4,800),(138,1000),(272,776),(134,520),(134,300)],[(134,96),(134,0)]]),'-':(220,[[(0,420),(220,486)]]),'“':(170,[[(30,1010),(0,800)],[(150,1010),(120,800)]]),'”':(170,[[(50,1010),(20,800)],[(170,1010),(140,800)]]),'"':(150,[[(20,1010),(20,800)],[(130,1010),(130,800)]]),"'":(40,[[(20,1010),(20,800)]]),'’':(50,[[(40,1010),(10,800)]]),'/':(260,[[(0,-60),(260,1060)]]),'(':(150,[[(140,1060),(10,760),(10,220),(140,-80)]]),')':(150,[[(10,1060),(140,760),(140,220),(10,-80)]])}
if __name__=='__main__':
    G={}; adv={}; cm={}; ES=78
    def bota(n,u,larg,geo): G[n]=geo; adv[n]=int(larg+W+ES); cm[u]=n
    for c,(l,t) in A_.items(): bota('g%04X'%ord(c),ord(c),l,desenha(t))
    for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        l,t=B_.get(c) or A_[c]; bota('g%04X'%ord(c.lower()),ord(c.lower()),l,desenha(t,tremor=0 if c in B_ else 15))
    for c,(bc,ac) in COMP.items():
        for low in(0,1):
            l,t=(B_.get(bc) or A_[bc]) if low else A_[bc]; mx=l/2; g=desenha(t); a=desenha([[(mx+x,(1085 if ac!='ced' else 0)+y) for x,y in q] for q in AC[ac]],w=72,t=40); cc=c.lower() if low else c; bota('g%04X'%ord(cc),ord(cc),l,g.union(a))
    for c,(l,t) in PT.items(): bota('g%04X'%ord(c),ord(c),l,desenha(t,w=86))
    bota('gx','x' and 0x2013,300,desenha([[(0,420),(300,510)]])); 
    ordem=['.notdef','space']+list(G); fb=FontBuilder(1000,isTTF=False); fb.setupGlyphOrder(ordem); cm[32]='space'; fb.setupCharacterMap(cm); cs={}; met={}
    def ch(g,wd):
        pen=T2CharStringPen(wd,None)
        for p in getattr(g,'geoms',[g]):
            for r,ccw in [(p.exterior,True)]+[(i,False) for i in p.interiors]:
                q=list(r.coords)[:-1]; ar=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1])); q=q if (ar>0)==ccw else q[::-1]; q=[(int(round((x+W/2+ES/2)*.72)),int(round(y*.72))) for x,y in q]; pen.moveTo(q[0]); [pen.lineTo(v) for v in q[1:]]; pen.closePath()
        return pen.getCharString()
    from shapely.geometry import box
    cs['.notdef']=ch(box(0,0,200,900),288); met['.notdef']=(288,0); cs['space']=ch(Polygon(),1) if False else T2CharStringPen(150,None).getCharString(); met['space']=(165,0)
    for n,g in G.items(): a=int(adv[n]*.72); cs[n]=ch(g,a); met[n]=(a,0)
    fb.setupCFF('Empena-Rolo',{'FullName':'Empena Rolo'},cs,{}); fb.setupHorizontalMetrics(met); fb.setupHorizontalHeader(ascent=930,descent=-180); fb.setupNameTable(dict(familyName='Empena Rolo',styleName='Regular',uniqueFontIdentifier='AsenStudios:EmpenaRolo:2026',fullName='Empena Rolo',psName='Empena-Rolo',version='Version 0.1',copyright='Copyright 2026 Asen Studios',licenseDescription='SIL Open Font License 1.1',licenseInfoURL='https://openfontlicense.org')); fb.setupOS2(sTypoAscender=930,sTypoDescender=-180,usWinAscent=1000,usWinDescent=220,sCapHeight=720,sxHeight=720); fb.setupPost(); fb.save('empena-rolo.otf')
    from fontTools.ttLib import TTFont
    f=TTFont('empena-rolo.otf'); 
    try: f.flavor='woff2'; f.save('empena-rolo.woff2')
    except Exception as e: print('sem woff2',e); f.flavor='woff'; f.save('empena-rolo.woff')
    print('letras',len(G))
