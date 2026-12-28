"""augusta.json: junta prédio, lote, uso, número, relevo e mobiliário num arquivo só, com a origem de cada dado."""
from dados import *
from shapely.strtree import STRtree
import json, random, datetime
def Yq(s,t):
    """altura do chão em (s, t), já com a subida das travessas fora da faixa da Augusta"""
    y=float(Y(s)); 
    for c in trav:
        if c['lado'] and np.sign(t)!=c['lado']: continue
        if abs(s-c['s'])<14 and abs(t)>8.2: y=float(Y(c['s']))*(1)+(abs(t)-8.2)*c['rampa'][0 if t<0 else 1]*1.0+(float(Y(s))-float(Y(c['s'])))*max(0,1-(abs(t)-8.2)/10)
    return y
Gs=lambda sg,s,k:float(np.interp(s,g[~np.isnan(GU[sg][k])],GU[sg][k][~np.isnan(GU[sg][k])]))
def livre(sg,s): # posição limpa da guia: fora das bocas de rua
    return Gs(sg,s,0)
def g2(x,y): q=jogo(x,y); return float(q[0]),float(q[1])
ruas=[LineString([g2(*p) for p in E])]+[LineString([g2(*p) for p in t['linha']]) for t in trav]
QUADRAS=[('Q1',31,186),('Q2',186,291),('Q3',291,400),('Q4',400,508),('Q5',508,724),('Q6',724,1042)]
USO={0:'terreno',1:'terreno',10:'residência',13:'residência coletiva',14:'residência com comércio',15:'residência com comércio',22:'apartamentos com loja no térreo',30:'escritórios',31:'escritórios',32:'escritórios com loja',40:'loja',41:'loja com residência',42:'loja com residência',43:'comércio ou serviço',44:'comércio ou serviço',50:'indústria',60:'garagem ou oficina',61:'estacionamento ou posto',62:'estacionamento ou posto',63:'estacionamento ou posto',70:'cinema, teatro ou clube',71:'cinema, teatro ou clube',80:'hotel ou pensão',81:'hotel ou pensão',91:'outro'}
# número da porta pela posição (segmentos numerados do GeoSampa), usado para conferir e para preencher
NS=[(11,1740),(179,1540),(291,1440),(400,1340),(508,1220),(647,1070),(724,1004),(1042,700)]
nesp=lambda s:np.interp(s,[a for a,_ in NS],[b for _,b in NS])
lotes=[]
for (t,c,U,a),pg in lot:
    q=[st(*u) for u in U]; tt=[x[1] for x in q]; mt=min(map(abs,tt))
    if mt>17 or max(c)==99: continue
    lado=1 if np.mean(tt)>0 else -1; ss=[x[0] for x in q if abs(x[1])<mt+2.5]; s0,s1=min(ss),max(ss)
    if s1-s0<2.5 or s0<30: continue
    n=c[1]+100*min(range(5,22),key=lambda k:abs(100*k+c[1]-nesp((s0+s1)/2))+(0 if abs(k-c[0])<=1 else 60)); lotes.append(dict(lado=lado,s0=s0,s1=s1,num=n,uso=c[2],pg=pg))
# prédios
import re
P=[]
for i,((t,h,U,a),pg) in enumerate(pred):
    q=[st(*u) for u in pg.exterior.coords]; tt=np.array([x[1] for x in q]); ss=np.array([x[0] for x in q]); mt=np.abs(tt).min()
    if mt<5 or h<2.4: continue
    if a<14: continue
    gp=Polygon([g2(*c) for c in pg.exterior.coords]).buffer(0).simplify(.25)
    if gp.geom_type!='Polygon' or gp.centroid.y<25: continue
    P.append(dict(h=round(float(h),1),pg=pg,gp=gp,s=float(np.mean(ss)),t=float(np.mean(tt)),mt=float(mt),s0=float(ss.min()),s1=float(ss.max()),lado=1 if np.mean(tt)>0 else -1))
P.sort(key=lambda p:(p['lado'],p['s']))
T=STRtree([p['gp'] for p in P])
rn=random.Random(1578)
OVR={}   # correções à mão: chave = (lado, s aproximado)
def visivel(p):
    # frente para a Augusta: raios de 1 em 1 m a partir da calçada
    n=0
    for s in np.arange(p['s0']+.3,p['s1']-.2,1.0):
        (x,y),u=P_(s); r=np.array([u[1],-u[0]])*p['lado']; a=g2(x+r[0]*8,y+r[1]*8); b=g2(x+r[0]*30,y+r[1]*30); l=LineString([a,b]); d=l.intersection(p['gp'])
        if d.is_empty: continue
        k=d.distance(Point(a)); ok=all(P[j] is p or P[j]['gp'].intersection(l).is_empty or P[j]['gp'].intersection(l).distance(Point(a))>k-.3 for j in T.query(l)); n+=ok
    return n
from eixo import P as P_
for p in P:
    p['frente']=visivel(p) if p['mt']<24 else 0
    L=[l for l in lotes if l['lado']==p['lado'] and l['pg'].intersection(p['pg']).area>.4*p['pg'].area]
    p['lote']=max(L,key=lambda l:l['pg'].intersection(p['pg']).area) if L else None
def estilo(p):
    h=p['h']; u=p['lote']['uso'] if p['lote'] else None; w=p['frente']
    if u in(80,81): return 'hotel' if h<40 else 'anos80'
    if u in(60,61,62,63) and h<16: return 'estacionamento'
    if h<9.6: return 'sobrado' if w<8.5 and u not in(70,71,43,44) else 'comercial'
    if h<15: return rn.choice(['comercial','sobrado','comercial','anos40'])
    if u in(30,31,32) or (h>30 and p['s']<190): return rn.choice(['escritorio','escritorio','moderno'])
    if h<34: return rn.choice(['anos40','anos60','anos60','anos40'])
    if h<62: return rn.choice(['anos60','anos80','anos60','anos80','moderno'])
    return rn.choice(['moderno','anos80'])
for i,p in enumerate(P): p['id']=i; p['estilo']=estilo(p)
if __name__=='__main__':
    from collections import Counter
    F=[p for p in P if p['frente']>1]; print(len(P),'prédios',len(F),'com frente',len(lotes),'lotes'); print(Counter(p['estilo'] for p in F))
    for p in F: print(p['lado'],round(p['s0']),round(p['s1']),'fr',p['frente'],'rec',round(p['mt'],1),'h',p['h'],p['estilo'],(p['lote']['num'],p['lote']['uso']) if p['lote'] else '-')
