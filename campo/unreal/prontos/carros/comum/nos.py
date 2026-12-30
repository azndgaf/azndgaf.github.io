"""Materiais de interior de carro em nós, para assar. Cada um tem grão, brilho que varia, uso onde a mão pega, pó em cima e encardido na fresta.
faz(nome) devolve o material. TOQUE: lugares onde a mão pega (x,y,z,raio), trocados por carro. A classe Nos é a do interiores/blender/base.py."""
import bpy,math
class Nos:
    def __init__(s, nome): s.m = bpy.data.materials.new(nome); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear(); s.b = s.n('BsdfPrincipled'); s.o = s.n('OutputMaterial'); s.liga(s.b.outputs[0], s.o.inputs[0]); s._c = {}
    def n(s, tp, **k): q = s.t.nodes.new('ShaderNode' + tp); [setattr(q, a, b) for a, b in k.items()]; return q
    def liga(s, a, b): s.t.links.new(a, b)
    def ent(s, soq, v):
        if v is None: return
        if hasattr(v, 'is_output'): s.liga(v, soq)
        else: soq.default_value = v if not (soq.type == 'RGBA' and isinstance(v, (int, float))) else (v, v, v, 1)
    def coord(s, q='Object'):
        if q not in s._c: s._c[q] = s.n('TexCoord').outputs[q]
        return s._c[q]
    def acaso(s): return s.n('ObjectInfo').outputs['Random']
    def geo(s, q): return s.n('NewGeometry').outputs[q]
    def mapa(s, v=None, e=(1, 1, 1), d=(0, 0, 0), g=(0, 0, 0)): q = s.n('Mapping'); s.ent(q.inputs[0], v or s.coord()); s.ent(q.inputs[1], d); q.inputs[2].default_value = g; q.inputs[3].default_value = e; return q.outputs[0]
    def por_peca(s, v=None, k=37.): c = s.n('CombineXYZ'); r = s.mat('MULTIPLY', s.acaso(), k); [s.liga(r, c.inputs[i]) for i in range(3)]; q = s.n('VectorMath', operation='ADD'); s.ent(q.inputs[0], v or s.coord()); s.liga(c.outputs[0], q.inputs[1]); return q.outputs[0]
    def ruido(s, e, v=None, d=4., r=.55, dist=0.): q = s.n('TexNoise'); s.ent(q.inputs['Vector'], v or s.coord()); q.inputs['Scale'].default_value = e; q.inputs['Detail'].default_value = d; q.inputs['Roughness'].default_value = r; q.inputs['Distortion'].default_value = dist; return q.outputs[0]
    def vor(s, e, v=None, tipo='F1', sai='Distance'): q = s.n('TexVoronoi', feature=tipo); s.ent(q.inputs['Vector'], v or s.coord()); q.inputs['Scale'].default_value = e; return q.outputs[sai]
    def mat(s, op, a, b=None, c=None): q = s.n('Math', operation=op); s.ent(q.inputs[0], a); s.ent(q.inputs[1], b); s.ent(q.inputs[2], c); return q.outputs[0]
    def faixa(s, x, a, b, c=0., d=1., liso=True): q = s.n('MapRange', interpolation_type='SMOOTHSTEP' if liso else 'LINEAR'); s.ent(q.inputs[0], x); [q.inputs[i + 1].__setattr__('default_value', v) for i, v in enumerate((a, b, c, d))]; return q.outputs[0]
    def mist(s, a, b, f, modo='MIX'): q = s.n('Mix', data_type='RGBA', blend_type=modo); s.ent(q.inputs[0], f); s.ent(q.inputs[6], a); s.ent(q.inputs[7], b); return q.outputs[2]
    def rampa(s, f, l): q = s.n('ValToRGB'); s.ent(q.inputs[0], f); e = q.color_ramp.elements; [e.new(.5) for _ in range(len(l) - 2)]; [(setattr(x, 'position', p), setattr(x, 'color', c)) for x, (p, c) in zip(e, l)]; return q.outputs[0]
    def eixo(s, v, i): q = s.n('SeparateXYZ'); s.ent(q.inputs[0], v); return q.outputs[i]
    def cor(s): return s.n('Attribute', attribute_name='Cor').outputs
    def relevo(s, h, dist, forca=1., nor=None): q = s.n('Bump'); q.inputs['Strength'].default_value = forca; q.inputs['Distance'].default_value = dist; s.ent(q.inputs['Height'], h); s.ent(q.inputs['Normal'], nor); return q.outputs[0]
    def fresta(s, d=.02, n=4): q = s.n('AmbientOcclusion', samples=n); q.inputs['Distance'].default_value = d; return q.outputs['AO']
    def img(s, arq, v=None): q = s.n('TexImage'); q.image = bpy.data.images.load(arq, check_existing=True); s.ent(q.inputs[0], v or s.coord('UV')); return q.outputs
    def fim(s, cor=None, rug=None, nor=None, **k):
        for a, v in {'Base Color': cor, 'Roughness': rug, 'Normal': nor, **{x.replace('_', ' '): y for x, y in k.items()}}.items(): v is not None and s.ent(s.b.inputs[a], v)
        return s.m

TOQUE=[]
def c3(*a): return (*a,1.)
class K(Nos):
    def soma(s,*x):
        r=x[0]
        for y in x[1:]: r=s.mat('ADD',r,y)
        return r
    def vezes(s,*x):
        r=x[0]
        for y in x[1:]: r=s.mat('MULTIPLY',r,y)
        return r
    def um(s,x): return s.mat('SUBTRACT',1.,x)
    def corta(s,x): q=s.n('Clamp'); s.ent(q.inputs[0],x); return q.outputs[0]
    def perto(s,p,r):
        q=s.n('VectorMath',operation='DISTANCE'); s.ent(q.inputs[0],s.coord()); q.inputs[1].default_value=p; return s.faixa(q.outputs['Value'],r*.35,r,1.,0.)
    def toque(s):
        r=None
        for x,y,z,a in TOQUE: d=s.perto((x,y,z),a); r=d if r is None else s.mat('MAXIMUM',r,d)
        return r if r is not None else 0.
    def cima(s,a=.45,b=.95): return s.faixa(s.eixo(s.geo('Normal'),2),a,b)
    def po(s,forca=.5):
        """pó: em cima, em manchas, com riscas de pano passado de lado e grãos soltos"""
        m=s.faixa(s.ruido(9,d=6,r=.6),.36,.66,.35,1.); pano=s.faixa(s.ruido(1.,s.mapa(e=(2.2,26,8),g=(0,0,.35)),d=4),.40,.62,.35,1.); gr=s.faixa(s.ruido(950,d=1),.66,.74); return s.corta(s.vezes(s.cima(),s.soma(s.vezes(m,pano,.62),s.vezes(gr,.6)),forca))
    def sujo(s,d=.007,forca=.8): return s.vezes(s.faixa(s.fresta(d,6),.35,.88,1.,0.),s.faixa(s.ruido(40,d=5),.3,.62,.35,1.),forca)
    def risco(s,e=1.,dens=.5):
        """riscos finos em três direções"""
        r=0.
        for i,(g,a) in enumerate(((.3,1.),(1.25,.8),(2.2,.6))): v=s.mapa(e=(7*e,420*e,60*e),d=(i*3.1,i*7.7,i),g=(.4*i,.2,g)); l=s.faixa(s.ruido(1.,v,d=2),.70,.745); l=s.vezes(l,s.faixa(s.ruido(16*e,s.mapa(d=(i*5.,2,1)),d=2),.60-.12*dens,.70),a); r=l if i==0 else s.mat('MAXIMUM',r,l)
        return r
PO=c3(.34,.30,.245); SUJO=c3(.075,.060,.046)
def plastico(nome,cor,rug,grao=820.,fundo=.00011,po=.5,claro=1.35,mole=True):
    s=K(nome); a=s.vor(grao,tipo='DISTANCE_TO_EDGE'); cel=s.faixa(a,.02,.30); f=s.ruido(grao*2.6,d=2); h=s.soma(s.vezes(cel,.8),s.vezes(f,.25)); t=s.toque(); us=s.corta(s.soma(s.vezes(t,.85),s.vezes(s.faixa(s.ruido(6,d=5),.52,.72),.18))); h=s.vezes(h,s.faixa(us,0,1,1.,.35)); r=s.risco(1.,.35); v=s.faixa(s.ruido(3.5,d=5),.3,.7,.90,1.12)
    base=s.mist(c3(*[x*.82 for x in cor]),c3(*[min(1,x*1.12) for x in cor]),cel); base=s.mist(base,c3(*[min(1,x*claro+.012) for x in cor]),s.vezes(r,.7)); p=s.po(po); j=s.sujo(); base=s.mist(base,SUJO,s.vezes(j,.55)); base=s.mist(base,PO,s.vezes(p,.55))
    rg=s.vezes(rug,v); rg=s.soma(rg,s.vezes(s.um(cel),.10),s.vezes(us,-rug*.42),s.vezes(r,-.10)); rg=s.corta(s.soma(rg,s.vezes(p,.30),s.vezes(j,.18))); n=s.relevo(s.soma(h,s.vezes(r,-.7)),fundo); return s.fim(base,rg,n,Specular_IOR_Level=.42)
def liso(nome,cor,rug,dedo=.5,met=0.,po=.4,risc=.5,claro=None,fundo=.00003,spec=.5):
    """plástico pintado, preto brilhante, cromo: dedo, risquinho, pó"""
    s=K(nome); d=s.vor(38,s.por_dist(),sai='Distance') if False else s.ruido(30,d=5); de=s.vezes(s.faixa(d,.46,.68),dedo); lin=s.faixa(s.ruido(1.,s.mapa(e=(1500,1500,300),g=(.3,.5,.6)),d=1),.45,.55); de=s.vezes(de,s.faixa(lin,0,1,.55,1.)); r=s.risco(1.6,risc); p=s.po(po); j=s.sujo(.005,.9); t=s.toque(); cl=claro or [min(1,x*2+.03) for x in cor]
    b=s.mist(c3(*cor),c3(*cl),s.vezes(r,.55)); b=s.mist(b,SUJO,s.vezes(j,.65)); b=s.mist(b,PO,s.vezes(p,.40)); rg=s.corta(s.soma(rug,s.vezes(de,.22),s.vezes(r,.18),s.vezes(p,.45),s.vezes(j,.35),s.vezes(t,.02 if rug<.2 else -rug*.35))); n=s.relevo(s.soma(s.vezes(r,-1.),s.vezes(s.ruido(1400,d=1),.12)),fundo); return s.fim(b,rg,n,Metallic=s.vezes(met,s.um(s.corta(s.soma(p,j)))) if met else 0.,Specular_IOR_Level=spec)
def tinta_prata(nome='friso'):
    """friso acetinado: tinta grafite com escovado fino de lado e quina roída"""
    s=K(nome); e=s.ruido(1.,s.mapa(e=(14,2600,2600)),d=3); r=s.risco(1.2,.7); p=s.po(.35); j=s.sujo(.006,.9); m=s.faixa(s.ruido(5,d=5),.4,.65); b=s.mist(c3(.115,.118,.122),c3(.185,.188,.192),s.faixa(e,.35,.65)); b=s.mist(b,c3(.34,.34,.34),s.vezes(r,.5)); b=s.mist(b,SUJO,s.vezes(j,.7)); b=s.mist(b,PO,s.vezes(p,.4)); rg=s.corta(s.soma(.33,s.vezes(s.faixa(e,.35,.65),.10),s.vezes(m,.10),s.vezes(p,.4),s.vezes(j,.3),s.vezes(r,-.05))); return s.fim(b,rg,s.relevo(s.soma(e,s.vezes(r,-1.5)),.00002),Metallic=s.vezes(.62,s.um(s.corta(s.soma(p,j)))))
def couro(nome='couro',cor=(.026,.025,.025),gasto=(),rasgo=(),grao=620.,liso_=.52):
    """couro com poro, ruga e uso: onde a mão pega fica liso e brilhante; onde pega mais, descasca"""
    s=K(nome); d=s.vor(grao,tipo='DISTANCE_TO_EDGE'); cel=s.faixa(d,.0,.26); d2=s.vor(grao*.42,s.mapa(d=(3,1,2)),'DISTANCE_TO_EDGE'); ruga=s.mist(1.,s.faixa(d2,.0,.10),s.faixa(s.ruido(20,d=3),.45,.7,.15,.6)); poro=s.faixa(s.ruido(grao*3.2,d=1),.30,.38)
    def lug(L):
        r=0.
        for i,(x,y,z,a) in enumerate(L): q=s.perto((x,y,z),a); r=q if i==0 else s.mat('MAXIMUM',r,q)
        return r
    g=s.corta(s.soma(s.vezes(lug(gasto),.95),s.vezes(s.faixa(s.ruido(14,d=5),.5,.75),.25))); ras=lug(rasgo); rs=s.vezes(s.faixa(s.soma(s.ruido(120,d=6,r=.66),s.vezes(ras,.20)),.715,.735),s.faixa(ras,.02,.2)); borda=s.vezes(s.faixa(s.soma(s.ruido(120,d=6,r=.66),s.vezes(ras,.20)),.69,.712),s.faixa(ras,.02,.2)); tr=s.vezes(s.faixa(s.vor(150,s.mapa(e=(1,1,2.2)),'DISTANCE_TO_EDGE'),.0,.035,1.,0.),s.faixa(ras,.0,.7),.8)
    b=s.mist(c3(*[x*.6 for x in cor]),c3(*[x*1.15 for x in cor]),cel); b=s.mist(b,c3(cor[0]*2.1+.012,cor[1]*1.9+.010,cor[2]*1.75+.008),s.vezes(g,.55)); b=s.mist(b,c3(.115,.098,.082),s.vezes(tr,.8)); b=s.mist(b,c3(.045,.038,.032),borda); b=s.mist(b,s.mist(c3(.20,.170,.140),c3(.30,.265,.225),s.ruido(420,d=3)),rs); j=s.sujo(.005,.7); b=s.mist(b,SUJO,s.vezes(j,.5)); p=s.po(.16); b=s.mist(b,PO,s.vezes(p,.4))
    rg=s.soma(liso_,s.vezes(s.um(cel),.12),s.vezes(g,-.24),s.vezes(s.faixa(s.ruido(22,d=4),.35,.7),.07),s.vezes(tr,.2)); rg=s.mist(rg,.88,rs); rg=s.corta(s.soma(rg,s.vezes(p,.3),s.vezes(j,.15))); h=s.soma(s.vezes(cel,.55,s.faixa(g,0,1,1.,.3)),s.vezes(ruga,.45),s.vezes(poro,.25),s.vezes(tr,-1.),s.vezes(rs,-1.8),s.vezes(borda,.5)); return s.fim(b,rg,s.relevo(h,.00016),Specular_IOR_Level=.45)
def fosco(nome,cor,rug,po=.3,ondas=0.):
    s=K(nome); p=s.po(po); j=s.sujo(.008,.8); h=s.ruido(900,d=2); b=s.mist(c3(*cor),SUJO,s.vezes(j,.5)); b=s.mist(b,PO,s.vezes(p,.5)); return s.fim(b,s.corta(s.soma(rug,s.vezes(s.faixa(s.ruido(18,d=4),.3,.7),.08),s.vezes(p,.12))),s.relevo(h,.00005),Specular_IOR_Level=.35)
def linha(nome='linha',cor=(.42,.42,.41)):
    s=K(nome); w=s.faixa(s.ruido(1.,s.mapa(e=(5200,1400,3000)),d=1),.4,.6); suja=s.faixa(s.ruido(26,d=4),.42,.66); b=s.mist(c3(*[x*.72 for x in cor]),c3(*cor),w); b=s.mist(b,c3(.15,.125,.10),s.vezes(suja,.62)); return s.fim(b,.82,s.relevo(w,.0001))
GASTO=[]; RASGO=[]
def faz(n):
    return {'topo':lambda:plastico(n,(.031,.031,.033),.62,760.,.00014,.62),'baixo':lambda:plastico(n,(.050,.050,.052),.58,1000.,.00010,.45),'volante_tampa':lambda:plastico(n,(.034,.034,.035),.52,1000.,.00010,.25),'capela':lambda:fosco(n,(.017,.017,.018),.70,.5),'preto':lambda:fosco(n,(.0035,.0035,.0035),.92,0.),'friso':lambda:tinta_prata(n),'botao':lambda:liso(n,(.030,.030,.031),.44,.35,0.,.35,.35,[.10,.10,.10]),'piano':lambda:liso(n,(.0065,.0065,.007),.10,1.,0.,.45,.9,[.06,.06,.06],.000012),'cromo_fosco':lambda:liso(n,(.56,.56,.55),.24,.5,1.,.3,.5,[.75,.75,.74]),'vermelho':lambda:liso(n,(.30,.012,.010),.38,.3,0.,.4,.3),'risco':lambda:liso(n,(.62,.62,.60),.5,0.,0.,.2,0.),'borracha':lambda:fosco(n,(.022,.022,.022),.80,.9),'couro':lambda:couro(n,gasto=GASTO,rasgo=RASGO),'linha':lambda:linha(n)}[n]()
