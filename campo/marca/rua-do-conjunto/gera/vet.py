# letra vira contorno: nenhum SVG daqui depende de fonte instalada
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import functools
LET='/home/claude/repo/campo/marca/letras/'
@functools.lru_cache(None)
def _f(f): t=TTFont(LET+(f if f.split('-')[-1] in('normal','italic') else f+'-normal')+'.ttf');return t,t.getGlyphSet(),t.getBestCmap()
def cam(t,f,h,x=0,y=0,al='m',cor='#000',esp=0,maxw=None,ex=''):
    """h = altura da maiúscula; y = linha de base; al = e, m, d"""
    T,G,C=_f(f);bp=BoundsPen(G);G[C[ord('H')]].draw(bp);cap=bp.bounds[3];k=h/cap;w=0;P=[]
    for ch in t:
        g=C.get(ord(ch));
        if g is None: raise SystemExit(f'{f} não tem {ch!r}')
        P.append((g,w));w+=G[g].width+esp*cap
    w-=esp*cap
    if maxw and w*k>maxw: k=maxw/w
    x0=x-{'e':0,'m':w*k/2,'d':w*k}[al];s=SVGPathPen(G,lambda v:f'{v:.2f}'.rstrip('0').rstrip('.'))
    for g,a in P: G[g].draw(TransformPen(s,(k,0,0,-k,x0+a*k,y)))
    return f'<path d="{s.getCommands()}" fill="{cor}" {ex}/>'
def svg(w,h,c,fundo=None): return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'+(f'<rect width="{w}" height="{h}" fill="{fundo}"/>' if fundo else '')+c+'</svg>'
def g(c,x=0,y=0,e=1,r=0,ex=''): return f'<g transform="translate({x} {y}) scale({e}) rotate({r})" {ex}>{c}</g>'
