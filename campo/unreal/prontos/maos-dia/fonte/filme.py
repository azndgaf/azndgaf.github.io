"""filme.py saida.jpg quem largura amostras: chegar, encostar, apertar e largar, de cada peça"""
from tempo import *; import subprocess
from folha import CAM
if __name__=='__main__':
    OUT,q,LG,AM=sys.argv[1:5]; M=carrega(q); fs=[]
    for n in ('porta_da_loja','geladeira','tomate','limao','garrafa'):
        f=np.load(f'f_{n}_{q}.npz'); Z,T=f['Z'],f['T']; s=spec(n,q); C,ml=camp(n); a=np.array(s['alvo'])
        for k,t in enumerate((T[1]*.42,T[1]*.80,T[1]+.05,T[3]+.1,T[4]+(T[5]-T[4])*.55)):
            x=Z[int(round(t*FPS))]; c=ctx(M,C,{},x,s['R0'],s['ombro']); e=un(np.array(CAM[n][0]))*.46; info=dict(pecas=[[PECA[n]['gltf'],PECA[n]['nos']+(['garrafa_601','garrafa_600_602','garrafa_600_1','garrafa_600_2'] if n=='garrafa' else []),np.eye(4).tolist()]],centro=a.tolist(),camera=(a+e).tolist(),lente=40,ambar=n=='garrafa'); g=f'/tmp/fm_{n}_{q}_{k}'; salva(g+'.npz',M,x,c,info,ml); subprocess.run(['python3','foto.py',g+'.npz',g+'.jpg',LG,AM],capture_output=True)
            subprocess.run(['convert',g+'.jpg','-gravity','southwest','-fill','white','-undercolor','#00000080','-pointsize','16','-annotate','+6+6',f' {["chegar","perto","encosta","aperta","larga"][k]}, {t:.2f} s ',g+'.jpg']); fs.append(g+'.jpg')
    subprocess.run(['montage',*fs,'-tile','5x','-geometry','+3+3','-background','#111','-quality','88',OUT])
