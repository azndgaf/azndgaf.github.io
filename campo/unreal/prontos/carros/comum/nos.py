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
    def torto(s,k,e):
        """coordenada torcida por ruído, para trinca não sair em favo"""
        q=s.n('TexNoise'); s.ent(q.inputs['Vector'],s.coord()); q.inputs['Scale'].default_value=e; q.inputs['Detail'].default_value=6; m=s.n('VectorMath',operation='SCALE'); s.liga(q.outputs['Color'],m.inputs[0]); m.inputs['Scale'].default_value=k*2; a=s.n('VectorMath',operation='ADD'); s.ent(a.inputs[0],s.coord()); s.liga(m.outputs[0],a.inputs[1]); return a.outputs[0]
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
def inox(nome='inox',lado=(0,0,1)):
    """aço escovado em pé, com dedo gorduroso, risco e amarelado de limpeza"""
    s=K(nome); e=s.ruido(1.,s.mapa(e=(1500,1500,22)),d=3); m=s.faixa(s.ruido(7,d=6,r=.6),.38,.68); de=s.vezes(s.faixa(s.ruido(34,d=5),.48,.66),.6); r=s.risco(1.,.75); j=s.sujo(.012,.95); z=s.eixo(s.coord(),2); pe=s.vezes(s.faixa(z,.02,.30,1.,0.),s.faixa(s.ruido(16,d=6),.38,.62)); b=s.mist(c3(.50,.50,.495),c3(.64,.64,.63),s.faixa(e,.3,.7)); b=s.mist(b,c3(.47,.46,.43),s.vezes(m,.28)); b=s.mist(b,c3(.78,.78,.77),s.vezes(r,.5)); b=s.mist(b,c3(.10,.085,.065),s.corta(s.soma(s.vezes(j,.75),s.vezes(pe,.55)))); rg=s.corta(s.soma(.24,s.vezes(s.faixa(e,.3,.7),.09),s.vezes(m,.10),s.vezes(de,.16),s.vezes(j,.35),s.vezes(pe,.30),s.vezes(r,.08))); return s.fim(b,rg,s.relevo(s.soma(s.vezes(e,.6),s.vezes(r,-1.4)),.000025),Metallic=s.corta(s.soma(1.,s.vezes(j,-.8),s.vezes(pe,-.6))))
def pintado(nome,cor,rug=.30,casca=.00006,pe=.8,amarela=.5,brilho=.5):
    """fibra pintada de trem: casca de laranja leve, raspão de sapato embaixo, mão perto de 1,2 m, fio de sujeira que escorre"""
    s=K(nome); z=s.eixo(s.coord(),2); q=s.ruido(260,d=1); r=s.risco(1.,.6); f=s.ruido(5,d=6,r=.62); m=s.faixa(f,.40,.68); j=s.sujo(.014,.95); pr=s.ruido(1.,s.mapa(e=(6,6,120),g=(0,.18,0)),d=3); sap=s.vezes(s.faixa(z,.08,.52,1.,0.),s.faixa(pr,.61,.70),s.faixa(s.ruido(5,s.mapa(d=(7,1,0)),d=3),.45,.6),pe); lama=s.vezes(s.faixa(z,.02,.26,1.,0.),s.faixa(s.ruido(24,d=6),.36,.62),pe*.7); esc=s.vezes(s.faixa(s.ruido(1.,s.mapa(e=(55,55,1.6)),d=3),.58,.72),s.faixa(s.ruido(3,d=3),.45,.65),.5); mao=s.vezes(s.faixa(z,.95,1.25),s.faixa(z,1.45,1.8,1.,0.),s.faixa(s.ruido(20,d=5),.45,.66),.5)
    b=s.mist(c3(*cor),c3(cor[0]*.86,cor[1]*.80,cor[2]*.66),s.vezes(m,amarela)); b=s.mist(b,c3(cor[0]*.55,cor[1]*.52,cor[2]*.46),s.vezes(esc,.45)); b=s.mist(b,c3(cor[0]*.62,cor[1]*.57,cor[2]*.48),s.vezes(mao,.35)); b=s.mist(b,c3(.030,.028,.026),s.vezes(sap,.72)); b=s.mist(b,c3(.14,.115,.085),s.vezes(lama,.6)); b=s.mist(b,c3(min(1,cor[0]*1.25+.06),min(1,cor[1]*1.25+.06),min(1,cor[2]*1.25+.06)),s.vezes(r,.35)); b=s.mist(b,SUJO,s.vezes(j,.62)); p=s.po(.35); b=s.mist(b,PO,s.vezes(p,.4))
    rg=s.corta(s.soma(rug,s.vezes(m,.12),s.vezes(sap,.18),s.vezes(lama,.35),s.vezes(esc,.10),s.vezes(mao,.10),s.vezes(j,.35),s.vezes(p,.3),s.vezes(r,.08))); return s.fim(b,rg,s.relevo(s.soma(s.vezes(q,.7),s.vezes(r,-.5)),casca),Specular_IOR_Level=brilho)
def concha(nome,cor,fosca=False):
    """banco de fibra: brilhante onde senta gente, riscado de rebite de calça, quina clara"""
    s=K(nome); r=s.risco(1.3,1.); f=s.faixa(s.ruido(7,d=9,r=.72),.36,.70); us=s.faixa(s.ruido(6,d=4),.35,.62); j=s.sujo(.010,.95); g=s.vor(1500,tipo='DISTANCE_TO_EDGE') if fosca else s.ruido(300,d=1); b=s.mist(c3(*cor),c3(*[x*.86 for x in cor]),f); b=s.mist(b,c3(*[min(1,x*1.5+.05) for x in cor]),s.vezes(r,.5)); b=s.mist(b,SUJO,s.vezes(j,.7)); ma=s.faixa(s.vor(11),.0,.055,1.,0.); b=s.mist(b,c3(.035,.03,.028),s.vezes(ma,s.faixa(s.ruido(4,d=2),.60,.66),.45)); p=s.po(.25); b=s.mist(b,PO,s.vezes(p,.35)); rg=s.corta(s.soma(.46 if fosca else .26,s.vezes(us,-.14 if fosca else .10),s.vezes(r,.14),s.vezes(j,.4),s.vezes(p,.25))); return s.fim(b,rg,s.relevo(s.soma(s.vezes(g,.9 if fosca else .35),s.vezes(r,-.8)),.00006))
def piso_trem(nome='piso'):
    """manta de vinil com grão colorido; caminho gasto no meio e na porta; barro no canto; risco de mala"""
    s=K(nome); x=s.eixo(s.coord(),0); y=s.mat('ABSOLUTE',s.eixo(s.coord(),1)); v=s.vor(420,sai='Color'); k=s.n('SeparateColor'); s.ent(k.inputs[0],v); k1,k2=k.outputs[0],k.outputs[1]; d=s.vor(420); pin=s.faixa(d,.30,.42,1.,0.); b=s.mist(c3(.105,.118,.128),c3(.135,.150,.160),s.ruido(3,d=4)); b=s.mist(b,c3(.34,.36,.36),s.vezes(pin,s.faixa(k1,.80,.82))); b=s.mist(b,c3(.028,.032,.036),s.vezes(pin,s.faixa(k2,.76,.78))); b=s.mist(b,c3(.05,.20,.17),s.vezes(pin,s.faixa(k1,.10,.12,1.,0.),.8))
    n=s.ruido(2.2,d=6,r=.6); cam=s.corta(s.vezes(s.faixa(s.soma(y,s.vezes(n,.5)),.42,.95,1.,0.),s.faixa(n,.30,.62,.5,1.))); can=s.vezes(s.faixa(s.soma(y,s.vezes(s.ruido(6,d=6),.35)),1.02,1.42),.9); man=s.vezes(s.faixa(s.ruido(7,s.mapa(d=(4,2,0)),d=7,r=.65),.54,.70),.55); r=s.risco(.45,1.1); arr=s.vezes(s.faixa(s.ruido(1.,s.mapa(e=(3.2,110,1),g=(0,0,.12)),d=3),.63,.69),s.faixa(s.ruido(2.6,d=2),.48,.6)); j=s.sujo(.03,.9)
    b=s.mist(b,c3(.175,.175,.165),s.vezes(cam,.42)); b=s.mist(b,c3(.085,.070,.052),s.vezes(can,.62)); b=s.mist(b,c3(.055,.047,.038),s.vezes(man,.6)); b=s.mist(b,c3(.022,.022,.022),s.vezes(arr,.6)); b=s.mist(b,c3(.26,.26,.25),s.vezes(r,.35)); b=s.mist(b,SUJO,s.vezes(j,.65)); gr=s.faixa(s.ruido(900,d=1),.68,.76); b=s.mist(b,PO,s.vezes(gr,can,.8))
    rg=s.corta(s.soma(.50,s.vezes(cam,-.17),s.vezes(can,.30),s.vezes(man,.12),s.vezes(arr,.12),s.vezes(r,.10),s.vezes(s.ruido(11,d=5),.10))); h=s.soma(s.vezes(s.ruido(1100,d=2),.6,s.faixa(cam,0,1,1.,.35)),s.vezes(r,-.7),s.vezes(gr,can,1.5)); return s.fim(b,rg,s.relevo(h,.00009),Specular_IOR_Level=.4)
def tecido(nome,cor,e=(1400,1400,1400),rug=.9): s=K(nome); a=s.ruido(1.,s.mapa(e=(e[0],20,e[2]*.02)),d=1); t=s.n('TexChecker'); t.inputs['Scale'].default_value=700; s.ent(t.inputs[0],s.coord()); m=s.faixa(s.ruido(14,d=5),.4,.66); b=s.mist(c3(*[x*.7 for x in cor]),c3(*cor),t.outputs['Fac'] if 'Fac' in t.outputs else t.outputs[1]); b=s.mist(b,SUJO,s.vezes(m,.35)); return s.fim(b,rug,s.relevo(t.outputs[1],.00010))
def papel(nome,cor): s=K(nome); f=s.ruido(120,d=5); return s.fim(s.mist(c3(*[x*.88 for x in cor]),c3(*cor),f),s.soma(.72,s.vezes(f,.1)),s.relevo(f,.00005))
def amarela(nome='faixa_amarela'): s=K(nome); g=s.faixa(s.ruido(1300,d=1),.45,.65); u=s.vezes(s.faixa(s.ruido(22,d=7,r=.68),.44,.58),.95); b=s.mist(c3(.66,.40,.030),c3(.11,.10,.09),u); b=s.mist(b,c3(.06,.05,.04),s.vezes(s.um(g),.30)); return s.fim(b,s.soma(.62,s.vezes(u,.15)),s.relevo(g,.00022))
def lataria(nome,cor=(.52,.52,.51),met=1.,rug=.30,teto=False):
    """chapa de trem por fora: escorrido que desce do teto, pó de freio marrom embaixo, lavagem de escova em faixa, risco"""
    s=K(nome); z=s.eixo(s.coord(),2); e=s.ruido(1.,s.mapa(e=(30,30,1100)),d=3); esc=s.vezes(s.faixa(s.ruido(1.,s.mapa(e=(26,26,.9)),d=5,r=.65),.50,.70),s.faixa(z,-.4,2.2,.35,1.)); freio=s.vezes(s.faixa(s.soma(z,s.vezes(s.ruido(2.4,d=6),1.1)),-.10,1.05,1.,0.),.85); m=s.faixa(s.ruido(2.6,d=7,r=.62),.36,.68); r=s.risco(.6,.7); j=s.sujo(.03,.95); esv=s.faixa(s.ruido(1.,s.mapa(e=(1.2,1.2,46)),d=3),.35,.65)
    b=s.mist(c3(*[x*.88 for x in cor]),c3(*[min(1,x*1.10) for x in cor]),e); b=s.mist(b,c3(*[x*.72 for x in cor]),s.vezes(m,.5)); b=s.mist(b,c3(.17,.145,.115),s.vezes(esc,.60)); b=s.mist(b,c3(.115,.070,.042),s.vezes(freio,.68)); b=s.mist(b,c3(*[min(1,x*1.4+.04) for x in cor]),s.vezes(r,.4)); b=s.mist(b,SUJO,s.vezes(j,.75)); p=s.po(.9 if teto else .3); b=s.mist(b,c3(.15,.13,.11),s.vezes(p,.8 if teto else .35)); suj=s.corta(s.soma(s.vezes(esc,.6),s.vezes(freio,.8),s.vezes(j,.9),s.vezes(p,.8 if teto else .4)))
    rg=s.corta(s.soma(rug,s.vezes(esv,.10),s.vezes(m,.12),s.vezes(suj,.42),s.vezes(r,.08))); return s.fim(b,rg,s.relevo(s.soma(s.vezes(e,.5),s.vezes(r,-1.2),s.vezes(s.ruido(500,d=2),suj,.8)),.00004),Metallic=s.vezes(met,s.um(s.vezes(suj,.85))) if met else 0.)
def ferro(nome='ferro',cor=(.030,.028,.027)):
    s=K(nome); m=s.faixa(s.ruido(8,d=7,r=.65),.36,.66); g=s.faixa(s.ruido(3,d=6),.52,.68); h=s.soma(s.vezes(s.ruido(180,d=5),.7),s.vezes(m,.5)); j=s.sujo(.03,.8); b=s.mist(c3(*cor),c3(.105,.062,.036),s.vezes(m,.8)); b=s.mist(b,c3(.010,.009,.008),s.vezes(g,.8)); p=s.po(.9); b=s.mist(b,c3(.17,.125,.085),s.vezes(p,.6)); return s.fim(b,s.corta(s.soma(.72,s.vezes(g,-.36),s.vezes(m,.1),s.vezes(p,.15))),s.relevo(h,.0004),Metallic=.15)
def concreto_rua(nome='concreto'):
    """passeio de concreto desempenado: areia aparecendo onde pisa, brita na quebra, trinca fina, limo na sombra, óleo e chiclete"""
    s=K(nome); a=s.vor(620); ar=s.faixa(a,.18,.42,1.,0.); f=s.ruido(5,d=8,r=.62); gas=s.faixa(f,.44,.62); bri=s.vezes(s.faixa(s.vor(95),.18,.34,1.,0.),s.um(s.faixa(s.eixo(s.geo('Normal'),2),.25,.7))); tri=s.vezes(s.faixa(s.vor(1.9,s.torto(.16,5.),'DISTANCE_TO_EDGE'),.0,.0040,1.,0.),s.faixa(s.ruido(1.3,d=3),.50,.58)); j=s.sujo(.035,.95); limo=s.vezes(s.faixa(s.ruido(3.2,s.mapa(d=(5,1,2)),d=7,r=.66),.55,.70),.55); man=s.vezes(s.faixa(s.vor(4.2,s.mapa(d=(2,8,1))),.05,.13,1.,0.),s.faixa(s.ruido(2,d=1),.5,.55),.65); des=s.ruido(1.,s.mapa(e=(5,42,1)),d=4)
    b=s.mist(c3(.165,.157,.142),c3(.245,.234,.212),f); b=s.mist(b,c3(.20,.18,.155),s.vezes(ar,gas,.55)); b=s.mist(b,c3(.30,.288,.262),s.vezes(s.faixa(des,.52,.66),.25)); b=s.mist(b,s.mist(c3(.13,.125,.12),c3(.30,.28,.25),s.vor(95,sai='Color')),bri); b=s.mist(b,c3(.050,.060,.028),limo); b=s.mist(b,c3(.04,.037,.033),man); b=s.mist(b,c3(.05,.042,.033),s.vezes(tri,.9)); b=s.mist(b,SUJO,s.vezes(j,.7)); rg=s.corta(s.soma(.80,s.vezes(gas,-.12),s.vezes(man,-.12),s.vezes(limo,.08))); h=s.soma(s.vezes(ar,gas,.55),s.vezes(bri,2.5),s.vezes(tri,-3.),s.vezes(s.ruido(300,d=4),.35),s.vezes(des,.5)); return s.fim(b,rg,s.relevo(h,.0011),Specular_IOR_Level=.35)
def terra(nome='terra'):
    """terra de gola de árvore, três misturadas: húmus escuro em torrão, crosta clara pisada com trinca, areia com pedrisco. Tudo torcido, nada em favo"""
    s=K(nome); q=s.torto(.045,14.); m1=s.faixa(s.ruido(3.1,s.torto(.10,3.),d=6,r=.6),.42,.58); m2=s.faixa(s.ruido(4.3,s.mapa(d=(7,2,1)),d=6,r=.6),.50,.62); g1=s.ruido(38,q,d=9,r=.74); g2=s.ruido(150,s.mapa(d=(1,5,2)),d=6,r=.7); tr=s.vezes(s.faixa(s.vor(21,q,'DISTANCE_TO_EDGE'),.0,.030,1.,0.),s.faixa(s.ruido(9,d=3),.45,.6)); a1=s.faixa(s.vor(210,q),.10,.34,1.,0.); a2=s.faixa(s.vor(74,s.torto(.03,30.)),.08,.24,1.,0.); ped=s.vezes(a2,s.faixa(s.ruido(17,s.mapa(d=(2,2,2)),d=2),.50,.58)); mus=s.vezes(s.faixa(s.ruido(5,s.mapa(d=(3,9,0)),d=9,r=.72),.56,.68),.75)
    hum=s.mist(c3(.022,.014,.009),c3(.082,.053,.034),g1); cro=s.mist(c3(.150,.112,.078),c3(.250,.200,.150),g2); cro=s.mist(cro,c3(.045,.030,.020),tr); are=s.mist(c3(.125,.085,.055),c3(.235,.178,.125),s.ruido(620,d=2)); are=s.mist(are,s.mist(c3(.12,.10,.085),c3(.36,.33,.29),s.vor(210,q,sai='Color')),s.vezes(a1,.6)); b=s.mist(hum,cro,m1); b=s.mist(b,are,m2); b=s.mist(b,s.mist(c3(.16,.14,.12),c3(.42,.39,.34),s.vor(74,s.torto(.03,30.),sai='Color')),ped); b=s.mist(b,c3(.040,.070,.016),mus)
    h=s.soma(s.vezes(g1,1.7,s.um(s.vezes(m1,.65))),s.vezes(g2,.5),s.vezes(tr,m1,-1.1),s.vezes(a1,m2,.7),s.vezes(ped,1.3),s.vezes(mus,.4)); return s.fim(b,s.mist(.95,.80,s.vezes(m1,.8)),s.relevo(h,.0045),Specular_IOR_Level=.25)
TREM={'pedra':lambda n:papel(n,(.30,.27,.235)),'filtro':lambda n:papel(n,(.52,.30,.12)),'cigarro':lambda n:papel(n,(.66,.64,.59)),'cinza':lambda n:papel(n,(.10,.095,.09)),'graveto':lambda n:papel(n,(.115,.078,.048)),'concreto':lambda n:concreto_rua(n),'terra':lambda n:terra(n),'lata':lambda n:lataria(n),'lata_teto':lambda n:lataria(n,(.30,.30,.29),.4,.45,True),'faixa_grafite':lambda n:lataria(n,(.022,.025,.028),0.,.20),'faixa_verde':lambda n:lataria(n,(.006,.150,.120),0.,.24),'faixa_ouro':lambda n:lataria(n,(.60,.36,.03),0.,.28),'ferro':lambda n:ferro(n),'roda':lambda n:ferro(n,(.10,.085,.07)),'sanfona':lambda n:fosco(n,(.055,.057,.060),.78,.7),'inox':lambda n:inox(n),'grp':lambda n:pintado(n,(.60,.595,.555)),'concha':lambda n:concha(n,(.012,.120,.108)),'concha_fosca':lambda n:concha(n,(.010,.092,.084),True),'concha_amarela':lambda n:concha(n,(.62,.33,.022)),'concha_amarela_fosca':lambda n:concha(n,(.50,.26,.020),True),'piso':lambda n:piso_trem(n),'aluminio':lambda n:liso(n,(.50,.50,.49),.34,.4,1.,.3,.8,[.72,.72,.71]),'faixa_amarela':lambda n:amarela(n),'preto_fosco':lambda n:fosco(n,(.02,.02,.02),.6),'plastico_preto':lambda n:liso(n,(.018,.018,.019),.42,.4,0.,.4,.6,[.09,.09,.09]),'plastico_alca':lambda n:liso(n,(.55,.54,.49),.34,.6,0.,.3,.8,[.35,.33,.29]),'cinta':lambda n:tecido(n,(.040,.042,.045)),'tecido_guarda':lambda n:tecido(n,(.018,.026,.070),rug=.75),'papelao':lambda n:papel(n,(.62,.58,.52)),'azul_tampa':lambda n:liso(n,(.02,.10,.42),.35)}
GASTO=[]; RASGO=[]; TREM_LIGADO=[]
def faz(n):
    if n in TREM and TREM_LIGADO: return TREM[n](n)
    return {'topo':lambda:plastico(n,(.031,.031,.033),.62,760.,.00014,.62),'baixo':lambda:plastico(n,(.050,.050,.052),.58,1000.,.00010,.45),'volante_tampa':lambda:plastico(n,(.034,.034,.035),.52,1000.,.00010,.25),'capela':lambda:fosco(n,(.017,.017,.018),.70,.5),'preto':lambda:fosco(n,(.0035,.0035,.0035),.92,0.),'friso':lambda:tinta_prata(n),'botao':lambda:liso(n,(.030,.030,.031),.44,.35,0.,.35,.35,[.10,.10,.10]),'piano':lambda:liso(n,(.0065,.0065,.007),.10,1.,0.,.45,.9,[.06,.06,.06],.000012),'cromo_fosco':lambda:liso(n,(.56,.56,.55),.24,.5,1.,.3,.5,[.75,.75,.74]),'vermelho':lambda:liso(n,(.30,.012,.010),.38,.3,0.,.4,.3),'risco':lambda:liso(n,(.62,.62,.60),.5,0.,0.,.2,0.),'borracha':lambda:fosco(n,(.022,.022,.022),.80,.9),'couro':lambda:couro(n,gasto=GASTO,rasgo=RASGO),'linha':lambda:linha(n)}[n]()
