from mao import *
import sys
l_=lambda a,b:np.linalg.norm(a-b)
tip=X[(dono==N.index('medio_c'))]; tip=tip[(tip@u_h).argmax()]; vinco=H0+0*u_h
m=(dono==IM)|np.isin(dono,[N.index(k+'_a') for k in K[1:]]); q=X[m]; t=(q-H0)@u_h; r=(q-H0)@row; s=(q-H0)@dor
faixa=abs(t-78)<5; print('mão comprida (punho a ponta)',round((tip-H0)@u_h),'largura nos nós',round(np.ptp(r[faixa])),'grossura na palma',round(np.ptp(s[abs(t-55)<5])))
for k in K: a=[H[N.index(k+'_'+s)] for s in 'abc']+[T[N.index(k+'_c')]]; print(k,'falanges',[round(l_(a[i],a[i+1])) for i in range(3)])
w=(dono==N.index('ante2')); print('punho largura',np.ptp(((X[abs(X[:,2]-900)<6]-H0)@row)).round(), 'antebraço', round(l_(H[N.index('ante')],H0)))
g=np.load('/home/claude/pov/direita.npz'); e=np.load('/home/claude/pov/esquerda.npz')
for nm,p in [('direita',g['dentro'])]+[(k,e[k]) for k in('apoio','pente','puxa')]:
    j=6; print(nm,'polegar',np.degrees(p[6:11]).round()); 
    for i,k in enumerate(K[1:]): print('   ',k,'base %d abre %d meio %d ponta %d'%tuple((np.degrees(p[11+i*4:15+i*4])+np.degrees([REP[k][0],0,REP[k][1],REP[k][2]]))))

print('repouso',{k:np.degrees(v).round() for k,v in REP.items()})