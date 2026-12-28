import mao as M,json,numpy as np
P=json.load(open('pose.json')); P0=dict(P,**{'1':[[44,3,0],[20,0,0],[8,0,0]],'2':[[48,0,0],[22,0,0],[10,0,0]]}); m0=M.mao(M.ARQ%('nelson','nelson'),P0); o0=1; m=M.mao(M.ARQ%('nelson','nelson'),P); u=M.rot(np.cross(m['u'],m['palma']),66)@m['u']
d=m0['ind']*.55+m0['med']*.45; z=m['pol']-d; y=u-z*(u@z)/(z@z); y/=np.linalg.norm(y); x=m['lado']-y*(m['lado']@y); z0=np.cross(x,y); z0/=np.linalg.norm(z0); z=z0*np.sign(z0@z); x=np.cross(y,z); B=np.stack([x,y,z]); o=(m['pol']+d)/2; R=lambda q:(q-o)@B.T
print('lado·x',m['lado']@x,'pol',R(m['pol'])*1000,'ind',R(m['ind'])*1000,'med',R(m['med'])*1000)
json.dump(dict(p=[round(float(q),5) for q in R(m['P']).ravel()],n=[round(float(q),3) for q in (m['N']@B.T).ravel()],uv=[round(float(q),4) for q in m['UV'].ravel()],i=m['I'].ravel().tolist()),open('/home/claude/repo/campo/marca/dinheiro/mao.json','w'),separators=(',',':'))
