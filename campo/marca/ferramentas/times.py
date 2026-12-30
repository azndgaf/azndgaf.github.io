"""Escudo (80 x 96 mm) e camisa (frente, 780 x 700 mm) dos dez times. Gera times.json, times/*.svg e times.html"""
import json,os,html
from embalagens import *
M=os.path.normpath(os.path.join(L.AQUI,'..')); os.makedirs(M+'/times',exist_ok=True)
def esc(p): return folha(p)
def cx(w,h,*p): return R(w,h,*p)
FORMA={ # contorno próprio de cada um: silhueta tem que separar de longe
'suico':lambda:U(folha([(-36,40),(-37,0),(-24,-28),(0,-44),(24,-28),(37,0),(36,40),(0,42)])),
'redondo':lambda:C(39),
'reto':lambda:Polygon([(-34,40),(34,40),(34,-14),(0,-44),(-34,-14)]).buffer(2,join_style='round'),
'losango':lambda:Polygon([(0,46),(38,0),(0,-46),(-38,0)]).buffer(1.6),
'flamula':lambda:Polygon([(-34,42),(34,42),(24,-34),(0,-20),(-24,-34)]).buffer(1.6),
'gota':lambda:folha([(0,44),(30,26),(36,-6),(18,-34),(0,-42),(-18,-34),(-36,-6),(-30,26)]),
'quadro':lambda:R(70,74,0,0,9),
'arco':lambda:U(C(35,0,7),R(70,46,0,-16,3)),
'oito':lambda:Polygon([(40*math.cos(math.pi/8+i*math.pi/4),40*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]),
'morro':lambda:U(Polygon([(-36,-38),(36,-38),(36,18),(0,42),(-36,18)]).buffer(1.6))}
def camisa():
    corpo=folha_([(-130,330),(-60,345),(-42,322),(0,306),(42,322),(60,345),(130,330),(250,205),(178,120),(150,150),(158,-330),(0,-338),(-158,-330),(-150,150),(-178,120),(-250,205)]); return corpo
def folha_(p): return Polygon(p).buffer(8).buffer(-14).buffer(6)
CAM=camisa(); GOLA=U(risco(curva([(-56,342),(-40,312),(0,296),(40,312),(56,342)]),15)).intersection(CAM.buffer(3)); PUNHO=U(risco([(-250,203),(-178,118)],17,'flat'),risco([(250,203),(178,118)],17,'flat')).intersection(CAM)
def palma(h):
    s=h/100; g=[folha([(-3,-50),(1,-10),(5,18),(10,18),(6,-12),(5,-50)])]
    for a,q in((78,34),(48,38),(14,34),(-22,34),(-56,38),(-86,34)): g.append(af.rotate(folha([(0,0),(7,q*.45),(3,q),(-5,q*.5)]),a,origin=(0,0)).buffer(0)); 
    return m(U(g[0],*[af.translate(q,7,20) for q in g[1:]]),e=s)
def pano(q): # cortina aberta, pregas para fora
    P=[folha([(q*a,34),(q*(a+4.4),34),(q*(b_+4),-2),(q*(b2+4),-17),(q*b2,-17),(q*b_,-2)]) for a,b_,b2 in((4,17,20),(10.5,20.5,23),(17,24,26),(23.5,27.5,29))]; return U(*P)
def barco():
    return U(folha([(-26,-6),(-19,-20),(19,-20),(27,-4),(16,-8),(-14,-9)]),risco([(-9,-6),(-9,28)],2),risco([(9,-6),(9,24)],2),folha([(-22,24),(3,24),(7,12),(1,1),(-21,1),(-16,12)]),folha([(6,19),(21,19),(24,11),(20,2),(6,2),(10,11)]))
def gancho(): return U(vaza(folha([(-6,30),(6,30),(5,8),(15,-2),(14,-16),(0,-25),(-15,-15),(-17,-3),(-9,-5),(-6,-13),(1,-15),(6,-8),(4,-2),(-4,6)]),C(2.6,0,24)),anel(6.5,3,0,33))
def lancadeira(): return vaza(folha([(-32,0),(-15,9),(15,9),(32,0),(15,-9),(-15,-9)]),R(26,8,0,0,3.6))
def trem():
    return vaza(U(R(40,34,0,4,7),R(48,8,0,-15,2),Polygon([(-18,-19),(18,-19),(24,-28),(-24,-28)])),R(13,11,-9,10,2),R(13,11,9,10,2),C(3.4,-13,-6),C(3.4,13,-6),R(12,2,0,-6))
def bonde(): return U(risco([(-34,14),(34,28)],2.4),risco([(0,21),(0,10)],3),vaza(R(38,25,0,-3,7),R(9,10,-11,0,1.6),R(9,10,0,0,1.6),R(9,10,11,0,1.6)))
def siri(): # casco largo, duas pinças para cima, patas de lado e olho em haste
    c=folha([(-22,2),(-15,9),(0,11.5),(15,9),(22,2),(14,-8),(0,-12),(-14,-8)]); o=[c]
    for q in(-1,1):
        o+=[risco([(q*16,6),(q*26,12),(q*24,20)],4.2),vaza(folha([(q*22,17),(q*14,24),(q*12.5,33),(q*18,40),(q*27,39),(q*32,31),(q*30,21)]),Polygon([(q*14.5,43),(q*22.5,26.5),(q*21.5,44)])),risco([(q*4.6,10),(q*5.6,16.5)],1.7),C(2.5,q*5.8,17.6)]
        o+=[risco([(q*x0,y0),(q*x1,y1),(q*x2,y2)],2.7) for x0,y0,x1,y1,x2,y2 in((18,0,29,3,33,-4),(16,-4,27,-4,30,-12),(13,-7,22,-10,24,-18))]
    return vaza(U(*o),risco([(-9,1),(0,-2),(9,1)],1.7))
def pavao(k): # leque de penas; o corpo se lê no vão
    a=[math.radians(8+164*i/9) for i in range(10)]; P=lambda r:[(r*math.cos(t),-14+r*math.sin(t)) for t in a]
    corpo=U(folha([(-7,-17),(-6,-4),(-2.6,6),(-3,12),(0,15.5),(3,12),(2.6,6),(6,-4),(7,-17),(0,-22)]),*[risco([(0,14),(d,21)],.9) for d in(-3.4,0,3.4)],*[C(1.3,d,21.5) for d in(-3.4,0,3.4)])
    if k==0: return U(*[risco([(0,-14),p],3.2) for p in P(25)],*[C(5.1,*p) for p in P(29.5)],C(13.5,0,-14))
    if k==1: return U(*[C(2.9,*p) for p in P(29.5)],corpo.buffer(1.7),C(.9,1.1,11.2))
    return U(*[C(1.2,*p) for p in P(29.5)],vaza(corpo,C(.75,0,11.6)))
def bateia(): return U(vaza(C(26,0,-2,17),C(20,0,1,11)),C(3.4,-5,-1),C(2.2,5,2),C(1.7,1,-6))
def pincho(n,r,a): return Polygon([((r if i%2==0 else r*a)*math.cos(math.pi/2+i*math.pi/n),(r if i%2==0 else r*a)*math.sin(math.pi/2+i*math.pi/n)) for i in range(2*n)])
def predio(): return vaza(U(R(46,22,0,-8),Polygon([(-15,3),(15,3),(0,16)]),R(2,14,0,20),Polygon([(1,27),(13,23.5),(1,20)])),R(7,12,0,-13),*[R(5,6,x,-5) for x in(-17,-9.5,9.5,17)])
def pinheira(h): # araucária: galhos que sobem, copa em taça
    s=h/100; return m(U(folha([(-3.4,-50),(-2,34),(2,34),(3.4,-50)]),*[U(risco(curva([(0,y),(q*w*.6,y+2),(q*w,y+15)]),4.6),m(C(9,0,0,5.5),q*w,y+18)) for w,y in((42,8),(31,19),(18,30)) for q in(-1,1)],C(9,0,46,5.5)),e=s)
def arte_t(id,nome,cidade,ano,estadio,apelido,porque,forma,campo,des,camp,fora,nome_t): return dict(id=id,nome=nome,cidade=cidade,ano=ano,estadio=estadio,apelido=apelido,porque=porque,forma=forma,campo=campo,des=des,camp=camp,fora=fora,nt=nome_t)
def onda_(y,a,p,esp): return LineString([(x,y+a*math.sin(2*math.pi*x/p)) for x in np.arange(-270,271,6)]).buffer(esp/2)
TIMES=[
arte_t('cortinas','Cortinas','São Paulo',1911,'Teatro Velho','o Pano','Do Victor. Escudo com a cortina de teatro aberta. Quando o time perde, a torcida pede para fechar.','suico','#111111',[(U(pano(-1),pano(1),R(56,4.4,0,36,2)),'#f4f4f0'),(('CORTINAS','limelight-400',8,27,0,-23),'#f4f4f0')],['#111111',[(U(*[folha([(q*a,345),(q*(a+w),345),(q*(b_+w*.7),40),(q*(b_+w),-345),(q*b_,-345),(q*b_,40)]) for q in(-1,1) for a,w,b_ in((60,44,104),(126,9,154))]),'#f4f4f0')],'#f4f4f0'],['#f4f4f0','#111111'],None),
arte_t('coqueiros','Coqueiros','São Paulo',1919,'Quintal dos Coqueiros','o Coco','Do Victor. Escudo com um coqueiro. Dizem que cai um coco por título.','gota','#1e6b43',[(m(palma(62),-2,3),'#f3e7c4'),(folha([(-24,-30),(0,-25),(24,-30),(0,-37)]),'#c98a3a')],['#1e6b43',[(U(*[m(risco([(0,-400),(0,400)],16),x,giro=38) for x in range(-520,560,62)]),'#2b8354')],'#f3e7c4'],['#f3e7c4','#1e6b43'],None),
arte_t('morumbas','Morumbas','São Paulo',1930,'Tigela do Barranco','o Pavão','Do Victor. Time de bairro de casarão. Quando ganha, desfila; quando perde, foi o gramado.','redondo','#6b1730',[(pavao(0),'#efe3cf'),(pavao(1),'#6b1730'),(pavao(2),'#efe3cf')],['#efe3cf',[(U(*[R(600,13,0,y) for y in range(-330,340,46)]),'#6b1730'),(U(*[R(600,3,0,y+13) for y in range(-330,340,46)]),'#2b2c30')],'#2b2c30'],['#6b1730','#efe3cf'],None),
arte_t('baixada','Baixada','Baixada',1912,'Armazém Nove','o Siri','Do Victor. Time do porto e da areia. Anda de lado, belisca e não larga.','oito','#0f4a57',[(m(siri(),0,1,e=.80),'#e8622c'),(U(*[LineString([(x,y+1.7*math.cos(2*math.pi*x/15)) for x in np.arange(-w,w+.1,.5)]).buffer(1.2) for y,w in((-22,24),(-28.5,17))]),'#ecdcb6')],['#0f4a57',[(U(*[onda_(y,15,150,e) for y,e in((70,30),(18,20),(-24,11),(-54,5))]),'#ecdcb6')],'#e8622c'],['#ecdcb6','#0f4a57'],None),
arte_t('bondinho','Bondinho','Rio de Janeiro',1913,'Pé do Morro','o Cabo','O rival que vem de ônibus e volta a pé.','flamula','#f3c51d',[(m(bonde(),0,4),'#161616')],['#f3c51d',[(m(R(800,46),0,40,giro=24),'#161616'),(m(R(800,8),0,40,giro=24),'#f3c51d')],'#161616'],['#161616','#f3c51d'],None),
arte_t('garimpo','Garimpo','Belo Horizonte',1908,'Cava Funda','os Peneiras','A torcida canta sentada e reclama em voz baixa.','quadro','#4a2a18',[(m(bateia(),0,-6),'#d9a531'),(U(m(pincho(4,8,.3),0,24),m(pincho(4,4.6,.3),15,18),m(pincho(4,4.6,.3),-15,18)),'#f6dc8a')],['#4a2a18',[(Polygon([(-270,350),(-120,350),(0,150),(120,350),(270,350),(270,250),(0,40),(-270,250)]),'#d9a531')],'#d9a531'],['#d9a531','#4a2a18'],None),
arte_t('coxilha','Coxilha','Porto Alegre',1910,'Várzea do Sul','o Barro','Joga na lama e gosta. No seco, estranha.','morro','#e2cfa8',[(folha([(-40,-42),(-40,-16),(-18,-6),(6,-18),(24,-10),(40,-20),(40,-42)]),'#1f4630'),(m(pinheira(46),6,6),'#1f4630')],['#e2cfa8',[(folha([(-300,-380),(-300,-60),(-120,10),(20,-70),(150,-20),(300,-90),(300,-380)]),'#1f4630')],'#1f4630'],['#1f4630','#e2cfa8'],None)]
def P_(g,q,w,h,ac=''): 
    g=U(*[z for z in getattr(g,'geoms',[g]) if z.geom_type in('Polygon','MultiPolygon')]); assert not g.is_empty
    return f'<path fill="{q}" fill-rule="evenodd"'+(f' data-peca="{ac}"' if ac else '')+f' d="{L.d_svg(g.simplify(.03),w/2,h/2)}"/>'
def svg(n,t,w,h,s): open(f'{M}/times/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">\n<title>{t}</title>\n{s}\n</svg>\n')
J=[];H=''
for t in TIMES:
    F=FORMA[t['forma']](); F=m(F,0,-(F.bounds[1]+F.bounds[3])/2); dentro=F.buffer(-3.4); borda=t['des'][0][1] if t['id'] not in('colegial','caravela','tecelao') else {'colegial':'#f2efe8','caravela':'#f3ead6','tecelao':'#b8683a'}[t['id']]
    cs=[(F,t['campo'],'fundo'),(vaza(F.buffer(-1.3),dentro.buffer(.4)),borda,'filete')]
    for g,q in t['des']:
        if isinstance(g,tuple): g=cabe(*g)
        cs.append((g.intersection(dentro.buffer(-.4)),q,'desenho'))
    s=''.join(P_(g,q,80,96,a) for g,q,a in cs); svg('escudo-'+t['id'],'Escudo '+t['nome'],80,96,s)
    base,pad,gola=t['camp']; K=[]; LX=lambda g:af.scale(g,1.5,1,origin=(0,0)); CM,GO,PU=LX(CAM),LX(GOLA),LX(PUNHO)
    for v,(b_,p_,go) in dict(casa=(base,pad,gola),fora=(t['fora'][0],([(R(600,26,0,110),t['fora'][1])] if t['id']=='colegial' else [(g,t['fora'][1-n%2]) for n,(g,_) in enumerate(pad)]),t['fora'][1])).items():
        ks=P_(CM,b_,780,700,'base')+''.join(P_(LX(g).intersection(CM),q,780,700,'estampa') for g,q in p_)+P_(GO,go,780,700,'gola')+P_(PU,go,780,700,'punho')+''.join(P_(af.translate(g,112,190),q,780,700,'escudo') for g,q,a in cs)
        svg(f"camisa-{t['id']}-{v}",f"Camisa {t['nome']}, {v}",780,700,ks); K.append(ks)
    J.append(dict(id=t['id'],nome=t['nome'],apelido=t['apelido'],cidade=t['cidade'],desde=t['ano'],estadio=t['estadio'],porque=t['porque'],escudo=f"times/escudo-{t['id']}.svg",escudo_mm=[80,96],camisa_casa=f"times/camisa-{t['id']}-casa.svg",camisa_fora=f"times/camisa-{t['id']}-fora.svg",camisa_mm=[780,700],cores=dict(casa=[base]+[q for _,q in pad]+[gola],fora=t['fora'])))
    H+=f'<section><svg class="e" viewBox="0 0 80 96">{s}</svg><svg class="k" viewBox="0 0 780 700">{K[0]}</svg><svg class="k" viewBox="0 0 780 700">{K[1]}</svg><p><b>{html.escape(t["nome"])}</b>, {html.escape(t["apelido"])}<br><i>{t["cidade"]}, {t["ano"]} · {t["estadio"]}</i><br>{html.escape(t["porque"])}</p></section>'
json.dump(dict(aviso='Times inventados. Sem estrela, faixa ou escudo de clube real.',times=J),open(M+'/times.json','w'),ensure_ascii=False,indent=1)
open(M+'/times.html','w').write('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Times</title><style>:root{color-scheme:dark}*{box-sizing:border-box;margin:0;padding:0}body{background:#2a2c30;color:#eceae4;font:14px/1.45 system-ui,sans-serif;padding:28px clamp(16px,4vw,56px) 60px}h1{font-size:26px;margin-bottom:24px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,400px),1fr));gap:40px 36px}section{display:grid;grid-template-columns:1fr 1.45fr 1.45fr;gap:14px;align-items:center}svg{width:100%;display:block}p{grid-column:1/-1;max-width:60ch}b{font-size:16px}i{font-style:normal;color:#b9b6ae}</style></head><body><h1>Os dez times</h1><main>'+H+'</main></body></html>')
print(len(J),'times')
