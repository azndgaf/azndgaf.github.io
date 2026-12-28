import sys,numpy as np; from carros import CARROS; import hatch; from hatch import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as pl
fg,ax=pl.subplots(2,2,figsize=(18,13)); k=0
for n in ('sedan','quadrado'):
    C,r=monta(CARROS[n]); 
    for a,nomes in ((ax[k][0],['pcf']),(ax[k][1],['tampa','vig','pct'])):
        for m in nomes:
            for q in (r[m].geoms if hasattr(r[m],'geoms') else [r[m]]):
                a.plot(*q.exterior.xy,label=m); [a.plot(*i.xy) for i in q.interiors]
        a.legend(); a.set_aspect('equal')
    c=CARROS[n]; fr=c['frente_']; E=lambda q:C.volta('f',C.volta_em('f',q)); 
    for p in fr['bocas']: ax[k][0].plot(*E(densa(p,.6,True)).T,'r')
    ax[k][0].plot(*E(np.vstack([curva(fr['g_cima'],30),curva(fr['g_baixo'][::-1],30)])).T,'k'); ax[k][0].plot(*C.volta('f',r['farol3']).T,'c'); ax[k][1].plot(*C.volta('t',r['lant3']).T,'c'); k+=1
pl.savefig('/tmp/dbg.png',dpi=55,bbox_inches='tight')
