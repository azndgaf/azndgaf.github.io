import sys; from concreto import *; import re
comeca(); i=FONTE.index("H=9.2"); j=FONTE.index("Z=passo("); CAB=FONTE[FONTE.index('CON=mat'):i]; exec(CAB); exec(FONTE[i:j])
P,tab=malha_pele(LASCA,pele); import time; t=time.time(); suja=lambda v:np.ones((len(v),3)); pcs,an,seg,z1,z2=monta(pele,tab,suja); print('s',time.time()-t)
for n,p in pcs.items(): print(n,sum(len(q)-2 for q in p.f),end=' ')
