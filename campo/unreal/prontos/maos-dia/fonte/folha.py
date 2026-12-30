"""folha.py saida.jpg largura amostras quem pecas [camera...]: fotos das pegas resolvidas"""
import sys,subprocess; from quatro import *
if __name__=='__main__': OUT,LG,AM=sys.argv[1:4]; qs=sys.argv[4].split(','); ns=sys.argv[5].split(',')
CAM=dict(porta_da_loja=([-.30,.10,-.14],[-.20,.05,.27]),geladeira=([-.16,.08,.27],[.22,.06,.22]),tomate=([-.20,.12,.22],[.22,.14,.18]),limao=([-.20,.12,.22],[.22,.14,.18]),garrafa=([-.24,.08,.18],[.24,.10,.17]))
fs=[]
if __name__!="__main__": qs=[]
for q in qs:
    M=carrega(q)
    for n in ns:
        s=spec(n,q); C,ml=camp(n); x=np.load(f'x_{n}_{q}.npy'); c=ctx(M,C,s['con'],s['x0'],s['R0'],s['ombro']); a=np.array(s['alvo'])+(np.array([0,.02,.02]) if n in('tomate','limao') else 0)
        for k,v in enumerate(CAM[n]):
            e=un(np.array(v))*.30; nos=PECA[n]['nos']+(['garrafa_601','garrafa_600_602','garrafa_600_1','garrafa_600_2'] if n=='garrafa' else [])
            info=dict(pecas=[[PECA[n]['gltf'],nos,np.eye(4).tolist()]],centro=a.tolist(),camera=(a+e).tolist(),lente=40,ambar=n=='garrafa'); f=f'/tmp/c_{n}_{q}_{k}'; salva(f+'.npz',M,x,c,info,ml); r=subprocess.run(['python3','foto.py',f+'.npz',f+'.jpg',LG,AM],capture_output=True,text=True); 
            if not os.path.exists(f+'.jpg') or 'Error' in r.stderr: print(r.stderr[-1500:])
            fs.append(f+'.jpg')
if __name__=="__main__": subprocess.run(['montage',*fs,'-tile',f'{2*len(ns) if len(ns)<3 else 4}x','-geometry','+3+3','-background','#111','-quality','88',OUT])
