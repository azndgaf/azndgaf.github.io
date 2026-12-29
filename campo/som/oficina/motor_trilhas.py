import sys;sys.path.insert(0,'/home/claude/som')
from giro import *
import os
P={'fs19024':dict(t1=17),'fs19025':dict(t0=.8,t1=14.5),'cm-Suzuki-Swift':dict(t0=20,t1=36),'cm-Suzuki-SX4':dict(t0=7,t1=82),'fs425869':dict(t0=0,t1=87),'fs106553':dict(),'cm-Fiat-Panda':dict(),'cm-Citro-n-Saxo':dict(hi=7900,t1=24.5),'fs433584':dict(t0=10,t1=20),'fs152661':dict(t0=1.5,t1=13.2),'fs425648':dict(),'cm-Seat-Ibiza':dict(t1=100)}
P['fs425655']=dict(pr=[(3,1950),(5,2500),(10,3700),(13,4300),(17,5200),(20,6150),(23,5000),(25,4350),(28,3300),(30,2800),(33,2100)],anda=.02)
P['swift-lenta']=dict(k='cm-Suzuki-Swift',t0=8,t1=16.4,lo=750,hi=1500)
import matplotlib;matplotlib.use('Agg')
os.makedirs('/tmp/ab/tr',exist_ok=True)
for k,a in P.items():
    a=dict(a);f=a.pop('k',k);t0=a.get('t0',0);t,r,c=folha(f,f'/tmp/ab/tr/{k}.png',**a);np.savez(f'/tmp/ab/tr/{k}.npz',t=t+t0,r=r,c=c);print(k,round(c.mean(),1))
