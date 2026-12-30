"""perto.py quem pose osso saida.jpg: a mão a 60 cm, de frente e de lado"""
from roupa import *; import pickle,subprocess
q,n,o,out=sys.argv[1:5]; C=Corpo(q); R=Roupa(C); d=pickle.load(open(f'p_{q}_{n}.pkl','rb')); P=R.veste(d['G'],d['O'],d['bolso'],n=='jaqueta')+d['extra']; c=d['O'][C.ix[o]]+[0,-.03,0]; k=np.sign(c[0]); fs=[]
for i,v in enumerate(([.25*k,.10,1.],[1.*k,.15,.45])): f=f'/tmp/pt_{q}_{n}_{o}_{i}'; figura(C,R,[(P,0,0,0)],f+'.npz',dict(centro=c.tolist(),camera=(c+un(np.array(v))*.9).tolist(),lente=50,largo=1.6)); subprocess.run(['python3','foto_corpo.py',f+'.npz',f+'.jpg','560','480','24'],capture_output=True); fs.append(f+'.jpg')
subprocess.run(['montage',*fs,'-tile','2x','-geometry','+2+2',out])
