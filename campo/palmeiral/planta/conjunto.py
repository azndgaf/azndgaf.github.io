# Planta do Conjunto Palmeiral, desenho nosso. Metros; x leste, y norte. Gera conjunto.png e conjunto.json
import json, math, random, os
from shapely.geometry import Polygon, LineString, Point, box
from shapely.affinity import rotate, translate
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P
random.seed(14)
AQ=os.path.dirname(os.path.abspath(__file__))
casas=Polygon([(22,262),(40,300),(74,318),(142,318),(196,120),(196,92),(134,92),(116,150),(98,208),(16,212)])
B=Polygon([(4,201),(94,201),(108,150),(124,98),(-6,110),(-6,150)])
A1=Polygon([(-2,84),(66,72),(60,2),(14,8),(-10,40)])
A2=Polygon([(82,72),(146,66),(154,34),(128,-6),(78,2)])
ruas={ # nome: (linha, largura)
 'Rua do Conjunto':([(-232,86),(-150,92),(-60,99),(-6,97),(76,90)],10),
 'Rua da Escola':([(76,90),(134,82),(206,84)],7),
 'Rua dos Blocos':([(76,90),(72,60),(68,0),(70,-14)],6),
 'Rua do Meio':([(130,86),(116,130),(106,170),(98,206)],6),
 'Rua do Campo':([(206,104),(246,103)],7),
 'Volta de Cima':([(98,206),(60,206),(14,206),(8,215),(18,262),(38,306),(74,326),(148,326),(204,120),(206,84)],6),
}
def fileiras(area,ang,L,D,passo,meta,folga=0.0):
    out=[];c=area.centroid
    for iy in range(-14,15):
        for ix in range(-40,41):
            r=box(-L/2,-D/2,L/2,D/2)
            r=translate(r,ix*(L+folga),iy*passo[0]+(0 if iy%2 else passo[1]))
            r=rotate(r,ang,origin=(0,0)); r=translate(r,c.x,c.y)
            if area.buffer(-1.2).contains(r): out.append(r)
    return out
rb=[LineString(l).buffer(w/2+1.0) for l,w in ruas.values()]
livre=lambda g:not any(g.intersects(r) for r in rb)
sob=[g for g in fileiras(casas,14,3.7,8.3,(18.1,-1.4),0) if livre(g)]
# BLOCO (Victor, 30/12): um par de laminas compridas de quatro andares, em niveis diferentes do morro; no meio, patio com as escadas e passarelas de concreto.
LC,LF,VAO,VIELA,PASSO=26,8,5,5,33.5   # lamina 26 x 8, vao de 5, viela de degrau entre blocos, passo entre fileiras (sobra rua interna com garagem coberta)
def peca(x0,y0,x1,y1,dx,dy,ang,c): return translate(rotate(translate(box(x0,y0,x1,y1),dx,dy),ang,origin=(0,0)),c.x,c.y)
def bl(area,ang,evita=None):
    c=area.centroid; melhor=[]
    for ox in range(0,31,2):
        for oy in range(0,34,2):
            o=[]
            for iy in range(-4,5):
                for ix in range(-5,6):
                    dx,dy=ix*(LC+VIELA)+ox,iy*PASSO+oy; h=VAO/2
                    p=dict(cima=peca(-LC/2,h,LC/2,h+LF,dx,dy,ang,c),baixo=peca(-LC/2,-h-LF,LC/2,-h,dx,dy,ang,c),patio=peca(-LC/2,-h,LC/2,h,dx,dy,ang,c),garagem=peca(-LC/2,-h-LF-1.4-5,LC/2-2.6,-h-LF-1.4,dx,dy,ang,c),viela=peca(LC/2,-h-LF,LC/2+VIELA,h+LF,dx,dy,ang,c),escadas=[peca(e-1.6,-h,e+1.6,h,dx,dy,ang,c) for e in(-8,0,8)])
                    k=p['cima'].union(p['baixo']).union(p['patio'])
                    if area.buffer(2.5).contains(k) and livre(k) and livre(p['garagem']) and not(evita and (k.distance(evita)<3 or p['garagem'].distance(evita)<2)): o.append(p)
            if len(o)>len(melhor): melhor=o
    for p in melhor: # viela so existe entre dois blocos
        p['viela']=p['viela'] if any(q is not p and q['cima'].distance(p['viela'])<.6 for q in melhor) else None
    return melhor
adm=rotate(box(84,100,110,113),-8); pB=bl(B,-9,adm); pA=bl(A1,-9)+bl(A2,-9)
bB=[g for p in pB for g in(p['cima'],p['baixo'])]; bA=[g for p in pA for g in(p['cima'],p['baixo'])]; gar=[p['garagem'] for p in pB+pA]
# estradinha de terra: sai da rua de cima, desce por tras dos blocos B, do lado do trem, e chega na churrasqueira
terra=[(12,206),(4,198),(-6,182),(-11,166),(-14,150),(-17,138),(-19,130)]
churras=rotate(box(-26.5,113.5,-10,130),-6)
# favelinha: casas pequenas e tortas em volta de uma viela que vai do campo ate a biqueira
viela=LineString([(258,140),(250,158),(268,178),(256,200),(276,222),(268,246),(284,268)])
atalho=[LineString([(268,178),(296,184)]),LineString([(256,200),(226,206)]),LineString([(276,222),(300,232)]),LineString([(250,158),(222,164)])]
morro=Polygon([(214,148),(304,146),(316,250),(300,262),(252,262),(222,240)])
fav=[]
for _ in range(9000):
    w,h=random.uniform(4,7.5),random.uniform(5,9); x,y=random.uniform(212,316),random.uniform(144,264)
    g=rotate(box(x-w/2,y-h/2,x+w/2,y+h/2),random.choice([0,90])+random.gauss(8,9))
    if morro.contains(g) and g.distance(viela)>1.1 and all(g.distance(a)>.8 for a in atalho) and all(g.distance(o)>.35 for o in fav): fav.append(g)

dele=min(sob,key=lambda g:g.centroid.distance(Point(118,176)))
longe=[]
tras=Polygon([(2,386),(206,386),(262,322),(270,300),(306,296),(345,262),(345,462),(-40,462)])
for _ in range(26000):
    w,h=random.uniform(4,8),random.uniform(4.5,9); x,y=random.uniform(-40,345),random.uniform(262,462)
    g=rotate(box(x-w/2,y-h/2,x+w/2,y+h/2),random.choice([0,90])+random.gauss(10+x*.05,8))
    if tras.contains(g) and abs((y-386)%26-13+4*math.sin(x/17))>1.6-13+13 and abs((x+y*.4)%38-19)>1.3 and all(g.distance(o)>.3 for o in longe[-1:]+[q for q in longe if abs(q.centroid.x-x)<12 and abs(q.centroid.y-y)<12]): longe.append(g)
# biqueira: lugar inventado, umas quadras para dentro da favela inventada (Victor, 30/12: perto, da para ir a pe)
biq=Polygon([(282,388),(308,384),(313,408),(287,411)]); viela_alta=[(284,268),(296,300),(286,326),(302,352),(292,374),(297,386)]
longe=[g for g in longe if g.distance(biq)>1.5 and g.distance(LineString(viela_alta))>1.2]
gramado=Polygon([(52,336),(74,334),(150,334),(176,336),(186,374),(40,374)])
muro=[(22,379),(200,379),(258,316),(268,296)] # termina antes da viela que sobe
print(len(pB),'blocos B em par',len(pA),'blocos A em par');print(len(longe),'casas atras do muro',len(fav),'casas na favelinha',len(sob),'sobrados',len(bB),'blocos B',len(bA),'blocos A',len(gar),'garagens')
f,ax=plt.subplots(figsize=(17,14.4),dpi=130); f.patch.set_facecolor('#12151b'); ax.set_facecolor('#12151b')
def pg(g,**k): ax.add_patch(P(list(g.exterior.coords),closed=True,**k))
for a,c in ((casas,'#1d2430'),(B,'#262021'),(A1,'#262021'),(A2,'#262021')): pg(a.buffer(2),fc=c,ec='#3b4452',lw=1)
ocup=[g.buffer(1.5) for g in sob+bB+bA+gar+[adm,churras]]+rb+[LineString(terra).buffer(3)]
mata=[Polygon([(-120,-70),(-10,-72),(30,0),(-16,36),(-20,72),(-120,68)]),Polygon([(-112,128),(-36,134),(-34,146),(-24,160),(-18,184),(2,214),(20,262),(36,318),(8,374),(-60,462),(-96,462)]),
      Polygon([(156,-70),(345,-70),(345,84),(212,72),(150,70),(160,20)]),Polygon([(196,268),(226,262),(262,270),(258,300),(196,366),(186,366)]),Polygon([(318,150),(345,150),(345,250),(324,262)]),
      Polygon([(-330,130),(-262,130),(-168,462),(-330,462)]),Polygon([(-330,-75),(-300,-75),(-262,60),(-262,120),(-330,120)]),Polygon([(-245,-75),(-190,-75),(-184,60),(-216,70)])]
def copa(a,n,r0,r1,ver):
    x0,y0,x1,y1=a.bounds
    for _ in range(n):
        q=Point(random.uniform(x0,x1),random.uniform(y0,y1)); r=random.uniform(r0,r1)
        if a.contains(q) and not (ver and any(o.intersects(q.buffer(r*.7)) for o in ocup)):
            pg(q.buffer(r),fc=random.choice(['#1f3a2a','#27452f','#2c4f35','#1b3326']),ec='none',zorder=1.2 if not ver else 5,alpha=.95)
for m in mata: copa(m,900,3,6.5,False)
for a_ in (B,A1,A2): copa(a_,260,1.6,3,True)
# avenida, ladeira e trilho
def rua(l,w,c,z=2):
    g=LineString(l).buffer(w/2,cap_style=1); pg(g,fc=c,ec='none',zorder=z)
av=[(-330,-80),(-268,40),(-226,130),(-122,460)]
rua(av,30,'#39424f'); rua(av,1.2,'#c9a24a',3)
tr=[(-172,-80),(-160,30),(-152,120),(-98,460)]
rua(tr,11,'#2a2f38',1)
for d in (-2.6,2.6): ax.plot([x+d for x,_ in tr],[y for _,y in tr],color='#8d97a6',lw=1.4,zorder=1.5)
for n,(l,w) in ruas.items(): rua(l,w,'#39424f')
cor=['#d98f5a','#c9775f','#b9a06a','#8fa37d','#7f94ab','#c7b9a0','#a97f8e']
for g in sob: pg(g,fc=random.choice(cor),ec='#12151b',lw=.6,zorder=4)
for g in bB+bA: pg(g,fc='#b9b2a4',ec='#6f6a60',lw=.8,zorder=4)
for p in pB+pA:
    pg(p['patio'],fc='#4d7a4a',ec='none',zorder=3.6)
    if p['viela']: pg(p['viela'],fc='#a98a78',ec='none',zorder=3)
    for e in p['escadas']: pg(e,fc='#e8a98f',ec='#7a4a3a',lw=.6,zorder=4.6)
    g=p['garagem']; pg(g,fc='#8fa3b3',ec='#dbe6ee',lw=.9,zorder=4)
rua(terra,3.4,'#8a6440',3); rua(terra,1.0,'#a37d55',3.1)
pg(churras,fc='#7d5f41',ec='#c79a66',lw=1.4,zorder=4); pg(rotate(box(-24.5,122.5,-16.5,128),-6,origin=churras.centroid),fc='#b5563c',ec='#f0c9b8',lw=.8,zorder=5)
for x,y in ((-22.5,118),(-17.5,117.2),(-13,121)): pg(Point(x,y).buffer(1.1),fc='#e8d9b8',ec='none',zorder=5)
pg(dele.buffer(1.3),fc='#ffd35a',ec='#fff',lw=1.6,zorder=6)
# comercio da rua do conjunto: (nome, lado, x, entra de verdade)
com=[('Farmácia','N',-118,1),('Padaria','N',-92,1),('Barbearia','N',-66,1),('Salão, açaí','N',-40,0),
     ('Mercado\ne caixa','S',-118,1),('Tabacaria','S',-92,1),('Tatuagem','S',-66,0),('Loja de tudo','S',-40,0),
     ('Bar com\nsinuca','N',-194,1),('Borracharia','S',-196,0)]
eixo=LineString(ruas['Rua do Conjunto'][0])
for n,s_,x,e in com:
    yr=eixo.intersection(LineString([(x,0),(x,200)])).y; y=yr+(19 if s_=='N' else -19)
    pg(box(x-11.5,y-11,x+11.5,y+11),fc='#e0684b' if e else '#8e5146',ec='#12151b',zorder=4)
    ax.text(x,y,n.replace(' ','\n',1) if '\n' not in n else n,color='#fff3ec',fontsize=8.6,ha='center',va='center',zorder=9,weight='bold')
def t(x,y,s,c='#e9edf3',fs=13,**k): ax.text(x,y,s,color=c,fontsize=fs,ha=k.pop('ha','center'),va='center',zorder=10,**k)
bx=dict(boxstyle='round,pad=.35',fc='#12151bdd',ec='none')
t(92,268,'CASAS',fs=20,weight='bold',bbox=bx); t(52,152,'BLOCOS B',fs=18,weight='bold',bbox=bx)
t(-55,141,'churrasqueira',c='#ffcf9a',fs=11,weight='bold',bbox=bx); t(-52,168,'estradinha\nde terra',c='#ffcf9a',fs=10.5,bbox=bx); t(30,42,'BLOCOS A',fs=15,weight='bold',bbox=bx); t(112,36,'BLOCOS A',fs=15,weight='bold',bbox=bx)
c=dele.centroid; t(c.x+5,c.y+1,'a casa dele',c='#ffd35a',fs=12,ha='left',bbox=bx)
pg(box(-14,90,-9,106),fc='#ffd35a',ec='none',zorder=7); ax.annotate('portaria\ndos blocos A',(-11.5,91),(-56,56),color='#ffd35a',fontsize=11,ha='center',va='center',arrowprops=dict(arrowstyle='-',color='#ffd35a'),bbox=bx,zorder=11)
pg(box(-168,18,-146,84),fc='#3f9c8b',ec='none',zorder=5); t(-157,51,'ESTAÇÃO',fs=11,rotation=85,weight='bold')
pg(box(-160,84,-148,100),fc='#3f9c8b',ec='none',zorder=5)
t(-206,196,'AVENIDA TEOTÔNIO',fs=13,weight='bold',rotation=72.5,bbox=bx)
t(-79,97.5,'RUA DO CONJUNTO',fs=9,rotation=4.4)
pg(adm,fc='#5fa8d8',ec='#cfe6f5',lw=1,zorder=5); c2=adm.centroid; t(c2.x,c2.y,'ADM',fs=9.5,c='#0d1b26',weight='bold')
pg(box(203,99,208,109),fc='#ffd35a',ec='none',zorder=7); ax.annotate('portaria\ndas casas',(205.5,99),(176,58),color='#ffd35a',fontsize=11,ha='center',va='center',arrowprops=dict(arrowstyle='-',color='#ffd35a'),zorder=11)
pg(gramado,fc='#3f7044',ec='#6fa074',lw=1,zorder=2)
for i in range(46):
    x=54+i*2.7; ax.plot([x,x-1.6],[334.5,341],color='#8a6b48',lw=1.3,zorder=2.5)
ax.plot(*zip(*muro),color='#e8e2d6',lw=4.5,zorder=5)
for g in longe: pg(g,fc=random.choice(['#b4694a','#c07a58','#a8604a','#8f8577','#9c9388','#7e9aa6','#c9a767','#a65f48']),ec='#12151b',lw=.4,zorder=1.6)
ax.annotate('',(-26,28),(-26,300),arrowprops=dict(arrowstyle='-|>',color='#ffffff',lw=2.2,ls=(0,(4,3))),zorder=11); t(-23,318,'ALTO',fs=11,weight='bold',bbox=bx); t(-27,14,'BAIXO',fs=11,weight='bold',bbox=bx); t(-23,232,'desce\nde leve',fs=10,bbox=bx)
t(113,358,'GRAMADO',fs=13,weight='bold',bbox=bx); t(22,366,'barranco\ne muro',fs=10.5,bbox=bx); t(170,424,'SÓ FAVELA ATÉ ONDE A VISTA ALCANÇA',fs=13,weight='bold',bbox=bx)
pg(box(93,83,97.5,92),fc='#ffd35a',ec='none',zorder=7); t(121,76,'portaria da ADM',c='#ffd35a',fs=10,bbox=bx)
for x,y in ((-11,98),(205.5,104),(95,88)):
    pg(Point(x-3,y+9).buffer(2.4),fc='#4da3ff',ec='#fff',lw=1,zorder=12); pg(Point(x+4,y-9).buffer(2.4),fc='#4da3ff',ec='#fff',lw=1,zorder=12)
pg(Point(-316,-47).buffer(2.4),fc='#4da3ff',ec='#fff',lw=1,zorder=12); t(-309,-47,'segurança: um no carro, um no pedestre',fs=11,ha='left',c='#a9d2ff',bbox=bx)
for g in fav: pg(g,fc=random.choice(['#b4694a','#c07a58','#a8604a','#8f8577','#9c9388','#7e9aa6','#c9a767']),ec='#12151b',lw=.5,zorder=4)
for l in [viela]+atalho: ax.plot(*l.xy,color='#6b5f55',lw=3 if l is viela else 2,zorder=3)
pg(box(246,84,304,136),fc='#31543a',ec='#5b8a66',lw=1.4,zorder=4); pg(box(249,87,301,133),fc='none',ec='#a9cfb1',lw=1,zorder=4.5)
ax.plot([275,275],[87,133],color='#a9cfb1',lw=1,zorder=4.5); pg(Point(275,110).buffer(6.5),fc='none',ec='#a9cfb1',lw=1,zorder=4.5)
t(275,110,'CAMPO',fs=13,weight='bold',bbox=bx); t(292,206,'FAVELINHA',fs=12,weight='bold',bbox=bx)
ax.plot(*zip(*viela_alta),color='#8a7a6b',lw=2.4,zorder=3); pg(biq,fc='#6a2f35',ec='#d0636b',lw=1.4,zorder=4); t(298,398,'biqueira',fs=11,c='#ffd0d3',weight='bold')
ax.plot([270,320],[-50,-50],color='#e9edf3',lw=3); t(295,-42,'50 metros',fs=11,bbox=bx)
ax.set_xlim(-335,340); ax.set_ylim(-75,456); ax.set_aspect('equal'); ax.axis('off')
t(-322,444,'RESIDENCIAL PALM LAME',fs=17,weight='bold',ha='left',bbox=bx); t(-322,-62,'salmão: escada aberta entre as duas lâminas      cinza: garagem coberta      laranja forte: entra de verdade primeiro',fs=11,ha='left',bbox=bx,c='#f0a58c')
f.savefig(AQ+'/conjunto.png',bbox_inches='tight',facecolor=f.get_facecolor(),pad_inches=.15)
r=lambda g:[[round(a,2),round(b,2)] for a,b in list(g.exterior.coords)[:-1]]
json.dump({'unidade':'m, x leste, y norte','casa_dele':r(dele),'sobrados':[r(g) for g in sob],'blocos_b':[r(g) for g in bB],'blocos_a':[r(g) for g in bA],'garagens':[r(g) for g in gar],'blocos':[{'grupo':n,'cima':r(p['cima']),'baixo':r(p['baixo']),'patio':r(p['patio']),'viela':r(p['viela']) if p['viela'] else None,'garagem':r(p['garagem']),'escadas':[r(e) for e in p['escadas']]} for n,q in(('B',pB),('A',pA)) for p in q],'estradinha':{'linha':terra,'largura':3.4,'piso':'terra batida'},'churrasqueira':r(churras),'ruas':{k:{'linha':l,'largura':w} for k,(l,w) in ruas.items()},'comercios':[{'nome':n.replace('\n',' '),'lado':l,'x':x,'entra':bool(e)} for n,l,x,e in com],'adm':r(adm),'portarias':{'adm':[95,88],'blocos_a':[-11,98],'casas':[205.5,104]},'campo':[246,84,304,136],'favelinha':[r(g) for g in fav],'favela_atras':[r(g) for g in longe],'gramado':r(gramado),'muro':muro,'viela':list(viela.coords),'viela_alta':viela_alta,'biqueira':r(biq),'avenida':av,'trilho':tr},open(AQ+'/conjunto.json','w'),ensure_ascii=False)
