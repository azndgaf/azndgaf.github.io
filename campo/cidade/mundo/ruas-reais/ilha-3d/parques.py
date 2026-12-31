# Parques oficiais (Gestao Urbana / GeoSampa) nos bairros do jogo, e as linhas de metro e trem com as estacoes
import json,pickle,math,numpy as np,collections
from pyproj import Transformer
from shapely.geometry import shape,LineString,Point
from shapely.ops import transform,unary_union,linemerge
from shapely.affinity import translate
M='/home/claude/osm/g/sp-mapas/mapas/'; b=json.load(open('base.json')); tr=Transformer.from_crs(4326,31983,always_xy=True); c0=np.array(b['c']); ids=b['ids']; J={k:np.array(v) for k,v in b['jogo'].items()}; Re={k:np.array(v) for k,v in b['real'].items()}
D=pickle.load(open('rede1.pkl','rb')); CEL={ids[i]:a for i,a in D['CEL'].items()}
gj=lambda f:json.load(open(M+f+'.geojson'))['features']; utm=lambda g:transform(lambda x,y,z=None:tr.transform(x,y),g)
PQ=[]
for f in('05_Parques_Municipais_existentes','05_Parques_Estaduais_Urbanos'):
    for x in gj(f):
        g=utm(shape(x['geometry'])).buffer(0); n=x['properties']['NOME']; best=None
        for k,cel in CEL.items():
            o=J[k]-Re[k]-c0; t=translate(g,*o); 
            if not t.intersects(cel): continue
            u=t.intersection(cel); 
            if u.area>2500 and u.area>.35*g.area and (best is None or u.area>best[2].area): best=(n,k,u,g.area)
        if best: PQ.append(best)
print('parques',len(PQ)); print(', '.join('%s(%s %.0f%%, %.1f ha)'%(n.title(),k,100*u.area/a,u.area/1e4) for n,k,u,a in sorted(PQ,key=lambda q:-q[2].area)))
pickle.dump(PQ,open('parques.pkl','wb'))
