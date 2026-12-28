"""Levantamento em dados, sem malha: Augusta inteira que já foi baixada, no formato combinado com o Construtor (campo/obra).
Grava ../dados/augusta-levantamento.json e ../dados/augusta-planta.png (para conferir a olho)."""
import lib
lib.TILES.update({'j0':((330454,7393612),47),'j1':((330273,7393419),47)})
from lib import *; import re, json, cv2
from shapely.geometry import Polygon, LineString, Point
from shapely.strtree import STRtree
from scipy.interpolate import PchipInterpolator
src=open('extrai.py').read(); exec(src.split('pred=[];lot=[]')[0]); exec('def borda'+src.split('def borda')[1].split('pred=junta')[0])
QT=['j1','j0',0,1,2,3]
def carrega():
    p=[];l=[]
    for t in QT:
        for col,c,ar in regioes(f'entrada/alt{t}.jpg'):
            F=int(np.abs(np.array([VAL[min(5*i,99)] for i in range(20)])-col[0]).argmin()); p.append((t,F*10+qd(col[1])[0]/10,[px2utm(t,*q) for q in c],ar*M*M))
        for col,c,ar in regioes(f'entrada/lot{t}.jpg'): l.append((t,[int(v) for v in qd(col)],[px2utm(t,*q) for q in c],ar*M*M))
    return junta(p),junta(l)
pred,lot=carrega()
# prédios colados com altura parecida saem da imagem como um só: a divisa oficial do lote separa; e o que falta numa folha é procurado nas outras
def separa(pred,lot):
    bruto=[]
    for t in QT:
        for col,c,ar in regioes(f'entrada/alt{t}.jpg',3):
            F=int(np.abs(np.array([VAL[min(5*i,99)] for i in range(20)])-col[0]).argmin()); e=(t,F*10+qd(col[1])[0]/10,[px2utm(t,*q) for q in c],ar*M*M); pg=Polygon(e[2]).buffer(0)
            if not pg.is_empty and pg.area>12: bruto.append((e,pg,borda(e)))
    R=[]; feito=None
    for e,pg in pred: R.append([e,pg])
    from shapely.ops import unary_union
    cheio=unary_union([p for _,p in R])
    for e,pg,b in sorted(bruto,key=lambda x:(x[2],-x[1].area)):      # tapa o que ficou sem prédio
        f=pg.difference(cheio)
        if f.area>.5*pg.area and f.area>14:
            f=max(getattr(f,'geoms',[f]),key=lambda q:q.area); R.append([e,f]); cheio=cheio.union(f)
    S=[]
    for e,pg in R:
        cortes=[(l,pg.intersection(l[1])) for l in lot]; cortes=[(l,q) for l,q in cortes if q.area>.12*pg.area and q.area>35]
        if len(cortes)<2: S.append((e,pg)); continue
        resto=pg
        for l,q in cortes:
            q=max(getattr(q,'geoms',[q]),key=lambda z:z.area); S.append(((e[0],e[1],list(q.exterior.coords),q.area),q)); resto=resto.difference(l[1].buffer(.05))
        for q in getattr(resto,'geoms',[resto]):
            if q.area>40: S.append(((e[0],e[1],list(q.exterior.coords),q.area),q))
    return S
n0=len(pred); pred=separa(pred,lot); print('prédios antes e depois de separar',n0,len(pred))
import dados as D0
R=[r for r in D0.R if r[0]>=0]
sj=lambda t,px:st(*px2utm(t,px,394))[0]
R+=[(sj('j0',p),a) for p,a in [(1206,816.15),(1107,816),(881,815),(709,814),(643,813),(593,812),(540,811),(480,810),(423,809),(370,808),(328,807),(264,806),(195,805),(165,804),(138,803)]]
R+=[(sj('j1',p),a) for p,a in [(1426,802),(1349,801),(1299,800),(1247,799),(1173,798),(1112,797),(1039,796),(958,795),(905,794),(865,793),(787,792),(673,791),(603,790),(532,789),(487,788),(427,787),(362,786),(253,785),(196,784),(141,783),(79,782)]]
R=sorted(R); alt=PchipInterpolator([a for a,_ in R],[b for _,b in R]); ZC,ZJ=31.6,-15.6     # s em que a rua encontra z=+24 e z=-24 do jogo
def Y(s):
    if ZJ<=s<=ZC: return 0.
    r=ZC if s>0 else ZJ; k=min(1,abs(s-r)/14); return float(alt(np.clip(s,R[0][0],R[-1][0]))-alt(r))*k*k*(3-2*k)
g2=lambda x,y:[round(float(v),2) for v in jogo(x,y)]
def em(s,t): (x,y),u=P(s); return g2(x+u[1]*t,y-u[0]*t)
# guias e calçadas
prof={-1:[],1:[]};pts=[]
for t in QT:
    B_,C_=D0.pts_via(t)
    for k,L in B_.items():
        for c in L:
            s,q=st(*px2utm(t,*c)); 
            if abs(q)<(13 if k in('lixeira','onibus') else 9.5): pts.append((k,float(s),float(q)))
    for px in range(12,1512,4):
        x,y=px2utm(t,px,394.5); s,q=st(x,y); y0=394.5-q/M
        for sg in (-1,1):
            v=[bool(C_[int(y0+sg*k),px]) if 0<=int(y0+sg*k)<789 else False for k in range(10,130)]
            if any(v):
                i=v.index(True); j=i
                while j<len(v) and v[j]: j+=1
                if j-i>5: prof[sg].append((s,(i+10)*M,(j+10)*M))
u=[]
for p in pts:
    if not any(p[0]==q[0] and abs(p[1]-q[1])<1.6 and abs(p[2]-q[2])<1.6 for q in u): u.append(p)
TJ=[('Alameda Santos',(330452.8,7393611.2)),('Alameda Jaú',(330363.5,7393515)),('Alameda Itu',(330269.9,7393416.2)),('Alameda Franca',(330176.6,7393317.4))]
trav=[dict(nome=n,s=round(float(st(*c)[0]),1),lados='os dois') for n,c in TJ]+[dict(nome=t['nome'],s=t['s'],lados={0:'os dois',1:'ímpar',-1:'par'}[t['lado']]) for t in D0.trav]
for t in trav:
    if 'Fernando' in t['nome']: t['lados']='par'
trav.sort(key=lambda t:t['s']); S0_,S1_=trav[0]['s'],1042.3
def guia(sg,s,k):
    a=[p[k] for p in prof[sg] if abs(p[0]-s)<10]; return float(np.median(a)) if a else None
def medido(s): return all(abs(s-t['s'])>13 for t in trav) and not -22<s<38
ss=[s for s in np.arange(S0_+13,S1_-12,8)]; eixo=[]
fx={(sg,k):[(s,guia(sg,s,k)) for s in np.arange(S0_,S1_,4) if medido(s) and guia(sg,s,k)] for sg in(-1,1) for k in(1,2)}
val=lambda sg,k,s:round(float(np.interp(s,*zip(*fx[sg,k]))),2)
def linha(ss): return dict(eixo=[[*em(s,0),round(Y(s),2)] for s in ss],s=[round(float(s),1) for s in ss],meia=[[val(-1,1,s),val(1,1,s)] for s in ss],calcada=[[round(val(-1,2,s)-val(-1,1,s),2),round(val(1,2,s)-val(1,1,s),2)] for s in ss])
centro=[ZC]+[s for s in np.arange(36,S1_,8)]; jard=[s for s in np.arange(S0_,-19,8)]+[ZJ]
fo=dict(tracado='GeoSampa segmento_logradouro',relevo='GeoSampa curvas de 1 m',larguras='GeoSampa calcada',faixas='OpenStreetMap até 170 m da Paulista; além disso, estimado')
ruas=[dict(id='augusta-centro',nome='Rua Augusta',tipo='secondary',piso='asfalto',faixas=3,mao='dupla',sentido='os dois',**linha(centro),fonte=fo),dict(id='augusta-jardins',nome='Rua Augusta',tipo='secondary',piso='asfalto',faixas=4,mao='dupla',sentido='os dois',**linha(jard),fonte=fo)]
# numeração: extremos dos trechos do GeoSampa
NS=[(-540,2270),(-404,2134),(-268,1990),(-132,1870),(11,1740),(179,1540),(291,1440),(400,1340),(508,1220),(647,1070),(724,1004),(1042,700)]
nesp=lambda s:np.interp(s,[a for a,_ in NS],[b for _,b in NS])
USO={0:'terreno',1:'terreno',10:'residência',13:'residência coletiva',14:'residência com comércio',15:'residência com comércio',20:'apartamentos',21:'apartamentos',22:'apartamentos com loja',30:'escritórios',31:'escritórios',32:'escritórios com loja',40:'loja',41:'loja com residência',42:'loja com residência',43:'comércio ou serviço',44:'comércio ou serviço',50:'indústria',60:'garagem ou oficina',61:'estacionamento ou posto',62:'estacionamento ou posto',63:'estacionamento ou posto',70:'cinema, teatro ou clube',71:'cinema, teatro ou clube',80:'hotel ou pensão',81:'hotel ou pensão'}
LT=[]
for (t,c,U,a),pg in lot:
    q=[st(*x) for x in U]; tt=[x[1] for x in q]; mt=min(map(abs,tt))
    if mt>17 or max(c)==99: continue
    s_=[x[0] for x in q if abs(x[1])<mt+2.5]; a0,a1=min(s_),max(s_)
    if a1-a0<2.5: continue
    e=nesp((a0+a1)/2); k=min((v for v in range(5,26) if abs(v-c[0])<=1),key=lambda v:abs(100*v+c[1]-e),default=None); n=100*k+c[1] if k else None
    LT.append(dict(lado=1 if np.mean(tt)>0 else -1,num=n if n and abs(n-e)<130 else None,uso=c[2],pg=pg))
PR=[]
for (t,h,U,a),pg in pred:
    q=[st(*x) for x in pg.exterior.coords]; s=[x[0] for x in q]; tt=np.array([x[1] for x in q])
    if a<14 or h<2.4 or np.abs(tt).min()<5 or np.mean(s)<S0_ or np.mean(s)>S1_: continue
    PR.append(dict(h=round(float(h),1),pg=pg,s0=min(s),s1=max(s),mt=float(np.abs(tt).min()),lado=1 if tt.mean()>0 else -1))
T=STRtree([p['pg'] for p in PR]); lotes=[];fundos=[]
CORR={(1,'ESP'):None}
for p in PR:
    vis=[]
    if p['mt']<24:
        for s in np.arange(p['s0']+.25,p['s1'],.5):
            (x,y),d=P(s); r=(d[1]*p['lado'],-d[0]*p['lado']); A_=(x+r[0]*8,y+r[1]*8) if p['mt']>8.05 else (x+r[0]*7,y+r[1]*7); l=LineString([A_,(x+r[0]*30,y+r[1]*30)]); i=l.intersection(p['pg'])
            if i.is_empty: continue
            k=i.distance(Point(A_))
            if all(PR[j] is p or PR[j]['pg'].intersection(l).is_empty or PR[j]['pg'].intersection(l).distance(Point(A_))>k-.3 for j in T.query(l)): vis.append((s,k+math.dist(A_,(x,y))))
    ct=[g2(*c) for c in p['pg'].simplify(.25).exterior.coords[:-1]]; sm=(p['s0']+p['s1'])/2
    if len(vis)<4: fundos.append(dict(altura_m=p['h'],contorno=ct)); continue
    s0,s1=vis[0][0]-.25,vis[-1][0]+.25; t0=float(np.median([v[1] for v in vis])); a,b=em(s0,p['lado']*t0),em(s1,p['lado']*t0)
    # quem olha da rua para o lado ímpar (t>0) vê o centro à esquerda; para o lado par, à direita
    fr=[b,a] if p['lado']>0 else [a,b]
    L=[l for l in LT if l['lado']==p['lado'] and l['pg'].intersection(p['pg']).area>.4*p['pg'].area]; L=max(L,key=lambda l:l['pg'].intersection(p['pg']).area) if L else None
    n=L['num'] if L and L['num'] else int(round(float(nesp(sm)))); n+=(n%2==0)==(p['lado']>0); ct2=[st(*c) for c in p['pg'].exterior.coords]; prof_=max(abs(c[1]) for c in ct2)-t0
    com=L and L['uso'] in(14,15,22,32,40,41,42,43,44); esq=any(abs(e-t['s'])<11 for t in trav for e in(p['s0'],p['s1']))
    ja=-31<a[1]<31 or any(Polygon([(x0,z0),(x1,z0),(x1,z1),(x0,z1)]).intersection(Polygon(ct)).area>.25*Polygon(ct).area for x0,x1,z0,z1 in((480.5,560,22.6,66.6),(581,609,22,48),(610,690,22,70),(440.5,563.5,-86,-24),(579,609,-62,-26)))
    lotes.append(dict(id=f"{'i' if p['lado']>0 else 'p'}{n}",rua='augusta-centro' if sm>0 else 'augusta-jardins',lado='impar' if p['lado']>0 else 'par',numero=n,s0=round(s0,1),s1=round(s1,1),frente=fr,frente_m=round(s1-s0,1),recuo_m=round(max(0,t0-val(p['lado'],2,sm)),1),fundo=round(prof_,1),contorno=ct,altura_m=p['h'],andares=max(1,round(p['h']/3.15)),piso_y=[round(Y(s1 if p['lado']>0 else s0)+.15,2),round(Y(s0 if p['lado']>0 else s1)+.15,2)],uso=USO.get(L['uso'],'outro') if L else None,uso_codigo=L['uso'] if L else None,comercio_no_terreo=bool(com) if L else None,nome_publico={'i1475':'Espaço Augusta de Cinema','i2075':'CineSesc'}.get(f"{'i' if p['lado']>0 else 'p'}{n}"),lado_obra='oeste' if p['lado']>0 else 'leste',tipo=None,decada=None,material=None,cor=None,estado=None,terreo=[],esquina=bool(esq),ja_no_jogo=bool(ja),conferido_na_rua=False,
      fonte=dict(medido=['contorno','altura_m','frente','recuo_m','piso_y']+(['uso_codigo']+(['numero'] if L['num'] else []) if L else []),estimado=['andares']+([] if L and L['num'] else ['numero']),falta_ver_na_rua=['tipo','decada','material','cor','estado','terreo'])))
for sd in ('par','impar'):      # duas frentes não ocupam o mesmo metro de calçada
    q=sorted([l for l in lotes if l['lado']==sd],key=lambda l:l['frente_m'],reverse=True)
    for i,a in enumerate(q):
        for b in q[i+1:]:
            if b.get('fora') or a.get('fora'): continue
            o=min(a['s1'],b['s1'])-max(a['s0'],b['s0'])
            if o<=1: continue
            if o>.8*b['frente_m'] and b['numero']==a['numero']: b['fora']=1; continue
            n0,n1=(a['s0'],b['s0']) if a['s0']<b['s0'] else (b['s1'],a['s1'])
            if n1-n0<3: b['fora']=1; continue
            k=[(a['s0'],0),(a['s1'],1)]; fr=a['frente'] if a['lado']=='par' else a['frente'][::-1]; L_=a['s1']-a['s0']; pt=lambda s:[round(fr[0][j]+(fr[1][j]-fr[0][j])*(s-k[0][0])/L_,2) for j in(0,1)]
            nf=[pt(n0),pt(n1)]; a.update(s0=round(n0,1),s1=round(n1,1),frente_m=round(n1-n0,1),frente=nf if a['lado']=='par' else nf[::-1])
lotes=[l for l in lotes if not l.pop('fora',None)]
from iptu import acha
for l in lotes:
    r=acha(l['numero'],l['lado']) if 'numero' in l['fonte']['medido'] else None
    if r:
        l['numero']=r['porta']; l['id']=l['id'][0]+str(r['porta'])
        if r['uso'][0]!='?' and r['uso']!='XX': l['uso_codigo']=int(r['uso']); l['uso']=USO.get(int(r['uso']),'outro'); l['fonte']['uso']='cadastro, código exato'
        else: l['fonte']['uso']='cadastro, código pode errar por 1'
        l['terreno_m2']=r['terreno']; l['construida_m2']=r['construida']
lotes.sort(key=lambda l:(l['s0'])); v={}
for l in lotes: v[l['id']]=v.get(l['id'],0)+1; l['id']+='' if v[l['id']]==1 else 'abcdef'[v[l['id']]-2]
mob=[]
NM=dict(arvore='arvore',luz='poste',onibus='ponto_onibus',lixeira='lixeira',semaforo='controlador_semaforo')
for k,s,q in u:
    if S0_<s<S1_ and not ZJ-3<s<ZC+3: sg=1 if q>0 else -1; x,z=em(s,q); d=em(s+1,q); mob.append(dict(tipo=NM[k],x=x,z=z,s=round(s,1),lado='impar' if sg>0 else 'par',giro=round(math.degrees(math.atan2(d[1]-z,d[0]-x)),1)))
J=dict(exemplo=False,licenca='CC BY-SA 4.0: dados derivados do GeoSampa, Prefeitura de São Paulo',sobre='Levantamento da Rua Augusta, da Alameda Franca (Jardins) à Rua Dona Antônia de Queirós. O que só se vê na rua está nulo, de propósito: não foi inventado.',eixos='x rumo à Consolação, y para cima, z rumo ao centro; metros; y=0 no asfalto da Paulista',cota_zero_m=dict(centro=round(float(alt(ZC)),2),jardins=round(float(alt(ZJ)),2)),travessas=[dict(t,x=em(t['s'],0)[0],z=em(t['s'],0)[1],y=round(Y(t['s']),2)) for t in trav],cotas_reais=[[round(float(a),1),b] for a,b in R if S0_-5<a<S1_+5],ruas=ruas,lotes=lotes,fundos=fundos,mobilia=mob)
json.dump(J,open('../dados/augusta-levantamento.json','w'),ensure_ascii=False,separators=(',',':'),default=float)
if __name__=='__main__':
    from collections import Counter
    print('lotes',len(lotes),Counter(l['rua'] for l in lotes),'com uso',sum(l['uso_codigo'] is not None for l in lotes),'número medido',sum('numero' in l['fonte']['medido'] for l in lotes),'já no jogo',[l['id'] for l in lotes if l['ja_no_jogo']]); print(Counter(m['tipo'] for m in mob)); print([(t['nome'],t['s'],round(Y(t['s']),1)) for t in trav])
    for sd in('par','impar'):
        q=[l for l in lotes if l['lado']==sd and 'numero' in l['fonte']['medido']]; print(sd,'fora de ordem',[(a['id'],b['id']) for a,b in zip(q,q[1:]) if b['numero']>a['numero']+4])
    for nome,(a,b) in dict(jardins=(S0_,-10),centro=(25,560),centro2=(540,S1_)).items():   # planta em faixas, lado ímpar embaixo
        k=5; W_=int((b-a)*k)+40; im=np.full((74*k+20,W_,3),245,np.uint8); f=lambda s,t:(int(20+(s-a)*k),int(im.shape[0]/2+t*k))
        inv=np.linalg.inv(B); s_t=lambda c:st(*((np.array(c)-tb)@inv))
        for l in fundos+lotes:
            q=[s_t(c) for c in l['contorno']]
            if a-30<np.mean([c[0] for c in q])<b+30: c=(215,215,215) if 'id' not in l else (120,190,120) if l['uso_codigo'] in(10,13,20,21) else (90,170,240) if l['comercio_no_terreo'] else (200,160,110) if l['uso_codigo'] is not None else (180,180,200); A=np.array([f(*x) for x in q]); cv2.fillPoly(im,[A],c); cv2.polylines(im,[A],True,(70,70,70),1)
        for sg in(-1,1):
            for kk in(1,2): cv2.polylines(im,[np.array([f(s,sg*val(sg,kk,s)) for s in np.arange(a,b,4)])],False,(60,60,60) if kk==1 else (160,120,60),2)
        for l in lotes:
            if a<l['s0']<b: x,y=f((l['s0']+l['s1'])/2,(1 if l['lado']=='impar' else -1)*(12 if l['lado']=='impar' else 10)); cv2.putText(im,str(l['numero']),(x-14,y),0,.38,(0,0,0),1); cv2.putText(im,f"{l['altura_m']:.0f}m",(x-10,y+13),0,.34,(150,30,30),1)
        for m in mob:
            if a<m['s']<b: s,t=s_t((m['x'],m['z'])); cv2.circle(im,f(s,t),4,dict(arvore=(40,120,30),poste=(30,30,220),ponto_onibus=(20,180,20),lixeira=(0,190,230)).get(m['tipo'],(220,60,20)),-1)
        for t in trav:
            if a-5<t['s']<b+5: x,y=f(t['s'],0); cv2.line(im,(x,0),(x,im.shape[0]),(200,100,200),1); cv2.putText(im,t['nome'].encode('ascii','ignore').decode()+f" y={Y(t['s']):.1f}",(min(x+4,W_-190),16),0,.42,(140,0,140),1)
        cv2.imwrite(f'../dados/planta-{nome}.png',im)
