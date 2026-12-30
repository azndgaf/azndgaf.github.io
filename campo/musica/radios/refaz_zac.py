import falas_zac2 as Z, re, soundfile as sf, glob, os
from narra import narra,SR0
src=open('falas_zac.py').read(); L=dict((m[0],(m[1],float(m[2]),m[3])) for m in re.findall(r"(\w+)=\('(\w+)',([\d.]+),'(.*?)'\)",src))
def p(n,x): sf.write(f'zac/{n}.wav',x,SR0)
N='pm_santa';P='pm_alex';D='pf_dora'
for n,(v,s,t) in L.items(): p(n,narra(t,v,(.98 if v!=P else .95) if n not in('ad1',) else 1.08,1.3 if v!=P else 1.2))
for i,t in enumerate(Z.V): p(f'v{i}',narra(t,P,.95,1.2))
for i,t in enumerate(Z.B): p(f'b{i}',narra(t,P,.95,1.2))
for i,t in enumerate(Z.R): p(f'r{i}',narra(t,P,.95,1.2))
for i,(v,s,t) in enumerate(Z.A): p(f'a{i}',narra(t,v,1.06 if v==P else .97,1.35))
for i,t in enumerate(Z.J): p(f'j{i}',narra(t,D,1.03,1.2))
for i,c in enumerate(Z.C):
    for q,(w,t) in enumerate(c): p(f'c{i}_{q}_{"o" if w=="o" else "n"}',narra(t,D if w=='o' else N,1.,1.4))
for i,m in enumerate(Z.M): 
    n=Z.M[m]; p(f'h_{m}',narra(Z.H[i%len(Z.H)].format(m=n),N,.99,1.3,musica=n)); p(f's_{m}',narra(Z.S[(i*3+1)%len(Z.S)].format(m=n),N,.97,1.3,musica=n))
print(len(glob.glob('zac/*.wav')))
