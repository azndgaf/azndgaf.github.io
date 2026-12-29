"""Tira do montador o que o retrato precisa, na malha base: expressões, borda da pálpebra, normais."""
import sys,re;A='/home/claude/jogo/campo/personagem/escultura/';sys.path.insert(0,A)
s=open(A+'monta.py').read().replace('__file__',repr(A+'monta.py'));s=s[:s.index("XP={};KD0")]+"""
D=expr(Q,N)
bo={}
for i_,((c,R),B) in enumerate(zip(OLH,BOS)):
    u=np.linspace(B[True][0],B[True][1],80);bo[f'c{i_}']=c;bo[f'R{i_}']=R;bo[f'u{i_}']=u
    for k_ in(True,False): bo[f'y{i_}{int(k_)}']=B[k_][2](u);bo[f'z{i_}{int(k_)}']=B[k_][3](u)
np.savez('/home/claude/tmp/ret/base_'+NOME+'.npz',X=X.astype('f4'),Q=Q.astype('f4'),N=N.astype('f4'),F=F.astype('i4'),D=D,CAR=np.load(f'/home/claude/tmp/{NOME}.npz')['car'],**bo);print('ok',D.shape,[float(np.linalg.norm(d,axis=1).max()) for d in D])
"""
exec(compile(s,'monta.py','exec'))
