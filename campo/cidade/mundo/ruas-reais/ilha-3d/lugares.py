import json,pickle,numpy as np,math
from pyproj import Transformer
O='/home/claude/ilha/v3/'; b=json.load(open(O+'base.json')); T=np.load(O+'terra.npz'); tr=Transformer.from_crs(4326,31983,always_xy=True); c=np.array(b['c']); MA=pickle.load(open('malha.pkl','rb')); MD=pickle.load(open('mao.pkl','rb'))['D']; S=[(0,c,l,MD[i]) for i,(c,t,l) in enumerate(MA['ar']) if t==0 and c!='SERRA']; ex=json.load(open(O+'extra.json')); J,Re=b['jogo'],b['real']
seg=np.array([(*l[i],*l[i+1]) for _,_,l,_ in S for i in range(len(l)-1)]); SM=np.array([m for _,_,l,m in S for i in range(len(l)-1)])
def pos(k,lon,lat): return np.array(tr.transform(lon,lat))-c-np.array(Re[k])+np.array(J[k])
def gruda(q,alvo):
    a,d=seg[:,:2],seg[:,2:]-seg[:,:2]; L=(d**2).sum(1)+1e-6; t=np.clip(((q-a)*d).sum(1)/L,0,1); r=a+d*t[:,None]; D=np.hypot(*(r-q).T); v=alvo-q; v/=np.hypot(*v)+1e-9; al=np.abs((d*v).sum(1))/np.sqrt(L); s=D+np.where(al<.9,60,0)+(1-al)*500+np.where(L<100,20,0)+np.where((SM!=0)&(np.sign((d*v).sum(1))*SM<0),70,0); i=s.argmin(); u=d[i]/math.sqrt(L[i]); u=u*np.sign((u*v).sum() or 1); return r[i],math.atan2(-u[1],u[0]),D[i],al[i]
P=[('Avenida Paulista','paulista_augusta',(-46.6625,-23.5556),(-46.6560,-23.5613)),('Rua Augusta, descendo para o centro','paulista_augusta',(-46.6588,-23.5565),(-46.6530,-23.5515)),('Augusta, lado dos Jardins','paulista_augusta',(-46.6612,-23.5590),(-46.6660,-23.5625)),('9 de Julho','paulista_augusta',(-46.6545,-23.5590),(-46.6500,-23.5535)),('Avenida Sumaré','perdizes',(-46.6765,-23.5380),(-46.6757,-23.5440)),('Ladeiras de Perdizes','perdizes',(-46.6730,-23.5400),(-46.6770,-23.5370)),('Centro','centro',(-46.6390,-23.5470),(-46.6340,-23.5500)),('Parque Ibirapuera','ibirapuera',(-46.6545,-23.5830),(-46.6600,-23.5900)),('Morumbi','morumbi',(-46.7170,-23.6010),(-46.7100,-23.5960)),('Paraisópolis','paraisopolis',(-46.7270,-23.6150),(-46.7300,-23.6180)),('Interlagos','interlagos',(-46.6930,-23.6930),(-46.6930,-23.6990)),('Grajaú','grajau',(-46.6975,-23.7365),(-46.6930,-23.7430)),('Santana','santana',(-46.6255,-23.5010),(-46.6270,-23.4930))]
R=[]
for n,k,a,d in P: q,an,D,al=gruda(pos(k,*a),pos(k,*d)); R.append([n,round(q[0],1),round(q[1],1),round(an,3)]); print(n,np.round(q),round(math.degrees(an)),round(D),round(al,2))
g=J['grajau']; ys=ex['ysul']; cx=ex['cxs']
R.append(['Diadema',*[None]*3]); q,an,D,al=gruda(np.array(J['diadema'])+[0,200],np.array(J['diadema'])+[600,-300]); R[-1]=['Diadema',round(q[0],1),round(q[1],1),round(an,3)]
q,an,D,al=gruda(np.array([cx-900,ys-4000]),np.array([cx+500,ys-4150])); R.append(['Orla da Baixada',round(q[0],1),round(q[1],1),round(an,3)]); q,an,D,al=gruda(np.array([cx+200,ys-1700]),np.array([cx+200,ys-3000])); R.append(['Baixada, por dentro',round(q[0],1),round(q[1],1),round(an,3)])
DK=json.load(open('decks.json')); mi=np.array(tr.transform(-46.6535,-23.5385))-c-np.array(Re['centro'])+np.array(J['centro']); cand=[]
for w,p in DK:
    p=np.array(p); L=np.hypot(*np.diff(p[:,:2],axis=0).T).sum(); cand.append((L,w,p))
cand.sort(key=lambda a:-a[0]); print([(round(a[0]),a[1],np.round(a[2][len(a[2])//2][:2])) for a in cand[:8]])
al_=min((a for a in cand if a[0]>40 and a[1]>6),key=lambda a:np.hypot(*(a[2][len(a[2])//2][:2]-np.array([559,1951])))); p=al_[2]; n=len(p)//3; a,b_=p[n],p[n+2]; R.insert(4,['Em cima do Minhocão',round(a[0],1),round(a[1],1),round(math.atan2(-(b_[1]-a[1]),b_[0]-a[0]),3),round(a[2]+.1,2)]); print(R[4])
s_=MA['ser']; R.append(['Estrada da serra',round(s_[3][0],1),round(s_[3][1],1),round(math.atan2(-(s_[9][1]-s_[3][1]),s_[9][0]-s_[3][0]),3)]); s_=MA['mir']; R.append(['Subida da Cantareira',round(s_[3][0],1),round(s_[3][1],1),round(math.atan2(-(s_[9][1]-s_[3][1]),s_[9][0]-s_[3][0]),3)])
TU=json.load(open('tuneis.json')); TU.sort(key=lambda a:-len(a[1])); print('tuneis',[(len(a[1])*6,a[1][0][:2]) for a in TU])
n_=0
for (w,p),nome in zip(TU,('Túnel do Ibirapuera','Túnel da 9 de Julho')):
    p=np.array(p); a,b_=p[0],p[3]; R.insert(5+n_,[nome,round(a[0],1),round(a[1],1),round(math.atan2(-(b_[1]-a[1]),b_[0]-a[0]),3),round(a[2]+.1,2)]); n_+=1
k=J; f=lambda i,dx,dy,h:[k[i][0]+dx,k[i][1]+dy,h]
cam=[[cx-2600,ys-7600,760],[cx-900,ys-4600,230],[cx+300,ys-1900,600],f('grajau',300,-900,330),f('grajau',0,600,230),f('interlagos',300,300,280),f('santo_amaro',-200,300,260),f('diadema',-600,-300,320),f('ibirapuera',500,-700,300),f('paulista_augusta',-500,-700,260),f('paulista_augusta',400,300,300),f('centro',-300,200,300),f('santana',-300,-300,480),f('santana',-2600,300,1100),f('perdizes',-4300,1200,2300),f('morumbi',-4200,-2500,3400),[cx-5200,ys+800,4300]]
ol=[f('grajau',0,0,100),f('grajau',0,1200,60),f('interlagos',0,800,60),f('interlagos',200,1500,60),f('santo_amaro',0,900,40),f('ibirapuera',900,-300,60),f('ibirapuera',300,900,60),f('ibirapuera',100,1000,80),f('paulista_augusta',0,200,110),f('paulista_augusta',800,300,110),f('centro',0,300,30),f('santana',0,300,40),f('santana',-300,2500,300),f('centro',-500,-500,60),f('paulista_augusta',0,-800,60),f('ibirapuera',0,-1500,40),f('grajau',300,1500,40)]
open('dist/d/lugares.js','w').write('window.LUGARES='+json.dumps(R,ensure_ascii=False)+';window.TOUR='+json.dumps([[[round(v) for v in p] for p in q] for q in (cam,ol)])+';window.TOUR_T=125;')
