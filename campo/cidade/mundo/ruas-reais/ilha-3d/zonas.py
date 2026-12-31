# Que letreiro toca em cada pedaco do mapa: raster de 8 m, 0 = nenhum, 1 a 22 = ordem de NOMES
import json,pickle,numpy as np,math,sys
from pyproj import Transformer
from scipy.ndimage import distance_transform_edt as edt
O='/home/claude/ilha/v3/'; b=json.load(open(O+'base.json')); T=np.load(O+'terra.npz'); tr=Transformer.from_crs(4326,31983,always_xy=True); c0=np.array(b['c']); J,Re=b['jogo'],b['real']; ids=b['ids']; p,x0,y1=b['p'],b['x0'],b['y1']; lab,terra,baix=T['lab'],T['terra'].astype(bool),T['baix'].astype(bool)
NOMES=['grajau','jardins','bras','capao','paulista','farialima','augusta','centro','liberdade','perdizes','pinheiros','ibirapuera','morumbi','paraisopolis','heliopolis','ipiranga','mooca','santo_amaro','interlagos','santana','diadema','baixada']
DE=dict(paulista_augusta='augusta',mooca_tatuape='mooca'); pos=lambda k,lon,lat: np.array(tr.transform(lon,lat))-c0-np.array(Re[k])+np.array(J[k])
g=2; L=lab[::g,::g]; te=terra[::g,::g]; ba=baix[::g,::g]; H,W=L.shape; Z=np.zeros((H,W),np.uint8); X=x0+(np.arange(W)*g+g/2)*p; Y=y1-(np.arange(H)*g+g/2)*p; XX,YY=np.meshgrid(X,Y)
for i,k in enumerate(ids): Z[(L==i)&te]=NOMES.index(DE.get(k,k))+1
def dist(P):
    D=np.full((H,W),1e9)
    for a,q in zip(P[:-1],P[1:]): d=q-a; t=np.clip(((XX-a[0])*d[0]+(YY-a[1])*d[1])/(d@d),0,1); D=np.minimum(D,np.hypot(XX-a[0]-t*d[0],YY-a[1]-t*d[1]))
    return D
at=lambda q:ids[int(lab[int((y1-q[1])/p),int((q[0]-x0)/p)])]
serra=T['serra'].astype(bool)[::g,::g] if 'serra' in T.files else None
pau=[pos('paulista_augusta',*q) for q in((-46.6625,-23.5556),(-46.6560,-23.5613),(-46.6440,-23.5712))]; pau=[pau[0]+(pau[0]-pau[1])*.12]+pau; dentro=lambda k:(L==ids.index(k))&te
P1=dentro('paulista_augusta'); aug=dist([pos('paulista_augusta',*q) for q in((-46.6660,-23.5625),(-46.6612,-23.5590),(-46.6588,-23.5565),(-46.6530,-23.5515),(-46.6485,-23.5487))]); dp=dist(pau); Z[P1]=NOMES.index('paulista')+1; Z[P1&(aug<190)&(dp>140)]=NOMES.index('augusta')+1
fl=[pos('pinheiros',*q) for q in((-46.6935,-23.5668),(-46.6893,-23.5728),(-46.6868,-23.5782),(-46.6815,-23.5850),(-46.6850,-23.5925))]; D=dist(fl); F=(D<260)&te&np.isin(L,[ids.index('pinheiros'),ids.index('jardins')]); print('faria lima passa por',[at(q) for q in fl],round(F.sum()*(g*p)**2/1e6,2),'km2'); Z[F]=NOMES.index('farialima')+1
q=pos('centro',-46.6160,-23.5430); B=(np.hypot(XX-q[0],YY-q[1])<950)&dentro('mooca_tatuape'); Z[B]=NOMES.index('bras')+1
if ba.any(): Z[ba&te]=NOMES.index('baixada')+1
from scipy.ndimage import label
Z[serra]=0; la,n=label(te); t=np.bincount(la.ravel()); t[0]=0; Z[la!=t.argmax()]=0   # serra e ilhota nao tem letreiro
for i in range(1,23):                                                              # lasca solta de menos de 6 ha vira o vizinho
    la,n=label(Z==i)
    if n>1:
        t=np.bincount(la.ravel()); ruim=np.isin(la,np.where(t<6e4/(g*p)**2)[0])&(la>0)
        if ruim.any(): ix=edt(ruim|(Z==0),return_distances=False,return_indices=True); Z[ruim]=Z[ix[0][ruim],ix[1][ruim]]
from PIL import Image
S=sys.argv[1]; Image.fromarray(Z).save(S+'/zonas-8m.png',optimize=True); json.dump(dict(leia='Pixel (coluna, linha) = ((X_cm/100 - x0)/8, (y1 + Y_cm/100)/8), com X leste e Y sul da Unreal. Valor 0 = nada; n = nomes[n-1].',x0=float(x0),y1=float(y1),passo_m=8,largura=int(W),altura=int(H),nomes=NOMES),open(S+'/zonas.json','w'),ensure_ascii=False,indent=1)
json.dump(1,open('/dev/null','w')); np.save('/tmp/Z.npy',Z); print({NOMES[i-1]:round(n*(g*p)**2/1e6,2) for i,n in zip(*np.unique(Z,return_counts=True)) if i}); print(T.files,H,W)
