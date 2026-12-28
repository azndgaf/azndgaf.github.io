"""Texto vira contorno fechado, em milímetros (y para cima, linha de base em y=0).
Cada estilo parte de uma fonte OFL e recebe desenho nosso: largura, peso, inclinação, canto, barra."""
import os, math
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon, box, LineString, Point
from shapely.ops import unary_union
from shapely import affinity as af
AQUI=os.path.dirname(os.path.abspath(__file__)); PASTA=os.path.join(AQUI,'..','letras')
# f=fonte, sx=largura, peso=engrossa (fração da altura), incl=graus, esp=espaço entre letras (fração da altura),
# canto='vivo'|'chanfro'|'redondo', raio=fração da altura
E={
 # Doppelgänger
 'dop-70':dict(f='damion-400-normal',peso=.016,desc='cursiva de caneta grossa, inclinada, letras emendadas numa peça só'),
 'dop-80':dict(f='goldman-400-normal',sx=1.06,peso=.012,esp=.05,canto='chanfro',raio=.05,desc='caixa larga, quinas cortadas a 45 graus'),
 'dop-90':dict(f='exo-2-700-italic',sx=1.08,esp=.03,desc='itálica de ombro redondo, fim dos anos 90'),
 'dop-00':dict(f='saira-600-normal',sx=1.12,peso=.008,esp=.05,canto='redondo',raio=.035,desc='reta, larga, ponta amaciada'),
 'dop-10':dict(f='encode-sans-expanded-700-normal',sx=1.02,esp=.05,desc='reta, aberta, traço constante'),
 'dop-20':dict(f='sora-600-normal',sx=1.12,esp=.42,desc='maiúsculas soltas, bem espaçadas, atravessando a tampa'),
 'dop-sg':dict(f='goldman-700-normal',sx=1.02,incl=9,esp=.03,canto='chanfro',raio=.03,desc='sigla esportiva inclinada 9 graus, quinas cortadas'),
 # Fiasco
 'fia-70':dict(f='righteous-400-normal',sx=1.05,esp=.04,desc='redonda e cheia, cara de eletrodoméstico dos anos 70'),
 'fia-00':dict(f='titillium-web-700-italic',sx=1.12,peso=.006,esp=.03,canto='redondo',raio=.03,desc='itálica leve, ponta macia'),
 'fia-20':dict(f='russo-one-400-normal',sx=1.08,esp=.10,canto='chanfro',raio=.03,desc='bloco de estampo, pensado para a chapa'),
 'fia-ap':dict(f='blinker-700-normal',sx=1.10,esp=.06,desc='reta e estreita, para versão e motor'),
 # Kaassouffle
 'kaa-70':dict(f='molle-400-italic',sx=1.04,desc='pincel deitado, com a barra que emenda a palavra'),
 'kaa-80':dict(f='michroma-400-normal',peso=.022,esp=.06,desc='larguíssima, traço fino por igual'),
 'kaa-90':dict(f='kanit-700-italic',sx=1.10,esp=.02,canto='redondo',raio=.03,desc='itálica forte, cantos amassados'),
 'kaa-10':dict(f='varela-round-400-normal',sx=1.10,peso=.028,esp=.06,desc='redonda como a meia-lua da marca'),
 'kaa-sg':dict(f='bevan-400-normal',sx=1.05,esp=.02,desc='serifa grossa de placa de motor'),
 # Vau
 'vau-90':dict(f='playfair-display-700-italic',sx=1.08,peso=.028,esp=.06,desc='itálica com serifa, carro de chofer'),
 'vau-00':dict(f='sansita-700-italic',sx=1.10,esp=.02,desc='itálica ondulada, só a primeira letra maiúscula'),
 # Kazan
 'kaz-10':dict(f='oxanium-700-normal',sx=1.22,esp=.10,desc='larga, oitavada, traço reto'),
 # Origami
 'ori-20':dict(f='chakra-petch-600-normal',sx=1.18,peso=.010,esp=.16,canto='vivo',desc='quina dobrada: todo canto é um corte reto'),
 # Myownnight
 'myo-10':dict(f='red-hat-display-800-normal',sx=1.12,esp=.02,desc='algarismo redondo e largo, de número de porta'),
 'myo-20':dict(f='lexend-giga-600-normal',sx=1.0,esp=.30,desc='maiúsculas largas, soltas na tampa'),
 # Perrengue
 'per-10':dict(f='rajdhani-700-normal',sx=1.30,peso=.012,esp=.08,canto='chanfro',raio=.03,desc='retangular, quina de chapa cortada'),
 # Méquetrèfe
 'meq-10':dict(f='josefin-sans-700-normal',sx=1.08,esp=.10,desc='geométrica magra, bem francesa'),
 'meq-20':dict(f='urbanist-700-normal',sx=1.18,esp=.22,desc='geométrica larga e espaçada'),
 # Tomada
 'tom-20':dict(f='electrolize-400-normal',sx=1.20,peso=.022,esp=.20,desc='traço de circuito, cantos arredondados'),
 # Überpreis
 'ube-00':dict(f='aldrich-400-normal',sx=1.05,peso=.014,esp=.04,desc='algarismo técnico, traço fino'),
 # Missô
 'mis-90':dict(f='sarpanch-700-normal',sx=1.05,incl=11,esp=.04,canto='chanfro',raio=.02,desc='larga, inclinada 11 graus, serifa cortada'),
 'mis-sg':dict(f='tomorrow-700-italic',sx=1.12,peso=.02,esp=.0,canto='chanfro',raio=.02,desc='sigla de pista: bloco itálico com cortes retos'),
 # adesivos de série especial
 'ade-80':dict(f='righteous-400-normal',sx=1.20,esp=.06,desc='adesivo dos anos 80, redondo e largo'),
 'ade-00':dict(f='fugaz-one-400-normal',sx=1.05,esp=.0,desc='adesivo itálico de vinil recortado'),
}
_C={}
def _fonte(f):
    if f not in _C:
        p=os.path.join(PASTA,f+'.ttf'); t=TTFont(p); _C[f]=(t,t.getGlyphSet(),hb.Font(hb.Face(hb.Blob.from_file_path(p))),t['head'].unitsPerEm)
    return _C[f]
def _achata(rec,tol):
    out=[];cur=[]
    for op,a in rec:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op in('qCurveTo','curveTo'):
            if op=='qCurveTo':
                if a[-1] is None:   # contorno só com pontos de controle
                    a=list(a[:-1]); i0=((a[-1][0]+a[0][0])/2,(a[-1][1]+a[0][1])/2); cur=[i0]; a=a+[i0]
                P=[cur[-1]]+list(a); segs=[]; on=P[0]
                for i in range(1,len(P)-1):
                    c=P[i]; n=P[i+1] if i==len(P)-2 else ((c[0]+P[i+1][0])/2,(c[1]+P[i+1][1])/2); segs.append((on,c,n)); on=n
            else: segs=[(cur[-1],*a)]
            for s in segs:
                L=sum(math.dist(s[i],s[i+1]) for i in range(len(s)-1)); n=max(2,min(24,int(math.sqrt(L/tol)*.9)+1))
                for k in range(1,n+1):
                    t=k/n;u=1-t
                    cur.append(tuple(u*u*s[0][j]+2*u*t*s[1][j]+t*t*s[2][j] for j in(0,1)) if len(s)==3 else tuple(u**3*s[0][j]+3*u*u*t*s[1][j]+3*u*t*t*s[2][j]+t**3*s[3][j] for j in(0,1)))
        elif op in('closePath','endPath'):
            if len(cur)>2: out.append(cur)
            cur=[]
    return out
def _area(c): return sum(c[i-1][0]*c[i][1]-c[i][0]*c[i-1][1] for i in range(len(c)))/2
def _glifo(gs,nome,tol):
    pen=DecomposingRecordingPen(gs); gs[nome].draw(pen); cs=_achata(pen.value,tol)
    if not cs: return Polygon()
    s=math.copysign(1,_area(max(cs,key=lambda c:abs(_area(c)))))
    pos=unary_union([Polygon(c).buffer(0) for c in cs if _area(c)*s>0]); neg=[Polygon(c).buffer(0) for c in cs if _area(c)*s<0]
    fora=[n for n in neg if not n.is_empty and not pos.intersects(n.representative_point())]   # acento desenhado ao contrário: é cheio, não é furo
    neg=[n for n in neg if n not in fora]
    if neg: pos=pos.difference(unary_union(neg))
    return unary_union([pos,*fora]) if fora else pos
def _cap(f):
    t,gs,_,_=_fonte(f); return _glifo(gs,t.getBestCmap()[ord('H')],2).bounds[3]
def escreve(partes,estilo,altura):
    """partes: texto ou [(texto,camada)]. Devolve {camada: geometria}. altura = altura da maiúscula em mm."""
    if isinstance(partes,str): partes=[(partes,'letra')]
    e=E[estilo]; t,gs,hf,upm=_fonte(e['f']); k=altura/_cap(e['f']); txt=''.join(p for p,_ in partes); dono=[c for p,c in partes for _ in p]
    b=hb.Buffer(); b.add_str(txt); b.guess_segment_properties(); hb.shape(hf,b,{'kern':True,'liga':True,'calt':True})
    x=0; sai={}; esp=e.get('esp',0)*altura/k
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        g=_glifo(gs,t.getGlyphName(i.codepoint),upm*.0012); 
        if not g.is_empty: sai.setdefault(dono[i.cluster],[]).append(af.translate(g,x+p.x_offset,p.y_offset))
        x+=p.x_advance+esp
    r={}
    for c,gg in sai.items():
        g=af.scale(unary_union(gg),k*e.get('sx',1),k,origin=(0,0))
        if e.get('incl'): g=af.affine_transform(g,[1,math.tan(math.radians(e['incl'])),0,1,0,0])
        pe=e.get('peso',0)+max(0,20-altura)*.003   # letra pequena engrossa, senão quebra no molde
        if pe: g=g.buffer(pe*altura,join_style='mitre',mitre_limit=3)
        q=e.get('raio',0)*altura
        if e.get('canto')=='redondo': g=g.buffer(-q*.6).buffer(q*1.2).buffer(-q*.6)
        if e.get('canto')=='chanfro': g=g.buffer(-q,join_style='mitre').buffer(q,join_style='bevel')
        r[c]=g.simplify(altura*.0016)
    m=min(g.bounds[0] for g in r.values()); return {c:af.translate(g,-m,0) for c,g in r.items()}
def caixa(d): 
    B=[g.bounds for g in d.values()]; return min(b[0] for b in B),min(b[1] for b in B),max(b[2] for b in B),max(b[3] for b in B)
def junta(*ds,dx=None):
    r={}
    for d in ds:
        for c,g in d.items(): r[c]=unary_union([r[c],g]) if c in r else g
    return r
def move(d,dx,dy): return {c:af.translate(g,dx,dy) for c,g in d.items()}
def barra(d,esp,y=0,sobra=(0,0),camada='letra'):
    """emenda a palavra numa peça só: barra na linha de base"""
    a=caixa(d); return junta(d,{camada:box(a[0]-sobra[0],y-esp/2,a[2]+sobra[1],y+esp/2).buffer(esp*.2).buffer(-esp*.2)})
def placa(d,mx,my,canto='chanfro',raio=3,moldura=0,cor_moldura='moldura'):
    """chapinha de fundo atrás da letra, com moldura opcional"""
    a=caixa(d); q=box(a[0]-mx,a[1]-my,a[2]+mx,a[3]+my); q=q.buffer(-raio,join_style='mitre').buffer(raio,join_style='bevel' if canto=='chanfro' else 'round')
    r={'base':q}; 
    if moldura: r[cor_moldura]=q.difference(q.buffer(-moldura,join_style='mitre'))
    r.update(d); return r
def traco_min(g):
    return min(_traco(p) for p in getattr(g,"geoms",[g]))
def _traco(g):
    """menor traço da letra: maior abertura que não come mais de 1,2% da área nem solta pedaço"""
    lo,hi=0,20; n=len(getattr(g,'geoms',[g]))
    for _ in range(16):
        m=(lo+hi)/2; h=g.buffer(-m/2)
        ok=not h.is_empty and len(getattr(h,'geoms',[h]))<=n and h.buffer(m/2*1.02).intersection(g).area>.975*g.area
        lo,hi=(m,hi) if ok else (lo,m)
    return round(lo,2)
def d_svg(g,ox=0,oy=0):
    out=[]
    for p in getattr(g,'geoms',[g]):
        for a in [p.exterior,*p.interiors]:
            c=list(a.coords)[:-1]; out.append('M'+'L'.join(f'{x+ox:.2f} {oy-y:.2f}' for x,y in c)+'Z')
    return ''.join(out)
