"""Dinheiro do jogo: sete cédulas de 150 x 68 mm. Bicho e desenho nossos, 'sem valor' escrito em tinta grande. Gera dinheiro/*.svg, dinheiro.json e dinheiro.html"""
import json,os
from embalagens import *
M=os.path.normpath(os.path.join(L.AQUI,'..')); os.makedirs(M+'/dinheiro',exist_ok=True); W,H=150,68
def F(p): return folha(p).buffer(0)
def barro(): # joão-de-barro na porta da casa
    casa=vaza(U(C(17,8,-3,14),R(34,6,8,-15,2)),F([(8,-13),(7,-2),(13,5),(19,-1),(18,-13)])); ave=U(F([(-22,-3),(-15,5),(-6,9),(-1,14),(5,14),(8,11),(3,8),(2,1),(-5,-5),(-13,-6)]),Polygon([(6,13),(12,11),(6,10)]),risco([(-6,-5),(-7,-12)],1),risco([(-3,-5),(-3,-12)],1)); return U(casa,vaza(m(ave,-14,0,.8),C(.9,-11,9.6)))
def tatu():
    c_=F([(-22,-9),(-20,2),(-10,11),(3,11),(13,4),(16,-6),(14,-10)]); return U(vaza(c_,*[risco(curva([(x,-10),(x-1.5,1),(x+1,12)]),1.1) for x in(-12,-7,-2,3,8)]),vaza(F([(14,-3),(18,2),(24,-1),(31,-9),(29,-11),(18,-9)]),C(.9,22,-4)),F([(17,0),(18,8),(21,1)]),risco(curva([(-20,-7),(-28,-10),(-34,-13)]),2),*[R(4,6,x,-11,1) for x in(-13,-7,6,11)])
def capivara():
    return vaza(U(F([(-25,-6),(-24,6),(-14,12),(0,11),(9,10),(12,-2),(8,-9),(-20,-10)]),F([(6,6),(9,15),(17,17),(27,13),(29,6),(25,2),(15,1),(9,-2)]),C(2.4,12,17),*[R(4.4,9,x,-12,1.4) for x in(-20,-13,3,8)]),C(1,19,12),C(.9,27.6,9.6))
def tamandua():
    return vaza(U(F([(-12,-7),(-13,5),(-4,10),(7,8),(12,2),(8,-7)]),F([(9,4),(16,6),(30,-3),(38,-10),(37,-11.4),(24,-6),(12,-3)]),F([(-11,4),(-22,13),(-34,8),(-37,-7),(-30,-13),(-24,-4),(-13,-3)]),C(1.7,14,6.4),*[R(3.8,10,x,-10,1) for x in(-10,-5,5,9)]),risco(curva([(12,-2),(4,3),(-4,2)]),1.5),*[risco(curva([(-15,q),(-24,q+5),(-32,q-5)]),.8) for q in(1,4)],C(.8,17.5,2.6))
def jacare():
    d=[(x,5.4-abs(x)*.05) for x in range(-22,14,4)]; return vaza(U(F([(-38,-6),(-28,-2),(-16,4),(4,5),(16,3),(26,4),(38,-1),(38,-4),(22,-6),(10,-8),(-12,-8),(-26,-7)]),*[Polygon([(x-2,y-2),(x+2,y-2),(x-.6,y+2.4)]) for x,y in d],C(2.4,20,4.4),*[m(R(8,3.4),x,-9,giro=g) for x,g in((-12,40),(-6,-30),(8,40),(14,-30))]),C(.8,20.6,4.8),risco([(23,-1.8),(37,-2.6)],.9))
def boto():
    return vaza(U(F([(-27,1),(-16,8),(-2,10.5),(8,9.5),(13,10.5),(18,8.6),(20.6,4),(18,-3),(10,-7),(-6,-7.4),(-19,-4)]),F([(17,3.6),(26,2.4),(37,3),(37.6,1.6),(27,-.6),(16,-2)]),F([(-24,2),(-31,7),(-39,9),(-35,1),(-37,-5),(-30,-4),(-23,-1)]),F([(-12,8),(-4,13),(4,9)]),F([(3,-5),(-3,-15),(3,-17),(12,-6)])),C(.9,15.4,3.6),risco(curva([(18,.8),(27,.6),(36.6,1.8)]),.7),risco(curva([(-18,-1.6),(-4,-3.6),(8,-3)]),.7))
def harpia():
    return vaza(U(F([(-9,-22),(-13,-4),(-8,5),(0,8),(8,5),(13,-4),(9,-22),(0,-24)]),F([(-9,14),(-6,20),(0,22),(6,20),(9,14),(6,7),(0,5),(-6,7)]),*[F([(q*2,20),(q*6,25),(q*13,26.5),(q*10,21),(q*6,17)]) for q in(-1,1)],*[F([(q*2,19),(q*9,21),(q*15,20),(q*9,15)]) for q in(-1,1)],*[F([(q*8,5),(q*22,15),(q*34,10),(q*33,-4),(q*26,-16),(q*18,-12),(q*10,-12)]) for q in(-1,1)]),*[C(1.5,q*4,14.4) for q in(-1,1)],folha([(-2.6,12.6),(0,13.6),(2.6,12.6),(1.4,8.6),(0,5.6),(-1.4,8.6)]),*[risco([(q*7,17.4),(q*2,15.8)],.8) for q in(-1,1)],*[risco(curva([(q*(13+i*4.6),-10-i*.4),(q*(17+i*4.2),1),(q*(21+i*3.4),9)]),.8) for q in(-1,1) for i in range(4)],*[risco(curva([(-8,y),(0,y-3),(8,y)]),.7) for y in(0,-5,-10,-15)])
N=[(2,'joão-de-barro',barro,'#1f666e','#d3e9e8','dois'),(5,'tatu',tatu,'#4b3a7a','#e6dff2','cinco'),(10,'capivara',capivara,'#8a2f48','#f5dbe0','dez'),(20,'tamanduá',tamandua,'#8a6410','#f6e9bd','vinte'),(50,'jacaré',jacare,'#8f4a1c','#f4dcc4','cinquenta'),(100,'boto',boto,'#2b4a86','#d9e1f2','cem'),(200,'harpia',harpia,'#3d4248','#e2e3e4','duzentos')]
def guiloche(cx,cy,r,n,k,a): 
    return U(*[risco([(cx+(r+a*math.sin(k*t+f))*math.cos(t),cy+(r+a*math.sin(k*t+f))*math.sin(t)*.92) for t in np.linspace(0,2*math.pi,160)],.22) for f in np.linspace(0,2*math.pi,n,endpoint=False)])
def ondas(seed,x0,x1): return U(*[risco([(x,-30+i*4+1.7*math.sin(x/9+i*.7+seed)) for x in np.linspace(x0,x1,70)],.2) for i in range(16)]).intersection(R(W-6,H-6))
def frente(v,n,b,esc,cla,ext):
    k=.86 if v!=200 else .8; med=C(25.5,38,0,25.5); q=U(*[g for g in[b()] ])
    return [c(R(W,H,0,0,1.6),cla),c(vaza(ondas(v%7,-72,72),C(28,38,0),R(18,12,65,26),*[R(w+4,h,-25,y) for w,h,y in((48,27,9),(60,7,-10),(52,5,-17),(26,6,-26))]),esc,'fio'),c(guiloche(38,0,25.6,7,18,1.6),esc,'fio'),c(m(q,38 if v!=200 else 38,0 if v!=200 else -1,min(k,46/larga(q))),esc,'relevo'),
      c(R(15,H,-67.5,0),esc),c(m(cabe('SEM VALOR','archivo-800',6,56),-67.5,0,giro=90),cla),
      p_(str(v),'alfa-slab-one-400',25,-25,9,esc,48,'relevo'),p_(ext.upper()+' DO JOGO','jost-600',4,-25,-10,esc,60),p_('não é dinheiro, é brincadeira','jost-600',2.6,-25,-17,esc,60),p_(n,'old-standard-tt-700',3.4,-25,-26,esc,50),p_(str(v),'alfa-slab-one-400',8,66,26,esc,14)]
def p_(t,f,h,x,y,cor,w,ac=''): return c(cabe(t,f,h,w,x,y),cor,ac)
def verso(v,n,b,esc,cla,ext):
    cal=U(*[m(vaza(R(8,8),folha([(-4,-4),(0,0),(-4,4)]),folha([(4,-4),(0,0),(4,4)])),x,y) for x in range(-68,72,8) for y in(-28,-20)]) # calçada: ladrilho nosso, losango e meia-lua
    sky=[(-75,-16)]; r=np.random.RandomState(v); x=-75
    while x<75: w=r.choice([5,7,9,12]); h=r.uniform(4,26); sky+=[(x,-16+h),(min(75,x+w),-16+h)]; x+=w
    sky+=[(75,-16)]; S=Polygon(sky); jan=U(*[R(1,1.5,a,b_) for a in np.arange(-73,75,2.4) for b_ in np.arange(-13,10,3) if r.rand()<.4])
    return [c(R(W,H,0,0,1.6),cla),c(ondas(v%5,-72,72),esc,'fio'),c(vaza(S.intersection(R(W,H)),jan.intersection(S.buffer(-.6))),esc),c(cal.intersection(R(W-3,H-3)),esc),c(R(60,15,0,23,2),cla),p_(str(v),'alfa-slab-one-400',9,-20,23,esc,16),p_('SEM VALOR','archivo-800',5.4,10,23,esc,34)]
J=[];HT=''
for v,n,b,esc,cla,ext in N:
    ks=[]
    for l,f in(('frente',frente),('verso',verso)):
        s=''
        for g,cor,ac in f(v,n,b,esc,cla,ext):
            g=U(*[z for z in getattr(g,'geoms',[g]) if z.geom_type in('Polygon','MultiPolygon')]); assert not g.is_empty; assert R(W,H).buffer(.3).contains(g),(v,l,g.bounds)
            s+=f'<path fill="{cor}" fill-rule="evenodd"'+(f' data-acabamento="{ac}"' if ac else '')+f' d="{L.d_svg(g.simplify(.02),W/2,H/2)}"/>\n'
        open(f'{M}/dinheiro/nota-{v}-{l}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">\n<title>Cédula de {v} do jogo, sem valor</title>\n{s}</svg>\n'); ks.append(f'<svg viewBox="0 0 {W} {H}">{s}</svg>')
    J.append(dict(valor=v,bicho=n,cores=dict(escura=esc,clara=cla),frente=f'dinheiro/nota-{v}-frente.svg',verso=f'dinheiro/nota-{v}-verso.svg')); HT+=f'<h2>{v}, {n}</h2><div>{"".join(ks)}</div>'
json.dump(dict(medida_mm=[W,H],aviso='Dinheiro de jogo. Mesma medida em todas, diferente da real; bicho, letra, cor e desenho nossos; SEM VALOR em destaque nas duas faces. Não acrescente brasão, assinatura, número de série, faixa holográfica nem nome de banco.',notas=J),open(M+'/dinheiro.json','w'),ensure_ascii=False,indent=1)
open(M+'/dinheiro.html','w').write('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dinheiro do jogo</title><style>:root{color-scheme:dark}*{box-sizing:border-box;margin:0;padding:0}body{background:#2a2c30;color:#eceae4;font:15px/1.5 system-ui,sans-serif;padding:28px clamp(16px,4vw,56px) 60px;max-width:1300px;margin:auto}h1{font-size:26px}h2{font-size:17px;margin:26px 0 8px}div{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:16px}svg{width:100%;display:block}</style></head><body><h1>Dinheiro do jogo</h1><p>Sete cédulas inventadas, todas com “sem valor”.</p>'+HT+'</body></html>')
print(len(J),'notas')
