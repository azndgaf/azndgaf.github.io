"""Rua Professor Frontino Guimarães (Vila Mariana): primeira rua de casas. Lê os mapas do GeoSampa em entrada/{uso,alt,via}v{0,1}.jpg e a tabela do cadastro,
e grava ../dados/rua-frontino-guimaraes.json e a planta. Eixos próprios: z anda pela rua (da Rio Grande para a rotatória), x para a esquerda de quem anda, y para cima.
Número de porta real NÃO entra: aqui mora gente. numero_jogo é inventado, fora da numeração da rua."""
import json
from relevo import ajusta
from scipy.optimize import linear_sum_assignment
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import median_filter
# cadastro (dado aberto): uso, terreno, construída, um vértice do lote. Sem porta e sem identificador.
TAB='10,231,261,332698,7390153;71,10294,28565,332580,7390226;10,350,150,332652,7390147;10,160,201,332691,7390152;10,199,300,332728,7390115;10,199,104,332695,7390113;10,143,140,332599,7390115;10,192,140,332599,7390115;81,319,243,332634,7390116;10,52,68,332586,7390174;10,248,245,332702,7390119;10,160,130,332684,7390151;10,225,232,332706,7390154;XX,362,0,332612,7390116;10,129,119,332588,7390159;12,154,120,332627,7390116;10,128,160,332595,7390140;14,399,332,332613,7390107;10,52,88,332590,7390167;10,160,130,332680,7390151;10,142,120,332619,7390116;10,372,400,332656,7390117;10,564,611,332687,7390099;10,47,70,332588,7390170;10,400,160,332666,7390117;10,133,135,332612,7390136;10,166,227,332601,7390143;31,133,240,332729,7390121;10,133,150,332730,7390158;14,189,160,332721,7390120;10,251,180,332709,7390120;10,144,130,332724,7390180;10,75,30,332763,7390268;10,176,210,332784,7390180;00,420,0,332856,7390245;00,2141,0,332771,7390130;10,62,70,332844,7390263;71,7652,24971,332867,7390127;10,110,90,332774,7390219;10,150,158,332783,7390253;10,204,213,332812,7390223;31,150,123,332747,7390238;10,180,254,332784,7390259;10,240,120,332850,7390190;10,141,170,332826,7390169;10,197,270,332802,7390195;40,75,120,332763,7390200;10,425,198,332817,7390212;10,125,105,332772,7390210;71,135,118,332741,7390214;10,430,231,332819,7390250;10,345,210,332814,7390228;40,105,76,332725,7390262;10,160,212,332769,7390199;10,125,100,332747,7390216;12,845,525,332842,7390255;14,1160,120,332801,7390147;10,75,50,332770,7390245;10,135,100,332721,7390245;62,860,62,332826,7390225;10,66,53,332771,7390265;71,93,67,332774,7390244;10,207,100,332785,7390193;10,175,72,332809,7390159;31,140,143,332713,7390216;31,178,178,332713,7390216;10,176,175,332794,7390149;10,196,213,332809,7390218;10,52,68,332832,7390266;10,425,365,332772,7390173;40,160,100,332743,7390224;10,135,90,332744,7390177;42,436,878,332785,7390261;62,1170,349,332911,7390106;10,125,50,332770,7390205;71,175,170,332736,7390197;10,189,200,332856,7390197;10,148,122,332759,7390196;71,160,126,332717,7390231;10,84,70,332845,7390268;10,145,202,332754,7390175;10,168,80,332787,7390144;10,100,105,332856,7390241;10,100,90,332856,7390241;10,75,50,332766,7390247;10,194,105,332777,7390232;10,109,50,332753,7390255;71,64,64,332767,7390267;10,160,136,332807,7390201;10,101,95,332807,7390201;10,100,90,332840,7390254;10,110,134,332750,7390225;10,150,80,332751,7390203;10,221,288,332773,7390216;40,150,110,332755,7390261;10,350,231,332801,7390209;42,190,139,332729,7390277;31,140,119,332719,7390240;40,214,600,332753,7390238'
import cv2,numpy as np,math,sys
from shapely.geometry import Polygon,LineString,Point
M=.18861; F={0:((332647,7390142),14),1:((332785,7390205),38)}
def utm(t,px,py):
    (cx,cy),a=F[t]; a=math.radians(a); dx=(px-763.5)*M; dy=(py-394.5)*M; return cx+dx*math.cos(a)+dy*math.sin(a),cy+dx*math.sin(a)-dy*math.cos(a)
def pix(t,x,y):
    (cx,cy),a=F[t]; a=math.radians(a); X,Y=x-cx,y-cy; return 763.5+(X*math.cos(a)+Y*math.sin(a))/M,394.5+(X*math.sin(a)-Y*math.cos(a))/M
AX=[(332559.5,7390120.5),(332570.4,7390125.9),(332595.1,7390135.3),(332623.0,7390145.0),(332632.5,7390148.3),(332637.6,7390150.0),(332643.8,7390151.2),(332676.2,7390155.0),(332704.1,7390158.6),(332714.0,7390159.9),(332732.6,7390164.0),(332741.9,7390166.1),(332756.7,7390170.5),(332769.3,7390176.4),(332775.4,7390179.7),(332781.8,7390184.2),(332789.8,7390190.9),(332802.5,7390202.4),(332806.9,7390206.8),(332812.5,7390213.7),(332824.1,7390230.6)]
# conferência: o eixo digitado cai em cima do eixo do mapa
for t in (0,1):
    im=cv2.imread(f'entrada/viav{t}.jpg').astype(int); m=(im[...,2]>200)&(im[...,1]<90)&(im[...,0]>200); D=cv2.distanceTransform((~m).astype(np.uint8),cv2.DIST_L2,5)
    L=LineString(AX); d=[]
    for s in np.arange(8,L.length-2,2):
        p=L.interpolate(s); x,y=pix(t,p.x,p.y)
        if 10<x<1515 and 10<y<780: d.append(D[int(y),int(x)])
    assert max(d)<2
L=LineString(AX); lots=[]
for t in (0,1):
    im=cv2.cvtColor(cv2.imread(f'entrada/usov{t}.jpg'),cv2.COLOR_BGR2RGB).astype(int); am=(im[...,0]>235)&(im[...,2]<185); w=((im[...,1]>150)&(im[...,2]>190)|(im.min(2)>95))&~am
    w=w.astype(np.uint8); w[:6]=1; w[-6:]=1; w[:,:9]=1; w[:,-9:]=1
    n,lb,stt,_=cv2.connectedComponentsWithStats((1-w).astype(np.uint8),connectivity=4)
    for i in range(1,n):
        if stt[i,4]<700: continue
        x,y,ww,hh=stt[i,:4]; toca=x<=9 or y<=6 or x+ww>=1518 or y+hh>=783
        m=(lb==i).astype(np.uint8); c=max(cv2.findContours(cv2.dilate(m,np.ones((3,3))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
        c=cv2.approxPolyDP(c,1.6,True)[:,0]; P=Polygon([utm(t,*q) for q in c]).buffer(0)
        if P.distance(L)<60 and P.area>30: lots.append(dict(t=t,P=P,toca=toca,cor=np.median(im[lb==i],0)))
u=[]
for l in sorted(lots,key=lambda l:l['toca']):
    if not any(l['P'].intersection(o['P']).area>.5*min(l['P'].area,o['P'].area) for o in u): u.append(l)
T=[r.split(',') for r in TAB.split(';')]; T=[(r[0],float(r[1]),float(r[2]),float(r[3]),float(r[4])) for r in T]
C=[]
for i,l in enumerate(u):
    V=np.array(l['P'].exterior.coords) if l['P'].geom_type=='Polygon' else np.array(l['P'].convex_hull.exterior.coords)
    for j,r in enumerate(T):
        d=np.hypot(V[:,0]-r[3],V[:,1]-r[4]).min(); e=abs(l['P'].area-r[1])/r[1]
        if d<2.6 and e<.25: C.append((d+e*12,i,j))
K=np.full((len(u),len(T)),9.)
for c,i,j in C: K[i,j]=c
for i,j in zip(*linear_sum_assignment(np.minimum(K,3.6))):
    if K[i,j]<3.5: u[i]['cad']=T[j]; u[i]['erro']=K[i,j]
# frente: raio a cada 0,5 m, para os dois lados
for l in u: l['hit']=[]
for s in np.arange(1,L.length,.5):
    p=L.interpolate(s); q=L.interpolate(min(L.length,s+.5)); a=L.interpolate(max(0,s-.5)); ux,uy=q.x-a.x,q.y-a.y; k=math.hypot(ux,uy); ux/=k; uy/=k
    for sg in (1,-1):   # +1 = esquerda de quem vai da Rio Grande para a rotatória
        r=LineString([(p.x,p.y),(p.x-uy*sg*26,p.y+ux*sg*26)]); b=None
        for l in u:
            g=r.intersection(l['P'])
            if not g.is_empty:
                d=g.distance(Point(p)); b=(d,l) if b is None or d<b[0] else b
        if b and b[0]<14: b[1]['hit'].append((s,sg,b[0],p.x-uy*sg*b[0],p.y+ux*sg*b[0]))

VAL=np.array([(i//10)*16+i%10 for i in range(100)]); dq=lambda v:int(np.abs(VAL-v).argmin())
O=np.array(AX[0]); dz=np.array(AX[-4])-O; dz=dz/np.hypot(*dz); dx=np.array([-dz[1],dz[0]])
loc=lambda x,y:[round(float((np.array([x,y])-O)@dx),2),round(float((np.array([x,y])-O)@dz),2)]
def eixo(s):
    p=L.interpolate(s); q=L.interpolate(min(L.length,s+.4)); a=L.interpolate(max(0,s-.4)); k=math.hypot(q.x-a.x,q.y-a.y); return p.x,p.y,(q.x-a.x)/k,(q.y-a.y)/k
def em(s,t): x,y,ux,uy=eixo(s); return loc(x-uy*t,y+ux*t)
# ---- relevo: curvas de 1 m e pontos cotados que cruzam o eixo
Z0=781.9; ss=np.arange(0,L.length,.25); PX=[np.array([pix(t,*eixo(s)[:2]) for s in ss])[:,0] for t in (0,1)]; sx=lambda t,x:float(ss[np.abs(PX[t]-x).argmin()])
cot=[(0,781.9)]+[(sx(0,x),c) for x,c in ((325,782),(400,783),(440,784),(503,785),(577,786),(640,787),(777,787.68),(955,788))]+[(sx(1,x),c) for x,c in ((667,789),(728,789.03),(948,790))]+[(L.length+8,790.3)]
cot=[c for i,c in enumerate(cot) if i==0 or c[0]>cot[i-1][0]+1]; H=PchipInterpolator([a for a,_ in cot],[b for _,b in cot]); Y=lambda s:round(float(H(s)-Z0),2)
# ---- guia e calçada
via=[cv2.cvtColor(cv2.imread(f'entrada/viav{t}.jpg'),cv2.COLOR_BGR2RGB).astype(int) for t in (0,1)]
def secao(s,sg):
    x,y,ux,uy=eixo(s)
    for t in (0,1):
        g=[]
        for k in np.arange(1.5,9,.06):
            px,py=pix(t,x-uy*sg*k,y+ux*sg*k)
            if not(10<px<1515 and 8<py<700): g=None; break
            c=via[t][int(py),int(px)]
            if abs(c-224).max()<16: g.append(k)
        if g and len(g)>5:
            b=[g[0]]
            for k in g[1:]:
                if k-b[-1]>.4: break
                b.append(k)
            return b[0],b[-1]-b[0]+.06
    return None
SS=np.arange(0,L.length,2.); G={}
for sg in (1,-1):
    r=[(s,)+q for s in SS if (q:=secao(s,sg)) and .6<q[1]<3 and 2.4<q[0]<5]; r=np.array(r); G[sg]=(r[:,0],median_filter(r[:,1],7),median_filter(r[:,2],7))
md=lambda s,sg,k:round(float(np.interp(s,G[sg][0],G[sg][k])),2)
est=sorted(set([0,6,12]+list(range(20,291,8))+[round(L.length,1)])); ln=lambda st_:dict(eixo=[em(s,0)+[Y(s)] for s in st_],meia=[[md(s,1,1),md(s,-1,1)] for s in st_],calcada=[[md(s,1,2),md(s,-1,2)] for s in st_])
NO=AX[0]
def trav(id_,nome,t,pts,nota=''):
    """pts: (px,py,cota ou None) na folha t"""
    q=[utm(t,a,b) for a,b,_ in pts]; d=np.r_[0,np.cumsum([math.dist(q[i],q[i+1]) for i in range(len(q)-1)])]; k=[(d[i],p[2]) for i,p in enumerate(pts) if p[2]]; f=PchipInterpolator([a for a,_ in k],[b for _,b in k])
    # dentro do cruzamento a travessa acompanha a rua principal; dos 9 aos 26 m passa para a altura medida
    dc=min(range(len(q)),key=lambda i:abs(q[i][0]-NO[0])+abs(q[i][1]-NO[1])) if id_=='rio-grande' else 0; l0=LineString(q); D=sorted(set([float(v) for v in d]+[float(d[dc]+v) for v in (-26,-21,-17,-13,-9,-5,5,9,13,17,21,26) if 0<d[dc]+v<d[-1]])); yn=[float(f(min(max(v,k[0][0]),k[-1][0]))) for v in D]; y0=float(f(d[dc]))
    def alvo(v,y):
        p=l0.interpolate(v); base=float(H(L.project(p))) if p.distance(L)<30 else y0; w=min(1,max(0,(p.distance(L)-6)/18)); w=w*w*(3-2*w); return base+(y-base)*w
    Q3=[(l0.interpolate(v).x,l0.interpolate(v).y,alvo(v,y)) for v,y in zip(D,yn)]
    # largura a cerca de 25 m do cruzamento
    l_=LineString(q); W=[]
    for s in np.arange(min(18,l_.length*.4),min(45,l_.length-2),2):
        p=l_.interpolate(s); e=l_.interpolate(s+.5); ux,uy=(e.x-p.x)/.5,(e.y-p.y)/.5; v=[]
        for sg in (1,-1):
            g=[k_ for k_ in np.arange(1.5,14,.08) if (lambda c:abs(c-224).max()<16)(via[t][min(788,max(0,int(pix(t,p.x-uy*sg*k_,p.y+ux*sg*k_)[1]))),min(1526,max(0,int(pix(t,p.x-uy*sg*k_,p.y+ux*sg*k_)[0])))])]
            if g: v+=[g[0],min(6,sum(1 for a in g if a-g[0]<6)*.08)]
        if len(v)==4: W.append(v)
    w=np.median(W,0) if W else [3.5,1.5,3.5,1.5]
    n=len(Q3); return dict(**({} if id_=='rio-grande' else dict(fecha=True,faixa=True)),id=id_,nome=nome,tipo='local',piso='asfalto',faixas=2,mao='a confirmar',sentido=1,eixo=[loc(*c[:2])+[round(c[2]-Z0,2)] for c in Q3],meia=[[round(float(w[0]),1),round(float(w[2]),1)]]*n,calcada=[[round(float(w[1]),1),round(float(w[3]),1)]]*n,nota=nota or None)
hs=lambda x:float(H(sx(0,x)))
travs=[trav('rio-grande','Rua Rio Grande',0,[(320,775,None),(332,575,None),(330,553,None),(320,517,780),(303,448,781),(286,392,781.9),(263,303,783),(240,232,784),(225,190,785),(204,105,786),(186,45,787)]),
 trav('maragliano','Rua Maragliano',0,[(1232,391,hs(1232)),(1200,340,789),(1152,282,790),(1137,251,None),(1126,220,None),(1123,197,790.9),(1131,168,791.28),(1145,115,792),(1205,5,None)]),
 trav('alcindo-parreira','Rua Alcindo Parreira',0,[(1232,391,hs(1232)),(1242,362,None),(1258,320,789),(1290,270,790),(1352,152,793.05),(1400,72,795),(1430,15,796.3)]),
 trav('coronel-lisboa','Rua Coronel Lisboa',0,[(1282,392,hs(1282)),(1273,430,None),(1270,448,788),(1248,492,787),(1228,540,786),(1212,588,785),(1196,630,784.21),(1154,735,783.11),(1135,784,None)])]
# ---- mobília
marc=[]
for t in (0,1):
    im=via[t]
    for tp,m in (('arvore',(im[...,0]<45)&(im[...,1]>70)&(im[...,1]<130)&(im[...,2]<45)),('poste',(im[...,0]>200)&(im[...,1]<70)&(im[...,2]<70)),('lixeira',(im[...,0]>210)&(im[...,1]>170)&(im[...,2]<90))):
        n,_,sv,cv_=cv2.connectedComponentsWithStats(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3))))
        for i in range(1,n):
            if sv[i,4]>=25 and cv_[i][1]<745:
                a=utm(t,*cv_[i])
                if not any(q[0]==tp and math.dist(q[1],a)<1.2 for q in marc): marc.append((tp,a))
rn=__import__('random').Random(5); C0=(332826.8,7390238.2); mob=[]; rot=[]
for tp,a in marc:
    p=Point(a); s=L.project(p); d=p.distance(L); rr=math.dist(a,C0)
    if rr<16: rot.append((tp,rr,a)); 
    elif d<8 and 1<s<L.length-1:
        x,y,ux,uy=eixo(s); sg=1 if ux*(a[1]-y)-uy*(a[0]-x)>0 else -1; t_=md(s,sg,1)+dict(poste=.35,arvore=.55,lixeira=.35)[tp]; q=em(s,sg*t_)
        mob.append(dict(tipo=tp,x=q[0],z=q[1],**({'porte':round(rn.uniform(.35,.9),2)} if tp=='arvore' else {'giro':-90 if sg>0 else 90}),**({'luz':True} if tp=='poste' else {})))
# ---- lotes
alt=[cv2.cvtColor(cv2.imread(f'entrada/altv{t}.jpg'),cv2.COLOR_BGR2RGB).astype(int) for t in (0,1)]
R=[]
for l in u:
    h=l['hit']
    if len(h)<4: continue
    sg=max((1,-1),key=lambda g:sum(q[1]==g for q in h)); h=[q for q in h if q[1]==sg]; r0=np.median([q[2] for q in h]); h=[q for q in h if q[2]<r0+2.5]
    if len(h)<4 : continue
    while len(h)>6 and abs(h[0][2]-h[2][2])>.7: h=h[1:]
    while len(h)>6 and abs(h[-1][2]-h[-3][2])>.7: h=h[:-1]
    a,b=h[0],h[-1]; s0,s1=a[0]-.25,b[0]+.25; P0=np.array(a[3:5]); P1=np.array(b[3:5]); d=P1-P0; k=np.hypot(*d); d=d/k; P0=P0-d*.22; P1=P1+d*.22; test=float(np.hypot(*(P1-P0))); nn=np.array([-d[1],d[0]])*sg
    A=l['P'].area; ca=l.get('cad'); co=l['cor']; cod=ca[0] if ca else ('XX' if co[1]>150 else f"{min(9,int(round(co[0]/16)))}?")
    # prédio: pixels verdes dentro do lote
    t=l['t']; Q=np.array([pix(t,*q) for q in l['P'].buffer(-.25).exterior.coords] if l['P'].buffer(-.25).geom_type=='Polygon' else []); m=np.zeros(alt[t].shape[:2],np.uint8); cv2.fillPoly(m,[np.round(Q).astype(int)],1)
    v=(m>0)&(alt[t].min(2)<60); ys,xs=np.nonzero(v); al=None; casa=None; proj=float(v.sum()*M*M)
    if proj>15:
        g=alt[t][ys,xs]; hh=np.array([round(round(c[0]/16) *0+round(c[0]/5/1)*0+dq(c[1])/10,1) for c in g[::3]]); vals,cnt=np.unique(np.round(hh*2)/2,return_counts=True); hm=vals[cnt.argmax()]; al=float(np.median(hh[np.abs(hh-hm)<=.5])); D=np.array([utm(t,x,y) for x,y in zip(xs[::3],ys[::3])]); f=(D-P0)@nn; rec=float(np.percentile(f,3)); fun=float(np.percentile(f,97)); w=(D-P0)@d
        vol=cv2.findContours(cv2.morphologyEx(v.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; vol=[c for c in vol if cv2.contourArea(c)*M*M>12]
        casa=dict(recuo_m=round(max(0,rec),1),comprimento_m=round(fun-rec,1),projecao_m2=round(proj),contornos=[[loc(*utm(t,*q)) for q in cv2.approxPolyDP(c,2.2,True)[:,0]] for c in vol])
    prof=float(max((np.array(l['P'].exterior.coords)-P0)@nn)); R.append(dict(sg=sg,s0=s0,s1=s1,P0=P0,P1=P1,test=test,A=A,cod=cod,cad=ca,al=al,casa=casa,prof=prof,P=l['P'],muro=[loc(*q) for q in LineString([q[3:5] for q in h]).simplify(.25).coords] if test>30 else None,toca=l['toca'],erro=l.get('erro')))
R.sort(key=lambda r:(-r['sg'],r['s0'])); lot=[]
for i,r in enumerate(R):
    u_='condomínio' if r['cod']=='XX' else 'residencial' if r['cod'][0]=='1' else 'não residencial'; ob=r['cad'][2] if r['cad'] and r['cad'][2] else None; proj=r['casa']['projecao_m2'] if r['casa'] else None; an=1; onde=''
    fam='casa' if u_=='residencial' else 'condominio' if u_=='condomínio' else 'comercio' if r['cod'][0] in '34' else 'nao_residencial'
    h_=r['al'] or 3.5; an=1 if h_<4.4 else 2 if h_>5.9 and h_<=8.8 else 3 if h_>8.8 else 1; onde='altura do GeoSampa'
    if 4.4<=h_<=5.9: an=2 if (ob and proj and ob/proj>=1.35) or (not ob and h_>5.2) else 1; onde='altura entre 4,4 e 5,9 m: decidido pela área construída / projeção' if ob else onde
    pl=[r['P0'],r['P1']] if r['sg']>0 else [r['P1'],r['P0']]; sc=(r['s0']+r['s1'])/2
    o=dict(id=('e' if r['sg']>0 else 'd')+f"{sum(1 for q in lot if q['lado']==('leste' if r['sg']>0 else 'oeste'))+1:02d}",numero=None,numero_jogo=int(1000+2*round(sc/2)+(0 if r['sg']>0 else 1)),rua='frontino',lado='leste' if r['sg']>0 else 'oeste',s=[round(float(r['s0']),1),round(float(r['s1']),1)],frente=[loc(*q) for q in pl],piso_y=[Y(r['s0' if r['sg']>0 else 's1']),Y(r['s1' if r['sg']>0 else 's0'])],testada_m=round(r['test'],1),fundo=round(min(r['prof'],60),1),terreno_m2=int(r['cad'][1]) if r['cad'] else round(r['A']),construida_m2=int(ob) if ob else None,
      altura_m=round(r['al'],1) if r['al'] else None,andares=an if r['test']<60 else None,uso=u_,uso_codigo=r['cod'] if '?' not in r['cod'] else None,uso_jogo=fam,contorno=[loc(*q) for q in list(r['P'].exterior.coords)[:-1]],**({'muro':r['muro']} if r['muro'] else {}),casa=r['casa'] if r['test']<60 else None)
    o['fonte']=dict(medido=['frente','testada_m','fundo','terreno_m2']+(['altura_m','casa'] if r['al'] else [])+(['construida_m2'] if ob else [])+(['uso_codigo'] if o['uso_codigo'] else []),andares=onde if o['andares'] else None,cadastro='casado por área e vértice' if r['cad'] else 'não casado: terreno medido no mapa e uso lido pela cor')
    lot.append(o)
for i,o in enumerate(lot):
    if o['uso_jogo']!='casa': continue
    c=o['casa'] or {}; viz=[p for p in lot if p['lado']==o['lado'] and p is not o and p['uso_jogo']=='casa' and min(abs(p['s'][0]-o['s'][1]),abs(o['s'][0]-p['s'][1]))<1 and p['altura_m'] and o['altura_m'] and abs(p['altura_m']-o['altura_m'])<=.4 and abs(p['testada_m']-o['testada_m'])<1.6]
    o['modelo']=('térrea' if o['andares']==1 else 'sobrado')+(' geminado' if viz else ''); o['vagas']=0 if c.get('recuo_m',0)<4 else 2 if o['testada_m']>=9 else 1; o['quintal_m']=round(max(0,o['fundo']-c.get('recuo_m',0)-c.get('comprimento_m',o['fundo'])),1)
cs=[o for o in lot if o['uso_jogo']=='casa']; ent=sorted(cs,key=lambda o:-o['testada_m'])[:30]
for o in cs: o['entravel']=o in ent
arv=[loc(*a) for tp,rr,a in rot if tp=='arvore' and rr<5]
J=dict(formato='obra-1',sobre='Rua Professor Frontino Guimarães, Vila Mariana: primeira rua de casas. Eixos próprios em metros: z anda pela rua, da Rua Rio Grande para a rotatória; x para a esquerda de quem anda; y para cima, 0 no cruzamento com a Rio Grande.',
 licenca='Dados: GeoSampa, Prefeitura de São Paulo, CC BY-SA 4.0 (este arquivo segue a mesma licença).',privacidade='Aqui mora gente. Número de porta real fica fora; numero_jogo é inventado e não existe na rua. A casa do jogo é criação nossa sobre o tamanho do lote: não retratar fachada, morador ou planta de verdade.',
 origem=dict(utm_31983=[float(O[0]),float(O[1])],eixo_z=[round(float(v),5) for v in dz],eixo_x=[round(float(v),5) for v in dx],cota_zero_m=Z0,y_em_relacao_a_paulista=round(Z0-815.86,2)),
 ruas=[dict(id='frontino',nome='Rua Professor Frontino Guimarães',tipo='residencial',piso='asfalto',faixas=2,mao='a confirmar',sentido=1,**ln(est))]+travs,
 rotatoria=dict(centro=loc(*C0),y=round(790.3-Z0,2),raio_eixo=7.8,raio_guia_externa=12.0,raio_ilha=3.6,arvores_na_ilha=len(arv),arvores=arv,entorno=[dict(tipo=tp,x=loc(*a)[0],z=loc(*a)[1]) for tp,rr,a in rot if rr>=5],saida=[loc(*q) for q in ((332831.1,7390244.7),(332835.8,7390258.0),(332838.6,7390269.9))],nota='raio da ilha estimado; o resto medido no mapa'),
 relevo_nota='Lido a olho nas curvas de 1 m: do lado d, os quintais ficam abaixo da rua (uns 2 m entre d08 e d20, uns 4 m entre d21 e d32); do lado e, depois da travessa, o fundo sobe uns 2 a 3 m. Pede muro de arrimo e escada.',
 lotes=lot,fundos=[],mobilia=mob)
if __name__=='__main__':
    json.dump(J,open('../dados/rua-frontino-guimaraes.json','w'),ensure_ascii=False,separators=(',',':'),default=float)
    from pathlib import Path; J['relevo']=ajusta(Path('../dados/rua-frontino-guimaraes.json').resolve()); json.dump(J,open('../dados/rua-frontino-guimaraes.json','w'),ensure_ascii=False,separators=(',',':'),default=float)
    for o in lot: print(o['id'],o['s'],o['testada_m'],o['fundo'],'T',o['terreno_m2'],'C',o['construida_m2'],'h',o['altura_m'],'a',o['andares'],o['uso'],o['uso_codigo'],o.get('modelo'),(o['casa'] or {}).get('recuo_m'),o.get('vagas'),o.get('quintal_m'),o['fonte']['cadastro'][:6])
    print(len(lot),'lotes',len(cs),'casas',len(ent),'entráveis',{t:sum(m['tipo']==t for m in mob) for t in('arvore','poste','lixeira')},len(arv)); print(J['ruas'][0]['meia'][::6],J['ruas'][0]['calcada'][::6]); [print(t['id'],t['meia'][0],t['calcada'][0],t['eixo']) for t in travs]
    # planta
    E_=6; xs=[p[0] for o in lot for p in o['frente']]; zs=[p[1] for o in lot for p in o['frente']]; x0,x1=min(xs)-45,max(xs)+40; z0,z1=min(zs)-15,max(zs)+30; T_=lambda p:(int((p[1]-z0)*E_),int((x1-p[0])*E_)); im=np.full((int((x1-x0)*E_),int((z1-z0)*E_),3),245,np.uint8)
    for r in J['ruas'][::-1]:
        for w,c in ((r['meia'][0][0]+r['calcada'][0][0],(215,215,215)),(r['meia'][0][0],(150,150,150))):
            for a,b in zip(r['eixo'],r['eixo'][1:]): cv2.line(im,T_(a),T_(b),c,int(2*w*E_),16)
    rc=J['rotatoria']; cv2.circle(im,T_(rc['centro']),int(12*E_),(150,150,150),-1,16); cv2.circle(im,T_(rc['centro']),int(3.6*E_),(120,190,120),-1,16)
    for r,o in zip(R,lot):
        l=r; cv2.polylines(im,[np.array([T_(loc(*q)) for q in l['P'].exterior.coords])],True,(120,120,120),1,16)
        for c in (o['casa'] or {}).get('contornos',[]): cv2.fillPoly(im,[np.array([T_(q) for q in c])],(150,215,150) if o.get('entravel') else (200,225,200) if o['uso_jogo']=='casa' else (90,160,235),16)
        cv2.polylines(im,[np.array([T_(q) for q in o.get('muro',o['frente'])])],False,(30,30,30),2,16); m_=np.mean(o['frente'],0); n_=np.array(loc(*(np.array(l['P'].centroid.coords[0])))); q=T_(m_+(n_-m_)*.75); cv2.putText(im,o['id'],(q[0]-10,q[1]),0,.42,(0,0,0),1,16); cv2.putText(im,f"{o['andares'] or '-'}a",(q[0]-8,q[1]+13),0,.36,(120,40,40),1,16)
    for m in mob+rc['entorno']+[dict(tipo='arvore',x=a[0],z=a[1]) for a in arv]: cv2.circle(im,T_((m['x'],m['z'])),4,{'poste':(0,0,220),'arvore':(0,130,0)}.get(m['tipo'],(0,200,230)),-1,16)
    cv2.imwrite('../dados/planta-frontino-guimaraes.png',im)
