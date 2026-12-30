"""ver_poses.py quem poses saida.jpg [amostras]: frente, lado, costas"""
from roupa import *; import pickle,subprocess
def tira(C,R,G_,O,arq,out,extra=[],H=760,S=20,bolso=(),jaqueta=False):
    P=R.veste(G_,O,bolso,jaqueta)+extra; info=dict(centro=[0,.90,0],camera=[0,1.15,7.6],lente=88,largo=3.4); figura(C,R,[(P,0,-1.0,0),(P,-np.pi/2,0,0),(P,np.pi,1.0,0)],arq,info); r=subprocess.run(['python3','foto_corpo.py',arq,out,str(int(H*1.42)),str(H),str(S)],capture_output=True,text=True); 
    if 'Error' in r.stderr: print(r.stderr[-900:])
if __name__=='__main__':
    q=sys.argv[1]; C=Corpo(q); R=Roupa(C); fs=[]
    for n in sys.argv[2].split(','):
        d=pickle.load(open(f'p_{q}_{n}.pkl','rb')); f=f'/tmp/pp_{q}_{n}'; tira(C,R,d['G'],d['O'],f+'.npz',f+'.jpg',d.get('extra',[]),bolso=d.get('bolso',()),jaqueta=n=='jaqueta',S=int(sys.argv[4]) if len(sys.argv)>4 else 16); fs.append(f+'.jpg')
    subprocess.run(['montage',*fs,'-tile','2x','-geometry','+3+3','-background','#111','-quality','88',sys.argv[3]])
